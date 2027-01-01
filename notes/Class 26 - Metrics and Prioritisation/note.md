<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/class-26-metrics-and-prioritisation/ . Share with this credit and link; terms in LICENSE.txt -->

# Class 26: Metrics, and deciding what to build first

9 October 2026 · Arun Nandewal, with Rohit · Portal title: "Workshop: AI-Powered Ideation & PRD Drafting"

## The class in one minute

- AARRR follows a user from first hearing about you to telling a friend.
- HEART checks how well a feature serves people. PMs use it the most.
- North star, L1, L2 and counter metrics show you understand the whole business.
- Aim at one number at a time.
- Before you rank features, ask which number you want to move.

**About the title.** The PRD part moved to a later class, because students had asked for metrics.

## Core ideas

### AARRR: the pirate framework

![AARRR for Zepto](images/fig-1-aarrr.svg)
*Said aloud it sounds like a pirate. In online shopping, 2 to 3 buyers out of 100 is already good.*

What counts as "active"? You decide, and it must matter to the business. Someone who opens Uber just to check prices may buy tomorrow. Someone who only spins a prize wheel on Amazon comes back often, but doesn't bring money yet. That person is **retained**, not revenue.

### HEART

Google made this one. Use it to design or improve a feature.

![HEART for Google Pay](images/fig-2-heart.svg)
*Who watches what is Arun's view.*

Happiness is often measured with **NPS** (net promoter score). Ask: "Would you tell a friend about us, from 0 to 10?"

| Answer | Name |
|---|---|
| 9–10 | Promoters |
| 7–8 | Passives. Don't count them |
| 0–6 | Detractors |

NPS = share of promoters − share of detractors.

### Stickiness

![Stickiness](images/fig-3-sticky.svg)
*Daily users divided by weekly users. Many companies use daily divided by monthly.*

Sticky doesn't always mean rich. People can use your app each day in a free trial and then leave for the next one. And a tax app is used once a year, which is fine.

### North star, L1, L2, counter

![Four levels for three companies](images/fig-4-north-star.svg)
*If your whole family's savings were in this company, which number would you check?*

- **L1** moves the north star by itself. More orders mean more revenue.
- **L2** needs one more step. A wish list helps only if the item later goes into the cart.
- A **counter metric** rises when you're doing harm.

**Remember:** if two numbers are your target, you have no target. Choose one, and watch the counter metric so you don't break anything.

Ask this in your next job interview too: "Which one number should I move in my first six months?" If the manager can't say, be careful.

### What to build first

![Three filters](images/fig-5-filters.svg)
*Short on time? Stop after MoSCoW.*

| Letter in RICE | Question | Who can answer |
|---|---|---|
| Reach | How many people will use it? | Data |
| Impact | How much does it help them? | Research |
| Confidence | How sure are we? | The PM, honestly |
| Effort | How long, with testing? | Engineers |

Arun's test for confidence: "If you're wrong, you lose your salary." Students went from 90% to 25% at once.

There's also **Kano**: basic things (the flight is on time), things where more is better (a comfortable seat) and nice surprises (a welcome drink). Arun wouldn't use it in an interview, because for digital products it's hard to say which is which.

### Corrections

| Said in class | More exact |
|---|---|
| People who score low on NPS are "retractors", from 1 to 6 | They're **detractors**, and the scale starts at 0 |
| The last letter of HEART can be revenue or referral | It's **task success** |
| Never have two metrics | One target, yes. But always keep a counter metric next to it |

## Worked example

### WhatsApp for children

Arun asked for five problems that children have on WhatsApp. The class gave **features**: a friendlier screen, QR codes, parental control. He stopped them. Nobody had asked what children struggle with, or what the goal was.

Say the goal is **active chats each week**. Here are five of the ideas with RICE. Reach and confidence come from the class. Impact (1 to 3) and effort in months are mine.

| Idea | Reach | Impact | Confidence | Effort | Score |
|---|---|---|---|---|---|
| Safety and parent controls | 80 | 3 | 80% | 3 | **64** |
| Child-friendly screen | 80 | 2 | 90% | 3 | **48** |
| Find contacts easily | 40 | 1 | 25% | 0.5 | **20** |
| Block and report spam | 20 | 2 | 40% | 1 | **16** |
| Attach a PDF | 20 | 1 | 30% | 1 | **6** |

First line: 80 × 3 × 0.8 ÷ 3 = 64.

If the goal were money, this list would look very different. And safety isn't only a score: for children, some of it is a legal duty, so it comes first in any case.

**Applied to car loans** (my example). *North star:* right decisions given on the same day. *L1:* files complete the first time. *L2:* a clear list of papers. *Counter:* loans that go unpaid early. *Prioritise:* a quick way to send unclear files to a manager scored higher than a customer tracking page, because the waiting there is certain and the work is small.

## Frameworks to reuse

### Answer any metrics question

| Step | Say this |
|---|---|
| 1. Goal | "What are we trying to improve?" |
| 2. User and action | "The useful action here is ___" |
| 3. North star | ___ |
| 4. Two that drive it | ___ and ___ |
| 5. Counter metric | ___, so we don't cause ___ |
| 6. Over what time | Per ___ |

## Self-test

1. A user opens the app daily but never buys. Are they active?
2. 60 promoters, 25 passives, 15 detractors. What's the NPS?
3. Is a wish list L1 or L2 for Amazon? Why?
4. Reach 50, impact 2, confidence 50%, effort 2. What's the score?
5. What's the first question before you rank features?

### Answers

1. It depends on how you define active. Choose an action that matters, then stick to it.
2. 60 − 15 = 45.
3. L2. It has to become a cart and then an order.
4. 50 × 2 × 0.5 ÷ 2 = 25.
5. Which number are we trying to move?

## Homework from this class

- Make AARRR, HEART and north star pictures for products you know.
- From the slides: find out why Tinder's downloads fell.

I did all of it for cercit, ranked six features, and wrote the Tinder plan.
