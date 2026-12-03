# Amazon Electronics Listings for Reseller Decisions (final project)

**The question:** Small electronics resellers want to know which products sell fast enough to stock. A public Kaggle file of Amazon listings looks like it answers that. Does it?

**What I built:** a curated dataset of **8,819 products, one row each**, from a raw file of 42,675 scraped rows. Every row says whether it has enough information to compare (a sales figure, a price and a Buy Box), and nothing missing was filled in by guessing.

## What I found
- **The "42K items" are really 8,819 products.** The scraper saw the same products again and again; one sponsored ad appears 456 times. I removed 33,856 duplicate rows using Amazon's product ID (ASIN), or the exact title when a row had no link.
- **Only 5,225 products (59%) can be fully compared.**
- **A common shortcut silently drops expensive products.** Prices like "2,299.00" contain a comma, and a plain conversion turns all 1,192 of them (every one $1,000+) into blanks.
- **Expensive products have the worst data:** 92% of products under $25 are complete, but only 52% of those over $1,000.
- **A hand check of 100 random rows found 0 conversion errors** and 6 rows with problems (warranty plans, now flagged).

## Files
| File | What it is |
|---|---|
| [`documents/4_Write_Up.pdf`](documents/4_Write_Up.pdf) | **Start here:** one-page plain-English summary |
| [`documents/1_Data_Sheet.pdf`](documents/1_Data_Sheet.pdf) | Full documentation: what was removed and why, what it must not be used for |
| [`documents/2_Validation_Record.pdf`](documents/2_Validation_Record.pdf) | Every check, with counts |
| [`documents/3_Governance_Plan.pdf`](documents/3_Governance_Plan.pdf) | Licensing, roles, checkpoints, incident procedure |
| [`documents/0_Project_Plan_Blueprint.pdf`](documents/0_Project_Plan_Blueprint.pdf) | The plan I wrote before building |
| [`notebook/ITAI3375_Final_Project_Full_Pipeline.ipynb`](notebook/ITAI3375_Final_Project_Full_Pipeline.ipynb) | The pipeline; runs top to bottom in free Colab in about a minute |
| [`notebook/Colab_run_output.pdf`](notebook/Colab_run_output.pdf) | Printout of a full run |
| `data/amazon_curated_v2.csv` | The curated dataset (8,819 × 28) |
| `data/data_dictionary.csv` | What every column means |
| `data/hand_check_100.csv` | The 100 rows I checked by hand, with problems noted |
| `data/log_*.csv`, `data/pipeline_counts.json` | Every removed row and every count, so any number can be traced |

**Source:** Kaggle, "Amazon Products Sales Dataset – 42K Items – 2025" by Ikram Sherazi, CC BY-NC 4.0. The raw file is not included; download it from Kaggle to rerun the notebook. The curated data carries the same non-commercial license.

## Reflection
*What was hard:* My first full run looked finished, and it was wrong. Rows with no product link had skipped duplicate removal, so one battery pack was still listed 746 times. I only found it by reading 100 random rows by hand. Then I made a second mistake in the hand check itself: I flagged a $1,500 calculator as an impossible price before rereading the title and seeing it was a 10-pack. Both taught me the same thing: the check is only as good as how carefully you read.

*What I would change:* Leave more time between planning and building, run the hand check before writing any documentation, and add a product-category column, checked by hand, so accessories and non-electronics can be filtered out.
