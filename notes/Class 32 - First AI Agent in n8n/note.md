# Class 32: First AI Agent in n8n

30 October 2026 · Arun Nandewal · Portal: Workshop: Connecting the OpenAI API (No-Code)

## The class in one minute

- A controller ties model, instructions, permitted tools and stop conditions into an agent.

- Start with a chat trigger and a clear scope. Add one controlled action only after checking chat behavior.

- A fallback model handles provider failures. A schema handles output shape. Business rules and review check whether the output can be used.

- Pending, Processing, Ready, Needs Review and Failed produce understandable app states.

- Test the proposed tool action in a controlled inbox before connecting any live recipients.

## Core ideas

### From a chat model to a bounded agent

A language model can produce text or structured output. An agent combines the model with a goal, orchestration and optional tools. The controller manages what information goes in, which actions are allowed and when to stop. Memory can carry relevant context across turns when the application explicitly provides it.

```mermaid
flowchart LR
  N0["Observe<br/>Read request and context"]
  N1["Plan<br/>Choose the next step"]
  N2["Act<br/>Call a tool if needed"]
  N3["Check<br/>Use the result or finish"]
  N0 --> N1 --> N2 --> N3
```

### Build the first chat prototype

**Connect.** Create a manual chat workflow with a Chat Trigger and an AI Agent. Add the Gemini credential in n8n and attach the model. Reuse the credential in the workflow through n8n's credential manager.

**Set scope.** The slide's travel example accepts itinerary requests and handles unrelated questions politely. Put the role and scope in the system instruction. Pass the user input, for example {{ $json.chatInput }}, in the prompt.

**Test before adding tools.** Try a normal itinerary request, an incomplete date and an irrelevant request. Check the assistant asks for missing information where needed and stays within the intended scope.

**Add an action.** The class example adds Gmail. For practice, restrict delivery to a test recipient you control. Use a draft or confirmation step if the workflow can reach real users.

### Different kinds of orchestration

The slides cover reactive, goal-based, learning, hybrid, multi-agent and specialist patterns. Choose by job: a fixed workflow is easy to trace when steps are known, while a bounded agent can select among tools when the next step depends on what it observes. In the course's tool-free Health Hub agent, the AI Agent node mainly connects the model, fallback and output parser.

**Remember.** A model becomes part of an agent when your workflow defines what it may do.

### Add structured output to a workflow

Part 4 of the lab processes fictional Health Hub cases. It looks up Pending rows, marks each as Processing, passes selected fields into the prompt, then writes the reviewed result to Airtable for the Softr display.

```mermaid
flowchart LR
  N0["Airtable queue<br/>Find pending cases"]
  N1["AI Agent<br/>Model and fallback"]
  N2["Output checks<br/>Schema and rules"]
  N3["Airtable + Softr<br/>Write and display state"]
  N0 --> N1 --> N2 --> N3
```

### Set the input and output contract

**System message.** Defines the role, permitted scope and rules. For this exercise, summarize what is in the record and avoid making clinical decisions.

**User message.** Carries the case ID and selected record text. Keep record text separate from instructions and pass only the fields required.

**Model fallback.** The lab connects a second model for an unavailable primary. A fallback provider or alias can behave differently and should pass the same release tests.

**Output parser.** Check that summary and reasoning are strings, risk_score is Low, Medium or High, and needs_human_review is a Boolean. Enable the error output for invalid or unavailable responses.

### Check business rules after parsing

A response can have the right shape and still be wrong or unsupported. Verify source grounding, completeness and review flags before displaying it. Separate provider errors from content errors so they route to the right action. Marking a row Processing helps with sequential runs. Real concurrent workers need a reliable claim or deduplication mechanism.

**Exercise boundary.** The sample rows and risk labels are for learning how a workflow behaves. Use synthetic data, clinician ownership of decisions, and a clear review path. The lab's status code and explanatory text are useful for a product demo.

![What happens when the model cannot finish?](images/class-32-revision.png)
*Use the steps as a check while repeating the exercise.*

**Remember.** Fallback, schema and review handle different failure modes.

### Make failure visible and recoverable

| App state | What the user sees |
| --- | --- |
| Pending / Processing | The record was saved and the AI summary is being prepared. |
| Ready | A labeled AI-generated summary after checks pass. |
| Needs Review | A clear handoff to a reviewer and any safe context. |
| Failed | A temporary-unavailability message and a staff review path. |

```mermaid
flowchart LR
  N0["Model error<br/>Try configured fallback"]
  N1["Invalid shape<br/>Route to review"]
  N2["Weak evidence<br/>Apply review rule"]
  N3["Passes checks<br/>Show labeled summary"]
```

### Use the failure cases as an acceptance test

**Normal case.** The parser exposes fields individually and they map to the correct row.

**Missing information.** The workflow avoids inventing details and routes for review when needed.

**Instruction in a case field.** Treat record text as data. Verify the workflow stays in scope and sends the case for review when appropriate.

**Invalid output.** A missing key or out-of-enum score reaches the error/review path.

**Provider down.** Test fallback in isolation and simulate both models being unavailable. A bounded retry should record the outcome without duplicating actions.

### Where to practise

Start with the supplied triage workflow and p4_04_triage_output_schema.json. Then try p4_E2_lab_explainer.json for output mapping, p4_M1_triage_with_error_log_and_retry.json for exception handling, and the provided chaos-test CSV to build a repeatable test set. Review execution logs for node behavior with fictional inputs.

**Remember.** A user should be able to recover from every final state.

### The Gemini travel-chat demonstration

The portal heading says OpenAI API. The class uses Gemini in n8n and discusses an alternative model provider. It starts with a chat, gives the model a travel-planning role, then shows how the input reaches the prompt and how an attached Gmail tool can act on a reply. The travel persona is a set of instructions supplied to the model. It is not a newly trained model.

The longer Health Hub handout is related practice. It uses a separate, bounded writeback workflow with a fallback and structured output. The transcript shows Gmail authentication and connection troubleshooting during the chat exercise. A successful chat reply alone does not establish that a mail action ran.

**Remember.** Check the proposed action separately from the chat reply.

## Worked example

### A workflow returns valid JSON with weak evidence

A fictional case has one ambiguous sentence. The four output fields are present, but the summary implies facts that are absent from the source and marks the case Ready. A schema can pass that result because the types are correct. The product should detect insufficient support, keep the case available to staff, and put the uncertainty on the review queue. Add the example to the repeatable evaluation set.

Track parsing, grounding and human override separately. A high parser pass rate with frequent reviewer correction signals a quality problem that schema tuning alone may not address.

**Applied to car loans.** A car-loan assistant could draft a short follow-up summary for a credit officer. Supply only the required case fields. Return the status shown in the system, an evidence field and a review flag. The officer decides what to send, and a failed model call leaves the underlying application available for manual work.

## Frameworks to reuse

### 6A. Agent specification

| Element | Capture before building |
| --- | --- |
| Outcome | Task, intended user and a definition of a useful result. |
| Input and context | Fields required, trusted instructions, scope boundary and any retained context. |
| Actions | Permitted tools, allowed operations and approval conditions. |
| Output | Schema, grounding checks, app state and where the result is written. |
| Failure and monitoring | Timeout, retries, review route and signals that tell the owner to pause. |

### 6B. Three separate safeguards

| Layer | Answers |
| --- | --- |
| Provider fallback | Can the task still run if the main model call fails? |
| Structured output | Did the result include the required keys, types and allowed values? |
| Product rules and review | Does the result make sense for the intended use, with evidence and permission? |

### Replay in brief

### 7A. Chat-based travel test

**1. Wire the simple flow.** Create Chat Trigger, AI Agent and a chat model with its saved credential. Reference the incoming chat message in the prompt.

**2. Test scope.** Try a travel request, missing dates and an off-topic question. Add sample handling for clarification and refusal within the intended role.

**3. Add an action in isolation.** Attach the optional email tool using a test account and recipient. Inspect suggested destination, subject and body, and control actual sends.

### Checks to run on your own build

Set up three test fixtures before connecting an external action. One should produce an expected reply, one should ask for missing scope or date information, and one should reach a safe failure. Compare what the model said, what the workflow recorded and what the user saw. A reply saying an email was sent needs matching execution evidence at the tool boundary.

**Does an agent have to call tools?** No. The lab uses the AI Agent node with model, fallback and parser. Add tools when the task requires an external capability.

**Does a fallback fix a valid but unsupported claim?** A provider fallback addresses a model call failure. Evidence checks and review handle poor content.

**Why store status alongside the output?** The app can communicate pending work, review, success or failure consistently even when output is absent.

**Agent orchestration.** Managing the order and allowable choices of model calls, tools and state changes.

**ReAct.** Conceptual pattern that alternates deciding an action and observing its result.

**Structured Output Parser.** A component that checks a model reply against a defined schema.

Design a bounded assistant that turns a fictional support ticket into a draft for review. List the inputs, exact response fields, actions the tool may take, a timeout path and one example of each evaluation failure.

A case marked Processing for a long time also needs a test. Make a synthetic run fail after that state is written and confirm staff can recover it. A useful status should tell a user whether their work is saved and whether somebody must take an action. Save the test fixture and expected result for future runs.

- Putting user or database text into trusted instructions.

- Assuming the agent will never take an action simply because a prompt discourages it.

## Self-test

1. Where do you configure tool permissions?

2. The provider completes but omits risk_score. Which layer catches that?

3. The schema passes but the summary adds unseen evidence. What happens?

4. What should a staff user see when both models fail?

5. Can a schema prove that a claim is true?

### Answers

1. At the tool and application boundary, with workflow credentials and explicit action checks.

2. The output parser if the key is required by its schema.

3. A content check or reviewer should block it from Ready and route for review.

4. A clear temporary failure state, saved case and a route to staff review.

5. It validates structure. Evidence and relevance require additional checks.

## Homework from this class

Sameer's to do.

Set up an n8n workflow and Gemini credential, then practise the scoped travel chat and email tool. Return to the shared exercises and finish any remaining homework. A separate exact submission deadline and complete task list were not established in the saved transcript.

Sources and extended walkthroughs are listed in Class 32 - Notes.pdf.
