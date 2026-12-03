# Data Sheet: UCI Adult Census Income Dataset

**The question:** The "Adult" dataset (48,842 people from the 1994 US Census survey) is one of the most used datasets in machine learning, especially for fairness research. Could a stranger understand what is in it, and what it should not be used for?

**What I did:** wrote a complete data sheet (motivation, composition, collection, processing, uses, distribution), profiled the actual data, and checked the official documentation against independent research papers.

## What I found
- **The documentation says there are 6 duplicate or conflicting rows. I found 52 exact duplicates,** including 23 test rows that are copies of training rows. I could not reconcile the two numbers and recorded that.
- The dataset became the standard table for fairness research, a use its original documentation never mentions.
- Zeros in capital-gain and capital-loss could mean "none" or "not reported"; the documentation does not say.

## Files
| File | What it is |
|---|---|
| [`Data_Sheet_UCI_Adult.pdf`](Data_Sheet_UCI_Adult.pdf) | The data sheet |
| [`Profiling_Notebook.ipynb`](Profiling_Notebook.ipynb) | Code used to profile the data |

**Source:** [UCI Machine Learning Repository, Adult](https://archive.ics.uci.edu/dataset/2/adult). UCI's file server was unreachable when I worked, so I profiled a public GitHub copy and say so in the data sheet.

## Reflection
*What was hard:* Separating what the documentation says from what I could verify. Several facts, such as how consent was collected in 1994, I could only report as "not stated" or "unconfirmed".

*What I would change:* I would contact the repository about the duplicate count instead of only recording the mismatch.
