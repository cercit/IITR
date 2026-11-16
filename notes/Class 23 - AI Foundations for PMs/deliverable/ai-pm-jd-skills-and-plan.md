# AI PM job descriptions: skills, my standing and a crawl / walk / run plan (Class 23 practice)

## 23.1 Nine AI PM and lending PM postings (fintech first)

Collected 16 Nov 2026 from job boards. **Caution:** posting dates run from mid-2025 to August 2026 and some are archived. The skills below come from search summaries of each posting, not a full read of every JD. Open each link and confirm before using any of this in an application.

| # | Company | Role | Why it's relevant | Link |
|---|---|---|---|---|
| 1 | Moneyview | Product Manager 1 | Digital lending; 4+ years PM, fintech or credit preferred | [jobs.accel.com](https://jobs.accel.com/companies/moneyview/jobs/88525456-product-manager-1) |
| 2 | RapiPay Fintech | Product Manager (lending) | 4–8 years in BFSI or fintech lending | [weekday.works](https://jobs.weekday.works/product-manager-at-rapipay-fintech-private-limited-4413522936) |
| 3 | Billeasy | AI Product Manager | 5+ years PM, 2+ in fintech or payments | [weekday.works](https://jobs.weekday.works/ai-product-manager-at-billeasy-4418701327) |
| 4 | FatakPay | Product Manager, Generative AI | GenAI in acquisition, fraud and risk, personalisation, service | [hirist.tech](https://www.hirist.tech/j/fatakpay-product-manager-generative-ai-1540384) |
| 5 | Vivriti Capital (NBFC) | Product Manager, AI/ML | Own the AI roadmap at an RBI-regulated NBFC | [hirist.tech](https://www.hirist.tech/j/vivriti-capital-product-manager-artificial-intelligence-machine-learning-1518592?jobPos=1) |
| 6 | L&T Finance | Product Manager, Voice / Agentic AI | LLM voice agents for collections, settlement, cross-sell | [weekday.works](https://jobs.weekday.works/product-manager-%25E2%2580%2593-voice-agentic-ai-at-l-t-finance-wkdy1wsag7) |
| 7 | LenDenClub | AI Product Manager | P2P lending, Mumbai | [joinsaarthi.com](https://joinsaarthi.com/jobs/lendenclub/ai-product-manager-mumbai-corporate-office/1a187f99-6e46-4715-8df3-c8661d75e3fc) |
| 8 | Razorpay | Product Manager II, AI | AI capabilities across payments, lending, risk, banking | [greenhouse](https://job-boards.greenhouse.io/razorpaysoftwareprivatelimited/jobs/4613879005) |
| 9 | Razorpay | Full Stack AI PM | Internal AI tools that remove repetitive work | [peerlist (archived)](https://peerlist.io/company/razorpay/careers/fullstack-ai-pm/jobh7b8jrg7br77a7irderq7mbrqdd) |

## Skills the postings keep asking for, and where I stand

**Have** = I can show proof today. **Learning** = partly shown. **Gap** = can't show it yet. My standing comes from `Career/career.md` (skill gaps table, 29 Oct 2026).

| Skill (how often it came up) | Standing | My evidence or what's missing |
|---|---|---|
| Credit and lending domain: bureau, LOS / LMS, underwriting (most lending roles) | **Have** | 12 years at an NBFC; cercit policy engine, FOIR / LTV rules, bureau bands |
| RBI rules: Digital Lending Guidelines, Fair Practices Code, DPDP Act, data localisation (most lending roles) | **Have** | Day job; cercit PRD regulatory section |
| Co-lending and LSP structures (lending roles) | **Learning** | Know them from work; no product built around them |
| AI-first working style: AI for research, PRDs, competitor analysis (several) | **Have** | Claude skills, agents and prompts published at github.com/cercit/AI-Skills |
| AI / ML concepts without coding: model pipeline, where AI belongs in a system (Razorpay, Vivriti) | **Have** | cercit XGBoost risk model, "AI assists, policy decides" design |
| GenAI use cases in risk, fraud, service, collections (FatakPay, L&T) | **Learning** | Concepts and the cercit reason summary; no live GenAI feature with users |
| LLM evaluation, red-teaming, cost and latency trade-offs (AI roles) | **Learning** | Class 25 practice on cercit; no eval harness running yet |
| Voice or agentic AI journeys (L&T Finance) | **Gap** | Nothing built |
| Years with a PM title: 4–8 years (almost all) | **Gap** | The hard filter. Projects only; MSSF work is the closest real thing |
| Working with engineering, design, compliance, risk teams (all) | **Learning** | Cross-team work at SFL; no engineering team on a product I own |
| Product analytics and experiments: funnels, cohorts, A/B (several) | **Gap** | Funnel analysis only; no live user analytics |
| Jira and Figma (some) | **Have / Learning** | Jira plans on cercit and UPI Recover; Figma basic |
| Roadmap and AI strategy ownership (Vivriti, Razorpay) | **Learning** | cercit roadmap and strategy canvas; not owned inside a company |

## 23.2 Crawl / walk / run plan for the gaps

| Stage | Timeframe | What I do | Proof I'll have at the end |
|---|---|---|---|
| **Crawl** | Next 4 weeks | 1. Add a small eval harness to cercit: 30 reference files, score the reason summary (from the Class 25 plan). 2. Add event tracking to Ownly or cercit and write up one funnel. 3. Read up on co-lending and LSP rules and write a one-page note. | An eval results table, a funnel write-up, a co-lending note |
| **Walk** | 1–3 months | 1. Run the 5 red-team tests on the live summary feature and fix what fails. 2. Run one small A/B test on Ownly (for example two checkout layouts) with real users. 3. Build a small voice or agent demo for one lending task, like an EMI-reminder call script. 4. Push for formal ownership of one internal platform (MSSF or the Vahan pack): requirements, backlog, adoption. | A red-team report, an A/B write-up, a voice or agent demo, an internal product I can name on my resume |
| **Run** | 3–6 months | 1. Take one internal change through IT end to end with engineers, and document it. 2. Write 2 AI PRDs with eval plans built in. 3. Apply to lending AI PM roles (Vivriti, L&T Finance and similar) with the above as proof, getting a referral first for each strong application. | A delivered internal change, 2 AI PRDs, applications backed by proof |

The years-with-a-PM-title gap can't be closed by learning. Only an internal PM or PO role, or a role at a company that values domain plus proof over title, closes it. That is why the walk stage pushes for formal ownership at work.
