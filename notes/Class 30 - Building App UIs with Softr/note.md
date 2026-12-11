# Class 30: Building App UIs with Softr

23 October 2026 · Arun Nandewal · Portal: Workshop: Building App UIs with Glide

## The class in one minute

- Softr serves the user-facing workflow. Airtable holds relationships, statuses and the source records.

- Lists and boards open details. Related blocks filter by the current patient or case.

- Build controlled create and edit actions. Check each one against the Airtable row that should change.

- Publish, then verify staff and doctor roles separately from the editor and from a signed-out visitor.

- The live class used Softr, and the assigned bulk-order practice transfers the same pattern to a new domain.

## Core ideas

### Design the app around staff tasks

The class separates storage from the interface. Airtable keeps the patients, cases, doctors, labs and medications. Softr selects which records and fields staff can see and exposes actions that write back to Airtable.

```mermaid
flowchart LR
  N0["Staff form<br/>Enter required values"]
  N1["Softr action<br/>Create the case"]
  N2["Airtable<br/>Save linked record"]
  N3["Cases view<br/>Show saved case"]
  N0 --> N1 --> N2 --> N3
```

### Map tasks to pages and blocks

| Page | What the block shows or does |
| --- | --- |
| Home | Navigation, sign-in and an authorized view of pending critical labs. |
| Patients | Searchable patient list. Selecting a row opens that patient's detail page. |
| Patient details | Profile and lists filtered to that patient's Cases and Medications. |
| Cases | Open Cases as a board grouped by Status or as a table. |
| Case details | Case fields and a Lab Results list filtered to the current case. |
| Lab Results | Most recent labs first, with a staff action to mark a notification. |

The lab builds the interface with Softr. The slides also use a bulk food-order example to show the same split. An order form writes into a back-end orders table, while the customer sees the order and delivery state relevant to them.

### The record context matters

When a list opens a detail page, the selected record supplies the context for each related list. A patient page with no current-patient filter can show unrelated cases. Test with two different sample patients whose related records are easy to distinguish.

**Remember.** Build around a staff task and its record context.

### Connect, write and publish

### Build in this order

**1. Connect the data source.** Use the lab's Airtable connection flow and scope access to the exercise base. A write action needs write permission. Use fictional data and keep tokens in the connector.

**2. Configure display.** Map item titles, secondary fields and status tags. Use the Patients grid for search, and an Open cases view for the Cases board. Configure item-click navigation and test the linked-list filters.

**3. Create a case.** Enable a New case action. Require Case ID, Patient, Doctor and Chief Complaint. Use linked-record selectors for Patient and Doctor. Set Status to Active in the lab and show a confirmation after the save.

**4. Edit a case.** Allow staff to change Status and Follow-Up Notes where required. Check that the right Airtable row updates and that unrelated fields are protected.

**5. Mark a lab.** The Lab Results list can set Doctor Notified. Hide the action when the checkbox is already marked. A manual checkbox records the staff action. The automated send itself is covered in Class 31.

**6. Publish and test.** Sign in with a test staff identity, open a separate signed-out window and test the live app on a phone. Editor changes are visible on the published site after publishing them.

### Two layers of access control

Authentication identifies the user. Authorization determines which records and actions that user may access. Use a staff-only page for any lab queue with case information. The workshop also shows a My cases filter using the signed-in doctor's email. Validate its matching behavior and access rules with separate identities, including direct links and writes.

**Demo setup.** The workshop describes a public Home with a lab teaser from the classroom dataset. Use a public sign-in page and an authenticated staff dashboard if visible records contain patient or case information.

![Publish and verify](images/class-30-revision.png)
*Use the steps as a check while repeating the exercise.*

**Remember.** Display rules and security rules must agree.

### Test the experience end to end

| Test | Expected result |
| --- | --- |
| Signed-out visitor opens /patients | The app requires sign-in, including on a copied detail link. |
| Staff selects a different patient | The profile and linked cases and medications update to match. |
| New Case misses a required field | A validation message appears and no Airtable row is created. |
| Staff updates follow-up notes | The existing Airtable record changes and shows the update after reload. |
| Doctor opens My cases | Only authorized cases are available. Another doctor sees a different result. |
| A filter matches no rows | The app explains that there are no matches and offers a way to reset the filter. |

### Troubleshooting

**Empty list.** Verify the base, table, attached Airtable view, block filter and account permissions in that order.

**Write fails.** Check the connection's write access, which required fields the form sends, and that the linked values identify existing records.

**Preview works, live site does not.** Publish the latest version and retry as the target role. Check that both views use the same base and filters.

### Practice and verify

Add an App Feedback form that records the page, rating and the point of confusion. Ask three classmates to find a patient's active case, update a follow-up note and locate the critical queue. Record where they hesitate, fix the two most frequent issues and retest the same tasks.

**Remember.** Test the live app as both an allowed and a restricted user.

### Live demo and bulk-order homework

The portal title says Glide. The live class built with Softr and Airtable, moving from a connected database to list and detail pages and a published interface. When a learner changed the build after publishing, the existing app needed another publish. Creating a whole new app was unnecessary.

The instructor set a Swiggy-style bulk-order exercise. Model what the buyer chooses, what gets ordered and how delivery information is tracked, then build an app that writes into the underlying data rather than duplicating it. Keep this separate from the shared Health Hub workshop's practice and feedback activities.

**Remember.** Publish the latest changes before testing again.

## Worked example

### Practice the nurse workflow

A fictional nurse finds a patient, adds a case and checks the newly created item's related labs. The New case form requires the linked Patient and Doctor, and the save returns a confirmation. The list or board should show the created case under Active. The nurse adds follow-up notes through the allowed edit action, then reloads to check persistence.

Repeat with no Doctor selected. The app should explain which field needs attention and preserve the other entries. Then open a different patient and use the lab list as a cross-record check. A direct link tested from an unauthorized account should enforce the same policy as normal navigation.

**Applied to car loans.** For a dealer portal, start with one job: a dealer checks whether an application still needs a document. The dealer should see only records tied to their dealership. Give the credit officer a separate review action. Test that a saved document appears after reload and that changing the ID in a link never reveals another dealer's application.

## Frameworks to reuse

### 6A. Page specification

| Field | Record before building |
| --- | --- |
| User and intent | Role, real task, entry point and success condition. |
| Data | Source table or view, detail record, related records and visible fields. |
| Actions | Who may create or edit, allowed fields and confirmation behavior. |
| States | Loading, empty, forbidden, missing record, saved and failed. |
| Proof | A test identity and sample records with a verifiable expected result. |

### 6B. Design access at each layer

Public navigation and hiding an interface control can help usability. Access requirements also need enforcement when the same data is reached through a detail URL, search, connected API or action.

```mermaid
flowchart LR
  N0["Identity<br/>Who signed in?"]
  N1["Rows<br/>Which records are visible?"]
  N2["Fields<br/>What can be disclosed?"]
  N3["Actions<br/>What may change?"]
```

### Replay in brief

**1. Connect.** Start a blank Softr app and connect the exercise base. Confirm the connection can read and write only what the build needs.

**2. Build Patients.** Add a list, map Patient Name and the class display fields and enable search. Open a patient detail page from the item action.

**3. Filter related blocks.** On the patient detail page, filter Cases and Medications by the current patient. On Case details, filter Lab Results by the current case.

**4. Build staff actions.** Enable New case on Cases, restrict Update case to Status and Follow-Up Notes, and add Mark doctor notified on Lab Results.

### Checks to run on your own build

Make a simple picture of the flow before adding features. Give every page an intended role, start state and result. Test a wrong patient, a missing field, a missing assignment and an allowed save in that order. Write down the first confusing moment for each participant. A failure to find the next step is useful evidence even if the database and published app are technically working.

**Why might a case appear in Airtable but not in Softr?** The selected view may filter it out, the current-record filter may not match, or the user's permissions may exclude it.

**Does publishing create another database?** In the workshop design the published app connects to the existing Airtable base. Publishing updates the deployed interface.

**What does a one-click update do?** It writes a known field value to a chosen record. The lab action marks Doctor Notified.

**Block.** A Softr component such as a list, table, details panel or form.

**Record context.** The selected record that the page uses as the basis for its data and related lists.

**Writeback.** An action in the app that changes the connected data source.

Sketch a bulk-order portal using the slide example. Identify a buyer and operations role, define who can see delivery information, and choose which fields a buyer can change after submission. Write three acceptance tests covering create, update and a restricted action.

Keep a short note of the active version, test identity and related records used. This lets another person distinguish a stale published build from an unexpected access rule. Repeat the exact actions that caused a problem.

## Self-test

1. What does a Patient details page use to filter medications?

2. How would you test a staff-only route?

3. The published app lacks a new button. Where do you look?

4. What proves a successful follow-up update?

5. Why check two patients on a detail page?

### Answers

1. The current Patient record and the medication's linked Patient field.

2. Open it signed out, then with allowed and disallowed test users. Repeat using direct links.

3. Check the released version, role-specific visibility and permissions on the active connection.

4. The expected existing row changes, and the new value remains visible after reload.

5. The related lists should change with the selected patient, proving the filter follows the record context.

## Homework from this class

Sameer's to do.

Build a Swiggy-style bulk-order database and front end. Show that a buyer's app action writes back to the right order record. The Health Hub mobile and feedback checks are workshop practice.

Sources and extended walkthroughs are listed in Class 30 - Notes.pdf.
