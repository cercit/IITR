# cercit: metrics and prioritisation (Class 26 practice)

Product: cercit, an AI-assisted credit appraisal tool for new car loans to salaried customers. The credit officer opens a file, sees the extracted documents, the policy checks and the AI recommendation, and signs off. AI assists, policy decides, the officer owns the decision.

All volumes below are planning assumptions for a 4-lender pilot (about 72,000 files a year, roughly 250 a working day, from the cercit market sizing of 9 Oct 2026). cercit runs on synthetic data today, so none of these are measured results.

---

## 26.1 North star, drivers and counter metrics

**North star: correct same-day decisions per week.**
Number of complete applications that get a final decision (approve or reject) within 4 working hours of the file being complete, where the decision is not reversed on later review.

Why this one: a lender buys cercit for turnaround without extra risk. Counting only fast decisions would reward rubber-stamping, so "not reversed" is part of the definition.

| Driver | Definition | Why it moves the north star |
|---|---|---|
| 1. Clean extraction rate | % of files where every document field is extracted without the officer re-typing anything | Re-keying is the biggest time sink in a manual CAM |
| 2. First-pass policy result | % of files where all policy checks return a clear pass or fail, with no "data missing" result | Missing data sends the file back to the branch and kills same-day |
| 3. Officer review time | Median minutes from opening a complete file to sign-off | The officer is the last step; this is where the hours go |

| Counter metric | Definition | What it protects against |
|---|---|---|
| A. Early delinquency on cercit-approved files | % of approved loans 30+ days past due within the first 6 EMIs, compared with the same lender's manual files | Speed bought with bad loans |
| B. Override rate | % of files where the officer's final decision differs from cercit's recommendation, tracked by reason | Officers ignoring the tool, or the tool drifting away from policy |

Review rhythm: north star and drivers weekly, counters monthly (delinquency needs 6 months of data before it means anything).

---

## 26.2 AARRR and HEART

cercit is B2B: the lender pays, the credit officer uses it. AARRR is written for one lender's rollout to its officers; revenue is the lender relationship.

### AARRR

| Stage | Meaning for cercit | Metric |
|---|---|---|
| Acquisition | A lender agrees to a pilot | Pilots signed per quarter |
| Activation | An officer finishes a first real CAM in cercit, signed off without leaving the tool | % of onboarded officers who sign off one file in their first week |
| Retention | Officers keep using it instead of going back to the Excel CAM | % of an officer's files done in cercit, week 4 vs week 1 |
| Referral | A lender's credit head recommends it inside or outside the group | Branches or group companies added after the pilot; reference calls given |
| Revenue | Pilot turns into a paid contract | Files billed per month at Rs 250 a file; pilot-to-contract conversion |

### HEART (for the officer's review screen)

| Category | Goal | Signal | Metric |
|---|---|---|---|
| Happiness | Officers trust the recommendation | Feedback button, survey after 2 weeks | Average trust score (1–5) from a 3-question survey |
| Engagement | Officers read the reasons, not just the verdict | Clicks on reason codes and source documents | % of sign-offs where at least one reason was opened |
| Adoption | New officers start on cercit | First CAM in cercit | Days from login created to first sign-off |
| Retention | Officers stay on cercit | Weekly active officers | % of officers active in week 4 who are still active in week 8 |
| Task success | A CAM is finished without help | Sign-off without errors or support tickets | % of files signed off with no field corrected and no support request |

---

## 26.3 Prioritise 6 features: MoSCoW, then RICE

**Goal for the next quarter:** raise correct same-day decisions per week for the pilot lenders, without moving early delinquency.

The six candidates are cercit's Phase 2 list plus two gaps found in testing.

### Step 1: MoSCoW (next quarter only)

| Feature | MoSCoW | Reason |
|---|---|---|
| F1. Bank statement analysis through Account Aggregator | Must | Income proof is the main reason files bounce back; fixes driver 2 |
| F2. Manager escalation workflow | Must | Amber files wait for a manager by phone today; this is where same-day fails |
| F3. Co-applicant support | Should | Common in real car loans, but Phase 1 is single applicant by design |
| F4. Customer status portal | Should | Cuts "where is my loan" calls; does not change decision speed |
| F5. Bulk processing and portfolio analytics | Could | Useful to the credit head, not to today's turnaround |
| F6. Commercial vehicle and 3-wheeler segments | Won't (this quarter) | New policy rules and new data; a separate project |

### Step 2: RICE on the Must and Should items

Rubric so the numbers can be compared:
- **Reach:** files affected per month in the pilot (base 6,000 files a month).
- **Impact:** 3 = removes a step that blocks same-day; 2 = saves 15+ minutes a file; 1 = saves under 15 minutes; 0.5 = helps, but not on turnaround.
- **Confidence:** 100% = measured, 80% = seen in testing, 50% = officer opinion only.
- **Effort:** person-weeks (product + build + test).

| Feature | Reach | Impact | Confidence | Effort | RICE = R×I×C ÷ E |
|---|---|---|---|---|---|
| F1. Bank statement analysis | 2,400 (files with a weak or missing salary slip, about 40%) | 3 | 50% | 6 | 600 |
| F2. Manager escalation | 1,500 (Amber files, about 25%) | 3 | 80% | 3 | 1,200 |
| F3. Co-applicant | 900 (about 15%) | 2 | 50% | 5 | 180 |
| F4. Customer status portal | 6,000 | 0.5 | 80% | 4 | 600 |

**Order: F2, then F1, then F4, then F3.** F2 wins because it is cheap and the delay is certain. F1 and F4 tie on score, but F1 moves the north star and F4 does not, so F1 goes first. The reach shares (40%, 25%, 15%) are my estimates from branch experience. They are the first thing to check against real pilot data before committing.

---

## 26.4 Tinder: downloads dropped. Root-cause analysis

The class gave the prompt with no data, so this is the investigation plan, not a found cause.

**1. Clarify the drop before guessing.**
- How much, since when, and was it sudden (one day) or gradual (weeks)?
- Which metric: store downloads, installs, or new sign-ups? Downloads can fall while sign-ups hold.
- Compared with what: last month, same month last year (seasonality, for example after Valentine's Day)?

**2. Rule out measurement problems first.**
- Did the tracking SDK, attribution partner or store reporting change?
- Is the drop in every data source, or only one dashboard?

**3. Split the drop.**
- Platform: iOS vs Android. One platform only suggests a store or release issue.
- Country or city. One market suggests a local cause (a ban, a competitor launch, a news story).
- Channel: paid vs organic vs referral. Paid-only points to marketing spend or ad account changes.
- New vs returning installs (reinstalls after a churn wave look like downloads).

**4. Hypotheses, internal and external.**

| Internal | External |
|---|---|
| Ad budget cut or campaign paused | Competitor launch or big promotion (Bumble, Hinge, a local app) |
| Store listing change: screenshots, rating fall after a bad release | Store algorithm or category change, app removed from a featured list |
| App size or device support change | Privacy or safety story in the news |
| Pricing change scaring off new users | Seasonal dip, exam season, festival period |
| Bug in onboarding seen in store reviews | Regulation or government block in a market |

**5. Rank and test.** Start with what is cheapest to check and would explain the most: tracking change, then one-platform or one-country splits, then paid-channel spend, then store rating and reviews over the same dates, then competitor activity.

**6. Decide.** Only after one cause explains most of the drop in the segment data, recommend a fix and a metric to watch for recovery. If no single cause explains it, report the split that holds most of the drop and what data is still missing.
