# Training-Data Adoption Audit: LMSYS Chatbot Arena Conversations

**The question:** Should a company fine-tune its language model on the public Chatbot Arena preference dataset?

**What I did:** traced the dataset's provenance and licensing chain, checked content quality in code, and answered five formal adoption questions.

## What I found
**Recommendation: decline for commercial training.**
- The dataset's own license is not the whole story: many responses come from models whose terms of service restrict using their outputs to train competing models.
- In a hand-checked sample of 6 conversation pairs, 3 (50%) contained at least one defective answer, such as invented historical facts or stray Chinese text in an English reply. The human voters correctly penalized all 3.
- The human preference votes are genuinely valuable, so the report suggests what an alternative path would need.

## Files
| File | What it is |
|---|---|
| [`Dataset_Adoption_Audit.pdf`](Dataset_Adoption_Audit.pdf) | The audit and decision |
| [`Audit_Notebook.ipynb`](Audit_Notebook.ipynb) | Code used to inspect the data |

**Source:** `lmsys/chatbot-arena-conversations` on Hugging Face. Not included.

## Reflection
*What I learned:* A public download link and a license tag do not grant commercial rights. The useful question is "what were the rights at every step before this file existed?"

*What I would change:* My hand check covered only 6 pairs, too few to estimate how common the problems are. I would review a larger random sample and report the rate with its uncertainty.
