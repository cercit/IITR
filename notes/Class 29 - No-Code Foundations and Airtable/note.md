<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/class-29-no-code-foundations-and-airtable/ . Share with this credit and link; terms in LICENSE.txt -->

# Class 29: No-code tools, and a database in Airtable

19 October 2026 · Arun Nandewal · Portal title: "No-Code Foundations & Database Design with Airtable"

## The class in one minute

- No-code tools are great for testing ideas and for a small team's own work.
- A database keeps each fact in one place and links the rest to it.
- Every row needs its own ID. A name isn't an ID.
- Learn three relationships: one to one, one to many, many to many.
- AI can link the tables for you. You must know if it did it right.

## Core ideas

### When is no-code enough?

![Three ways to build](images/fig-1-three-ways.svg)
*Many real projects use the first two together.*

Don't use them for lakhs of outside users, for work a regulator checks line by line, or for machines and devices. And if the data is private, first ask if your company allows it in that tool at all.

### Why not one big Excel sheet?

"Priya Singh", "Priya  Singh" and "Priya" become three people. A doctor's phone number sits in 40 rows, and someone changes only 39 of them. In a **relational database**, each thing has its own table, and the tables are linked.

![Five tables](images/fig-2-five-tables.svg)
*The clinic we built. A blue arrow means "points to".*

### IDs

| Word | Meaning | Example |
|---|---|---|
| Primary key | The one ID for a row. Never repeated | Case C-001 |
| Foreign key | An ID from another table | The patient ID inside a case |

### Three relationships

![Three relationships](images/fig-3-relations.svg)
*Interviewers like this question.*

Don't think about one moment, think about what's **possible**. A patient sees one doctor today. But a patient can see many over the years, and a doctor sees many patients. That's many to many. In our clinic, the **Cases** table sits in between.

### Link, lookup, rollup

![Link, lookup, rollup](images/fig-4-link-lookup.svg)
*Airtable's words. Other tools have the same ideas with other names.*

### Field types matter

After you bring in a file, check every column. Age is a number. Speciality is a single choice. Email is an email. Dates are dates. A wrong type breaks the website later, and an AI reading "29 yrs" as text can't compare it.

### Corrections

| Said in class | More exact |
|---|---|
| Use the patient's name as the unique ID | Two people can have the same name. Use a patient ID, as one student suggested |
| Supabase isn't relational | It is. Supabase runs on PostgreSQL, a relational database, and can also store AI vectors |
| Airtable is open source | It's a company's product with a free plan |

**Remember:** never let AI delete "duplicates" before you've looked at them. Two Priya Singhs may be two people.

## Worked example

### A car-loan database

For practice, I had Claude build five small tables with invented data: dealers (3), customers (6), loan files (7), documents (11) and notes (3).

1. **Each table has its own ID:** D01, C01, F01, P01, N01.
2. **Links:** a loan file points to one customer and one dealer. A document points to one file.
3. **Two people called Priya Singh.** C01 has two files, C03 has one. If the name were the ID, one person would seem to have three loans.
4. **Lookup:** which papers are missing, and whom do I call? F02 needs a salary slip (Amit Verma). F05 needs a PAN (Imran K).
5. **Rollup:** Sunrise Motors has 3 files, 2 of them open.
6. **A test that must fail:** We tried to add a file for customer C77, who doesn't exist. The database refused it. That's what links are for.

## Frameworks to reuse

### Design a database on paper first

| Step | Fill this in |
|---|---|
| Things we store (one table each) | ___ |
| ID for each | ___ |
| "One ___ can have many ___" | ___ |
| Many to many? The table in between | ___ |
| Fields that need a choice list, number or date | ___ |
| Questions it must answer | ___ |
| A wrong row that must be refused | ___ |

### Prompt to check Airtable's work

"Look at all tables. List every field with its type, and every link with both ends. Tell me what looks wrong. Don't change anything."

## Self-test

1. What's the difference between a primary key and a foreign key?
2. Movies and actors: which relationship?
3. Why shouldn't a phone number be a primary key?
4. Link, lookup or rollup: "total papers received for this file"?
5. When would you not use a no-code tool?

### Answers

1. The primary key names a row in its own table. A foreign key points to a row in another.
2. Many to many. You need a table in between, such as "roles".
3. People change numbers, and families share them.
4. Rollup.
5. For very many outside users, strict audits, devices, or private data the tool isn't approved for.

## Homework from this class

- Finish the clinic base and check it.
- Make another database for a field you know.
- Post what you learned.

The second database is the car-loan one above, made with Claude's help.
