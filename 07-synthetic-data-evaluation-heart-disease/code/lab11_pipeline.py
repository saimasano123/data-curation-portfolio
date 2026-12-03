"""
Lab 11 - Generate and evaluate a synthetic dataset.
Reproduce: python lab11_pipeline.py   (writes everything to ./out)

Requirements (versions used): python 3.13, pandas 3.0.5, scikit-learn 1.9.1,
scipy 1.18.1, sdv 2.0.0 (GaussianCopulaSynthesizer, copulas 0.14.1), matplotlib 3.11.2.
CTGAN was planned as a second generator but could not be installed (see report).
"""
import json, hashlib, warnings
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import make_pipeline
from sklearn.metrics import roc_auc_score, recall_score
from sklearn.neighbors import NearestNeighbors
from sdv.metadata import Metadata
from sdv.single_table import GaussianCopulaSynthesizer
from sdv.sampling import Condition

warnings.filterwarnings("ignore")
OUT = Path("out"); OUT.mkdir(exist_ok=True)
SEED = 11
N_UNCOND, N_GAP = 1000, 300
CAT = ["sex", "cp", "fbs", "restecg", "exang", "slope", "ca", "thal", "disease"]
NUM = ["age", "trestbps", "chol", "thalach", "oldpeak"]
FEATS = [c for c in CAT + NUM if c != "disease"]
R = {}  # results collected for the report

# ---------------------------------------------------------------- 1. real data
raw = pd.read_csv("data/heart_kaggle_uci_cleveland.csv")
R["raw_rows"] = len(raw)
R["raw_sha256"] = hashlib.sha256(Path("data/heart_kaggle_uci_cleveland.csv").read_bytes()).hexdigest()
# In this Kaggle copy, target=1 means NO disease (exang=1 -> 23% target=1; asymptomatic cp=0 -> 27%).
raw["disease"] = 1 - raw["target"]
raw = raw.drop(columns="target")
invalid = (raw.ca == 4) | (raw.thal == 0)       # codes that do not exist in the UCI codebook
R["invalid_rows"] = int(invalid.sum())
R["invalid_rows_female"] = int((invalid & (raw.sex == 0)).sum())
real = raw[~invalid].drop_duplicates().reset_index(drop=True)
R["exact_duplicates_after_invalid_drop"] = int(raw[~invalid].duplicated().sum())
R["clean_rows"] = len(real)

def grp(df):
    return np.where(df.sex == 0, "F", "M") + np.where(df.disease == 1, "+", "-")

real["grp"] = grp(real)
R["real_group_counts"] = real.grp.value_counts().to_dict()
train, hold = train_test_split(real, test_size=0.30, random_state=SEED, stratify=real.grp)
train, hold = train.drop(columns="grp"), hold.drop(columns="grp")
R["train_rows"], R["hold_rows"] = len(train), len(hold)
R["train_group_counts"] = pd.Series(grp(train)).value_counts().to_dict()
R["hold_group_counts"] = pd.Series(grp(hold)).value_counts().to_dict()

# ---------------------------------------------------------------- 2. generate
def fit_and_sample(tr, seed):
    np.random.seed(seed)
    md = Metadata.detect_from_dataframes({"heart": tr})
    for c in CAT: md.update_column(c, sdtype="categorical", table_name="heart")
    for c in NUM: md.update_column(c, sdtype="numerical", table_name="heart")
    syn = GaussianCopulaSynthesizer(md, enforce_min_max_values=True, enforce_rounding=True)
    syn.fit({"heart": tr})
    md.save_to_json(str(OUT / "sdv_metadata.json"), mode="overwrite") if seed == SEED else None
    u = syn.sample(N_UNCOND)["heart"]
    g = syn.sample_from_conditions([Condition(num_rows=N_GAP, column_values={"sex": 0, "disease": 1})])["heart"]
    return syn, u, g

syn, U, G = fit_and_sample(train, SEED)
U.to_csv(OUT / "synthetic_unconditional_1000.csv", index=False)
G.to_csv(OUT / "synthetic_gapfill_female_disease_300.csv", index=False)
R["generator"] = {"tool": "SDV 2.0.0 GaussianCopulaSynthesizer", "params": syn.get_parameters()}
R["learned_distributions"] = {k: v["distribution"] if isinstance(v, dict) else str(v)
                              for k, v in syn.get_learned_distributions().items()}
R["oldpeak_zero_share"] = {"real_train": round(float((train.oldpeak == 0).mean()), 3), "U": round(float((U.oldpeak == 0).mean()), 3),
                           "real_train_p90": float(train.oldpeak.quantile(.9)), "U_p90": float(U.oldpeak.quantile(.9))}
R["ordinal_means_by_disease"] = {c: {"real": train.groupby("disease")[c].mean().round(2).to_dict(),
                                     "U": U.groupby("disease")[c].mean().round(2).to_dict()} for c in ["ca", "slope", "cp", "thal"]}
# reproducibility check: same seed again
_, U2, _ = fit_and_sample(train, SEED)
R["reproducible_same_seed"] = bool(U.equals(U2))

# ---------------------------------------------------------------- 3. validity + plausibility
def rule_flags(df):
    f = pd.DataFrame(index=df.index)
    f["invalid_ca"] = ~df.ca.isin([0, 1, 2, 3])
    f["invalid_thal"] = ~df.thal.isin([1, 2, 3])
    f["hr_above_age_max+15"] = df.thalach > (220 - df.age + 15)
    f["oldpeak_neg"] = df.oldpeak < 0
    f["bp_out_90_200"] = ~df.trestbps.between(90, 200)
    return f
for name, df in [("real_train", train), ("U", U), ("G", G)]:
    fl = rule_flags(df)
    R[f"rules_{name}"] = {**fl.sum().astype(int).to_dict(), "any": int(fl.any(axis=1).sum()), "n": len(df)}
R["exact_copies_of_train_U"] = int(U.merge(train.drop_duplicates(), how="inner").shape[0])
R["exact_copies_of_train_G"] = int(G.merge(train.drop_duplicates(), how="inner").shape[0])
R["duplicates_within_U"] = int(U.duplicated().sum()); R["duplicates_within_G"] = int(G.duplicated().sum())
G.sample(25, random_state=SEED).to_csv(OUT / "manual_review_sample_G25.csv")

# ---------------------------------------------------------------- 4. fidelity
def fidelity(a, b):
    rows = []
    for c in NUM:
        ks = stats.ks_2samp(a[c], b[c])
        rows.append([c, "KS", round(ks.statistic, 3), round(a[c].mean(), 1), round(b[c].mean(), 1)])
    for c in CAT:
        p = a[c].value_counts(normalize=True); q = b[c].value_counts(normalize=True)
        tvd = 0.5 * p.subtract(q, fill_value=0).abs().sum()
        rows.append([c, "TVD", round(tvd, 3), "", ""])
    return pd.DataFrame(rows, columns=["column", "metric", "distance", "mean_real", "mean_syn"])
fid = fidelity(train, U); fid.to_csv(OUT / "fidelity_U_vs_train.csv", index=False)
R["fidelity_U"] = fid.to_dict("records")
cr, cs = train[CAT + NUM].corr(), U[CAT + NUM].corr()
cdiff = (cr - cs).abs()
R["corr_mean_abs_diff_U"] = round(float(cdiff.values[np.triu_indices(len(cdiff), 1)].mean()), 3)
top = cdiff.where(np.triu(np.ones(cdiff.shape), 1).astype(bool)).stack().sort_values(ascending=False).head(5)
R["corr_top_diffs_U"] = [[a, b, round(float(cr.loc[a, b]), 2), round(float(cs.loc[a, b]), 2)] for (a, b), _ in top.items()]

# ---------------------------------------------------------------- 5. coverage + bias by group
def age_band(s): return pd.cut(s, [0, 44, 54, 64, 120], labels=["<45", "45-54", "55-64", "65+"])
def cell_table(df, label):
    t = df.assign(band=age_band(df.age), sexl=df.sex.map({0: "F", 1: "M"}))
    return t.groupby(["sexl", "band", "disease"], observed=False).size().rename(label)
cov = pd.concat([cell_table(real, "real_n"), cell_table(U, "U_n")], axis=1)
cov["real_pct"] = (100 * cov.real_n / cov.real_n.sum()).round(1)
cov["U_pct"] = (100 * cov.U_n / cov.U_n.sum()).round(1)
cov.to_csv(OUT / "coverage_cells.csv"); R["coverage_cells"] = cov.reset_index().astype(str).values.tolist()
R["disease_rate_by_sex"] = {
    "real": real.groupby("sex").disease.mean().round(3).to_dict(),
    "U": U.groupby("sex").disease.mean().round(3).to_dict()}
R["female_share"] = {"real": round(float((real.sex == 0).mean()), 3), "U": round(float((U.sex == 0).mean()), 3)}

# G vs real female positives vs real male positives (does the gap-fill look female or male?)
fpos = real[(real.sex == 0) & (real.disease == 1)]; mpos = real[(real.sex == 1) & (real.disease == 1)]
comp = []
for c in NUM + ["cp", "exang", "ca", "thal", "slope"]:
    comp.append([c, round(fpos[c].mean(), 2), round(G[c].mean(), 2), round(mpos[c].mean(), 2)])
comp = pd.DataFrame(comp, columns=["feature", "real_F+ (n=%d)" % len(fpos), "G (n=%d)" % len(G), "real_M+ (n=%d)" % len(mpos)])
comp["G_closer_to"] = np.where((comp.iloc[:, 2] - comp.iloc[:, 1]).abs() <= (comp.iloc[:, 2] - comp.iloc[:, 3]).abs(), "F+", "M+")
comp.to_csv(OUT / "gapfill_vs_real_groups.csv", index=False); R["gap_compare"] = comp.values.tolist()
R["G_age_bands"] = age_band(G.age).value_counts().sort_index().to_dict()
R["realFpos_age_bands"] = age_band(fpos.age).value_counts().sort_index().to_dict()
# combination coverage: profiles of held-out F+ patients that appear in G
key = ["cp", "exang", "slope", "ca", "thal"]
gk = set(map(tuple, G[key].values)); hfp = hold[(hold.sex == 0) & (hold.disease == 1)]
R["holdout_Fpos_combo_covered"] = [int(sum(tuple(r) in gk for r in hfp[key].values)), len(hfp)]
R["G_distinct_combos"] = len(gk); R["realFpos_distinct_combos"] = len(set(map(tuple, fpos[key].values)))

# ---------------------------------------------------------------- 6. privacy (distance to closest record)
pre = ColumnTransformer([("c", OneHotEncoder(handle_unknown="ignore"), [c for c in CAT if c != "disease"]),
                         ("n", StandardScaler(), NUM)])
pre.fit(train[FEATS])
def dcr(a, ref):
    nn = NearestNeighbors(n_neighbors=1).fit(pre.transform(ref[FEATS]))
    return nn.kneighbors(pre.transform(a[FEATS]))[0].ravel()
d_hold = dcr(hold, train); d_U = dcr(U, train)
trFpos = train[(train.sex == 0) & (train.disease == 1)]; hoFpos = hold[(hold.sex == 0) & (hold.disease == 1)]
d_G = dcr(G, trFpos); d_hoF = dcr(hoFpos, trFpos)
p5 = np.percentile(d_hold, 5)
R["privacy"] = {"median_dcr_holdout_to_train": round(float(np.median(d_hold)), 2),
                "median_dcr_U_to_train": round(float(np.median(d_U)), 2),
                "p5_holdout": round(float(p5), 2),
                "U_rows_closer_than_p5": int((d_U < p5).sum()),
                "median_dcr_G_to_train_Fpos": round(float(np.median(d_G)), 2),
                "median_dcr_holdFpos_to_train_Fpos": round(float(np.median(d_hoF)), 2),
                "G_rows_closer_than_min_holdout_F+": int((d_G < d_hoF.min()).sum()),
                "train_Fpos_n": len(trFpos)}
# how many of the train F+ patients are the nearest neighbour of many G rows (memorisation concentration)
nn = NearestNeighbors(n_neighbors=1).fit(pre.transform(trFpos[FEATS]))
idx = nn.kneighbors(pre.transform(G[FEATS]))[1].ravel()
R["G_nn_concentration_top3_share"] = round(float(pd.Series(idx).value_counts().head(3).sum() / len(G)), 3)
np.save(OUT / "dcr.npy", {"hold": d_hold, "U": d_U, "G": d_G, "hoF": d_hoF}, allow_pickle=True)

# ---------------------------------------------------------------- 7. utility by group (TSTR + augmentation), repeated splits
def model(kind):
    p = ColumnTransformer([("c", OneHotEncoder(handle_unknown="ignore"), [c for c in CAT if c != "disease"]),
                           ("n", StandardScaler(), NUM)])
    clf = LogisticRegression(max_iter=2000, C=0.5) if kind == "lr" else RandomForestClassifier(300, min_samples_leaf=3, random_state=0)
    return make_pipeline(p, clf)
def evaluate(trn, tst, kind):
    m = model(kind).fit(trn[FEATS], trn.disease); p = m.predict_proba(tst[FEATS])[:, 1]
    out = {"auc_all": roc_auc_score(tst.disease, p)}
    for s, lab in [(0, "F"), (1, "M")]:
        k = tst.sex == s
        out[f"auc_{lab}"] = roc_auc_score(tst.disease[k], p[k]) if tst.disease[k].nunique() == 2 else np.nan
        out[f"recall_{lab}"] = recall_score(tst.disease[k], (p[k] >= .5).astype(int), zero_division=0)
        out[f"spec_{lab}"] = recall_score(1 - tst.disease[k], (p[k] < .5).astype(int), zero_division=0)
        out[f"n_pos_{lab}"] = int(tst.disease[k].sum())
    return out
rows = []
N_REP = 20
for rep in range(N_REP):
    tr, te = train_test_split(real.drop(columns="grp"), test_size=0.30, random_state=100 + rep, stratify=real.grp)
    _, u, g = fit_and_sample(tr, 100 + rep)
    for kind in ["lr", "rf"]:
        for setup, trn in [("A real only", tr), ("B synthetic only (U)", u),
                           ("C real + 300 synthetic F+", pd.concat([tr, g])),
                           ("D real + real F+ repeated x4", pd.concat([tr] + [tr[(tr.sex == 0) & (tr.disease == 1)]] * 4))]:
            rows.append({"rep": rep, "model": kind, "setup": setup, **evaluate(trn, te, kind)})
ut = pd.DataFrame(rows); ut.to_csv(OUT / "utility_repeated_splits.csv", index=False)
summ = ut.groupby(["model", "setup"])[["auc_all", "auc_F", "auc_M", "recall_F", "spec_F", "recall_M", "spec_M"]].agg(["mean", "std"]).round(3)
summ.to_csv(OUT / "utility_summary.csv"); R["utility_summary"] = summ.reset_index().values.tolist()
R["utility_cols"] = [" ".join(c).strip() for c in summ.reset_index().columns]
R["test_pos_F_per_split"] = int(ut.n_pos_F.iloc[0]); R["test_pos_M_per_split"] = int(ut.n_pos_M.iloc[0])
# paired difference C - A in female recall, per rep (LR)
pa = ut[(ut.model == "lr")].pivot(index="rep", columns="setup", values="recall_F")
diff = pa["C real + 300 synthetic F+"] - pa["A real only"]
R["recallF_C_minus_A_lr"] = {"mean": round(float(diff.mean()), 3), "reps_better": int((diff > 0).sum()),
                             "reps_worse": int((diff < 0).sum()), "reps_equal": int((diff == 0).sum())}
pa2 = ut[(ut.model == "lr")].pivot(index="rep", columns="setup", values="auc_F")
d2 = pa2["C real + 300 synthetic F+"] - pa2["A real only"]
R["aucF_C_minus_A_lr"] = {"mean": round(float(d2.mean()), 3), "reps_better": int((d2 > 0).sum()), "reps_worse": int((d2 < 0).sum())}
pa3 = ut[(ut.model == "lr")].pivot(index="rep", columns="setup", values="recall_M")
d3 = pa3["C real + 300 synthetic F+"] - pa3["A real only"]
R["recallM_C_minus_A_lr"] = {"mean": round(float(d3.mean()), 3), "reps_better": int((d3 > 0).sum()), "reps_worse": int((d3 < 0).sum())}

json.dump(R, open(OUT / "results.json", "w"), indent=1, default=str)
print(json.dumps(R, indent=1, default=str))
