# AI PM in 2027
What the role will ask for, and how I'm preparing

Sameer Shreenivas Mittimani · 12 years in vehicle finance, moving into product management · December 2026

---

# The job is changing in three ways

- **AI is inside the product.** The PM decides where a model belongs, and where a rule or a person must stay.
- **Model choice is a product decision.** Quality, speed and cost trade off differently for each feature.
- **Trust is a feature.** Users and regulators want the reason behind an AI answer.

---

# Small models got cheap, and quality decides

Input price in US$ per million tokens:

- GPT-5.6 Luna, before: $1.00
- GPT-5.6 Luna, from 30 July 2026: $0.20
- Claude Haiku 5.5, October 2026: $0.10

In my own project, an AI summary for a car-loan file works out to between ₹0.05 and ₹0.34 a file at 250 files a day. Quality on my own test cases and data handling decide the model.

---

# What fintech AI PM job posts ask for

From 9 postings I read on 16 November 2026. A small sample.

- **Lending knowledge:** bureau data, loan origination, underwriting
- **RBI and data rules:** digital lending guidelines, DPDP Act, data localisation
- **AI concepts, no coding needed:** where the model sits and what it can get wrong
- **GenAI use cases:** risk, fraud, collections, customer service

Experience asked for: usually 4 to 8 years.

---

# The skills I think matter most in 2027

1. **Problem first:** is this a job for a rule, a model or a person?
2. **Evals:** a golden set of real cases before launch
3. **Model selection:** quality, time to first token, cost per task
4. **Safety:** tests for injection, false premises and leaks
5. **AI UX:** show the source and make correction easy
6. **Metrics:** a north star with guardrails, such as override rate

---

# How I apply it: cercit

- **What it is:** AI credit appraisal for salaried new-car loans. A working prototype on synthetic data, built as the PM with Claude Code.
- **Who decides:** AI assists. Policy rules decide. The credit officer signs off.
- **A call I made:** I shipped the risk model with the lower AUC (0.741 against 0.754) because it was better calibrated (Brier 0.0146 against 0.0155).
- **How I'd measure it:** correct same-day decisions a week, with early delinquency and officer override rate as guardrails.

---

# Questions I expect in interviews

| Question | What a good answer shows |
|---|---|
| Should this feature use AI at all? | You can defend a no as well as a yes |
| How would you know it works? | Golden set, one main metric, guardrails |
| Which model, and why? | Quality, latency and cost, with numbers |
| What could go wrong? | Bias, injection, privacy, regulation |
| What have you built? | A live link and one decision you'd now change |

---

# Where I stand today

| Have | Learning | Gap |
|---|---|---|
| Lending from both sides: processing and recovery | Evals and red-team testing | A PM job title |
| Building with AI coding agents | GenAI in risk and collections | A/B tests with live users |
| Prototypes built from PRD to working site | Co-lending structures | Voice and agent products |

---

# My plan: crawl, walk, run

- **January 2027:** finish the Instamart AI assistant capstone with a 60-query golden set. Build an eval harness for cercit.
- **February to March:** red-team the live AI summary. Run one test with real users. Build a small voice or agent demo for a lending task.
- **April to June:** deliver one internal change with engineers. Write two AI PRDs with eval plans. Apply with referrals.

---

# Sources

- GPT-5.6 Luna price: OpenAI, "Advancing the price-performance frontier with GPT-5.6", 30 July 2026. Earlier price: InfoWorld.
- Claude Haiku 5.5 price: Anthropic model page, platform.claude.com, checked 23 December 2026. For prompts up to 100,000 tokens.
- Job post themes: 9 postings on Accel jobs, Weekday, Hirist, Greenhouse and Peerlist, read 16 November 2026.
- Cost per file: my Class 25 worksheet, at ₹88 to the dollar.
- cercit results: my portfolio project, about 17,000 synthetic records.
