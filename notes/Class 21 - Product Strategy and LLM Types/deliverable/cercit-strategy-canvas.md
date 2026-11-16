# cercit: strategy canvas (Class 21 practice)

The eight fields from the class canvas, filled for cercit's first lender pilot. Numbers are planning assumptions from the cercit market sizing (9 Oct 2026); cercit runs on synthetic data today.

| Field | Question | cercit |
|---|---|---|
| **Vision** | What future do we want to create? | A credit officer at any bank or NBFC decides a clean new-car loan file the same day, with every reason traceable to a document and a policy rule. |
| **Target** | Whom do we prioritise? | Credit and underwriting officers at mid-size NBFCs and private banks doing new-car loans for salaried customers. Buyer: the state or national credit head. Not the customer, not the dealer, not used cars. |
| **Problem** | What is going wrong? | A CAM is built by hand: officers re-type documents into Excel, check policy from memory and chase missing proofs on the phone. A clean file that should take an hour waits a day or more, and the reasons behind a decision are hard to audit later. |
| **Evidence** | What supports it? | My own 12 years in branch and national retail operations; officers handle 25 to 40 CAMs a day in the persona research; manual officer cost works out to about Rs 95 a file in the sizing. Still missing: timed observations of real files at a pilot lender. |
| **Value proposition** | Why would they choose us? | Documents extracted and cross-checked, every policy rule run the same way every time, and a recommendation with plain reasons and links to the source. The officer reviews instead of re-typing. |
| **Difference** | Why can we win? | Built by someone who has sat at the branch counter and in national retail: the policy engine, FOIR and LTV rules and decision bands mirror how vehicle-finance credit actually works. Deterministic policy plus an explainable model is easier for compliance to accept than a black-box score. |
| **Choices and non-goals** | What do we do, and what do we defer? | Do: salaried, single applicant, new cars, bureau required, human sign-off on every file. Defer: self-employed income, co-applicants, used vehicles, CV and 3W, fully automatic approval, fraud and document-forgery checks (they stay with existing verification teams). |
| **Metrics** | What outcome shows it is working? | Correct same-day decisions per week (north star), with early delinquency on cercit-approved files and the officer override rate as guardrails. For the pilot: same-day share of clean files and officer minutes per file, before vs after, over one quarter. |

## Defending one choice: why human sign-off stays in Phase 1

- **Claim:** keeping a human approver on every file makes the pilot easier to sell, not harder.
- **Evidence:** RBI's Digital Lending Guidelines and every credit policy I have worked under need an accountable approver; a credit head will not hand over decisions to a new vendor on day one.
- **Trade-off:** less dramatic time savings than full automation. The officer still spends a few minutes a file.
- **What would change my mind:** two quarters of pilot data where officers agree with the Green-band recommendation in nearly every case and early delinquency matches manual files. Then auto-approval for Green files becomes a Phase 2 proposal.
