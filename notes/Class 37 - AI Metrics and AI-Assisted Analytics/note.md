# Class 37: AI Metrics and AI-Assisted Analytics
23 November 2026 · Arun Nandewal · Academic Session 37 (Arun's own doc calls it "Class 36: AI Product Metrics")

## The class in one minute

- When asked which metrics make an AI product succeed, sort your answer into business, product and technical lenses instead of listing whatever comes to mind.
- Accuracy can't be pushed up directly; you move it through precision (fine-tuning what the model answers) and recall (training it on more of the right data).
- Each response is scored on exact wording (BLEU), meaning (ROUGE), confidence (perplexity) and human feedback such as likes, copies and shares.
- Systems that answer from company documents (RAG) are judged on citations, retrieval accuracy at document, page and paragraph level, and retrieval speed.
- After launch, watch drift and harmful prompts on the technical side, adoption and stickiness on the product side, and AI-attributed revenue and ROI on the business side.

## Core ideas

### One question, three lenses

Arun ran the whole class on one example. A user asks Microsoft M365 Copilot, "Tell me what is the best time to visit Paris from India?" Copilot mentions ongoing protests, suggests checking the travel advisory, names February–March and October–November, and offers to refine the plan if told the budget, companions and cities.

As users, the class wanted completeness (visa, fares and safety were missing), factual grounding, recency, low latency, precision to the question, usefulness, effort saved and reliability (the same prompt giving the same answer later). Then Arun flipped it: you are interviewing for a PM role at Microsoft. What metrics make Copilot successful? He called this the most common entry-level PM interview question.

The class's answers were good but scattered. He regrouped them:

```mermaid
mindmap
  root((M365 Copilot success))
    Business
      AI-attributed revenue
      Lifetime value
      ROI
    Product
      Adoption
      Time to first value
      Conversion
      Stickiness
    Technical
      Accuracy, precision, recall
      BLEU, ROUGE, perplexity
      RAG retrieval
      Drift and adversarial rate
```

He said 99% of the candidates he sees at Microsoft only name product metrics like daily active users. Few reach the technical layer. The structure also lets you talk for 35–45 minutes on one question, because you can go top-down from the business or bottom-up from the model. On how many metrics to name: as many as you can define and explain how to measure. A goal like "zero data leaks" is not a metric; "percentage of adversarial prompts caught" is.

**Remember:** a metrics answer is judged by its structure and by whether you can say how each item is measured.

### Accuracy moves through precision and recall

Accuracy is correct answers divided by total answers. Users ask for it, but a PM can't set it directly. Arun used an entrance exam to explain.

Precision is about what you attempt. Student A attempts 62 questions and gets 60 right; student B attempts 98 and also gets 60 right. A is better because A knew what to leave alone. For a model, you raise precision by fine-tuning: written instructions on what it should and shouldn't answer.

Recall is about what you studied. If you read material covering only 80 of the exam's questions, studying more raises the number you can attempt. For a model, that means training on the cases it currently fails.

His cricket example: a model covering cricket, hockey and football scores 85%. Narrow it to cricket and football and it reaches 90%; cricket alone, 92%; add more cricket data and it climbs to 94% and then 96%. You never reach 100%. Zomato would do the same with a GPT model: first restrict it to food and restaurant questions, then train it on Zomato's own data. Training on everything doesn't help; it produces a generalist that knows a little about everything and nothing well.

**Remember:** to promise better accuracy, say whether you will narrow the scope (precision) or add training data (recall).

### Scoring wording and meaning

"Syntactic" means a word-for-word match; "semantic" means the same meaning. Arun's example was the Hindi phrase "raita phail gaya": word for word it is "the curd got spilt", but it means "something got ruined". In the Paris answer, the word "Paris" must appear (syntax), while words like travel, affordable and sightseeing carry the meaning of "best time to visit" (semantics).

| Score | Measures | Suits | Benefit |
| --- | --- | --- | --- |
| BLEU | Word-for-word match against a reference | Healthcare, finance, legal | Fewer hallucinations |
| ROUGE | Match in meaning | Reasoning, creative writing | More readable, usable answers |
| Perplexity | How confident the model is | Low means grounded; high means inventive or possibly hallucinating | Tuned through temperature |

Accuracy, precision and recall are the numeric checks. BLEU and ROUGE judge wording. Human feedback is the fourth signal: thumbs up or down, copy, download, share, or choosing between two versions.

**Remember:** high-stakes domains lean on exact wording (BLEU); open-ended generation leans on meaning (ROUGE).

### RAG and its own metrics

RAG (retrieval-augmented generation) lets a company use an LLM on its own data without the data leaving its systems. Documents are split into chunks, each chunk becomes an embedding (a numeric representation of meaning), and when a user asks something, the closest chunks are retrieved and attached to the prompt. Arun demonstrated this on a RAG playground with live cricket commentary: the model answered a question about who a bowler bowled to, which GPT-3 could not have known. The LLM plays no part in chunking or retrieval; the company's own search over the embeddings does that.

Chunking can be fixed-size (for example 500 characters with a 50-character overlap so context isn't cut), recursive (split at spaces, full stops or line ends) or semantic (split by meaning).

RAG has three metrics: faithfulness (answers with citations divided by all answers), retrieval accuracy, and retrieval latency. The chunk-size trade-off is the key PM decision:

```mermaid
flowchart LR
  S["Smaller chunks<br/>book + page + paragraph"] --> A["More accurate"]
  S --> SL["Slower answers"]
  L["Larger chunks<br/>book only"] --> F["Faster answers"]
  L --> LA["Less accurate"]
```

A drug research team (Cipla was his example) will wait days for a precise source; a consumer won't wait three minutes. RAG also costs more than a plain LLM (storage, retrieval, chunking, embedding), justified by answer quality, data safety and control.

**Remember:** a retrieval score at the book level can hide failures that only show at page and paragraph level.

### After launch: drift, product and business metrics

Once live, the model is watched for four problems. Model drift: accuracy falls over months, say from 94% in January to 85% by October, visible in fewer likes and shares. Data drift: questions past the training cut-off, like today's gold rate. Concept drift: reasoning fails, as in "I live 100 metres from a car wash, should I walk there?" when the car needs washing. Adversarial rate: how many of the day's prompts were attacks, and how many were stopped.

Product metrics for an AI feature: adoption (for LLM apps, a conversation that ended, was saved or reused), time to first value (first copy, download, share or artifact), AI-driven conversion (the user starts paying) and stickiness (reuse of a new capability, measured as daily over monthly active users). Operational metrics compare the AI with a human baseline: queries per day, cost per query, cost per prediction, errors and processing time.

Business metrics: AI-attributed revenue is money paid for the AI itself, such as the extra $5 for Notion with AI or bookings made through MakeMyTrip's Myra bot. Support tickets resolved by AI are cost savings, not revenue, and are measured as cost before AI minus cost after AI. Ask early whether a product targets the top line (revenue) or the bottom line (cost); most Indian companies, Zomato and Zepto included, use AI for cost. Then come lifetime value, revenue per user (one licence may serve five people), and ROI: revenue minus cost (including GPU, inference and API), divided by cost.

**Remember:** keep AI revenue and AI cost savings in separate lines, and do the ROI maths before launch.

## Worked example

Arun's Dandi March example. Three books mention the march: Book 1 on pages 59, 61 and 63; Book 2 on pages 45 and 98; Book 3 on page 110, each on a specific paragraph. Book 4 has nothing. A student asks Copilot when the march happened and who took part. The system retrieves: Book 1 p59 para 4, Book 2 p45 para 2, Book 2 p87 para 1, Book 3 p110 para 5, Book 3 p76 para 4.

| Level | Expected | Retrieved correctly | Score |
| --- | --- | --- | --- |
| Book | 1, 2, 3 | 1, 2, 3 | 100% |
| Page | 59, 61, 63, 45, 98, 110 | 59, 45, 110 | 50% |
| Paragraph | Six exact paragraphs | Book 2 p45 para 2 | 1 of 6, about 17% |

At book level the system looks perfect. Pages 87 and 76 were wrong pulls, and only one paragraph matched.

Applied to car loans: an assistant drafting a credit appraisal memo might find the right bank statement (document level) but read the salary from the wrong month (page level). Score it at field level, and require every figure in the memo to cite its source page. That is faithfulness and paragraph-level retrieval in a credit officer's terms. On the business side, the gain is cost saved per file, not revenue.

## Frameworks to reuse

| Lens | Metric | Formula or definition | How measured | Guardrail |
| --- | --- | --- | --- | --- |
| Business | AI-attributed revenue | Revenue paid for the AI capability | Billing split | |
| Business | ROI | (Revenue − cost) ÷ cost | Finance + infra costs | |
| Product | Adoption | Conversations ended, saved or reused | Event logs | |
| Product | Stickiness | DAU ÷ MAU | Usage analytics | |
| Technical | Accuracy | Correct ÷ total answers | Eval set | |
| Technical | Faithfulness | Cited answers ÷ all answers | Eval tooling | |
| Technical | Retrieval accuracy | Correct items ÷ expected, per level | Fact table | |
| Post-release | Adversarial rate | Good prompts ÷ total prompts | Safety logs | |

## Self-test

1. Why can't a PM promise to raise accuracy directly?
2. Student A attempts 62 and gets 60; student B attempts 98 and gets 60. Which shows better precision?
3. Which score fits a legal answer better, BLEU or ROUGE, and why?
4. Retrieval is 100% at book level and 50% at page level. What should you conclude?
5. An AI bot now resolves half the support tickets. Is that AI-attributed revenue?

### Answers

1. Accuracy results from precision and recall; you change those through fine-tuning and training.
2. Student A: fewer attempts for the same correct count.
3. BLEU, because exact wording matters in legal text and it reduces hallucination.
4. The right sources are found but wrong pages are pulled, so check deeper levels before trusting answers.
5. No. It is a cost saving, measured as cost before AI minus cost after AI.

## Homework from this class

Sameer's to do. These are not done for you.

- Revise this class at least three times.
- Pick an AI-native product (Arun suggested a Zomato chat agent, a retail support agent or Sarvam's APIs) and write all these metrics for it yourself, without AI.
- Write at least a couple of PRDs that include these metrics.
- Have n8n running locally before the RAG hands-on session planned for early December.
- Fill in the class feedback form, and volunteer for the mock interview if you want to.
