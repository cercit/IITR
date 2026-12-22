# Design thinking: collecting documents for a new-car loan (Class 08)

The class took exam grading and worked backwards from the user's whole job. I've done the same for a process I know: getting a salaried buyer's papers together for a new-car loan. The example product is cercit, my portfolio project.

**What this is based on:** my own years in loan processing and branch work, and the cercit PRD. I did not interview new users for it and I use no company figures. Anything marked *assumption* needs checking with real people.

## 1. The whole job

The obvious AI task is "read the salary slip." The actual job starts earlier and ends later. The buyer wants the car on the promised date. The papers are a hurdle in between.

| Stage | What happens today | Who does the work | What goes wrong |
|---|---|---|---|
| 1. Ask | The sales executive tells the buyer what to bring, from memory | Dealer sales executive | The list differs by person. The buyer hears "salary slips" but not "last three months" |
| 2. Gather | The buyer looks through email, HR portal, bank app and a drawer | Buyer | The bank statement is password-protected. The slip is a cropped screenshot |
| 3. Send | Photos go over WhatsApp, one by one | Buyer, sales executive | Files arrive unnamed, blurred, or in someone else's chat |
| 4. Check | Someone opens each file to see whether it is complete | Lender's field or branch staff | A missing page is found a day later |
| 5. Chase | Calls go to the dealer, who calls the buyer | All of them | The buyer is asked twice for the same paper and stops answering |
| 6. Read and match | Name, employer, salary and account are compared across papers | Credit officer | Typing the same figures again; small name differences |
| 7. Decide | The file is finally complete and can be appraised | Credit officer | Most of the elapsed time went into stages 3 to 5 (*assumption, to be measured*) |

## 2. The people

| Person | What they want | What they fear | What they won't do |
|---|---|---|---|
| **Buyer**, salaried, first car loan | Know exactly what is needed, once | Private papers sitting in a stranger's phone | Install an app for one loan |
| **Dealer sales executive** | Keep the delivery date | Losing the sale over a missing page | Learn a new portal for each lender |
| **Credit officer**, 25 to 40 files a day | Open a file that is already complete | Being blamed for a mismatch they missed | Trust a value without seeing the page it came from |

## 3. The problem in one line

> A salaried car buyer needs to hand over the right papers **once**, because every repeat request costs a day and makes them doubt the lender.

This is a completeness problem before it is a reading problem. Better OCR on a file with a missing page still gives an incomplete file.

## 4. Ideas for each stage, then a choice

| Stage | Options I considered | Choice | Why, and what the others would push onto people |
|---|---|---|---|
| Ask | Printed list · PDF by email · **a personal checklist link** | Checklist link | It changes with the case (salaried, joint account). A printed list is the same for everyone |
| Gather | Ask for everything · **show where each paper is usually found** · account aggregator | Show where to find it; offer account aggregator as a choice | A consent-based bank fetch removes the statement upload, but not every buyer will agree to it |
| Send | New app · email · **upload from the phone browser** | Browser upload | An app install is new work for one loan. Email keeps the naming problem |
| Check | Staff check later · **instant check while the buyer is still there** | Instant check | Blur, wrong month, missing page and locked PDF can all be caught within the same minute |
| Chase | Reminder calls · **one message naming the one missing item** | One message | "Page 3 of your October statement is missing" can be acted on. "Documents pending" can't |
| Read and match | Officer types · OCR only · **OCR first, stronger model for hard pages, then a person** | Three-step route | Same idea as the class: cheap reader first, uncertain pages go up |
| Decide | AI decides · **officer decides on a complete file** | Officer decides | The AI fills in and explains. Policy rules and a person decide |

**Ideas I rejected because they add work:** barcode labels on each page (the exam QR-code mistake again), making dealers rename files, and asking buyers to scan at a fixed resolution.

## 5. The simplified journey

```mermaid
flowchart LR
 A["Buyer gets one checklist link"] --> B["Uploads from phone"]
 B --> C{"Instant check passes?"}
 C -->|No| D["Says exactly what is wrong"]
 D --> B
 C -->|Yes| E["Ticked off the list"]
 E --> F{"All papers in?"}
 F -->|No| B
 F -->|Yes| G["Values read and matched"]
 G --> H{"Reading confident?"}
 H -->|No| I["Person checks that page"]
 H -->|Yes| J["Complete file to officer"]
 I --> J
```

Seven stages become four for the buyer: open the link, upload, fix anything flagged, done. The chase loop moves from days later to the same minute.

**Human gates I would not remove:** a person confirms any low-confidence value, a person resolves a name mismatch, and the officer makes the credit decision.

## 6. Two things that could break it, and how I'd test them

**Risk 1: the instant check is wrong.** If it rejects a good salary slip, the buyer leaves.
- Prototype: only the checker. No portal, no login.
- Test: 50 sample documents with known faults (blur, wrong month, missing page, locked PDF) and 50 clean ones. All synthetic.
- Pass: at least 45 of the 50 faults caught, and no more than 2 of the 50 clean papers rejected.

**Risk 2: buyers don't finish on their own.** The dealer ends up doing it for them and nothing has improved.
- Prototype: a clickable checklist with a dummy case.
- Test: 5 people who have taken any loan, on their own phones, without help.
- Pass: 4 of 5 finish without asking what to do next.

These pass marks are my starting targets. They are not results. I test the two separately, as the class did with handwriting and grading, so that a failure points to one cause.

**Comparing with people:** two officers check the same 100 papers independently. I compare the tool with both, and also the officers with each other. If two people disagree on a paper, the tool shouldn't be marked wrong for it.

## 7. Three lenses

| Lens | View | What would change my mind |
|---|---|---|
| **Desirable** | Yes for the buyer and officer. The dealer gains only if it is quicker than WhatsApp | Sales executives keep using WhatsApp in a pilot |
| **Feasible** | Yes. Blur, page-count and date checks are simple. cercit already reads KYC and income papers | The checker fails the test in section 6 |
| **Viable** | Likely. The saving is in chasing time, not in reading cost | Measured chasing time turns out to be small |

## 8. How I'd know it worked

- **Main measure:** share of applications complete on first submission.
- **Supporting:** hours from first request to complete file; number of times a buyer is contacted for papers.
- **Guardrails:** share of buyers who drop out at upload; clean papers wrongly rejected; documents opened by anyone outside the case.

I don't have a baseline. The first two weeks of any pilot should only measure today's process.

## What I learned

I started with "AI reads the documents" because that is the interesting part to build. Mapping the job showed that by the time there is something to read, most of the delay has already happened. The most useful feature is a plain message, sent straight away, that names the one missing page.
