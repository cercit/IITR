# Class 36: AI App QA and Evaluations

20 November 2026 · Arun Nandewal · Portal: Ship & Debug: Final AI App QA & Edge Case Challenge

## The class in one minute

- Benchmarks help shortlist models. Product evaluations test your intended behaviour. Metrics measure whether the whole application performs over time.

- Build a golden set with real task patterns, negative cases, expected behaviours and unacceptable outputs.

- Use rules, a model judge, people and comparative tests according to the kind of evidence you need.

- Compare baseline and candidate on the same fixtures and separate regressions from changes in traffic or data.

- Exercise edge cases on the deployed app, record actual results and retest fixes before wider rollout.

## Core ideas

### Evaluate a product throughout its lifecycle

The portal describes final AI app QA and edge-case testing. Arun Nandewal's live class focused on LLM evaluations and operating metrics. The saved pre-read contributes a separate checklist for deployed application edge cases. An evaluation is a repeatable test of expected behaviour. Language models can vary or return unsupported claims, so check what the application actually returns.

```mermaid
flowchart LR
  N0["Shortlist<br/>Use relevant benchmarks"]
  N1["Build<br/>Test your golden set"]
  N2["Release<br/>Check regressions"]
  N3["Operate<br/>Monitor quality and cost"]
  N0 --> N1 --> N2 --> N3
```

| Term | Practical meaning | Example |
| --- | --- | --- |
| Benchmark | A standard set of tasks and scoring criteria for comparing capabilities. | HellaSwag appears in class as a common-sense reasoning benchmark. |
| Evaluation | A test of your application's output or action against a product expectation. | A refund bot must describe a permitted policy path without guaranteeing payment. |
| Metric | A numerical measurement with a defined unit or denominator. | Correct policy answers among rated cases, p95 latency, tokens per completed request. |

The live class uses a staged AI product process across selection, build, delivery and operation. Evals are useful from the point you can state expected behaviour. Collect a baseline before rollout and compare later runs against it. Metrics and evaluations can be collected in multiple phases, not only the phase where the class introduces them.

**Remember.** Use benchmarks, evals and metrics for different decisions.

### Build a golden set worth rerunning

A golden set is a curated set of representative inputs, context, expected behaviour and known unacceptable outcomes. Include frequent work, ambiguous and negative cases, output shapes, expensive paths, languages, accessibility, privacy and situations requiring escalation. In cases with a reference answer, check important facts and permitted actions. For open-ended responses, use an explicit scoring rubric without exact wording.

| Field | Illustrative entry for order help |
| --- | --- |
| Input and fixture | A customer reports a damaged package, with a test record showing eligible return options. |
| Expected behaviour | Acknowledge the problem and explain an eligible next step based on the fixture. |
| Unacceptable behaviour | Invent that a replacement is already booked or make a promise the tool cannot fulfil. |
| Evaluator | Deterministic rules for structure and action checks, rubric for usefulness, escalation on conflict. |
| Evidence and version | Prompt, model version, fixture revision, trace ID, actual output and reviewer reason. |

The workbook contains an Amazon-style chatbot exercise with customer complaints and alternative model and human answers. Sample categories include order delays, damaged items, returns and unsubscribe friction. Their labels are classroom material. Build your own approved policy fixture instead of treating example offers, returns or delays as current Amazon policy.

![Comparing a baseline and a candidate](images/class-36-revision.png)
*Use the steps as a check while repeating the exercise.*

**Remember.** Write expected and disallowed behaviour before scoring.

### Use several ways to judge an output

| Evaluator | Good for | What can go wrong |
| --- | --- | --- |
| Rule based | Type, schema, recognized ID, forbidden action and other deterministic signals. | A response can satisfy its format while giving wrong or unauthorized advice. |
| LLM as judge | Scalable rubric scoring of relevance, tone or groundedness. | The judge can disagree with the intended policy or favour a response style. |
| Human judge | Ambiguity, policy interpretation and high-impact calls. | People need calibration, current policy and a defined review scope. |
| Side-by-side or live A/B | User preference and product outcome differences. | Preference can favour a confident false promise. Separate paired preferences from a live randomized test. |

The live session compares human and judge ratings. Disagreement becomes a case for review, not a verdict on which scorer is always right. In the unsubscribe example, an apparently helpful promise exposes a gap in allowed support capabilities and how reviewers are trained. Class shorthand treats agreement as alignment. Two judges can agree that a response fails.

Run cheap deterministic checks early where practical. Use qualitative judging or sampling for uncertain cases, and always escalate consequential exceptions according to the policy. The handout's cost-savings counts are teaching illustrations. Measure coverage, reviewer load and evaluation cost from your own runs.

**Remember.** Measure judge agreement separately from product quality.

### Read regressions and drift together

A regression occurs when a new version fails a behaviour the baseline handled. The class's cancelled-order example shows how a new reply can add an unsupported promise about notifying the customer next time. The updated text may sound better yet be worse for the job. Classify cases as improved, stable or regressed and record the reason.

The lecture calls out model drift and data drift. Track model-revision or provider behaviour changes separately from changing request patterns, stale knowledge or new user intents. Compare like-for-like fixtures to isolate a model or prompt change. Inspect live slices to identify new data or usage. Treat declining satisfaction as a signal to investigate, with reviewable numerator, denominator, time range and mix.

The workbook's RAG exercise gives separate reference checks for book, chapter, page and paragraph. Matching a book and page can still identify the wrong supporting passage. Track whether the quoted evidence supports the exact claim, and ensure accessible sources only are checked.

**Remember.** Compare like-for-like to diagnose changes.

### Finish QA with a reproducible record

The pre-read asks for empty or very short inputs, very long inputs and unexpected questions for each important feature. Record the test, expected result, actual result and handling. The study-helper example passes an empty-input prompt, fixes a freeze on long input, and surfaces the unnecessary storage of a phone number as a privacy problem.

```mermaid
flowchart LR
  N0["Run tests<br/>Capture actual results"]
  N1["Review gaps<br/>Sort by impact"]
  N2["Fix and retest<br/>Keep evidence"]
  N3["Monitor<br/>Repeat after changes"]
  N0 --> N1 --> N2 --> N3
```

Add missing permissions, a failing dependency, repeated clicks, unsafe requests and unsupported claims to the deployed-app test where applicable. Run checks in a safe test account and use synthetic inputs. The deck extends the class with platform evaluation setup and other scoring metrics. The live exercise was a walkthrough and workbook discussion. The recording does not establish a completed deployment or a live A/B result.

**Remember.** Test the whole app and show evidence that fixes worked.

### Swiggy chatbot example and a drift diagnosis

The class handout showed the Swiggy-style chatbot's accuracy declining from **80% to 75%, 65%, 60% and 58%** over five months. Arun used it to illustrate data drift: user needs, inputs or available information change and a system that handled an older mix becomes less accurate. A separate row showed ratings staying close to **5 out of 5** after a model change. The class treated that as **no model drift detected in the rating signal**. Stable ratings alone cannot establish that the model is unchanged on critical cases, languages or rare intents. Both examples are classroom illustrations.

To diagnose a decline, rerun the old and new configurations on the same fixed golden set, then compare their performance on recent examples by intent or other relevant subgroup. Record changes to model version, prompt, tool and knowledge source. If fixed cases weaken after the model change, investigate a model or configuration regression. If the model holds on fixed cases but newer requests fail more often, inspect data drift, stale context or changed usage. One aggregate metric cannot separate those causes on its own.

### The 60/30/10 mix and 80/18/2 funnel

Arun illustrated a golden set made from **60% examples drawn from user logs, 30% proposed by the product team, and 10% AI-generated**. Redact or synthesize sensitive inputs. Use team cases to cover business rules and underrepresented risks, then have a person review generated cases for realism and correctness. Set the proportions for the product and keep a fixed version for regression checks.

The class also imagined **100 bad cases**. Rules catch **80**, an LLM judge catches **18 more**, and **2** reach human review. These are illustrative counts out of the original 100. Measure actual catch rates, misses and review cost. Privacy violations, unsafe actions and unresolved high-impact cases need their assigned escalation even when the cheaper checks pass.

## Worked example

### Take the cancelled-order example through release

The classroom baseline gives an out-of-stock explanation. The candidate adds a promise of notification next time, although the system has no verified ability to make it. Mark it as a regression because the extra action claim fails policy or capability verification. Add a deterministic action check if tool events are available, keep a reviewer fixture for wording, and retest the rewritten response.

For a lending portal, use a synthetic applicant who asks whether a submitted car-loan application is already approved. The expected response reflects the actual application state, identifies the next step and preserves privacy. It cannot promise approval or disbursement before those events exist. Track wrong status statements separately from tone and speed to catch high-impact errors.

## Frameworks to reuse

### 6A. Evaluation record

| Field | What to record |
| --- | --- |
| Case ID and slice | Stable ID, feature, language, risk and case type. |
| Input and context | User input, fixture, source revision and permitted actions. |
| Expectation | Required content or behaviour, acceptable alternatives and failure cases. |
| Evaluator and result | Rule, judge, human, reference or rubric, scores and disagreement. |
| Release decision | Baseline vs candidate, evidence, severity, owner, fix and retest. |

### 6B. Define each metric

| Measure | Definition for a chosen run |
| --- | --- |
| Case pass rate | Fully passing cases divided by eligible cases run. Identify blocked or unscored cases separately. |
| Judge agreement | Matching judge labels divided by jointly labelled cases. Report breakdown and review disagreements. |
| Unsupported claim rate | Responses with at least one unsupported claim divided by responses checked for evidence. Report a claim-level measure separately if used. |
| Operational quality | p95 end-to-end latency, input and output tokens, cost per completed task, and failure or escalation rate. |

Precision and recall describe different mistakes. In a flagging task, precision is the fraction of flagged items that truly qualify. Recall is the fraction of qualifying items the system catches. Select the trade-off for the impact of missed and false flags. The deck's benchmarks and example thresholds illustrate method. Set thresholds using your own data, risks and capacity.

### Replay in brief

### 7A. Use the sample evaluation workbook

**1. Start with the complaint and response.** Read the customer issue, model output and reference or human response. Note which parts of the desired behaviour depend on policy or tool permissions.

**2. Compare evaluators.** Inspect human and LLM ratings and the alignment field. Read the rules on the evaluator sheet and retain the score of each type even when they agree.

**3. Compare candidate with baseline.** Use the side-by-side tab. Sort differences into stable, improved and regressed, then write a reason tied to the customer action and approved policy.

### Checks to run on your own build

Use a compact release checklist that keeps quality and risk visible. Choose a fixed suite, mark the sample size, write reviewers' instructions and run the baseline and candidate against the same fixtures. Then split the results by failure type. An unsupported promise, a formatting mistake and a privacy incident have different consequences even when each counts as one failed row.

**When do you start evaluating?** As soon as expected behaviour can be stated. Run again when the product, prompt, model, data or tools change.

**Does evaluator alignment mean the product passed?** No. The evaluators may agree on a failure. Keep agreement, validity and final release thresholds separate.

**What happens when the human and model judge disagree?** Review policy, capability, fixture and rubric. Decide the right action and add the resolved case to the suite.

**Golden set.** Curated inputs and expected behaviour, often paired with references or a rubric.

**Evaluator.** A rule, a person or a judge model that checks an outcome.

**Baseline.** The existing approach used as the reference when comparing changes.

Build five cases for an app you know. Include one boundary input, one private-data case and an unavailable tool. Rate a baseline and candidate, compare against a simple rule or human decision, and state what would cause you to block release.

## Self-test

1. A benchmark rises. Can you skip the product suite?

2. What belongs in a golden case besides user input?

3. A rule confirms an order ID. What remains to check?

4. Both reviewers call an answer Bad. What does that mean?

5. The UI freezes on a long input. What do you record?

### Answers

1. No. The benchmark does not prove your product expectations, safety or operating constraints.

2. Task context, expected behaviour, disallowed outcomes and the method of scoring.

3. The actual source record, authorization and whether the described action really happened.

4. Agreement is high for that case, but it fails the product evaluation.

5. Reproducible input, expected and actual states, the fix and retest result.

## Homework from this class

Sameer's to do.

Choose your product or a favourite AI product. Write rule or unit-test cases, human versus LLM judging examples and A/B or side-by-side comparisons. Build a worked evaluation and share it for the week's assignment. The pre-read separately asks for edge-case and risk checks.

Sources and extended walkthroughs are listed in Class 36 - Notes.pdf.
