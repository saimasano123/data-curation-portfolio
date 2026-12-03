# Reflection: What This Course Changed

## How my work changed over the term
My first assignments argued from definitions. The memo on FAIR data explains what the principles mean; the cancer-dataset assessment says the data is "valuable". By the end, every claim I made came with a count: 52 duplicates where the documentation says 6, 3 of 6 sampled conversations defective, 33,856 duplicate rows removed, 13 of 20 labels in agreement. The biggest change in my work is not a tool I learned. It is that I stopped writing "the data looks good" and started writing "I checked N items and M had problems."

## What was difficult

**Tools broke more often than the data did.** In the knowledge-base project I spent most of my time getting software to run: a local model that took almost 5 minutes to load, an app that answered from the web instead of my documents, a free plan that ran out of credits. Worse, one tool's hidden setting made my two experimental conditions nearly identical, and I only caught it by looking at the actual chunks. I learned to check what a setting produces, not what it says.

**My own checks found my own mistakes.** In the Apollo project, two of my answer-key entries were wrong. In the final project, my first full run left one product listed 746 times, and in the hand check I then marked a $1,500 calculator as an impossible price before rereading the title and seeing it was a 10-pack. Each time, the mistake was mine, and the only reason I found it was that I read the actual rows instead of trusting the summary.

**Saying no felt like failing, at first.** Two of my projects ended in a recommendation not to use the data: the synthetic heart-disease records, which taught a model "woman → disease", and the Chatbot Arena dataset, which carries licensing risk. I expected a project to end with something that works. I now think recommending against unfit data is one of the most valuable things a curator does.

**My own standards were not always met.** My labeling pilot reached a kappa of 0.51 against the 0.6 target I had set in the same document. It would have been easy to soften the target after the fact. Reporting that the guidelines were not ready yet was the honest result.

## What I would do differently
- **Start validation earlier.** In several projects, including the final one, I checked the data after most of the writing was done, and the checks changed the numbers. I would now run a hand check before writing documentation.
- **Use bigger samples where it matters.** A 6-pair sample or a 3-file pipeline test says very little. I would size samples to the claim I want to make.
- **Leave more time between planning and building.** My final project plan and build ran close together, so the full-file run was the part under the most time pressure.
- **Look for duplicates first.** In the Amazon data, almost half the rows were repeat sightings of the same products. Every percentage I reported in the midterm would have changed if I had checked that on day one.

## What I am taking into a job
Document what you removed and why, not only what you kept. Count your own errors. Treat "unknown" as an answer you record, not a gap you fill in. And when the data is not fit for the job, say so.
