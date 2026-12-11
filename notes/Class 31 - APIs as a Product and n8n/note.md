# Class 31: APIs as a Product and n8n

26 October 2026 · Arun Nandewal · Portal: APIs-as-a-Product & Automation with Zapier

## The class in one minute

- Read each API as a contract: method, endpoint, parameters, authentication, status and payload.

- Public access, authentication and commercial pricing answer different questions. An API can be free to begin and still require an account and key.

- n8n moves records between a trigger, typed actions, transformations and explicit error branches.

- For critical notifications, mark the same source record only after a successful send. Test repeated runs before scheduling.

- Choose a pricing and quota model with the actual requests and side effects in mind.

## Core ideas

### An API is a contract between systems

An API lets one product request data or actions from another under a defined contract. The consumer sends a method, endpoint, parameters, headers and sometimes a body. The provider responds with a status and usually a payload. Authentication identifies the caller. Authorization controls what the caller can do. Rate limits protect the service and shape pricing.

```mermaid
flowchart LR
  N0["n8n caller<br/>Method and URL"]
  N1["API endpoint<br/>Checks identity and input"]
  N2["Service<br/>Runs allowed operation"]
  N3["n8n output<br/>Status and payload"]
  N0 --> N1 --> N2 --> N3
```

| Method | Typical use in this lab |
| --- | --- |
| GET | Read patient records or current weather. |
| POST | Create a record or event. |
| PATCH | Update selected fields, such as Doctor Notified. |
| PUT | Replace the resource representation where supported. |
| DELETE | Remove a resource if the service permits it. |

### Status codes guide recovery

**200 or 201.** The request succeeded or a resource was created. Inspect the actual response before mapping fields.

**401, 403 or 404.** Check credentials for 401, permission for 403 and the endpoint or record for 404.

**429 or 503.** Check retry guidance for throttling or temporary unavailability. Back off and avoid duplicating writes.

### The API as a product

The slides compare per-transaction payment APIs, per-message communications APIs, usage-based maps and model APIs, and plan-bundled database APIs. A PM should specify the developer's first successful action, documentation, auth scopes, versioning, limits, observability and how usage maps to unit cost.

**Remember.** Inspect the request and its response before mapping fields.

### Read a real response before mapping it

The lab's API Explorer shows an unauthenticated joke request, a weather endpoint with path and query parameters, and an authenticated Airtable request. In the weather example, Chennai is part of the path and format=j1 requests a JSON response. Read the response shape before building comparisons.

```text
GET /Chennai?format=j1
```

```text
current_condition[0].weatherDesc[0].value
```

JSON objects use braces and arrays use brackets. The lab weather payload returns temp_C as a string. Convert it to a number before comparing it, and handle missing data before relying on that comparison. An Airtable list response contains records with an id and fields. Use the record ID for updates and named lookups for display values where available.

### Assemble the critical-lab workflow

```mermaid
flowchart LR
  N0["Trigger<br/>Run on demand"]
  N1["Find critical labs<br/>Skip marked records"]
  N2["Send test email<br/>Use a controlled inbox"]
  N3["Update Airtable<br/>Mark successful send"]
  N0 --> N1 --> N2 --> N3
```

**Trigger.** Start with a Manual Trigger. The supplied workflow also includes a scheduled trigger. Verify test execution before enabling scheduling.

**Read.** Search Lab Results for Result Status = Critical and Doctor Notified unchecked. Read the doctor email lookup and keep the original record ID.

**Send.** Use the Gmail node with a test address you control. Build the subject and message from the demo record.

**Close the loop.** The main lab build can re-send when run again. The M1 version ticks Doctor Notified after the send succeeds, so subsequent searches skip those items.

**Record identity.** After Gmail runs, its output describes the sent message. Use the stored Airtable ID or refer to the earlier search node when updating the lab row.

### Troubleshoot safely

If the same test record reappears, check the update node, filter and record ID. A checkbox reduces repeats during sequential runs. Overlapping runs or a send that succeeds before a write fails can still cause duplicates. A live design needs an idempotency key or a durable send-and-reconcile mechanism.

![Notification state](images/class-31-revision.png)
*Use the steps as a check while repeating the exercise.*

**Remember.** Use a stable ID through each workflow node.

### Build variations and prove they work

| Workflow file | What to learn |
| --- | --- |
| p3_A_api_explorer.json | Inspect public and authenticated calls and map nested JSON. |
| p3_main_critical_lab_alert.json | Search records and send a test email. |
| p3_M1_lab_alert_close_the_loop.json | Record successful notification and rerun to check duplicates. |
| p3_E1_patient_register_to_sheets.json | Append or update a row with a stable patient key. |
| p3_E2_followup_calendar.json | Map the calculated follow-up date into a calendar event. |
| p3_E3_gmail_to_airtable.json | Read labeled mail and create an Inbound Reports row. |
| p3_M2_daily_digest_raw_api.json | Read open cases using REST and tolerate failure of the optional joke. |

### Test before scheduling

**Success.** A fictional critical result routes to the test doctor and the correct lab record is marked.

**Filter.** A normal or already-marked result produces no notification.

**Bad destination.** A missing recipient is routed for correction and is not counted as sent.

**Repeat.** Run again with the same data. Check logs and confirm the M1 path avoids a duplicate in sequential testing.

### Budget requests

A 15-minute poll runs 96 times in a day. Even one API call per run gives 2,880 calls over 30 days, before write requests. Work out the effective quota and cost from the deployment's plan. A schedule copied from a teaching workflow may exceed a pilot's expected budget.

**Remember.** Measure cadence and duplicate risk before enabling a schedule.

### Live n8n build and remaining exercises

The portal title names Zapier. The transcript shows an n8n walkthrough where the instructor imports the main critical-lab workflow, checks the Airtable search and maps a Gmail node. The class explains the search as pulling records, identifying critical cases and sending to the appropriate test inbox. Google Sheets and further exercise imports are discussed as extensions.

The workshop's M1 version adds confirmation to the source record after a successful send. That difference matters when studying the live main workflow. The default demo can still select the same record on the next run.

**Remember.** Use a separate test inbox for notification practice.

## Worked example

### Three eligible results, one failed send

Suppose L-002, L-005 and L-007 qualify. The first two messages send successfully. The third addresses a missing test recipient. The first two rows should be marked Doctor Notified, and the failing row should be visible to staff for review. Repair only the failed row and rerun it. In a live app, record which delivery attempts succeeded so a write failure after send can be reconciled without emailing again.

The optional daily digest supplies a second failure design. If a joke request fails, the digest can still use valid open-case data. Optional and essential dependencies warrant different recovery rules.

**Applied to car loans.** Suppose a vehicle-finance team uses a partner API to receive application updates. A stable application ID connects the event to the correct row. A rejected request needs a response that the operator understands, and a repeated event should leave one status change. Count alerts sent separately from API requests so that polling frequency does not get mistaken for the number of real customer events.

## Frameworks to reuse

### 6A. API contract template

| Part | What the consumer needs |
| --- | --- |
| Endpoint and method | A stable path and operation with examples. |
| Scope and access | Which identity can access which records and methods. |
| Request and response | Allowed inputs, required fields, types and sample success output. |
| Limits and failures | Rate or quota window, relevant status codes, retry guidance and safe repeated writes. |
| Product measures | First successful request, error rates, usage, cost and support issues. |

### 6B. Compare API business models

| Model | Class example and product trade-off |
| --- | --- |
| Per transaction | Payment APIs align price with payment volume. Failed, refunded and disputed transactions require careful definitions. |
| Per message or unit | Communications and mapping APIs scale with usage. Give users predictable consumption information. |
| Per token | Model usage charges depend on input, output and model choice. Budget guardrails and retries. |
| Bundled with plan | Database API access can be part of a subscription with quotas or upgrade triggers. |

### Replay in brief

**1. Inspect the raw calls.** Run API Explorer. Compare the joke response, nested weather response and authenticated Airtable records. Confirm base and role before connecting.

**2. Set up credentials.** Save the test Airtable and Gmail credentials in n8n. Scope the Airtable token to the sandbox base and intended operations. Replace example base IDs in any imported workflow.

**3. Filter and map.** Find Critical and unnotified labs. Read the original lab ID and pull the doctor email from the lookup if present. Many lab lookups come back as arrays.

```text
AND({Result Status}='Critical', NOT({Doctor Notified}))
```

### Checks to run on your own build

Make a small run log with the trigger time, source record ID, response code, downstream action and update result. Use a deliberately missing test recipient and a previously marked item. These can show different kinds of outcome: a failed action that needs handling, and an item that correctly produces no action. Keep these separate in a dashboard so a filter working as intended does not look like an email outage.

**What makes an API public?** It is offered to external consumers under a defined contract. It may still require credentials and impose quotas.

**What changes after running Gmail?** The current workflow item may be a send result instead of the Airtable row. Keep a reference to the source ID.

**When should a 429 be retried?** Follow the API's wait or retry guidance. Bound attempts and account for duplicate side effects.

**Endpoint.** The API address for an operation.

**Credential scope.** The operations or resources an identity may use.

**Idempotency.** Designing a repeated request or event to have the intended effect once.

Write an API contract for a campus room booking service. Specify read access, a create operation, a recoverable duplicate request and how a consumer can test permissions and quota behavior before rollout.

For a low-volume pilot, record how often the job runs even when nothing changes. Compare polling with an event trigger on effort, reliability and capacity. Pick an approach with a clear definition of what counts as a delivered notification and what the operator can do after an interrupted run.

- Sending the whole record when only a few fields are needed.

- Reading a numeric string without converting and checking it.

## Self-test

1. Which part of /Chennai?format=j1 selects a response format?

2. A lookup returns [email]. What do you check?

3. What happens if a retry repeats the send after an update fails?

4. How do quotas affect a periodic integration?

5. What should a late confirmation failure trigger?

### Answers

1. The format query parameter. Chennai is a path value.

2. Select the needed value, handle an empty array, and verify the resulting destination.

3. It can notify twice. Track a stable event or send ID and reconcile the delivery.

4. Poll frequency and requests per run determine baseline consumption. Include retries and changes.

5. Reconcile the original send using a stable ID before sending anything again.

## Homework from this class

Sameer's to do.

Finish the remaining shared API automation exercises, including the Airtable, Sheets and calendar practice. Inspect the provider's API and charging model. Begin with a manual test and classroom data before enabling a schedule.

Sources and extended walkthroughs are listed in Class 31 - Notes.pdf.
