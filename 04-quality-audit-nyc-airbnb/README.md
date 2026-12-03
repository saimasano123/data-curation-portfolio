# Data Quality Audit: NYC Airbnb Listings (2019)

**The question:** Is the public NYC Airbnb dataset good enough to train a pricing or vacancy model?

**What I did:** audited a 3,000-row sample across 16 columns for completeness, uniqueness, validity, consistency, coverage and timeliness, with counts for each.

## What I found
- `last_review` and `reviews_per_month` are missing for 626 listings (20.9%), all listings with zero reviews. A model cannot tell a dormant listing from a brand-new one.
- **Coverage fails at the intersections:** shared rooms on Staten Island have only 2 observations, so any prediction for them would be untrustworthy.
- **The data is from 2019.** New York's short-term rental law (Local Law 18) and post-pandemic prices make it unsuitable for current decisions.

## Files
| File | What it is |
|---|---|
| [`Quality_Audit_Report.pdf`](Quality_Audit_Report.pdf) | The audit report |
| [`Quality_Audit_Notebook.ipynb`](Quality_Audit_Notebook.ipynb) | Code and outputs |

**Source:** NYC Airbnb Open Data (AB_NYC_2019), originally from Inside Airbnb via Kaggle.

## Reflection
*What was hard:* A dataset can look complete column by column and still fail for specific groups. Overall completeness was high; the problems only showed when I crossed borough with room type.

*What I would change:* I audited a 3,000-row sample. I would audit the full file, or at least explain how the sample could hide rare groups.
