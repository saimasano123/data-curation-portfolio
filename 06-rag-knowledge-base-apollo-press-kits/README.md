# Retrieval Knowledge Base: NASA Apollo Press Kits

**The question:** When building a retrieval (RAG) system, how much does the size of the text chunks change the answers?

**What I did:** built a knowledge base from 9 Apollo mission press kits (1,446 pages, about 652,000 words), wrote 15 test questions with known answers *before* building, and compared 300-character and 1,000-character chunks. I read every retrieved chunk, not just the answers: 30 runs, 90 chunks.

## What I found
- **Larger chunks did better.** Of 13 answerable questions, 1,000-character chunks answered 6 fully and 3 partly; 300-character chunks answered 3 fully and 2 partly.
- **Small chunks failed by cutting answers in half:** in 4 cases the right page was found but the answer was in the next chunk.
- Some failures were not retrieval at all: the model misread damaged scanned text ("B e v m" read as "five").
- **My own answer key had two errors,** which I found only because I read the retrieved chunks.

## Files
| File | What it is |
|---|---|
| [`Knowledge_Base_Evaluation_Report.pdf`](Knowledge_Base_Evaluation_Report.pdf) | Method, results, failure analysis |
| [`Process_Log.pdf`](Process_Log.pdf) | Dated log of 20 checkpoints, including what broke |
| [`RAG_Chunking_Comparison.ipynb`](RAG_Chunking_Comparison.ipynb) | The Colab notebook that ran the comparison (API key read from Colab secrets, not stored) |
| `Evaluation_Recording_Workbook.xlsx` | Question-by-question results |

**Source:** NASA Apollo press kits (US government works). The PDFs are not included because of their size.

## Reflection
*What was hard:* Most of my time went into getting a tool to work. A local model took almost 5 minutes to load on my laptop; one app answered from web search instead of my documents; a free plan ran out of embedding credits. In one tool, a hidden delimiter setting made my two chunk sizes nearly identical, so the comparison would have been invalid without my noticing. I switched to Google Colab, where I could control every setting.

*What I learned:* Check what a setting actually produces by looking at the output, instead of trusting the setting.
