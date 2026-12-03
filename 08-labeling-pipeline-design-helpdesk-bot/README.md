# Labeling Pipeline Design: Campus Help-Desk Chatbot

**The scenario:** a campus chatbot gives two candidate answers to each student question. Labelers pick the better one, and the choices become training data. *The campus is fictional.*

**What I did:** designed the labels and a step-by-step decision order, chose who should label and why, planned quality control (double labeling, adjudication, agreement targets), estimated cost, and ran a two-person pilot on 20 items.

## What I found
- **The pilot missed my own quality bar.** The two labelers agreed on 13 of 20 items (65%), and Cohen's kappa was 0.51, below the 0.6 target set in the design.
- **25% of labels were "Unsure,"** mostly because the campus fact sheet did not cover the question. The guidelines, not the labelers, were the gap.
- I changed two cost inputs using measured pilot values: labeling took 0.6 minutes per item instead of the 2.0 I guessed, and adjudication rose from 8% to 28%. Estimated cost for 3,000 items: **$3,180 ($1.06 per item).**

## Files
| File | What it is |
|---|---|
| [`Labeling_Pipeline_Design.pdf`](Labeling_Pipeline_Design.pdf) | Guidelines, quality plan, cost, pilot results |
| `Pilot_Test.xlsx` | Both labelers' answers, agreement and kappa |
| `Labeling_Cost_Sheet.xlsx` | Cost model, before and after the pilot |

## Reflection
*What was hard:* Accepting that the guidelines I wrote were not good enough yet. One labeler also designed the items, which probably made agreement look better than it would with outsiders.

*What I would change:* Expand the fact sheet before relabeling, use a labeler who did not write the items, and rerun the pilot to see whether kappa clears 0.6.
