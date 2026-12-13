# Class 38: Mixpanel 301 and KPI Dashboards
4 December 2026 · Arun Nandewal · Academic Session 38

## The class in one minute

- A PM's morning starts with 30–45 minutes on dashboards, because leaders ask "how is the business doing?" and expect the answer to be ready.
- A good dashboard splits into the top line (users, engagement, retention, revenue) and the bottom line (cost, speed, errors).
- Mixpanel and Google Analytics only collect raw events from your app; building useful views on top is the PM's job.
- Funnels show where users drop off and how long each step takes; drill-through shows the full path users take and is the tool for finding root causes.
- Google Analytics adds ready reports on where users come from, what they buy and who they are, plus Explore for building your own views.

## Core ideas

### A dashboard answers one question

Arun's framing: your CEO will not ask you to pull data. They will ask how the business is doing, and you need a dashboard that answers it and shows what is lagging.

The class used Mixpanel's sample "AI company" project. Its dashboard has core metrics at the top (user engagement, prompts sent, how often people use the AI, activation, retention, time to first prompt) and performance at the bottom (API cost, speed, error rate and the business impact of failures). Arun called these the top line and the bottom line.

Reading a chart is the first skill: time runs along the bottom, counts up the side, and you should be able to state one observation per card, such as "on 29 April, 382 users sent a prompt". You can switch chart types with a right-click and change the time range and granularity. Hourly data showed usage peaking around 4–6 PM, which tells marketing when to run a campaign.

**Remember:** design the dashboard around the question leadership will ask, not around the data you happen to have.

### Where the data comes from

Analytics tools such as Mixpanel, Google Analytics, CleverTap and Microsoft Clarity give you an SDK, a small piece of code you put inside your app or site. Arun compared it to a GPS chip in a car. Once it is in, events stream in live: who clicked what, when, from which city and device.

Out of the box you get default telemetry: pages visited, clicks, device, browser, location, session start and end. Arun walked through a Myntra visit (home, men, t-shirts, product, cart) that any tool can read from the page addresses. What companies keep to themselves is customised telemetry: price, discount, coupon, campaign, how much of a video was actually watched, scrolling and hovering. On his own platform he only unlocks mentoring slots once someone has watched videos to 95%.

Users show up as an anonymous distinct ID, not a name or email. That avoids duplicates and keeps personal data out of analysis.

The tools hand you raw events and nothing more. Mixpanel deliberately has no export or Claude connector. Rohit, the TA, said some firms pipe data into their own database and use Excel or Power BI for privacy and cost reasons.

**Remember:** the tool collects; the PM decides what to look at and builds the view.

### Funnels: where and how long

A funnel counts users at each step of a journey. In the AI company demo, 2,479 people started a session, 1,671 opened the AI feature and 1,634 sent a prompt. The big loss is between arriving and opening the feature, so the problem is that people don't find the AI.

Arun's Groww onboarding funnel was starker: 996 started sign-up, 896 verified their mobile, 790 entered PAN, and almost nobody completed KYC. Funnels also show the average time between steps; a step that takes 12 hours is where people stall.

```mermaid
flowchart LR
  A["Started session<br/>2,479"] --> B["Launched AI<br/>1,671"]
  B --> C["Sent prompt<br/>1,634"]
  A -. "biggest drop:<br/>discoverability" .-> B
```

**Remember:** read both the count lost at each step and the time spent getting there.

### Drill-through: the whole path

Drill-through (a Sankey chart in Power BI or Tableau, as Sameer pointed out in class) follows every user from one step to wherever they went next. It is the root-cause tool. Arun described a 2023 incident at Microsoft where his team traced a single suspicious session step by step through this kind of view at midnight. He set an exercise: ask Claude to build a clickable drill-through page for Myntra or any product, showing where users typically go.

```mermaid
flowchart LR
  U["All users"] --> R["Response sent"]
  U --> L["Launched AI"]
  U --> F["Gave feedback"]
  U --> O["Other"]
  R --> R2["Next step..."]
  L --> L2["Next step..."]
```

**Remember:** a funnel tells you where users leave; drill-through tells you where they went instead.

### Google Analytics reports and Explore

GA suits e-commerce. Its Reports section covers the user lifecycle: acquisition (direct, organic search, paid, referral, email), engagement, monetisation and retention, with real-time views. You can add comparisons; web vs mobile traffic is the split that usually matters. Purchase and checkout journeys are GA's funnels, broken down by device. Monetisation shows revenue, ad revenue and average purchase value.

Two more ideas from the class: a snapshot saves the data as of a fixed moment, such as just before a monthly GST filing, for audits. User data can be segmented by demographics or usage, so you can export, say, people who wishlist but never buy and send them a discount.

Explore is where you build your own views: pick dimensions such as city, metrics such as add-to-carts, a chart type, segments like paid vs organic traffic, and filters. Which report should a PM check first? The one for the area they own.

**Remember:** ready-made reports cover the basics; Explore answers the question you actually have.

## Worked example

Take Arun's Groww onboarding funnel. Of 996 people who began signing up, 896 verified their phone and 790 entered their PAN, but almost none finished KYC and none linked a bank account. A PM reading this would look at the PAN-to-KYC step first, check how long users spend there, split it by device and channel, and form a hypothesis: maybe the KYC step asks for a document people don't have to hand, or the verification fails silently.

Applied to car loans: an online loan application might run lead, phone OTP, PAN and bureau consent, income proof, sanction. If most applicants stop at income proof and that step takes hours, the likely fix is pulling bank statements through an Account Aggregator instead of asking for PDF uploads. The dashboard should split this by salaried vs self-employed applicants and by dealer vs direct leads.

## Frameworks to reuse

| Section | What to show |
| --- | --- |
| Top line | Active users, key actions, usage frequency, activation, retention, revenue |
| Bottom line | Infra or API cost, speed, error rate, cost of errors |
| Diagnosis | Funnel per key journey, time between steps, drill-through |
| Slices | Device, channel, segment, time of day |

## Self-test

1. What belongs in the top line and the bottom line of a dashboard?
2. What is the difference between default and customised telemetry?
3. What did the AI company funnel show?
4. When would you use drill-through instead of a funnel?
5. Why do analytics tools identify users with a distinct ID?

### Answers

1. Top line: users, engagement, retention, revenue. Bottom line: cost, speed, errors and their impact.
2. Default is what the tool captures automatically (pages, clicks, device); customised is business data the company tracks privately (price, discount, watch time).
3. Many users started a session but never opened the AI, so discoverability is the issue.
4. When you need to see where users went and trace a root cause, not just where they dropped.
5. To avoid duplicates and keep personal data out of analysis.

## Homework from this class

Sameer's to do. These are not done for you.

- Work through the deck's Mixpanel and Google Analytics exercises in both demo accounts.
- Keep a document with one screenshot and one written observation per chart.
- Ask Claude to build an interactive drill-through page for one product and study it.
- Fill in the batch NPS survey if not done.
