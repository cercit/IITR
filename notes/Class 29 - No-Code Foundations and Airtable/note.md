# Class 29: No-Code Foundations and Airtable

19 October 2026 · Arun Nandewal · Portal: No-Code Foundations & Database Design with Airtable

## The class in one minute

- Choose no-code when a small team needs to test a standard workflow quickly. Check scale, vendor dependence and audit requirements before expanding.

- Model each entity once. Link Cases to Patients and Doctors, Lab Results to Cases, and Medications to Patients.

- A lookup displays a related value. A count totals linked rows. A conditional rollup aggregates only linked rows that meet the condition.

- Check the data with a reversible status change and a two-link lookup before connecting the app.

- Share the class base read-only after checking that it contains only the fictional records.

## Core ideas

### When to build with no-code

Use the simplest stack that lets you learn whether the workflow helps users. In the Patient Health Hub exercise, Airtable holds the records, Softr provides the staff-facing screens, and later classes add n8n automations and a Gemini model. This class builds the data layer that the other parts depend on.

### Choose by the constraint you cannot compromise

**No-code.** Configure forms, lists and rules visually. Start here for a small internal tool, a fast prototype or a workflow that the operations team changes frequently.

**Low-code.** Keep visual building blocks and add formulas, transformations or bespoke integration code where required. n8n illustrates this middle ground.

**Custom code.** Consider it early when offline operation, deep integrations, audit needs, throughput, cost at scale, or genuinely distinctive logic drives the design.

```mermaid
flowchart LR
  N0["Airtable<br/>Records and relationships"]
  N1["Softr<br/>Staff screens"]
  N2["n8n<br/>Workflow automation"]
  N3["Gemini<br/>Model output"]
  N0 --> N1 --> N2 --> N3
```

### Why split a flat register into tables?

The messy clinic register repeats names, phone numbers and medicine columns. A phone change then needs several edits, and spelling differences can create apparent duplicates. Store each entity once, identify it consistently, and link to it from the records that use it.

**Cardinality.** One patient can have many cases and many medications. One doctor can own many cases. A case can have many lab results. A many-to-many relationship between doctors and patients can be represented by an Appointments table with one link to each.

**Identifiers.** A primary key identifies a row. A foreign key references another row. For integrations, distinguish a readable case ID such as C-009 from the platform record ID used to update the record.

**Remember.** Choose no-code on the basis of the constraints.

### Build the Patient Health Hub base

Create the base and import 1_doctors.csv, 2_patients.csv, 3_cases.csv, 4_lab_results.csv and 5_medications.csv in that order. The starter counts are 5 doctors, 8 patients, 10 cases, 10 labs and 10 medications. Use the fictional course records for all practice.

```mermaid
flowchart TD
  Patients --> Cases
  Doctors --> Cases
  Patients --> Medications
  Cases --> Labs["Lab Results"]
```

### Field types and links

**Doctors and patients.** Give named fields appropriate types, such as email, phone, number and single select. Keep date fields as dates and use a checkbox for true/false flags.

**Cases.** Link Patient to Patients and Doctor to Doctors. Use a single select for Active, Follow-Up and Discharged.

**Lab Results and Medications.** Link each lab to its Case and each medication to its Patient. Lab status uses Normal, Abnormal and Critical. Doctor Notified and Reminder Active are checkboxes.

### Checks before building views

Review newly created records after link conversion. A misspelled name can produce a second patient or doctor. Verify the reverse links and expand a patient to see the linked cases and medications.

Use lookups for display and routing fields such as Patient Name, Doctor Email and Case ID. A lookup retrieves a value through a link. API integrations can use a lookup when a linked field provides only record IDs.

![Relationship design check](images/class-29-revision.png)
*Use the steps as a check while repeating the exercise.*

**Remember.** Link records before relying on lookups.

### Counts, formulas and views

**Count.** Total Cases counts all linked cases. Doctors' Caseload counts cases linked to each doctor.

**Conditional rollup.** Open Cases counts linked Case IDs where Status is other than Discharged. The lab uses COUNTA(values) in the conditional rollup.

**Formula.** Follow-Up Date in the exercise is seven days after Admission Date. The following formula produces a date string for the calendar workflow.

```text
DATETIME_FORMAT(DATEADD({Admission Date}, 7, 'days'), 'YYYY-MM-DD')
```

### Views for recurring tasks

| View | Filter or grouping |
| --- | --- |
| Open cases | Exclude Discharged. Group by Doctor. |
| Case board | Kanban grouped by Status. |
| Follow-Up cases | Include Status = Follow-Up. |
| Critical - not notified | Include Critical with Doctor Notified unchecked. |
| Active reminders | Include Reminder Active checked. Sort by Time of Day. |

Leave an unfiltered grid baseline. Add Created On timestamps to Patients, Cases and Lab Results and a Notified At timestamp on Lab Results for later workflow tracking.

### Practice and verify

Open the fictional Priya Singh record. Confirm two linked cases, then change C-009 to Discharged and check that Open Cases decreases by one while Total Cases stays the same. Restore the status. Build Appointments as a junction table using the extra CSV. Verify both directions by opening a doctor and a patient.

**Remember.** A total count and a conditional count answer different questions.

### What happened in the Airtable build

The live session moved from choosing build tools to configuring the fictional healthcare database. The group imported tables, explored field attributes and linked records, and used grouping or views to see the same data from different angles. A classroom question about grouping drew a comparison to an Excel pivot. A view can organise a table for a role, while the underlying rows and relationships stay the same.

The closing exercise was to share the classroom base read-only and explain what you learnt about databases, cardinality and linking in the weekly LinkedIn post. Use sample data and check the sharing scope before posting.

**Remember.** Verify a live relationship using a reversible change.

## Worked example

### Rescue the messy clinic register

In the workshop, a partner clinic sends a flat register. Stage it as Raw Register. Standardize spaces, capitalization and phone punctuation, but review any ambiguous dates and unmatched names manually. Group rows by normalized patient and date to spot likely duplicates, then inspect the underlying visit before marking a duplicate. Load accepted rows into a Visits table with Patient and Doctor links. The expected lab check is 13 visits after two duplicates are removed, with no new patient introduced by the import.

The product decision for this fictional three-clinic chain should state the workflow that no-code can support, the risks that need review, and the scale or compliance threshold that would prompt re-evaluation.

**Applied to car loans.** A lender could model Applicants, Vehicles, Applications and Dealer Appointments. Applicant names can be duplicated across people, so pick a stable test ID for joins. Link each application to its applicant and vehicle, and keep the approved or declined status on the application. A dealer dashboard can count open applications without creating a new copy of the records.

## Frameworks to reuse

### 6A. No-code decision card

| Question | Evidence to collect |
| --- | --- |
| How quickly must a pilot ship? | A date, the first usable workflow and the smallest test group. |
| How complicated is the flow? | List screens, relationships, permissions, exceptions and integration actions. |
| What changes as usage grows? | Estimate record count, API calls, maintenance effort and per-user or per-task cost. |
| Where can data go? | Check allowed storage, access, retention, audit and export against the real constraints. |
| What would trigger an exit? | Name a scaling or control requirement that forces a different implementation. |

### 6B. Field selection rule

| Need | Field to choose | Example |
| --- | --- | --- |
| Store an association | Link | Case to Patient. |
| Display an attribute across a link | Lookup | Doctor Email in Cases. |
| Count all associations | Count | Total Cases. |
| Aggregate a filtered subset | Conditional rollup | Count Case IDs with Status other than Discharged. |
| Compute from fields on a row | Formula | Follow-Up Date from Admission Date. |

### Replay in brief

**1. Import.** Start from the five numbered CSVs. Verify field names and row counts before editing field types.

**2. Type and relate.** Set the single-select options and checkboxes, then link the four relationship fields. Inspect unmatched spellings and newly created records.

**3. Expose lookups.** Add Patient Name and Email plus Doctor Name and Email to Cases. Add Case ID, Patient Name and Doctor Email to Lab Results through Case. Add patient lookups to Medications and Medicine Names to Patients.

**4. Calculate.** Add Total Cases, Open Cases and Caseload. Create Follow-Up Date, Days Since Admission and Course Status.

### Checks to run on your own build

When a table will feed an interface or automation, first test how mistakes would appear. Import one case with an invalid status and another with a misspelled doctor. Use field typing and link inspection to identify both. After correction, check the doctor's case count and the address that a later workflow would read. The important distinction is between a displayed label and the identity of the linked record.

**Why keep both a link and a lookup?** A link preserves identity and relationships. A lookup exposes a field from the related row for forms, reports or routing.

**Can one patient and one doctor be many-to-many?** Yes. Appointments stores each encounter, with its own date and status and a link to each side.

**Why maintain an unfiltered view?** It gives you a baseline to tell whether rows are absent or simply filtered out.

**Base, table, record.** Airtable workspace for related data, a collection of one entity type, and a row in that collection.

**Cardinality.** How many items on either side can share an association.

**Junction table.** A linking table that stores records connecting two entities in a many-to-many relationship.

Pick a simple internal workflow such as tracking course projects. Identify students, projects and submissions. Draw the relationships, set three data validation rules, create one filtered view and describe a test that proves a relationship works in both directions.

Suppose the report shows the right open-case count but the wrong doctor email. Follow the Case to Doctor link and inspect the lookup path, before changing a formula. A correct total can coexist with incorrect relationships, so the two checks catch different defects. Verify both against sample rows.

## Self-test

1. A doctor changes their email. Which record is the source of truth?

2. What should change when one of two open cases is discharged?

3. Why import Doctors and Patients before Cases?

4. A lab has its case ID but lacks the doctor email. What would you check?

5. Why use a junction table for appointments?

### Answers

1. The Doctor row. Downstream lookups should reflect the change through the existing link.

2. Total Cases stays at two. Open Cases drops to one.

3. Cases can then link to the existing parent records.

4. The Lab-to-Case link, the Case-to-Doctor link and the Doctor Email lookup path.

5. Each appointment stores its own date and links to exactly one doctor and one patient.

## Homework from this class

Sameer's to do.

Build and check the five-table fictional Airtable base. Share the classroom version read-only and explain database relationships and cardinality in a weekly LinkedIn post. The handout's role views, junction table and register cleanup are additional practice.

Sources and extended walkthroughs are listed in Class 29 - Notes.pdf.
