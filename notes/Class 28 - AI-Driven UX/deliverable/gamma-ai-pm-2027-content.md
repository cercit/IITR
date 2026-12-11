# Gamma deck content: "AI PM in 2027" (Class 28, task 28.3)

**How to use this:** in Gamma, choose *Create → Paste in text*, paste everything between the two lines marked START and END, pick *Presentation*, and keep "Card-by-card" so each `---` becomes one slide. Audience setting: *interviewers / hiring managers*. Tone: *professional, plain*. Every number on the slides has its source on the last slide; don't let Gamma add new statistics, and delete any it invents.

---- START ----

# AI PM in 2027
## What the role will ask for, and how I'm preparing
Sameer Shreenivas Mittimani · Vehicle finance → product management

---

# The job is changing in three ways

- **AI is inside the product, not beside it.** PMs decide where a model belongs, and where a rule or a human must stay.
- **Model choice is a product decision.** Quality, speed and cost trade off feature by feature.
- **Trust is a feature.** Users and regulators want the reason behind every AI answer.

---

# Models are getting cheap fast

- OpenAI cut GPT-5.6 Luna's API price by 80% on 30 July 2026, to $0.20 per million input tokens.
- Anthropic's Claude Haiku 5.5 (October 2026) costs $0.10 per million input tokens for normal-length prompts.
- **So what:** in most features, cost stops being the deciding factor. Quality on your own test cases and data handling decide.

Example from my own work: an AI summary for each car-loan file costs well under ₹1 per file at 250 files a day.

---

# What fintech AI PM job posts ask for

From 9 postings I reviewed in November 2026 (Razorpay, Vivriti Capital, L&T Finance, FatakPay, Moneyview and others):

- Lending domain: bureau data, loan origination, underwriting
- RBI rules: digital lending guidelines, DPDP Act, data localisation
- AI and ML concepts without coding: where the model sits in the system
- GenAI use cases in risk, fraud, collections and service
- Experience bar: usually 4 to 8 years

---

# The 2027 AI PM skill stack

1. **Problem first:** is this a rule, a model or a human job?
2. **Evals:** a golden set of real cases before launch, not a demo
3. **Model selection:** quality, time to first token, cost per task
4. **Safety:** red-team tests for injection, false premise and data leakage
5. **AI UX:** show the reason, show the source, give an easy way to correct it
6. **Metrics:** a north star plus guardrails, such as override rate and harm signals

---

# How I apply it: cercit

An AI credit appraisal tool for new car loans, built as a portfolio product.

- **AI assists, policy decides, the officer owns the decision.**
- A deterministic policy engine plus an explainable risk model
- North star: correct same-day decisions per week
- Guardrails: early delinquency on approved files, officer override rate
- 5 red-team tests written for the AI summary before it ships

---

# What interviews will test in 2027

- "Should this feature use AI at all?" Defend a no as well as a yes.
- "How would you know it works?" Golden set, metrics, guardrails.
- "Which model, and why?" Quality, latency and cost, with the numbers.
- "What could go wrong?" Bias, injection, privacy, regulation.
- "Show me something you built." A live link beats a slide.

---

# My gaps, honestly

| Have | Learning | Gap |
|---|---|---|
| Lending domain, RBI rules | Evals and red-teaming | A PM title and years |
| AI-first ways of working | GenAI in risk and collections | Live A/B tests with real users |
| Built AI products end to end | Co-lending structures | Voice and agent products |

---

# My plan: crawl, walk, run

- **Next 4 weeks:** an eval harness for cercit; one funnel with real event data
- **1–3 months:** red-team the live AI summary; one A/B test with real users; a small voice or agent demo for a lending task
- **3–6 months:** one internal change delivered with engineers; 2 AI PRDs with eval plans; targeted applications with referrals

---

# Sources

- GPT-5.6 Luna price cut, 30 July 2026: eWeek, "OpenAI Responds to AI Cost Pressure With Deep GPT-5.6 Price Cuts"
- Claude Haiku 5.5 pricing: Anthropic pricing page (platform.claude.com), via Apidog's pricing summary
- Job post themes and the 4–8 year bar: 9 postings on Accel jobs, Weekday, Hirist, Greenhouse and Peerlist, reviewed 16 November 2026
- cercit cost per file: my own calculation (Class 25 practice), using the prices above
- cercit design and metrics: my portfolio project, cercit.github.io

---- END ----

## Before you present it

- Open the deck and remove any number or logo Gamma added that isn't on these slides.
- Put a cercit screenshot on the "How I apply it" slide.
- Read the gaps slide out loud once. If a line doesn't feel true for you, change it. Interviewers will ask about it.
