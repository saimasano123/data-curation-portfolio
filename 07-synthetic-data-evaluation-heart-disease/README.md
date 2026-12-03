# Synthetic Data Evaluation: Heart-Disease Records

**The question:** The UCI Cleveland heart-disease dataset has only 24 women with heart disease out of 296 patients. Can synthetic records fill that gap?

**What I did:** defined the gap before generating anything, fit a Gaussian copula model (SDV) on a 207-row training split, generated 1,000 general rows and 300 rows of women with disease, and tested them for fidelity, utility and realism, including a manual review.

## What I found
**My recommendation: do not use the synthetic rows for the gap they were meant to fill.**
- The synthetic "women with disease" looked more like men with disease on 7 of 10 features.
- The generator erased the link between disease and two of its strongest predictors, and collapsed one distribution (oldpeak mean fell from 1.1 to 0.2).
- Adding them raised recall for women from 69% to 96% but dropped specificity from 97% to 36%: the model learned "woman → disease".
- Simply repeating the 17 real cases did better.

## Files
| File | What it is |
|---|---|
| [`Synthetic_Data_Evaluation_Report.pdf`](Synthetic_Data_Evaluation_Report.pdf) | The report and decision |
| `code/lab11_pipeline.py`, `code/make_figures.py` | Generation and evaluation code |
| `outputs/fig1_age_coverage.png`, `fig2_oldpeak.png`, `fig3_utility_women.png` | Key figures |
| `outputs/*.csv`, `outputs/results.json` | Synthetic sets, evaluation tables, manual review sample. **All rows in the synthetic CSV files are generated, not real patients.** |

**Source:** UCI Heart Disease (Cleveland). The real data file is not included; download it from the [UCI repository](https://archive.ics.uci.edu/dataset/45/heart+disease).

## Reflection
*What was hard:* The headline number (recall up from 69% to 96%) looked like success. It took the specificity drop and a manual review to see that the model had learned a shortcut.

*What I learned:* A negative result is a real result. Recommending against the data I generated was the most useful thing this project produced.
