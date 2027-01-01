<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/class-41-gtm-strategy-for-ai-products/ . Share with this credit and link; terms in LICENSE.txt -->

# Class 41: How to sell and price an AI product, and MCP

14 December 2026 · Arun Nandewal · Portal title: "GTM Strategy for AI Products"

## The class in one minute

- When a company opens in a new country, it often sends a growth person first, not a product person.
- There are eight common ways to charge. AI costs money at every use, so the wrong one hurts.
- A price must pay for today's use, this model's training, and the next model.
- In an interview, offer three plans. Don't just find the price where you lose nothing.
- MCP lets an AI use your apps. Give it only what you'd give a new helper.

## Core ideas

### Two kinds of leaders

![Two leads](images/fig-1-two-leads.svg)
*A growth lead asks "How big is the company, how fast does it grow, who signs?"*

### Eight ways to charge

![Eight ways](images/fig-2-eight.svg)
*Prices change often. Checked 23 December 2026 where a number is shown.*

**Why seats stopped working for AI.** One employee started 20 agents, and each kept running. The seat price stayed the same, the cost didn't. GitHub Copilot shows the move: since June 2026, each seat brings a fixed number of credits, and use above that is charged ([GitHub](https://docs.github.com/en/enterprise-cloud@latest/copilot/get-started/plans)).

**Pay for the result** sounds best. But write down what "result" means before you sign. "Solved" according to whom?

### What makes an AI price

The model (a small one or the best) · reading and storing people's files · training it once · running it each time someone asks (**inference**).

### Go high or go low?

If nobody else has it, start high. If five others do, the price falls. When two big ones are left, the discounts stop.

### MCP

![MCP](images/fig-4-mcp.svg)
*Made by Anthropic. In class, Claude searched a food app, then read the files on a laptop.*

For a product team, watch: how often it's called, how often it works, seconds, refused permissions, and how people rate it.

### Corrections

| Said in class | More exact |
|---|---|
| 50,000 users × 60 prompts = 0.3 million | It's 3 million prompts a month |
| Swiggy has no MCP, so go and build one | It has had one since January 2026 ([Swiggy](https://www.swiggy.com/corporate/press-release/swiggy-now-lets-you-order-food-dineout-and-shop-on-instamart-directly-inside-chatgpt-and-claude/)). And don't publish one in a company's name |
| MCP works only on the desktop, and is safe because the key stays there | Many now work over the web too. And the *data* it fetches does go to the model. A bad line in a file can also try to give orders to the AI |
| Always click "always allow" | Fine for reading a test folder. For paying, sending or deleting, allow each time |

## Worked example

### Price the new model

From class: training cost $5 million. Each prompt costs $0.01. A paying user stays three months, sends two prompts a day and pays up to $20 a month.

![The math](images/fig-3-math.svg)
*Running costs are small here. Training is the mountain.*

**My answer in an interview:** three plans.

| Plan | Price | For whom |
|---|---|---|
| Free | $0, five prompts a day on the older model | To form the habit |
| Plus | $10, 300 prompts a month | Most people |
| Pro | $20, 2,000 prompts a month | Heavy users |

Then the check: a Pro user who uses all 2,000 prompts costs 2,000 × $0.01 = **$20**. We'd earn nothing. So the limit must come down, or the price go up. That's the check most people forget: **what does my worst user cost?**

**Applied to car loans** (my example). For cercit, my loan-file tool: ₹250 for each file, and not per seat. Lenders have few officers but many files. In a slow month they pay less.

## Frameworks to reuse

### Sell one AI product: five answers

| Question | Fill this in |
|---|---|
| Who signs, and who uses it? | ___ |
| Price, and way of charging | ___ |
| Two sentences you'd say in a lift | ___ |
| Why us, and not ___? | ___ |
| What does the worst user cost? | ___ |

## Self-test

1. Who thinks more about "who signs": product or growth lead?
2. A video tool sells credits. Why does the buyer like it?
3. Income in one month is $1 million. What's the yearly rate (ARR)?
4. Why did agents break seat prices?
5. An MCP can read and delete files. What do you allow?

### Answers

1. Growth.
2. The buyer knows the most it can cost.
3. $12 million, if every month stays like this one.
4. One person can run many, day and night.
5. Reading, in one folder. Deleting, only with a yes each time.

## Homework from this class

- Find two AI products for each way of charging.
- Price and pitch one AI product, with a flyer.
- Set up one MCP. Take the free course.

The list, the pitch and the flyer for cercit are ready.
