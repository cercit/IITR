# Workshop: Capstone Introduction and Product Design Practice
21 December 2026 · Arun Nandewal, with Rohit running the mock interview · Portal title: Capstone Introduction Session

## The class in one minute

- The capstone asks one question: should Swiggy Instamart ship, hold or change its AI shopping assistant after a six-week pilot?
- The work joins real user tests, a messy pilot dataset and a one-page plan, and ends in a short memo to the head of product.
- It carries 100 marks and is due on 10 January 2027. Keep the logs of the AI chats you use.
- A portfolio should prove you can solve a problem, and a reader should reach the point within three clicks.
- Design questions are won in the pain points: walk through the user's day before suggesting features.

## Core ideas

### What the capstone asks

Three teams disagree. Growth says the assistant lifts orders for everyone. Finance says it costs more than it earns. Trust and Safety says it lets down Hindi and Hinglish users and raises cancellations. You test each claim.

```mermaid
flowchart LR
  F["Frame<br/>user, hypotheses"] --> R["Test with<br/>5+ real users"]
  F --> P["Clean and read<br/>pilot data"]
  R --> C["Reconcile"]
  P --> C
  C --> M["Decide, plan<br/>and write memo"]
```

| Area | Marks |
| --- | --- |
| Frame the problem | 10 |
| Real-user research | 20 |
| Pilot data | 22 |
| AI metrics and golden set | 15 |
| Next version: PRD, metrics, backlog, economics | 13 |
| Judgement, memo and answers | 15 |
| AI log | 5 |

The data is messy on purpose: test accounts, repeated sessions, two date formats and mixed spellings. No code or significance tests are needed.

Arun hopes to have Instamart product leads look at the best three to five submissions and give feedback. He was clear that this isn't a promise of a job.

**Remember:** the brief wins over anything said from memory. In class he guessed 18 January and a November start; the brief says 10 January and 7 September.

### What makes a portfolio work

Arun and Rohit looked at several student portfolios and gave the same advice in different words:

- Cut the detail. A reader should get to the point in three clicks.
- Show that you can solve a problem. A fancy site is optional.
- Keep GitHub active and tidy, because some hiring managers look there first.
- Arrive with your material sorted, so building the site takes an hour.

| Folder | What goes in it |
| --- | --- |
| 1 | Resume, LinkedIn PDF, one professional photo |
| 2 | Projects, as documents and slides |
| 3 | Prompt library, as PDFs |
| 4 | 4a: links to GitHub projects. 4b: automations such as n8n workflows |
| 5 | Other interests, with an image for each |

Each project also needs one image and a short description.

Rohit's example was JellyKit, a set of PDF tools that runs on your own device, so files are never uploaded. He said its maker had job offers after it took off. The idea came from an everyday annoyance that many people share.

**Remember:** one real problem solved beats ten projects described.

### Product design: start with the person

Rohit ran a mock interview: design something like ChatGPT for homemakers. The volunteers went to features quickly, and he kept pulling them back to four questions.

1. **What is the business goal?** Offer options: more users, engagement, retention or revenue. Here it was retention.
2. **Who exactly?** The class settled on Meena, 32, a homemaker with school-age children.
3. **What hurts, and how often?** Deciding what to cook (three times a day) and homework help (six days a week).
4. **What goes first?** For a new product use MoSCoW (must, should, could, won't). RICE needs reach data you don't have yet.

The must-have became "Aaj kya banega?" on the first screen, because a question asked three times a day brings people back. Photo and voice in any language support the homework need.

```mermaid
flowchart TD
  G["Goal: retention"] --> U["Meena, 32"]
  U --> P1["What to cook?<br/>3 times a day"]
  U --> P2["Homework help<br/>6 days a week"]
  P1 --> F1["Must: meal idea on<br/>the first screen"]
  P2 --> F2["Must: photo, voice,<br/>any language"]
```

Arun then solved it himself in about five minutes by listing her day from morning to night: school bags, house help not turning up, a dull afternoon, homework, an evening out, a diary. Each moment gave a pain point, and he scored each for impact and effort.

**Remember:** spend seven or eight minutes on goal and pain points, and the features follow.

### HEART metrics without freezing

The last drill was HEART metrics (happiness, engagement, adoption, retention, task success) for Claude. Arun's shortcut is to list what a user does each day, then turn each count into a rate.

| | Count | Rate |
| --- | --- | --- |
| Happiness | Thumbs up, copies, shares | Share of positive ratings, NPS |
| Engagement | Daily users, prompts per session | Daily ÷ monthly users |
| Adoption | New users, first prompt sent | Share of sign-ups who send a prompt |
| Retention | Users returning in week 4 | Renewal rate |
| Task success | Answers accepted | Share of tasks finished |

The class left the last two rows mostly open; those cells were filled in for these notes.

**Remember:** a count tells you size, a rate tells you whether it is getting better.

## Worked example

Applied to car loans, using the same method: design an AI assistant for a dealership's finance executive.

- **Goal:** fewer files sent back by the lender.
- **Person:** Ravi, 28, handles 8–10 loan files a day at a car showroom.
- **His day:** collects documents in the morning, chases missing bank statements at noon, re-uploads rejected scans in the evening.
- **Pain:** he learns a document is unreadable only after the lender returns the file, almost daily.
- **Must:** check each photo as it is taken and say what is missing.
- **Should:** message the customer with the list.
- **Metric:** share of files accepted first time.

## Frameworks to reuse

| Design question step | Time | Write down |
| --- | --- | --- |
| Goal and limits | 2 min | One business goal |
| Person and their day | 5–6 min | 4–6 moments with a pain in each |
| Solutions | 8 min | One idea per pain |
| Priority | 5 min | Impact and effort, then pick one or two |
| Metrics and risks | 5 min | One main metric, one thing to watch |

## Self-test

1. What are the three possible capstone decisions?
2. Why is MoSCoW a better fit than RICE for a brand-new product?
3. What goes in portfolio folder 4?
4. Why was meal planning chosen as the main feature?
5. How do you turn "number of prompts" into a stronger metric?

### Answers

1. Ship, hold or change.
2. RICE needs reach data, which doesn't exist before launch.
3. GitHub project links and automation workflows.
4. It is a problem felt three times a day, which supports retention.
5. Use a rate, such as prompts per session or growth in prompts per user.

## Homework from this class

Sameer's to do. These are not done for you.

- Start the capstone and bring questions to the one-hour session on 28 December.
- Speak to at least five real grocery shoppers, spread over several days.
- Sort portfolio material into the five folders before the 4 January revision class.
- Practise design and product improvement questions.
