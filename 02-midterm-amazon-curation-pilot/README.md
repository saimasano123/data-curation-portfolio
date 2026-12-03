# Amazon Curation Pilot (midterm)

**The question:** Before curating 42,000 scraped Amazon listings, can the riskiest step, turning text like "2K+ bought in past month" into numbers, be done reliably?

**What I did:** a random 1,000-row pilot (`random_state=42`), with a curation plan, a quality audit and a governance review. I deliberately did *not* process the full file yet; the plan lists what was left out and why.

## What I found
- 29.5% of listings had no price, 36.4% no Buy Box, and **27.3% no usable sales figure**.
- 189 rows (18.9%) held page text in the sales field, such as "No featured offers available": the scraper read the wrong part of the page.
- My parser took a number from 3 rows that did not contain the word "bought", so I planned a keyword guard (built in the [final project](../01-final-project-amazon-reseller-dataset/)).
- Sampling mattered: the first 1,000 rows of the file made the market look far busier (80.3% at 1,000+ sales) than a random sample did (14.3%).

## Files
| File | What it is |
|---|---|
| [`Midterm_Curation_Plan_and_Quality_Audit.pdf`](Midterm_Curation_Plan_and_Quality_Audit.pdf) | Problem framing, dataset choice with five checks, lifecycle plan, audit, governance |
| [`Midterm_Pilot_Notebook.ipynb`](Midterm_Pilot_Notebook.ipynb) | The pilot code |
| `pilot_curated_sample_1000.csv`, `pilot_parsing_failures.csv` | Pilot output and the 189 logged failures |

## Reflection
*What was hard:* Choosing a dataset meant accepting a cost. The candidates with permissive licenses did not have the fields the decision needed, so I chose a non-commercial one and had to say so plainly instead of hoping nobody noticed.

*What I would change:* I would have checked for duplicate products in the pilot. The final project showed that almost half of the pilot's rows were repeat sightings of the same products, which changes most of the percentages above.
