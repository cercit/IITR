# Class 34: AI Product Strategy and Hugging Face

13 November 2026 · Arun Nandewal · Portal: Workshop: Build-along: Complete & Ship Your AI App

## The class in one minute

- AI-added features start with an existing habit and context. AI-native product experiences can begin with a user intent and redesign the whole task.

- The Slack and Microsoft 365 examples have different sources of workflow context. Evaluate an equivalent user task instead of listing features.

- Use model cards, dataset cards and sample tasks to shortlist candidates. Test licences, intended use, output quality and operational performance.

- Pair any leaderboard result with representative evaluation, a baseline and a pilot release decision.

- Use live discovery to build a shortlist, then use an independent pilot set to make a deployment decision.

## Core ideas

### Choose the product strategy by workflow

AI-added products bring assistance into an existing workflow. They start with users, distribution, history and a familiar interface. AI-native products start from the user's intent and can redesign what happens next around generation, review and iteration. They must earn trust and establish repeat usage.

| Question | AI-added approach | AI-native approach |
| --- | --- | --- |
| Entry point | A familiar page or action. | A user goal or prompt. |
| Main asset | Installed base and existing context. | A workflow designed around model capabilities. |
| Main challenge | Integrating into current habits and systems. | Reliable outcomes and a new habit. |
| Example in the deck | Slack recap inside a channel. | A work assistant that starts with an outcome and gathers context. |

### Teardown from each product's starting point

**Slack AI.** Uses conversation, channel and workspace context. The class shows catching up from recaps and summaries, finding decisions and checking sources where applicable. Judge the time and effort needed to understand what happened.

**Microsoft 365 Copilot.** The class shows assistance across documents, spreadsheets, presentations, meetings, files and mail. For a leadership-meeting prep example, measure whether the brief brings together permissioned sources and supports checking claims.

**AI-native comparison.** The deck imagines a new interface starting with an outcome, such as a custom playlist request or a work question. Compare how much users can steer and revise the result and how easily they can trace it.

### Consider business model and user control

The handout also describes embedded, enabled and native products and discusses per-app pricing, a bundle, inclusion in an existing licence, and usage-based charges. These are strategy exercises. Compare buyer simplicity, rising usage cost and willingness to pay. Give the user control over prompts, revisions and context retention.

**Remember.** Start the teardown with a user's job.

### Use Hugging Face to prove feasibility

```mermaid
flowchart LR
  N0["Explore<br/>Models and datasets"]
  N1["Prototype<br/>Space or inference"]
  N2["Evaluate<br/>Compare with baseline"]
  N3["Pilot<br/>Track quality and cost"]
  N0 --> N1 --> N2 --> N3
```

### What to find in the Hub

**Models.** Shortlist by task and language. Read the model card for intended use, data, metrics, known limits and licence. Record the revision you test.

**Datasets.** Open the dataset card and sample rows. Check provenance, licence, schema, language, label definitions and available splits. Make a separate representative set for your use case.

**Spaces.** Use an interactive demo to test a task and get feedback. Keep sensitive input out of a public demo and keep secrets server-side.

**AutoTrain.** The class describes a no-code fine-tuning exercise. Choose a model, map input and labels, and prepare training, validation and test splits. Compare with a baseline before deciding whether to fine-tune.

### Hands-on shortlist

For a support-ticket routing pilot, search for text classification models and intent-labelled datasets. Choose two candidates and compare on the same set of fictional ticket examples. Include ambiguous tickets and language variants. Have an unsure prediction enter a manual queue. The deck also suggests a food-image classifier as a quick Space exercise.

### Estimate model cost with representative prompts

Input and output sizes vary by tokenizer and task. Estimate typical and long-case token use, then multiply input and output tokens by their separate unit rates. Include retries in pilot cost estimates. Use the tokenizer exercise from the deck as an early sizing step.

![Model candidate checklist](images/class-34-revision.png)
*Use the steps as a check while repeating the exercise.*

**Remember.** Check cards and representative examples before committing to a model.

### Evaluate and make the release decision

| Evidence | Use it to answer |
| --- | --- |
| MTEB or similar embedding results | Does the model perform well on retrieval, similarity or classification in a relevant language and domain? |
| General LLM benchmarks from the deck | How strong is the broad snapshot of instruction following, reasoning and knowledge? The deck identifies its Open LLM leaderboard example as archived. |
| Your own representative evaluation | Does it solve your task on real input shapes, language variants and difficult examples? |
| Operational pilot metrics | Can you meet latency, error, cost-per-completed-task and review targets under expected load? |

### Illustrative ticket-routing evaluation

Compare against a keyword or manual-routing baseline. Score macro-F1 and per-class recall so common categories do not conceal missed rare categories. Measure incorrect automatic routing, human-review rate and p95 latency. Inspect low-confidence, ambiguous and multilingual examples before choosing a launch policy.

### Write a decision memo

**Recommendation.** Name the task, candidate revision, benchmark evidence, your evaluation set and the strongest alternative.

**Release criteria.** Set acceptance bars for quality, latency, cost and safety before the pilot. Log regressions, document limits and identify an owner who can halt rollout.

**Revisit triggers.** Rerun checks after model, prompt, training data or provider changes. Update the model documentation and track whether live guardrails drift.

**Remember.** Set the launch criteria before reviewing results.

### Live strategy and Hub practice

The portal lists a complete-and-ship build-along. The transcript shows a strategy class and a tour of Hugging Face. In the live work, the instructor discussed M365 Copilot pricing alternatives, searched for models and datasets, inspected fashion-related results and explored Spaces. Deck activities such as a scored model pilot and full fine-tuning are useful extensions. A class-wide completed run of those activities is unconfirmed.

The assigned product exercise was to choose an existing product, redesign it as an AI-native experience and write a PRD covering pain points, prioritised features and the proposed workflow. Treat pricing amounts discussed as illustrations, and define your own pilot evidence.

**Remember.** Capture the class demo and planned pilots as separate evidence.

### M365 Copilot pricing case

Arun used four hypothetical pricing structures to show how an AI feature changes the economics of an existing subscription. The live example says **$5.50 for Outlook Copilot, $3 for Teams Copilot and $10 for the M365 Copilot option**. The strategy handout instead records $5 for Outlook. These are classroom figures.

| Strategy | Customer upside | Business trade-off |
|---|---|---|
| Separate charges for each Copilot | Buy only the app capability you need. | Shows willingness to pay by product, but creates multiple choices and charges. |
| **$25 monthly bundle** | One price and a simpler purchase decision. | Heavy multi-app users may value it more than occasional single-app users. |
| Include Copilot in the annual M365 licence | Easy to adopt with predictable billing. | Microsoft absorbs varying inference costs in the licence economics. |
| Base M365 licence plus Copilot usage | Light users can pay for what they use. | Revenue can scale with demand, but buyers need a way to forecast and control spending. |

**Remember:** compare adoption, customer predictability, inference cost and margin at different usage levels.

### Spotify as an AI-native experience

Instead of choosing an existing playlist, the user starts by saying what they are doing, such as a morning workout. The assistant creates a playlist, adjusts it as the user describes how they feel, and can save the useful context for a later session. The class discussed voice, dynamic generation, revisions and permissioned memory. This was a redesign exercise. A practical test would compare time to useful music, how often the user corrects the playlist and whether later suggestions reflect only preferences the user chose to save.

### Hugging Face examples from the live walkthrough

- **Models:** filter for text-to-speech. Arun preferred sorting by likes for initial discovery and compared likes with GitHub stars. Likes and downloads help find candidates. Neither establishes performance on your task.
- **Model cards and arXiv:** open a model page, inspect its examples, supported libraries, usage instructions and links to research. Use an arXiv paper to understand the reported method and limits, then test the candidate on your own examples.
- **Datasets:** the fashion search surfaced a Zalando example and Fashionpedia. Check rows, labels, licence and provenance before picking by record count or popularity.
- **Spaces:** the class tried a music demo using MiniMax to turn a prompt into song material. A Space demonstrates the selected workflow and inputs. Capacity and GPU requirements depend on the model and deployment.

## Worked example

### One workflow, two AI strategies

Consider a manager who needs to prep for a recurring leadership meeting. Inside an existing collaboration product, start from the meeting or channel and summarize accessible updates. An AI-native approach could start from the desired outcome and collect context across explicitly connected tools. Evaluate both on time to a reviewable brief, unsupported claims, coverage and whether sources can be checked.

A lightweight model example uses fictional customer support tickets. A keyword baseline might route common intents but miss a rare issue. Compare it with two candidates on the same evaluation set. Examine disagreements and record the effect of routing uncertain messages to staff before comparing cost per completed ticket.

**Applied to car loans.** Compare a document checklist embedded in an existing dealer portal with an intent-first assistant for missing-document follow-up. Give both approaches the same cases, including ambiguous evidence and missing permissions. Compare time to a reviewable decision, correct guidance and the fraction needing help.

## Frameworks to reuse

### 6A. Strategy teardown template

| Dimension | Question |
| --- | --- |
| User task | Where does the user begin, what needs to be accomplished and why now? |
| Context advantage | What useful data and permissions does the product already have? |
| Workflow impact | Which steps change, which stay familiar and what control does the user need? |
| Distribution and economics | Who can adopt it, what must change in the habit, and who bears variable cost? |
| Evidence | Time and effort, quality checks, repeated use and permission or safety failures. |

### 6B. Candidate record

| Record | What to capture |
| --- | --- |
| Identity | Model name, revision, licence, card and task. |
| Evidence | Quality from the card, internal representative evaluation, baseline and known gaps. |
| Data | Relevant languages and coverage, dataset provenance, splits and restrictions. |
| Cost and operations | Typical input and output, p95 latency, errors, throughput and per-task cost. |
| Go/no-go | Acceptance bars, review plan, decision owner and revisit trigger. |

### Replay in brief

**1. Use the Model Hub.** Search for a well-defined task such as text classification. Compare two model cards, including intended use and limits, and try inference on a fictional input.

**2. Inspect the dataset.** Read the dataset card, schema and sample rows. Check labels and train/validation/test splits. Use class examples such as support intent, multilingual translation or image classification to practise.

**3. Estimate tokens.** Run a representative short and long sample through the tokenizer exercise. Translate each result into cost only with a known model-specific rate.

**4. Prototype in a Space.** Test an interactive food-image classifier or support-intent classifier. Compare with a baseline, and record what the demo cannot assess.

```mermaid
flowchart LR
  N0["Define<br/>Write the target outcome"]
  N1["Try<br/>Run a representative case"]
  N2["Check<br/>Compare expected and actual"]
  N3["Record<br/>Keep the result and decision"]
  N0 --> N1 --> N2 --> N3
```

### Checks to run on your own build

Before reading a top-line benchmark, write the task, user language and test cases you need. Then open model cards and record revision, licence, relevant metric and known limits. Try two difficult cases, such as an ambiguous ticket and a phrase mixing two languages. A high score is useful for shortlisting, and the observed failures help define the review queue and acceptance criteria.

**Is AI-native always preferable?** Choose based on distinct workflow value, distribution, user control and reliable execution. Existing context and habits may matter more than a new interface.

**What is the difference between a model and dataset card?** One describes the model's use, metrics and limits. The other describes data provenance, structure and conditions of use.

**When would you use MTEB?** When shortlisting embeddings for retrieval, similarity or another relevant task. Choose the evaluation slice that matches the application.

**Embedding.** A vector representation used for similarity, retrieval and related tasks.

**Model card.** Documentation for an available model, including intended use, performance and limits.

**Dataset split.** Separate slices for fitting, tuning and final evaluation.

Pick your own bounded AI feature. Decide whether it improves an existing workflow or warrants a new experience. Shortlist two models, write a baseline and a representative test set plan, then set a condition that would stop rollout.

Write down what the test set excludes, such as a new language or a rare service request. Missing coverage can change a release decision even when supported cases pass.

## Self-test

1. Why might AI-added launch sooner?

2. What should be held out until final scoring?

3. Why pin a revision for an evaluation?

4. Two models pass quality gates. What decides the pilot?

5. What does a model card help you check first?

### Answers

1. An existing product can supply distribution, context, workflow and customer trust.

2. A representative test set that was excluded from training and tuning.

3. It makes the candidate reproducible and reveals which changed version needs retesting.

4. Compare cost, latency, reliability, licence and ease of support for the intended workflow.

5. Intended use, model details, evidence, known limits and licence information where documented.

## Homework from this class

Sameer's to do.

Redesign an existing product such as Hotstar, Swiggy or Uber as an AI-native experience. Write a PRD covering the pain points, prioritised features and proposed behaviour. Practise the Hugging Face model and dataset searches described in class.

Sources and extended walkthroughs are listed in Class 34 - Notes.pdf.
