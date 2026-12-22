# Class 41: GTM Strategy for AI Products, and MCP
14 December 2026 · Arun Nandewal · Academic Session 41

## The class in one minute

- A GTM (go-to-market) or growth lead owns selling a product in one market; a product lead owns solving the user's problem everywhere.
- The two define "customer" differently: the product lead thinks of the person who uses the product, the GTM lead of the company that buys it.
- AI products are priced in about eight ways, from pay-per-use to pay-per-result, and each breaks in its own way.
- A price has to cover model, data, storage, training and inference costs, and also fund the next model.
- MCP (Model Context Protocol) gives AI models one standard way to use other apps, and a PM should measure it with five numbers.

## Core ideas

### Growth lead or product lead?

Arun opened with a question: when an AI company opens its first office in India, why does it hire a growth lead and not a product manager? The class answered with sales, partnerships, market knowledge and speed, and he agreed.

| | Growth / GTM lead | Product lead |
| --- | --- | --- |
| Faces | Outward: clients, partners, market | Inward: users, engineering, roadmap |
| Area | One geography | Global |
| Customer means | The buyer (a company or account) | The user (a persona) |
| Metrics | ARR, growth rate, revenue, account conversion | Engagement, adoption, retention |
| Levers | Pricing, partnerships, positioning | Product, prioritisation, technology |
| Time | Results in months | Room to solve a problem properly |

ARR is annual recurring revenue. Both roles share competitor and market analysis, the cost-to-revenue picture, and decisions on where people and money go.

His career advice: GTM pays faster but you grow or you are out. Product is closer to a marathon. People who are good at convincing clients and closing large accounts suit GTM.

**Remember:** product asks who will use it; GTM asks who will buy it.

### Eight ways to price an AI product

| Model | How it works | Examples from class | Weak point |
| --- | --- | --- | --- |
| Usage-based | Pay for tokens, calls or hours | LLM providers | Surprise bill at month end |
| Fixed tiers | Good, better, best | Gemini plans, Uber classes | No option between tiers |
| Graduated | Pay a little more as you use more | Azure, AWS, Lovable | Total cost creeps up |
| Seat-based | Pay per employee | Microsoft, Salesforce | Agents multiply usage per seat |
| Credit-based | Load money first, top up later | OpenAI API, ElevenLabs | Work stops when credits end |
| Outcome-based | Pay only when the job is done | AI support agents | Outcome must be fixed in a contract |
| Success fee | A share of the client's growth | Uber, Zomato, Swiggy commissions | Depends on the client doing well |
| Freemium | Free until a limit, then pay | n8n trial, ChatGPT | Many users never pay |

The best case was seat pricing for Copilot. A seat assumes one person typing prompts. Once people set up agents, each employee had many automations running, some doing nothing more useful than sending a morning poem. Cost rose, revenue per seat did not, and Microsoft moved towards usage-based pricing.

Credits work like a prepaid phone and usage like a postpaid bill. Credits suit video and audio creation, where a team has a fixed budget for a film.

```mermaid
flowchart TD
  A["What does the customer pay for?"] --> B["Access"]
  A --> C["Consumption"]
  A --> D["Results"]
  B --> B1["Tiers, seats, freemium"]
  C --> C1["Usage, graduated, credits"]
  D --> D1["Outcome, success fee"]
```

**Remember:** seat pricing fails when one seat can run twenty agents.

### What the price has to cover

Four things set the price of an AI product:
1. **Model complexity.** Frontier and custom models cost more than small, fast ones.
2. **Data processing.** Files have to be uploaded, parsed and made searchable.
3. **Storage.** Users create images and documents, forget them, and expect them to be there later.
4. **Training and inference.** Training is paid once per model. Inference is the compute burned on every prompt.

New AI features reach customers in two ways: embedded in the existing plan at no extra charge, or sold as an add-on. Where there is no competitor you can charge 20–50% more. When rivals cut prices to win share, everyone follows, which is called a race to the bottom. Discounts then come through volume and longer commitments.

**Remember:** break-even keeps you alive; the price also has to pay for the next model.

### MCP: one plug for every app

Before MCP, each tool needed its own login and integration. MCP is a shared standard, introduced by Anthropic, that lets an AI model use an app's functions directly. Arun compared it to USB-C. An API lets two programs talk; MCP wraps that in a form a language model can understand and call.

Two live demos ran in Claude Desktop. The Zomato connector could search and list restaurants, though it struggled with the location. The file-system connector could read a chosen project folder. His safety rule: give it only a folder you are comfortable exposing, and know what you have allowed.

```mermaid
flowchart LR
  U["You ask in chat"] --> L["LLM"]
  L --> M["MCP connector"]
  M --> Z["Zomato"]
  M --> F["Files"]
  M --> S["Slack, Gmail, Figma"]
```

A PM tracks five things: number of calls, success rate, response time, permission violations and user trust score.

**Remember:** an MCP that is called often but fails for one city is a product bug, so measure success as well as calls.

## Worked example

Arun's interview problem: a new model cost $5 million to build. Inference costs about 1 cent per prompt, a paying user sends 60 prompts a month, stays three months and will pay up to $20 a month. How do you price it?

Most of the class did a single break-even sum, and he had two objections. "Willing to pay up to $20" is a ceiling, so offer steps such as $5, $10, $15 and $20 to reach more people. And the goal is to fund the next model, which he put at $8 million, so the target is well above $5 million.

The sums below are worked out for these notes, since the class did not finish them. At $20 a month, one user brings in $60 over three months and costs $1.80 in inference, leaving $58.20. Recovering $5 million needs about 86,000 users. Recovering $13 million needs about 223,000. If the average user picks a $10 plan, the figures slightly more than double, so the cheaper tier only pays off if it brings in over twice as many people.

Applied to car loans: an AI credit appraisal tool sold to lenders could charge per seat, per file or per result. Per file is easiest to defend, because cost rises with files and the lender can compare it with today's cost per file. Paying per approved loan would be a mistake: it rewards the tool for saying yes.

## Frameworks to reuse

| Question before you price | Your answer |
| --- | --- |
| Who buys, and who uses? | |
| What does one unit of use cost us? | |
| What is the most a customer would pay? | |
| Which model fits: access, consumption or results? | |
| What happens if an agent uses it all day? | |
| What must this price fund next? | |

## Self-test

1. How do a GTM lead and a product lead describe the same customer?
2. Why did seat-based pricing struggle for Copilot?
3. How do credits differ from usage-based billing?
4. Why is a break-even price too low for a model company?
5. Name the five MCP metrics.

### Answers

1. GTM describes the buying account (size, growth, needs); product describes the person using it.
2. Employees ran many agents on one seat, so cost grew without extra revenue.
3. Credits are paid before use and cap the spend; usage is billed afterwards.
4. It leaves nothing to build the next model.
5. Calls, success rate, response time, permission violations, user trust score.

## Homework from this class

Sameer's to do. These are not done for you.

- Find two AI products for each pricing model and post the list on LinkedIn.
- Pick one AI product and practise its GTM: price, pitch, why it beats rivals, and a flyer the sales team could use.
- Set up one MCP connector in Claude Desktop with a safe folder.
- Take the free DeepLearning.AI course on MCP (audit mode).
