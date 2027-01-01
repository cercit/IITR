<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/class-17-pricing-and-business-models/ . Share with this credit and link; terms in LICENSE.txt -->

# Class 17: Pricing

7 September 2026 · Arun Nandewal · Portal title: "Pricing, Packaging & Business Model Analysis"

## The class in one minute

- Say what a product does, and also how well it must do it. PQRSTU helps you remember.
- Know what one order earns and costs before you talk about price.
- There are five common ways to price. Most companies mix two or three.
- Plans like Free, Pro and Premium let people choose. Each step up needs a real reason.
- Companies buy slowly, with many people deciding. People buy fast, on their own.

## Core ideas

### First, a gap in most PRDs

A **functional** requirement says what the product does: "I can send a message." A **non-functional** one says how well: "It arrives in one second, and nobody else can read it."

Arun made his own checklist for the second kind: **PQRSTU**.

![PQRSTU](images/fig-1-pqrstu.svg)
*The class filled this in for "buy an item on Amazon".*

"Fast", "smooth" and "easy" don't count. An engineer will read them differently from you. Where do the numbers come from?

- **An old product:** your busiest day so far, plus some extra. If 25 crore people watched the last World Cup final, plan for 30 to 35 crore.
- **A new product:** the size of your market (SAM), or what competitors handle.
- **Any product:** test the number on a prototype or in beta.

**Remember:** in an interview, giving both kinds sets you apart from most candidates.

### What one order earns

![Where ₹100 goes](images/fig-2-one-order.svg)
*Class numbers, not Zomato's real ones.*

| Word | Meaning |
|---|---|
| Order value | Everything the customer pays: ₹100 |
| Revenue | The part the app keeps: ₹30 |
| Contribution | What's left after the costs of that order: ₹15 |
| CAC (customer acquisition cost) | What you spend to win one new customer |
| LTV (lifetime value) | What one customer leaves you over all the years they stay |

### Five ways to price

![Five pricing models](images/fig-3-models.svg)
*Arun counted four. I've added subscription, which he covered later in the class.*

Most companies mix them. ChatGPT is free to start, then a subscription, then pay-per-use for developers. That's a **hybrid**.

Two stories from class:

- **boAt.** People were paying ₹20,000 to ₹35,000 for Sony, Bose and Apple headphones. boAt went for people who wanted good sound but had about ₹5,000.
- **Jio.** Free for months. By then people had a habit, and Jio knew how much data they used. Then it sold plans by GB per day.

Some apps look free for ever. There the advertiser pays, not you.

### Plans and tiers

![Three plans](images/fig-4-tiers.svg)
*The question isn't "what's in Pro?" It's "what makes someone move to Pro?"*

People like to feel in control, and a choice of three does that. Prices such as ₹299 also feel lower than ₹300. But don't hide things. Unclear prices and hard-to-cancel plans are called **dark patterns**, and India has had rules against them since 2023.

A company that buys 40 licences isn't 40 users. Like a gym membership in January, many are never used. Watch real use, because unused licences get cancelled.

### Selling to people and to companies

![B2C and B2B](images/fig-5-b2c-b2b.svg)
*Once a company starts using a product, it's hard to leave. That's why selling to it takes so long.*

### Who sets the price?

The PM suggests it, with the business team. Finance usually has the last word, because it answers for profit and loss.

### Five mistakes

1. Copying a competitor's price. Their costs and customers aren't yours.
2. Using only your cost. People may gladly pay more.
3. Offering too many plans. People can't choose, so they leave.
4. Giving everything away free, or so little that nobody sees the benefit.
5. Setting a price once and never testing it.

## Worked example

### Is one customer worth it?

A customer orders 10 times a month. Each order leaves ₹15.

1. Orders per year: 10 × 12 = 120.
2. Left over per year: 120 × ₹15 = **₹1,800**.
3. If they stay four years: 4 × 1,800 = **₹7,200**. This is the lifetime value.
4. Say it costs ₹1,500 in adverts to win them. They pay it back in ten months. Good.
5. But if you need a ₹20 advert for **every order**, you lose ₹5 each time. They'll never pay it back.

**Three corrections.** In class the one-year figure, ₹1,800, was called the lifetime value. Lifetime means all the years. Average revenue per user was worked out from the full ₹100, but the app's own revenue is ₹30, so it's 120 × 30 = ₹3,600 a year. And CAC is normally counted once per new customer, not on every order.

**Applied to car loans** (my example). A loan is priced as cost plus: the cost of borrowing the money, the expected loss from people who don't pay, the running cost, and a margin. The loan amount is like the ₹100 order value. It isn't the lender's income. A lender who quotes only "loans given" can be growing and losing money at the same time.

## Frameworks to reuse

### Choosing a price

| Question | Your answer |
|---|---|
| What does one more customer cost us? | ₹___ |
| What is it worth to them? | ₹___ |
| What do they pay today to solve it? | ₹___ |
| What do we charge for: per person, per use, per month? | ___ |
| What makes a free user pay? | ___ |
| Money left per year ÷ cost to win them | ___ |

## Self-test

1. Make this better: "The app should be fast."
2. An order of ₹500, 20% commission, ₹60 in costs. What's the revenue and what's left?
3. When is freemium a bad idea?
4. Which model fits: (a) a photo-editing app, (b) cloud storage for developers, (c) software for a 5,000-person bank, (d) packed rice?
5. A customer leaves ₹2,400 a year and stays three years. What's the lifetime value?

### Answers

1. For example: "Search results appear within 3 seconds on a 4G phone."
2. Revenue ₹100. Left over ₹40.
3. When each free user costs you real money, or the free plan already does all they need.
4. (a) Freemium with a subscription. (b) Usage. (c) A company plan with a contract. (d) Cost plus.
5. ₹7,200.

## Homework from this class

- Look at products that use each pricing model, and say how you'd price them.
- From the slides: design Free, Pro and Premium plans for an AI career coach.

I did both: six products, and a coach at ₹0, ₹199 and ₹599.

What I noticed: the price follows the cost. When one more user costs almost nothing, as in music, a free plan works. When every unit costs real money, as in loans or AI, the price has to follow use or cost.
