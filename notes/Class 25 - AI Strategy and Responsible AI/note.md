<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/class-25-ai-strategy-and-responsible-ai/ . Share with this credit and link; terms in LICENSE.txt -->

# Class 25: Choosing the right AI model

5 October 2026 · Arun Nandewal · Portal title: "AI Strategy, Research Acceleration & Responsible AI"

## The class in one minute

- Don't start with the newest model. Start with the job.
- Go from 500 models to one in four steps: job, limits, tests for your field, your own data.
- You pay for what you send, what it thinks and what it answers. Thinking is often the largest part.
- More users mean a larger bill. AI doesn't get cheaper with scale the way T-shirts do.
- Keep watching. The model, the data and the users all change.

**About the title.** Responsible AI and attacks on prompts were planned, but the class ran out of time. Class 24 has a part on hidden orders, and my homework tests five attacks.

## Core ideas

### Where does AI sit in the product?

![Three kinds of AI product](images/fig-1-three-kinds.svg)
*The question is the same for all three: is the value to the user worth what the model costs?*

Arun described two kinds of CEO. One says "use the latest model" and doesn't think. The other says "don't worry about models, tell me the problem". Be the second kind.

### From 500 models to one

![Four steps](images/fig-2-funnel.svg)
*Two useful sites: [artificialanalysis.ai](https://artificialanalysis.ai) and [llm-stats.com](https://llm-stats.com).*

**Step 1** is about the job. In Excel's Copilot, "write a formula", "find help" and "draw a chart" are different jobs. They can use different models. You never see which.

**Step 2** sets limits. High accuracy for everything sounds safe, but it makes everything costly. In class, students first wanted "high" on all five jobs.

**Step 3** uses **benchmarks**: tests with known answers. A score of 45 or 56 means little by itself. It only says who is ahead.

**Step 4** is where you decide.

1. Take past cases, and remove the broken ones.
2. Run a cheap model and a strong one on the same cases.
3. Count right, wrong and missed. Ask users too.
4. Choose the cheapest one that passes your limit.

### How long will people wait?

![Two waiting times](images/fig-3-latency.svg)
*A chat needs a quick first word. A night job can take its time.*

### What it costs

![Cost of one feature](images/fig-4-cost.svg)
*My numbers, to show the method.*

![T-shirts and AI requests](images/fig-5-scale.svg)
*So a popular free AI feature can hurt the company.*

Three ways to bring it down:

- Send easy requests to a small model, or to a plain rule.
- Shorten what you send. If every request starts with the same long instructions, many providers charge less for that repeated part. This is called **caching**.
- Ask for less thinking and shorter answers when the job is simple.

### When things change

| Word | What changed | How you notice | What to do |
|---|---|---|---|
| Data drift | The questions or facts are new | One type of question keeps failing | Give it fresh documents |
| Model drift | Results get worse with time | Ratings and sales fall | Run your tests again. Change the prompt or the model |

Example from class: a flight chatbot learned from 2024 data. A card company changed its rules later, so the bot gives old answers. Often you don't need a new model. Let it look up the current rules.

### Corrections

| Said in class | More exact |
|---|---|
| Choose the model with the happiest users, even if it's less accurate | For chat, perhaps. For refunds or loans, a wrong answer costs money, and the user may not even know it was wrong. Set a minimum for accuracy first |
| Testing on saved cases is A/B testing | It's an offline test. A/B testing shows two versions to real users at the same time |
| Cached answers sit on the user's phone | Usually the provider keeps the repeated **start of your prompt**, so it needn't read it again |
| Costs rise because training grows with users | If you use someone's API, you don't pay for training. You pay for each request |

The live costing sheet mixed "cost for one task" with "price for a million tokens", so I rebuilt the example with clean numbers.

**Remember:** prices are for a **million tokens**. Always check which unit a chart uses.

## Worked example

### Amazon: fewer false refunds

You have 20 lakh refund requests a day. Five jobs, not one:

| Job | Kind | Accuracy | Can wait | Use |
|---|---|---|---|---|
| Is this product allowed a refund? | Rule | Exact | 2 seconds | Plain code. No AI |
| Which buyers return too often? | Pattern in data | Medium, a person checks | A minute | Machine learning |
| What does the refund policy say? | Find in documents | High | 30 seconds | Search first, then a small LLM |
| Write a mail when a refund is late | Write | Medium | 5 seconds | Small LLM |
| Which products get "broke in a week" reviews? | Sort | Medium | Overnight | Small model, in batches |

And not every request needs all five. The late-refund mail is needed for about 5%, so that's 1 lakh a day, not 20.

The PM's real work was in the first column. After that, only two of the five jobs need an LLM that writes.

**Applied to car loans** (my example, from my homework). An LLM writes a short note on why a file passed or failed. At 250 files a day, even the costliest of three models came to about 34 paise a file. So price doesn't decide it. What decides: it must never invent a fact, and customer data must be safe.

## Frameworks to reuse

### Model choice on one page

| Question | Your answer |
|---|---|
| The job, in one line | ___ |
| Could a rule do it? | ___ |
| Lowest accuracy we accept, and the cost of a mistake | ___ |
| Longest wait | ___ |
| Requests a day × tokens × price | $___ |
| Tested on ___ real cases. Result | ___ |
| When do we test again? | ___ |

## Self-test

1. Name the three things you pay for.
2. 10,000 requests, 1,000 output tokens each, $5 a million. What's the daily output cost?
3. Why isn't the newest model always the right one?
4. Which matters more in a chat: time to first token or total time?
5. A bot gives last year's fees. Which kind of drift, and what's the fix?

### Answers

1. Input, thinking and output tokens.
2. One crore tokens is 10 million. 10 × $5 = $50.
3. It may cost more and be slower, while the older one already does the job.
4. Time to first token.
5. Data drift. Let it read the current fee list.

## Homework from this class

- Compare models on the two sites and finish the cost example.
- Set up GitHub, VS Code, Copilot, Node and Git for the coming class.

I compared three models for cercit, worked out the daily cost, and wrote five attack tests.
