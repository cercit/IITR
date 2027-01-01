<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/class-37-ai-metrics-and-ai-assisted-analytics/ . Share with this credit and link; terms in LICENSE.txt -->

# Class 37: Which numbers to watch in an AI product

23 November 2026 · Arun Nandewal · Portal title: "AI Metrics & AI-Assisted Analytics"

## The class in one minute

- Asked "Which metrics?", don't fire off a list. Go floor by floor: business, product, running it, model.
- Precision: when it answers, is it right? Recall: did it find everything?
- For RAG, check the search first and the answer after.
- After launch, results can get worse without anyone touching the product.
- For each number, say how you'd measure it. If you can't, leave it out.

## Core ideas

### Four floors

![Four floors](images/fig-1-floors.svg)
*Question from class: "You run Microsoft 365 Copilot. What do you measure?" Most people name only one floor.*

### Precision and recall

![The exam](images/fig-2-exam.svg)
*The teacher's exam story. Accuracy alone wouldn't show you why B lost marks.*

They pull against each other. Tell the AI "answer only when sure", and precision goes up, but it stays silent more often. Give it better papers to read, and recall goes up.

**Which matters more?** Finding fraud: recall, don't miss one. Telling a customer the rate: precision, don't be wrong.

### Checking a RAG search

![RAG pages](images/fig-3-rag.svg)
*"Who joined the Dandi March?", asked over four books.*

If the right page never came, the best model can't answer well. The third check is **faithfulness**: does the answer say only what the pages say?

Cut the papers into **small pieces** and you find the exact line, but may lose what's around it. **Big pieces** keep the story, but bring a lot you don't need. Try two or three sizes on your own questions.

### Scores you'll hear about

| Name | In simple words |
|---|---|
| BLEU | Do the words match a model answer? Made for translation |
| ROUGE | How much of the model answer's words are covered? Made for summaries |
| Perplexity | How surprised the model is by a text. Lower means less surprised. It doesn't mean "true" |
| People's feedback | Thumbs up, copied, downloaded, shared |

### After launch

![Drift](images/fig-4-drift.svg)
*A smaller number means nothing until you know which of the three it is.*

### Corrections

| Said in class | More exact |
|---|---|
| ROUGE measures meaning | It counts matching words, like BLEU. For meaning, use an AI judge or a score such as BERTScore |
| Page-level "accuracy" is 3 of 6 | That's recall. Precision is 3 of 5. You need both |
| Concept drift is when the model can't reason, like walking to the car wash | That's a reasoning mistake. Concept drift is when the right answer itself changes |
| Fine-tune to raise precision, train on more to raise recall | One way. Usually you first change the prompt, the "how sure" limit and the papers |

## Worked example

### Is a support bot worth it?

Numbers from class, with my steps shown.

| Person | |
|---|---|
| Works | 6 real hours a day, 5 minutes for each question |
| Answers | 12 an hour × 6 = **72 a day** |
| Costs | ₹2,000 a day |
| One answer | 2,000 ÷ 72 = **about ₹28** |

Now the bot (my made-up numbers): ₹3 for each answer, but 30 of 100 questions still go to a person.

100 questions cost 100 × 3 + 30 × 28 = 300 + 840 = **₹1,140**. By people alone: **₹2,800**.

So it saves ₹1,660 for each 100 questions. But if wrong answers bring those customers back a second time, the saving shrinks. Watch that number too.

**Applied to car loans** (my example). A bot that tells dealers which papers are missing. *Business:* days from first file to approval. *Product:* dealers who use it again next week. *Running:* cost per file. *Model:* of 100 files, how many missing papers did it find (recall), and how many times did it ask for a paper that was already there (precision)? The last one makes dealers stop using it.

## Frameworks to reuse

### Answer the metrics question in an interview

1. Ask: "Who uses it, and for what job?"
2. Name one main number.
3. Give one number from each floor, and how you'd measure it.
4. End with one number that must *not* get worse.

### Metrics sheet

| Floor | Number | How it's measured | Today | Goal | Bad sign |
|---|---|---|---|---|---|
| Business | ___ | ___ | ___ | ___ | ___ |
| Product | ___ | ___ | ___ | ___ | ___ |
| Running | ___ | ___ | ___ | ___ | ___ |
| Model | ___ | ___ | ___ | ___ | ___ |

## Self-test

1. A bot answers 50 of 100 questions and 45 are right. Precision? Recall?
2. The search brings 10 pages, 4 are useful, and 5 useful ones exist. Precision? Recall?
3. Revenue went up after you launched the AI. Is it "AI revenue"?
4. The bank changes its fee and the bot tells the old one. Which drift?
5. A startup uses OpenAI's model. What will an investor ask?

### Answers

1. 45 of 50 = 90%. 45 of 100 = 45%.
2. 4 of 10 = 40%. 4 of 5 = 80%.
3. Only the part you can link to it, such as the ₹ people pay extra for the AI plan.
4. Concept drift. The right answer changed.
5. "What stops OpenAI or Google from copying you?"

## Homework from this class

- Pick an AI product and write all its metrics by yourself, without AI.
- Put metrics into two PRDs.

The metrics sheet for a food app's chat helper is mine to write. For the PRDs, see Class 34.
