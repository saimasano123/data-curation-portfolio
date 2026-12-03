"""Figures for the Lab 11 report. Run after lab11_pipeline.py: python make_figures.py"""
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

OUT = Path("out")
REAL_C, SYN_C, SYN2_C = "#2a78d6", "#eb6834", "#1baf7a"
INK, INK2, SURF = "#0b0b0b", "#52514e", "#fcfcfb"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": "#c9c8c3",
                     "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
                     "axes.spines.top": False, "axes.spines.right": False, "figure.facecolor": SURF,
                     "axes.facecolor": SURF, "axes.grid": True, "grid.color": "#ebeae6", "grid.linewidth": .6})

raw = pd.read_csv("data/heart_kaggle_uci_cleveland.csv"); raw["disease"] = 1 - raw.target
real = raw[~((raw.ca == 4) | (raw.thal == 0))].drop_duplicates()
U = pd.read_csv(OUT / "synthetic_unconditional_1000.csv")
G = pd.read_csv(OUT / "synthetic_gapfill_female_disease_300.csv")
bands = ["<45", "45-54", "55-64", "65+"]
band = lambda s: pd.cut(s, [0, 44, 54, 64, 120], labels=bands)

def bars(ax, cats, series, ylab, loc="upper right"):
    w = 0.8 / len(series); x = np.arange(len(cats))
    for i, (lab, vals, col, ns) in enumerate(series):
        b = ax.bar(x + (i - (len(series) - 1) / 2) * w, vals, w - 0.03, color=col, label=lab, zorder=3)
        for r, v, n in zip(b, vals, ns):
            ax.text(r.get_x() + r.get_width() / 2, v + 1, n, ha="center", va="bottom", fontsize=7.5, color=INK2)
    ax.set_xticks(x, cats); ax.set_ylabel(ylab); ax.grid(axis="x", visible=False)
    ax.legend(frameon=False, loc=loc)

# Fig 1: age of female disease cases, real vs gap-fill
fpos = real[(real.sex == 0) & (real.disease == 1)]
r = band(fpos.age).value_counts().reindex(bands); g = band(G.age).value_counts().reindex(bands)
fig, ax = plt.subplots(figsize=(6.2, 3.1))
bars(ax, bands, [(f"Real women with disease (n={len(fpos)})", 100 * r / r.sum(), REAL_C, [f"n={v}" for v in r]),
                 (f"Synthetic gap-fill set (n={len(G)})", 100 * g / g.sum(), SYN_C, [f"n={v}" for v in g])], "% of group", loc="upper left")
ax.set_title("Age of women with heart disease: real vs synthetic", loc="left", color=INK, fontsize=10)
ax.set_ylim(0, 100); fig.tight_layout(); fig.savefig(OUT / "fig1_age_coverage.png", dpi=200)

# Fig 2: oldpeak distribution
train_like = real  # whole clean real set for the picture
bins = [-0.01, 0, 0.5, 1, 2, 3, 7]; labs = ["0", "0.1-0.5", "0.6-1.0", "1.1-2.0", "2.1-3.0", ">3"]
rr = pd.cut(train_like.oldpeak, bins, labels=labs).value_counts().reindex(labs)
uu = pd.cut(U.oldpeak, bins, labels=labs).value_counts().reindex(labs)
fig, ax = plt.subplots(figsize=(6.2, 3.1))
bars(ax, labs, [(f"Real (n={len(train_like)})", 100 * rr / rr.sum(), REAL_C, [""] * 6),
                (f"Synthetic, unconditional (n={len(U)})", 100 * uu / uu.sum(), SYN_C, [""] * 6)], "% of rows")
ax.set_xlabel("ST depression (oldpeak)")
ax.set_title("oldpeak: the generator collapses the long right tail", loc="left", color=INK, fontsize=10)
fig.tight_layout(); fig.savefig(OUT / "fig2_oldpeak.png", dpi=200)

# Fig 3: female recall vs specificity by training setup (logistic regression, 20 splits)
ut = pd.read_csv(OUT / "utility_repeated_splits.csv"); ut = ut[ut.model == "lr"]
order = ["A real only", "B synthetic only (U)", "C real + 300 synthetic F+", "D real + real F+ repeated x4"]
short = ["A: real only", "B: synthetic only", "C: real + 300\nsynthetic F+", "D: real + real F+\nrepeated x4"]
m = ut.groupby("setup")[["recall_F", "spec_F"]].mean().reindex(order) * 100
s = ut.groupby("setup")[["recall_F", "spec_F"]].std().reindex(order) * 100
fig, ax = plt.subplots(figsize=(6.2, 3.3)); x = np.arange(4); w = 0.38
for i, (col, lab, c) in enumerate([("recall_F", "Recall, women (disease caught)", REAL_C),
                                   ("spec_F", "Specificity, women (healthy cleared)", SYN_C)]):
    ax.bar(x + (i - .5) * w, m[col], w - 0.03, yerr=s[col], color=c, label=lab, zorder=3,
           error_kw={"ecolor": INK2, "elinewidth": .8, "capsize": 2})
    for xi, v in zip(x, m[col]):
        ax.text(xi + (i - .5) * w, 3, f"{v:.0f}", ha="center", color="white", fontsize=7.5, zorder=4)
ax.set_xticks(x, short); ax.set_ylim(0, 115); ax.set_ylabel("% (mean ± SD, 20 splits)")
ax.grid(axis="x", visible=False); ax.legend(frameon=False, loc="upper center", ncol=2, fontsize=8)
ax.set_title("Effect on women in held-out real data (logistic regression)", loc="left", color=INK, fontsize=10)
fig.tight_layout(); fig.savefig(OUT / "fig3_utility_women.png", dpi=200)
print("figures written")
