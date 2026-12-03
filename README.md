# Data Curation Portfolio — Saima Sano

Work from **ITAI 3375 Curating Data for AI Optimization** (Fall 2026). Each folder is one project: a real or realistic dataset, a decision someone needs to make, and the evidence I gathered before recommending anything.

**If you have five minutes, start with [the final project](01-final-project-amazon-reseller-dataset/).** I took a 42,675-row scraped Amazon file, found that it held only 8,819 distinct products, and built a documented, validated dataset with a notebook that reproduces every number.

## What's here

| # | Project | What I did | Main skill shown |
|---|---|---|---|
| 01 | [Amazon reseller dataset (final project)](01-final-project-amazon-reseller-dataset/) | Cleaned, deduplicated and documented 42,675 scraped listings into 8,819 products | End-to-end curation, validation with counts |
| 02 | [Amazon curation pilot (midterm)](02-midterm-amazon-curation-pilot/) | 1,000-row pilot that tested the riskiest step before building the full pipeline | Planning, piloting, quality audit |
| 03 | [Data sheet: UCI Adult census data](03-data-sheet-uci-adult-census/) | Full documentation of a widely used dataset; found 52 duplicates where the source documents 6 | Documentation for strangers |
| 04 | [Quality audit: NYC Airbnb listings](04-quality-audit-nyc-airbnb/) | Audited 3,000 listings for completeness, duplicates, coverage and timeliness | Data quality measurement |
| 05 | [Governance plan: college AI assistant](05-governance-plan-college-ai-assistant/) | Laws, named roles, audit checkpoints and an incident procedure for a student-records chatbot | Governance and compliance |
| 06 | [Knowledge base: NASA Apollo press kits](06-rag-knowledge-base-apollo-press-kits/) | Built and tested a retrieval system over 1,446 pages; compared two chunk sizes on 15 questions | Retrieval data preparation and evaluation |
| 07 | [Synthetic data: heart-disease records](07-synthetic-data-evaluation-heart-disease/) | Generated synthetic patients to fill a gap, tested them, and recommended **not** using them | Evaluating generated data honestly |
| 08 | [Labeling pipeline: help-desk chatbot](08-labeling-pipeline-design-helpdesk-bot/) | Designed labeling guidelines, ran a two-person pilot, measured agreement and cost | Annotation design, inter-rater agreement |
| 09 | [Training-data audit: Chatbot Arena](09-training-data-adoption-audit-chatbot-arena/) | Traced the licensing of a public LLM preference dataset; recommended declining it | License and provenance tracing |
| 10 | [Text extraction: job postings](10-text-extraction-pipeline-job-postings/) | Turned unstructured text files into structured records and recorded what was lost | Unstructured-to-structured pipelines |
| 11 | [Choosing sources and checking licenses](11-choosing-sources-repositories-and-licenses/) | Compared three repositories for one task; traced a dataset's license to its source | Source selection |
| 12 | [Data as a business asset](12-data-as-a-business-asset/) | Valued a public cancer dataset for a decision-maker; argued that closed data can still be FAIR | Data valuation, FAIR principles |
| 13 | [Economics of data programs](13-economics-of-data-programs/) | Costed a three-year data program and planned how to absorb a 50% QA budget cut | Cost modeling, decision memos |
| 14 | [The data curation job market](14-the-data-curation-job-market/) | Profiled five job postings and an industry, and mapped my skill gaps | Career research |

Each folder has its own README: what the project is, what I found, which files to open, and a short reflection on what was hard and what I would change.

**[Reflection on the course as a whole](REFLECTION.md)**

## How to read the files

- **PDF** files open directly on GitHub. They are the written reports.
- **.ipynb** files are Jupyter/Google Colab notebooks. GitHub shows them with their outputs. To rerun one, open it in [Google Colab](https://colab.research.google.com/) with *File → Upload notebook*.
- **.csv** and **.xlsx** files are data and working spreadsheets. Download them to open in Excel.

## What is not included, and why

- **Raw source datasets.** Each folder says where to download them. Some licenses do not allow redistribution, and the Amazon data was scraped by a third party, so I share only my curated outputs.
- **Course slides and readings.** They belong to the instructor.
- **Some organizations and people in the governance and memo projects are fictional.** Each document says so where it applies.
