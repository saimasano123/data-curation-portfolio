# Text Extraction Pipeline: Job Postings

**The question:** How do you turn unstructured text into structured records, and what gets lost on the way?

**What I did:** built a pipeline that reads job-posting text files and extracts title, organization, location, pay and skills into one record per file, then documented what went in, what came out, what was discarded and who could be misrecorded.

## What I found
- 3 of 3 files were extracted (100%). One posting has no pay because the original did not list it, and it was left blank, not guessed.
- The schema discards the original wording and anything outside the chosen fields.
- Postings with several locations, or pay given both hourly and yearly, would be recorded poorly by this schema.

## Files
| File | What it is |
|---|---|
| [`Extraction_Pipeline_Write_Up.pdf`](Extraction_Pipeline_Write_Up.pdf) | What went in, what came out, what was lost |
| [`Extraction_Pipeline.ipynb`](Extraction_Pipeline.ipynb) | The pipeline |
| `curated_output.csv` | The 3 structured records |

## Reflection
*What was hard:* Three clean files made the pipeline look perfect. A 100% extraction rate on 3 files says very little.

*What I would change:* Test it on messier real postings, and add fields for multiple locations and pay ranges.
