# Class 33: AI App with Lovable and n8n

2 November 2026 · Arun Nandewal · Portal: AI App Architecture & Build-along: Setup

## The class in one minute

- A Lovable form sends a request to an n8n workflow. The webhook, AI Agent and response node make up the visible backend example.

- Define and test the response shape before connecting the UI. Keep progress, invalid input and provider failure states visible.

- Serial work has dependencies. Parallel work needs an explicit merge. A coordinator routes work and a reviewer checks it.

- In high-impact workflows such as hiring, keep a human reviewer in charge of outcomes and use fictional inputs for practice.

- Pinned node data can hide failures, so verify a fresh live execution before calling the integration ready.

## Core ideas

### Connect a web app to an AI workflow

The class deck shows a travel planner built with a Lovable front end and an n8n backend using Gemini. A traveller supplies their preferences, the workflow generates an itinerary, and the app displays it. The slide shows the project structure and backend/frontend stages. The implementation contract below is an original practice design based on that example.

```mermaid
flowchart LR
  N0["Lovable UI<br/>Collect preferences"]
  N1["n8n webhook<br/>Receive and validate"]
  N2["AI Agent<br/>Generate itinerary"]
  N3["Lovable UI<br/>Render the result"]
  N0 --> N1 --> N2 --> N3
```

### Make the data contract first

**Request.** Choose explicit fields such as destination, startDate, endDate, interests and optional budget band. Validate required fields, allowed types and date order at the backend.

**Success response.** Return an itinerary object with destination and an ordered days array. Each day has a date and a list of activity suggestions. Return the same field names on every successful run.

**Error response.** Return a predictable error code and a short message the UI can show. An invalid date should highlight the date field. A temporary provider error should preserve the entered form values.

### Decide where responsibilities sit

Lovable collects inputs and displays progress, errors and the itinerary. n8n coordinates requests and keeps model credentials on the server side. The AI step produces a draft plan. Structured output and code checks stop malformed responses before they reach the page.

**Product boundary.** An itinerary is a draft. Keep model-suggested venues separate from verified booking and availability data. Live prices and reservations would require additional trusted integrations and explicit user confirmation.

**Remember.** Test the response contract before the UI consumes it.

### Build and verify the travel planner

**1. Start at the backend.** Create the webhook, then add the validation step, AI Agent with model credential, and response step. Check a fictional payload manually in a test workflow.

**2. Verify the response contract.** Confirm the status, JSON content type and field names. Check that each itinerary day falls within the requested dates and that an invalid request never reaches the model.

**3. Connect the form.** Send the input as JSON. Parse the response before rendering. Give the user a visible progress state and prevent repeated submissions while one is pending.

**4. Exercise failure paths.** Use a blank destination, a reversed range and a simulated provider error. Test in the published app as well as the development environment.

### Trace a failed request

| Symptom | Where to look |
| --- | --- |
| Webhook does not receive an execution | Check the deployment URL, HTTP method and workflow activation. |
| Browser reports a cross-origin error | Configure approved origins at the server boundary or use a trusted proxy. Authentication still applies. |
| The app is stuck loading | Check that all workflow branches return a response, and that the client handles timeouts. |
| Text appears where cards should be | Compare the response keys and types with the UI contract. |
| Two plans arrive after one click | Check event handlers, loading state and server-side request identity. |

Keep API keys out of the front-end source and browser requests. For a public pilot, use an appropriately secured server endpoint with rate limits, access controls, and execution logs that omit unnecessary personal data.

![Release the travel planner](images/class-33-revision.png)
*Use the steps as a check while repeating the exercise.*

**Remember.** A successful node run is one part of app QA.

### Multi-agent orchestration

The deck's second demonstration is an HR resume analyser. Its visible serial example reads a job description and candidate responses, evaluates candidates against the description, and writes scores to a spreadsheet. The course shows notifications as an integration. For practice, use fictional profiles and make the results and any messages drafts for human review.

| Pattern | Where it fits |
| --- | --- |
| Serial | Tasks run in sequence. A rubric or normalized input is needed before scoring, and a score is needed before writing a review row. |
| Parallel | Independent tasks run together, such as extracting several different evidence categories. An explicit merge step combines results by stable candidate ID. |
| Coordinator | A controller routes an item to a specialist based on the task, then collects or validates outputs. |
| Reviewer | A separate check or a human reviews missing evidence, inconsistencies and proposed actions before they affect a candidate. |

### A safe practice design

Use a job-related rubric and ask the system to link each rating to evidence in the supplied mock resume. Keep raw evaluation output separate from the human decision. Test missing evidence, conflicting outputs and equivalent profiles. Provide an explicit reviewer action before any status change or outbound message.

### Revision exercise

Explain where the UI ends and workflow orchestration begins. Draw one serial and one parallel path for the same task, then identify the input and output of each node. State which failure would force a manual review.

**Remember.** Choose serial or parallel execution based on dependencies.

### What the live app build revealed

The travel demo exposed a rendering mismatch when the workflow returned output that the generated Lovable interface did not display as intended. The class discussed changing the output format in n8n or adapting the UI when Lovable credits were available. The durable lesson is to agree the response format on both ends and test it with a live request.

For the Health Hub practice, the instructor asked learners to unpin cached workflow data, set some fictional cases back to Pending and rerun the entire chain. In n8n, pinned data can stand in for a node's normal output during manual iteration. Unpinning and a new Pending row verify that the current trigger, lookup, model and writeback actually work together.

**Remember.** Remove pinned data to prove that real inputs reach the workflow.

## Worked example

### A two-day travel planner request

An illustrative request uses Lisbon as the destination, a two-day range and the interests local food and museums. The backend rejects reversed dates before calling the agent. A valid request returns two ordered day objects. The UI renders the day headings and suggestions separately and makes the generated nature of the plan clear.

Now simulate a provider timeout. The form retains the request. The backend returns a structured error, and the page offers a retry once the request has stopped. Record whether a retry triggers the same backend execution twice, whether both executions incur cost, and how that would be prevented.

**Applied to car loans.** In a vehicle-finance portal, collect the applicant's request and show a progress state while the back end reads the appropriate record. Agree on a response with current status, missing-document labels and next steps. An authorized officer can review an exception before any applicant communication is sent.

## Frameworks to reuse

### 6A. Front-end and workflow contract

| Contract item | Travel example |
| --- | --- |
| Request | Destination, start date, end date, interests and optional budget band. |
| Validation | Required input, date ordering and a defensible maximum request size. |
| Success | Itinerary with ordered dates and suggestions. |
| Failure | Stable error code, user-readable message and any relevant field. |
| Operational behavior | Loading status, timeout, retry and duplicate prevention. |

### 6B. Pick the orchestration pattern by dependency

```mermaid
flowchart LR
  N0["Serial<br/>Each step depends on the last"]
  N1["Parallel<br/>Independent tasks share an input"]
  N2["Coordinator<br/>Routes tasks to specialists"]
  N3["Reviewer<br/>Checks evidence and actions"]
```

### Replay in brief

### 7A. Replay the travel planner from the local slide

**1. Review the project map.** The course slide shows backend steps for a webhook, AI Agent, output, publish and URL test. The front end covers a build prompt, UI run and output formatting.

**2. Run the backend first.** In a test workflow, submit a small sample payload and inspect both success and invalid-input behavior.

**3. Connect from Lovable.** Map inputs to request fields. Render the result after checking types and show progress while the request runs.

### Checks to run on your own build

Take one real sample request from the app, recording the data and returned fields. Then trigger a failure on purpose by supplying an impossible date range or stopping a test dependency. Keep the entered values available and update the interface only after the backend reports the actual outcome. Save the request, response and screenshots together so the next developer can reproduce the issue.

**Why test the webhook before the form?** It separates a workflow configuration or contract error from a front-end wiring problem.

**When would parallel tasks help?** When the checks do not depend on each other and their results can be combined deterministically.

**Who decides hiring outcomes in the practice design?** A human using a job-related rubric. The model supplies a draft with evidence and uncertainty for review.

**Webhook.** An HTTP interface through which a form or service starts a workflow.

**Response contract.** What the caller can expect from success and failure responses.

**Merge by key.** Combine independent outputs using the same stable request or entity ID.

Write a one-page spec for an internal event planner. Draw the request, progress and error states, define the smallest useful result, and indicate where a human must approve an actual booking or outbound message.

A browser may load the interface correctly even when the backend version is old. Use an identifiable fictional input and check the execution timestamp, expected workflow and returned payload. On the review side, ask two specialists to use the same stable test ID so their independent results can be combined reliably. If their evidence disagrees, hold the decision and surface the source text or test fixture the reviewer needs.

- Putting model API keys or privileged workflow credentials in the generated front-end source.

- Allowing a success path with no matching UI error and timeout path.

## Self-test

1. Who owns validation if a form already validates dates?

2. Why is a reviewer different from a specialist?

3. How do you keep two parallel outputs from crossing candidates?

4. A request hits the webhook but the UI never stops loading. What do you check?

5. What can a pinned result hide?

### Answers

1. The backend still validates every request. Client validation can give early feedback.

2. A specialist produces an output. A reviewer decides whether it is suitable to use or escalate.

3. Put a stable candidate ID on each input and merge only matching IDs.

4. All branches return a response, and the client handles failure and timeout.

5. It can bypass live node input during a manual test and hide a broken upstream dependency.

## Homework from this class

Sameer's to do.

Practise the Lovable travel planner integration and repair any rendering mismatch. Import the Health Hub workflow, unpin test data, reset fictional cases to Pending and run end to end. Continue the shared easy, medium and bonus workflow exercises.

Sources and extended walkthroughs are listed in Class 33 - Notes.pdf.
