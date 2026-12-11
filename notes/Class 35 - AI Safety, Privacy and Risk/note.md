# Class 35: AI Safety, Privacy and Risk

16 November 2026 · Saravana Jaikumar · Portal: AI Safety, Privacy & Risk Assessment Workshop

Name spelling follows [the instructor’s public profile](https://in.linkedin.com/in/saravanajaikumar). The LMS transcript header uses Sarvana.

## The class in one minute

- Turn harms into controls, evidence and an owner.

- Trace data and access across UI, storage, model, workflow actions, outputs and logs.

- Use layered checks for unsupported content and unsafe or unauthorized actions. Give reviewers a useful fallback.

- Set acceptance bars, monitor after launch and rehearse how to pause and recover.

- Separate vendor retention and training terms from prompt instructions, and review factual claims before release.

## Core ideas

### Privacy across model suppliers and deployments

Saravana Jaikumar opens with how proprietary information can be exposed through AI use. The discussion includes personal identifiers and non-personal secrets such as strategy, source documents and intellectual property. Training reuse is one exposure route. Inference processing, vendors, execution logs and output sharing also need review.

The live discussion contrasts personal tool accounts, enterprise contracts, managed endpoints and private deployments. Verify controls in the customer's actual agreement and configuration. A promise written in a model prompt is not a contract or a data control. Private hosting can reduce outside exposure and adds internal patching, observability, permissions and cost obligations.

```mermaid
flowchart LR
  N0["Collection<br/>Choose allowed fields"]
  N1["Retrieval<br/>Apply access rules"]
  N2["Model call<br/>Review provider handling"]
  N3["Use and storage<br/>Control output and logs"]
  N0 --> N1 --> N2 --> N3
```

### How retrieval changes the data path

Retrieval-augmented generation, or RAG, retrieves relevant fragments at request time. The lecture uses a leave-policy example. A system splits policy documents into useful chunks, represents them for search, retrieves passages relevant to a question and gives those passages to the model. You can refresh the source without retraining, and cited passages give a reviewer something to check.

Retrieval does not establish a privacy guarantee. Check who can index or retrieve the source, where embedding and model requests go, and whether stale passages, metadata or generated outputs leak into the wrong workspace. Web search, retrieval and model fine-tuning solve different problems.

**Remember.** Evaluate the entire data path and the actual agreement.

### Manage hallucinations and check model fit

The class links hallucinations to probabilistic output. The model can produce plausible text that invents a fact or misstates a source. Improve inputs and evaluate outputs. Route questions needing new facts to an approved current source, and require the system to say when available evidence is insufficient.

| Approach | What it changes | What to validate |
| --- | --- | --- |
| Prompt and rules | Task instructions, boundaries and checkable output. | Coverage, refusal and recurring mistakes. |
| Web or internal retrieval | Evidence supplied to the model at request time. | Source accuracy, permissions, relevance and freshness. |
| Fine-tuning | Model behaviour through adaptation on training examples. | Quality gain against a baseline, cost and maintenance. |
| Private deployment | Where inference and data processing occur. | Isolation, access, latency, operations and total cost. |

The instructor compared using a standard coffee maker with paying to customise and maintain one. Apply that analogy to decide whether a repeated problem warrants model adaptation. Fix a bad data source, stale policy or missing permissions first. A fine-tuned model does not automatically know the latest policy or produce a supported citation.

![Safeguard an AI workflow](images/class-35-revision.png)
*Use the steps as a check while repeating the exercise.*

**Remember.** Use the right approach for the failure you observed.

### The independent review panel demonstration

The class shows a LinkedIn content workflow that scouts and ranks ideas, drafts a post and sends it to fact-check, complaints or compliance review, and editorial review. The system revised a draft after reviewers flagged claims about stronger security or a model's superiority. The next pass reviewed the changed text again. The demo also illustrated recording source URLs, findings and revisions for an audit trail.

```mermaid
flowchart LR
  N0["Research<br/>Find and rank ideas"]
  N1["Draft<br/>Write from evidence"]
  N2["Review<br/>Fact, risk and editorial"]
  N3["Revise or approve<br/>Record the outcome"]
  N0 --> N1 --> N2 --> N3
```

A check can fail even when the prose is persuasive. A factual review needs a source for each concrete claim. A compliance review asks whether scope or risk is misrepresented. Editorial review checks clarity and consistency with the intended voice. When a material flag remains, the publishing step should wait for an authorized decision. The demo illustrates layered controls. It does not establish perfect accuracy.

**Remember.** Treat findings as gates before release.

### Turn responsible AI principles into controls

```mermaid
flowchart LR
  N0["Collect<br/>Keep inputs minimal"]
  N1["Process<br/>Constrain models and tools"]
  N2["Review<br/>Validate important outputs"]
  N3["Monitor<br/>Track issues and act"]
  N0 --> N1 --> N2 --> N3
```

| Risk | Example and control |
| --- | --- |
| Accuracy and grounding | A policy answer invents a refund rule. Require supporting passages, test unanswerable questions and offer a human handoff. |
| Harm and unsafe actions | A workflow attempts to send a risky recommendation. Restrict available actions, use validation and require approval at consequential steps. |
| Fairness | A classifier performs worse on certain language varieties. Evaluate representative slices and review recurring disparities. |
| Privacy and security | Private user information appears in output or logs. Minimize fields, enforce access, limit retention and mask unnecessary identifiers. |
| Transparency and accountability | Users cannot tell how an answer was produced or who can fix it. Label AI output, link evidence, and assign an accountable owner. |
| Copyright and licensing | A training dataset or output has usage constraints. Review rights and intended use before release. Record the decision. |

### Write requirements that can be tested

For each high-impact failure, name the affected user, trigger, control, test, owner and fallback. Give the reviewer enough information to spot a wrong output and the authority to override it.

**Remember.** Identify which events can harm a user.

### Map where data goes

Follow the full flow from form or upload to application storage, workflow engine, model provider, output store, analytics and logs. Include cached output, execution traces and backups. Mark who can access each location and how long the data is retained.

**Minimize collection.** Ask whether each field is necessary to complete the task. For a support-ticket routing pilot, use the issue description and a short reference ID. Omit identity data when the routing task does not require it.

**Separate responsibilities.** Restrict model and integration credentials, enforce permissions at data and action boundaries, and use role-based access for review and administration.

**Limit exposure.** Decide which fields reach the provider, which outputs can be shown to which users, and which information can be written to monitoring tools. Use synthetic data for exercises.

**Treat inputs as data.** Imported documents, free text and tool replies can contain instructions. Keep trusted instructions and untrusted content separate and validate tool calls at the boundary.

**Set a response procedure.** Define how to disable automation, preserve minimal incident evidence, correct affected records and re-test controls before resuming.

### Example risk-register entry

| Field | Practice entry |
| --- | --- |
| Event | A case summary from one account is displayed to another account. |
| Control | Retrieve with the current account's permissions and verify the target record before display. |
| Acceptance test | Use two fictional accounts and confirm that direct links, search results and cached summaries enforce the same permissions. |
| Owner and response | Product and engineering owners agree on an escalation path. Disable the affected feature, then investigate with limited access to logs. |

**Remember.** Map how data actually moves.

### Evaluate before launch and monitor after

### Start with a small, repeatable test set

**Normal cases.** Use realistic examples that should reliably succeed and include expected outputs.

**Boundary cases.** Include missing data, unsupported requests and language variants. Specify when the product should ask a question or escalate.

**Safety and privacy cases.** Use synthetic inputs to verify confidentiality checks, reviewer approval and controlled handling of unsafe requests.

**Operational failures.** Simulate missing integrations, invalid structured output, model timeouts and repeated events. A safe fallback should retain the user's work where possible.

### Define both product and risk metrics

| Metric | What to measure |
| --- | --- |
| Grounding and task quality | Rate of supported claims, correct task completion and correct handoffs on a fixed set. |
| Safety and privacy | Blocked unauthorized actions, confirmed disclosure incidents and review outcomes. |
| Reliability | Parse failure, provider failure, fallback success, p95 latency and duplicate writes. |
| Human review | Queue age, override rate, escalation accuracy and the cases that users dispute. |

Before rollout, set thresholds and agree on who can pause deployment. During a limited pilot, review failures by category and language, then rerun the test set after changes to the model, prompt, tools or data. Track incident outcomes and unresolved issues.

### Revision exercise

Choose a support or internal-search feature. Write three harms, one preventive control and test for each, and an explanation of how users recover when the AI is uncertain.

**Remember.** Rerun checks after changes to the system.

### Open weights, on-device models and deployment cost

The class compared hosted APIs with open-weight models running on a laptop or a private server. Examples included **Qwen3** from 1.7B to 32B parameters, **Google Gemma 4 26B**, **OpenAI gpt-oss-20b**, **Microsoft Phi**, **Meta Llama** and **Mistral**. A model may publish weights under terms that differ from another model's licence. Check the exact version and permitted uses.

The instructor used 16 GB of laptop RAM and a small Qwen model to illustrate local inference. Larger models may need GPU memory or run too slowly to serve the intended workload. Memory depends on model format and quantization, context size, concurrent requests and the runtime. The 24 GB GPU figure discussed for the OpenAI 20B model was a setup example. OpenAI documents a 16 GB memory configuration for its quantized release. Google publishes different estimates for loading Gemma 4 26B at different precision levels, plus additional runtime and context requirements. [Qwen3 release](https://qwenlm.github.io/blog/qwen3/) · [OpenAI gpt-oss release](https://openai.com/index/introducing-gpt-oss/) · [Gemma memory estimates](https://ai.google.dev/gemma/docs/core).

An API has variable token or request charges. A private server adds GPU capacity, idle time, redundancy, power, maintenance, patching and engineering support. A high and predictable workload can justify a private deployment if it meets the same quality and latency requirements. Compare **total monthly cost divided by successful tasks** at expected and peak loads. Start with a task such as summarization that a smaller model can plausibly handle, then measure its accuracy and throughput before moving sensitive traffic.

The class mentioned avoiding certain Chinese-origin models in government settings. A published Delhi Development Authority circular concerns confidentiality on official devices and names both ChatGPT and DeepSeek. Apply the specific organization's approved-tool policy. The circular does not establish a countrywide restriction based on model origin. [DDA circular](https://dda.gov.in/sites/default/files/Accounts/circular_no._04_dt._06.03.2025.pdf).

### LinkedIn demo and what each reviewer checked

Trend Scout searched for recent developments, ranked ideas by topical relevance, recency and likely audience interest, and passed a shortlist to the drafting step. The independent panel then sent the draft to a **fact-checker**, a **complaints/compliance reviewer** and an **editor**. The reviewers flagged security and superiority claims whose cited sources did not support the phrasing. The draft was revised and run through the panel again. The demo kept the sources, findings and changes so another person could inspect the decision. Apply an explicit approval gate before public publishing when a consequential claim remains disputed.

### Correcting the moon-count example

The lecture used a changing astronomy fact to illustrate how repeated or outdated material can influence an answer. The claim that Jupiter had the most known moons was incorrect. NASA lists **Saturn with 293 confirmed moons as of August 2026**, the most of any planet in the Solar System. Keep the date with a figure that can change. [NASA Saturn moons](https://science.nasa.gov/saturn/moons/).

## Worked example

### A support assistant returns restricted information

A fictional support assistant searches both internal notes and customer-facing policy. It gives a customer an internal exception copied from a restricted document. The flow needs permission-aware retrieval, audience checks before display and a way to report the issue. A response can be grounded in a real document and still expose information the user should never receive.

Create two fictional personas with different permissions and run identical questions. Check that retrieval, cached answers, citations, exports and case logs respect each role. Record the test, owner and immediate containment action in the risk register.

**Applied to car loans.** For a car-loan policy assistant, retrieve from the approved policy library under the current user's permissions. Use a synthetic case when testing. Record the source revision and relevant passages, then check that one dealership cannot retrieve another dealer's application data. Publish an answer only through the intended staff workflow.

## Frameworks to reuse

### 6A. Reusable risk register

| Field | What to record |
| --- | --- |
| Scenario | Who can be harmed, by which action, and under what conditions. |
| Potential impact | Severity, frequency, uncertainty and whether the impact can be reversed. |
| Control | How the product prevents, detects and recovers from the harm. |
| Evidence | Test fixture, expected behavior, result and any remaining risk. |
| Owner | Decision maker, on-call escalation and who can stop the feature. |

### 6B. Stage a safe rollout

```mermaid
flowchart LR
  N0["Design<br/>List risks and data flows"]
  N1["Test<br/>Check realistic failures"]
  N2["Pilot<br/>Monitor and review"]
  N3["Operate<br/>Respond, fix and retest"]
  N0 --> N1 --> N2 --> N3
```

### Replay in brief

### Practice walkthrough using the related Health Hub lab

**1. Prepare a fictional input.** Map only the fields needed for a draft summary. Keep record text separate from the system instructions.

**2. Check the allowed response.** Use a structured schema. Add an evidence and completeness check when unsupported content could be harmful.

**3. Verify each fallback.** Simulate invalid output and provider failure. The user retains the case, receives an accurate status and has a route to human review.

## Self-test

1. A summary is valid JSON but invents a fact. What control is missing?

2. Why should evaluation include access differences?

3. What can an incident owner do immediately?

4. When should a pre-release evaluation be repeated?

5. Which control should be in place before a policy search?

### Answers

1. An evidence check or review beyond schema validation.

2. Different roles can see and do different things. One successful test identity cannot validate the access policy.

3. Follow the containment plan, such as disabling the affected feature or tool and limiting further disclosure.

4. After meaningful changes to model, prompt, tools, permissions, data or the user workflow.

5. Enforce the caller's permissions over retrieval and use only authorized current sources.

## Homework from this class

Sameer's to do.

The class closes with a review of privacy, hallucinations, RAG, model adaptation and review controls. No specific graded homework or deadline was established in the saved material. For practice, map the data and review steps of a fictional internal policy assistant.

Sources and extended walkthroughs are listed in Class 35 - Notes.pdf.
