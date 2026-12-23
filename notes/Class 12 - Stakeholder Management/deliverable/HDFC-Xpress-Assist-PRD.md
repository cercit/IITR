# Xpress Assist: PRD

An AI credit copilot for HDFC Bank car-loan applications that miss the 30-minute Xpress path.

| | |
|---|---|
| Author | Sameer Mittimani |
| Status | Concept PRD, v0.2 |
| Made for | Class 12. The homework was two PRDs: one of my own ([UPI Recover](https://github.com/cercit/upi-wrong-payment-recovery/blob/main/docs/PRD.md)), one from the shared prompt. This is the second, drafted with AI |
| Product | HDFC Bank Xpress Car Loan (new cars, salaried) |
| Type | Internal tool for credit officers |
| Last updated | 23 Dec 2026 |

> Independent case study. Not affiliated with or endorsed by HDFC Bank. Built only from public information and my own lending-domain experience. Every number without a public source is tagged [ASSUMPTION] and would be replaced with internal data in a real PRD. How HDFC Bank handles these files inside the bank isn't public, so section 1 describes how such lenders usually work.

---

## 1. Problem statement

HDFC Bank markets Xpress Car Loan as a fully digital loan with approval and disbursal in about 30 minutes, open to both existing and new-to-bank customers ([HDFC Bank press release](https://www.hdfc.bank.in/press-release/2022/q2/hdfc-bank-launches-industry-first-30-minute-xpress-car-loan)). At launch in May 2022 the bank expected 20% to 30% of its car-loan customers (loans up to ₹20 lakh) to use it, so most would still go another way. I assume the 30-minute promise holds for applicants who clear every instant rule: a pre-approved relationship, a clean bureau file, and income that the system can verify on its own.

Applicants who miss even one rule, such as new-to-bank salaried buyers, borderline bureau scores, or a salary credit that doesn't match the declared income, would drop into manual underwriting. In most lenders, a credit officer then builds the Credit Appraisal Memo (CAM) by hand. They pull the bureau report, read 3–6 months of bank statements, check salary slips against the statements, calculate FOIR, check LTV against the dealer quotation, and write the recommendation. [ASSUMPTION: 45–90 minutes of officer time per file; manual-track decisions take 1–3 working days.]

The customer came for a 30-minute loan and now waits, often without knowing why. The dealer, who wants to deliver the car this week, may take the buyer to a lender that says yes faster. The bank then loses a customer it might have approved, after paying for the underwriting.

**In one line:** salaried new-car buyers who fall off the instant path can wait days for a decision, because the CAM is put together by hand. Some take the dealer's other financing option before the bank decides.

## 2. Goals and non-goals

### Goals
1. Cut the time from "application falls to manual" to "officer decision" for salaried new-car applicants.
2. Remove the copy-paste work from the credit officer's day, so their time goes to judgement and not to data entry.
3. Keep credit quality the same or better. Speed must not come from loosening policy.

### Non-goals
- Changing HDFC's credit policy (FOIR caps, bureau cut-offs, LTV grid). Xpress Assist applies policy; it doesn't set it.
- Fully automatic approval or rejection of manual-track files. A human signs every decision in this phase.
- Replacing the existing Xpress instant engine. Xpress Assist only works on files the instant engine has already routed to manual.
- Fraud and document-forgery checks. These stay with the existing verification teams.

## 3. Success metrics

| Type | Metric | Baseline | Target | Window |
|---|---|---|---|---|
| North star | Manual-track files decided within 4 working hours | [ASSUMPTION: ~20%] | 70% | 90 days after pilot |
| Leading (adoption) | CAMs where the officer accepts pre-filled fields without editing | – | 80% of fields | First 30 days |
| Leading (efficiency) | Officer time per CAM | [ASSUMPTION: 60 min] | ≤ 20 min | 60 days |
| Lagging (business) | Sanctioned but not disbursed (customer went elsewhere) | [ASSUMPTION: 25%] | ≤ 15% | 6 months |
| Counter metric | 90+ DPD at 12 months on assisted approvals vs non-assisted | Parity | No worse than parity | 12 months |
| Counter metric | Officer override rate on the AI recommendation | – | Tracked, not targeted | Ongoing |

The override rate is deliberately not targeted. If it's pushed down, officers learn to rubber-stamp, and that is how a copilot turns into an unreviewed auto-approver.

## 4. Users

**Primary: credit officer, retail assets.** Handles 25–40 files a day [ASSUMPTION], most of them routine. They want the drudgery gone, not their role. They'll only trust a recommendation if they can see which rule or data point produced it.

**Secondary:**
- **Branch / regional credit manager.** Approves files above the officer's authority and watches TAT and quality for the region.
- **Dealer sales executive.** Not a system user, but the person chasing "what's the status" on the customer's behalf.
- **Car buyer.** Never sees Xpress Assist directly. Feels it only as a faster, clearer answer.

## 5. Solution overview

Xpress Assist opens every manual-track file with a pre-built CAM. The officer's job moves from assembling to reviewing.

**Guiding principle:** AI assists and automates the appraisal; policy rules control the decision; humans handle exceptions and high-risk cases.

Four separate components, kept separate on purpose:

| Component | Question it answers | Deterministic? |
|---|---|---|
| Document AI | What does each document say? (salary slip, bank statement, dealer quotation) | No: extraction with a confidence score |
| Data / feature engine | What does the customer's financial behaviour look like? (average balance, salary regularity, EMI bounces, existing obligations) | Yes |
| Policy engine | Does this file qualify under current policy? (FOIR, bureau, LTV, age, employer category) | Yes, versioned and auditable |
| Recommendation layer | Given all of the above, what should the officer look at first? | No, and always explained |

### What the officer sees
1. **Decision band:** Green (meets every policy rule), Amber (one or more rules need judgement), or Red (fails a hard rule).
2. **Reasons, in plain language:** for example, "FOIR 47% (cap 50%) – pass" or "Salary credit ₹72,400 vs declared ₹85,000 – mismatch 15%".
3. **Pre-filled CAM:** every field linked back to its source document and page.
4. **Open items:** what's missing and who needs to provide it.
5. **Approve / Refer / Decline**, with a mandatory reason on any override.

### Decision layers (run in order; a hard fail stops the run)
1. Hard filters: KYC, negative list, age at maturity, serviceable pin code
2. Bureau: score band, DPD history, enquiry count in the last 90 days
3. Income and obligations: FOIR, net surplus after proposed EMI
4. Collateral: LTV against the dealer quotation and model risk tier
5. Policy rules: product norms, dealer/OEM scheme conditions

## 6. Scope

| In scope (phase 1) | Out of scope |
|---|---|
| New cars only | Used cars, two-wheelers, commercial vehicles |
| Salaried individuals | Self-employed, partnership, company borrowers |
| Single applicant | Co-applicants and guarantors |
| Files routed to manual by the existing Xpress engine | Changes to the instant Xpress engine |
| Pre-filled CAM plus recommendation for a human | Automatic approve or decline without a human |
| Bank statements via Account Aggregator or uploaded PDF | Scanned or photographed statements (phase 2) |
| Officer and credit-manager web screen | Customer-facing status app (phase 2 candidate) |
| Audit log of every recommendation and override | Fraud / forgery detection (stays with existing teams) |

Why each out-of-scope line is there:
- **Self-employed** is the first question risk will ask. Their income needs GST and ITR analysis, which is a different engine.
- **Automatic decisions** will be the first question compliance asks. Phase 1 builds the evidence (override data, 12-month performance) needed before anyone can argue for it.
- **Photographed statements** will be the first question ops asks. Extraction accuracy on phone photos is too uneven to put in front of a credit decision in phase 1.

## 7. User stories and acceptance criteria

**Story 1: pre-built CAM**
As a credit officer opening a manual-track file, I want the CAM already filled from the bureau report, bank statements and salary slips, so that I review the file instead of typing it.

- *Happy path:* Given all documents are received and readable, when I open the file, then every CAM field is filled, each field shows its source document and page, and fields below 90% extraction confidence are highlighted for me to check.
- *Blocked path:* Given a required document is missing or unreadable, when I open the file, then the CAM shows which document is missing, which fields depend on it, and a one-click request to the dealer or customer.
- *Already-done path:* Given I have already edited a field, when a late document arrives and the CAM refreshes, then my edit is kept and I'm shown what the new document says, instead of my edit being overwritten.

**Story 2: explained recommendation**
As a credit officer, I want to see the decision band with each rule's result, so that I can defend my decision to my manager and to audit.

- *Happy path:* Given a file passes every rule, when the policy engine runs, then the band is Green and every rule is listed with its value, threshold and result.
- *Blocked path:* Given the bureau call fails or times out, when the policy engine runs, then no band is shown, the file is marked "Bureau pending", and it retries automatically. It never shows a band built on partial data.
- *Already-done path:* Given the file was already decided, when someone reopens it, then it shows the band and policy version as they were at decision time, not a recalculation under today's policy.

**Story 3: override with reason**
As a credit officer, I want to override the recommendation with a reason, so that my judgement is recorded and the rules can learn from it.

- *Happy path:* Given the band is Amber, when I approve, then I must pick a reason code and add a note, and both are saved to the audit log with my ID and a timestamp.
- *Blocked path:* Given the band is Red because of a hard filter (such as negative list), when I try to approve, then approval is disabled and the file can only be referred to a credit manager.
- *Already-done path:* Given I already referred the file, when I try to act on it again, then I see who holds it now and can't make a second decision.

## 8. Prioritisation (RICE)

Scores are illustrative. Reach is manual-track files per quarter [ASSUMPTION: ~30,000]; effort is in person-months.

| Feature | Reach | Impact | Confidence | Effort | RICE |
|---|---|---|---|---|---|
| Pre-filled CAM from bureau + bank statement | 30,000 | 3 | 80% | 4 | 18,000 |
| Rule-by-rule decision band with reasons | 30,000 | 2 | 80% | 2 | 24,000 |
| Missing-document requests to dealer | 12,000 | 1 | 80% | 1 | 9,600 |
| Override reason codes + audit log | 30,000 | 1 | 100% | 1 | 30,000 |
| Salary slip ↔ statement mismatch check | 9,000 | 2 | 50% | 2 | 4,500 |
| Dealer-facing status link | 30,000 | 0.5 | 50% | 2 | 3,750 |

What the ranking says: the audit log and the decision band rank highest because they're cheap and touch every file. The pre-filled CAM is the biggest build but also the biggest time saving, so it's the core of the MVP despite ranking third.

Where RICE misleads: the audit log would be a must-have even at a score of zero. RBI's digital lending guidelines and any internal model-risk review will ask for a decision trail on day one. The dealer status link scores low but would help sales. It's a strong phase 2 candidate once the officer side works.

## 9. Rollout

| Stage | What happens | Exit criteria |
|---|---|---|
| 0. Shadow (4 weeks) | Xpress Assist builds a CAM for every manual file; officers work as usual and don't see it | Field accuracy ≥ 95% vs officer-built CAMs; band matches officer decision ≥ 90% |
| 1. Pilot (8 weeks) | 1 region, 2 branches, officers use it live | Officer time per CAM ≤ 25 min; no rise in early delinquency signals |
| 2. Regional (quarter) | Full region, all salaried new-car files | North-star target met in the pilot region |
| 3. National | Phased by region | Credit risk sign-off on 6-month performance |

Shadow mode comes first because it produces the accuracy evidence risk and compliance will ask for, without any customer being affected.

## 10. Stakeholders (RACI)

| Activity | Product | Retail credit | Risk / policy | Compliance | IT / data | Branch ops |
|---|---|---|---|---|---|---|
| Define policy rules in the engine | C | C | A/R | C | I | I |
| Build CAM + recommendation | A/R | C | C | I | R | I |
| Shadow-mode accuracy review | R | R | A | I | C | I |
| Go-live approval per stage | R | C | A | C | C | I |
| Officer training | C | A | I | I | I | R |

R = responsible, A = accountable, C = consulted, I = informed.

## 11. Risks and mitigations

| Risk | Mitigation |
|---|---|
| Officers rubber-stamp the recommendation | Mandatory reason on overrides; spot-audit a sample of Green approvals every month |
| Extraction error feeds a wrong FOIR | Every field links to its source; low-confidence fields are flagged; the policy engine never uses an unverified field |
| Model drift or bias against a segment | Monthly approval and default rates by segment; a policy change needs risk sign-off, never a model retrain alone |
| Customer data leaves the bank | All processing inside the bank's environment; no customer data sent to external LLM APIs; DPDP Act 2023 consent logged |
| Faster manual decisions increase volume past team capacity | Track queue depth; the time saved is meant to absorb volume, not to cut headcount in phase 1 |

## 12. Dependencies

- Credit bureau API (existing integration)
- Account Aggregator consent flow for bank statements
- Dealer quotation in a standard format from the dealer management system
- Current policy rule book in machine-readable form, owned by Risk
- Loan origination system hand-off (read the file, write the CAM back)

## 13. Open questions

1. What share of Xpress applications actually fall to manual today, and why? The 2022 launch estimate is the only public number I found. (The top 3 reasons shape the MVP.)
2. Is the policy rule book already codified anywhere, or does Risk hold it in circulars and PDFs?
3. Can the loan origination system accept a CAM written by another system, or does it need a new integration?
4. Who owns the override data: credit, or risk?
5. What evidence would compliance need to consider auto-decisions for Green files in phase 2?

## Appendix: related work

This PRD uses the same idea as [cercit](https://samsm.vercel.app/projects/cercit.html), my working loan-review demo: AI reads the documents, policy rules decide, and a person signs. It runs on synthetic data only.

Public sources, checked 23 December 2026:
- [HDFC Bank launches industry-first 30-minute Xpress Car Loan (press release)](https://www.hdfc.bank.in/press-release/2022/q2/hdfc-bank-launches-industry-first-30-minute-xpress-car-loan)
- [Xpress Car Loan product page](https://v.hdfc.bank.in/xpress-car-loan/index.html)
- [Car loan eligibility, HDFC Bank](https://www.hdfc.bank.in/car-loan/eligibility)
