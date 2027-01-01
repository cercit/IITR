<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/class-39-experimentation-design-and-ab-testing/ . Share with this credit and link; terms in LICENSE.txt -->

# Class 39: A/B testing, and reading a real result

7 December 2026 · Arun Nandewal · Portal title: "Experimentation Design & A/B Testing Workshop"

## The class in one minute

- An A/B test shows two versions to similar people at the same time, and compares.
- Write your guess and your main number *before* you start.
- Most tests don't win. The teacher said about 85 of 100 of his fail. That's normal.
- A bigger number isn't enough. Ask: could this be luck? And did money per visitor go up?
- Trick users with false "only 1 left", and you win today and lose them later.

## Core ideas

### How it works

![A/B test](images/fig-1-ab.svg)
*The travel button story from class: clear words about a benefit got more clicks.*

The version you have today is the **control**. The new one is the **variant**. Change **one** thing. If you change the colour and the words together, you'll never know which one worked.

### What to do, and when

![Plan](images/fig-4-plan.svg)
*A Christmas week can make any red button look like a winner. Run full weeks, and longer if your sales have seasons.*

**Groups:** look at phone type, city, new or old users too. But choose them before you start. Look at 20 groups afterwards, and one will look special just by luck.

### Corrections

| Said in class | More exact |
|---|---|
| In the Quick Mart data, the old version has the higher average order | It's the new one: ₹440 against ₹432. I counted it again |
| You can't compare phones, because the two groups aren't the same size | You can. Compare the *share* who paid, not the count |
| Test at least 90 days | It depends on how many users you need. Work that out first. Full weeks are a must |
| Show the first 50 users A, and the next 50 B | Split by chance. The first 50 may be different people from the next 50 |
| It doesn't check the stock, it just says "6 left" | A false "only 6 left" is a dark pattern. India's 2023 guidelines on dark patterns name it "false urgency" ([text](https://en.vikaspedia.in/viewcontent/social-welfare/social-awareness/consumer-education/the-guidelines-for-prevention-and-regulation-of-dark-patterns-2023)) |
| Fewer clicks is always better | Some screens protect people: "You're paying ₹50,000. Sure?" Don't test those away |

## Worked example

### Did Quick Mart's new checkout work?

The class file: 1,000 visitors at checkout, 500 on each version. Claude checked my numbers with a small program.

![Result](images/fig-2-result.svg)
*More people pay, and they're faster.*

![How sure](images/fig-3-sure.svg)
*The first two are probably real. The order value may be luck.*

**What I'd tell the boss:** "Use the new checkout. Out of 100 visitors, about 7 more pay. That's roughly ₹37 more for each visitor. I'm not promising bigger baskets."

**What I'd check first:**

1. **185 of the 347 who didn't pay have no step noted.** The three known steps all got better (104 lost before, 58 now). But the unknown ones didn't: 88 before, 97 now. Where do they go?
2. **Cities weren't split evenly.** Delhi had 95 old and 61 new. When I balance the cities, the gain is still 7.3 points. Good. But find out why the split went wrong.
3. **Delhi, Pune and Ahmedabad show no gain.** Each has few people, so it may be luck. Watch them.

**Applied to car loans** (my example). *If we* show the list of papers before the enquiry form, *then* more files come complete the first time, *because* dealers know what to bring. *Main number:* complete files out of 100. *Must not get worse:* number of enquiries. Split by dealer, not by customer. One dealer can't work in two ways at once.

## Frameworks to reuse

### Test card

| Question | Fill this in |
|---|---|
| If we ___, then ___, because ___ | |
| Main number, today | ___ |
| Smallest gain worth having | ___ |
| Users needed in each group | ___ |
| How long (full weeks) | ___ |
| Must not get worse | ___ |
| Split by: user, dealer, city? | ___ |
| If yes, we ___. If no, we ___ | |

**How many users?** To see a jump from 62% to 69%, you need about 650 in each group. For smaller jumps, many more. Use a free online calculator.

## Self-test

1. What are control and variant?
2. The new page gets more clicks and the same sales. Did it win?
3. Why not stop on the first good day?
4. The likely range of the difference is −2 to +9. What do you say?
5. A sale banner says "Ends in 10 minutes" every time. What's wrong?

### Answers

1. The version of today, and the new one.
2. Only if clicks were the goal. Sales usually are.
3. Numbers jump around early. A good day can be luck.
4. We can't be sure yet. Zero is inside the range.
5. It's a lie. Users notice, and it can break the rules on dark patterns.

## Homework from this class

- Make a variant document: today's screen, your guess, the new screen.
- Do the Quick Mart analysis yourself, then compare it with an AI tool.

Both are with my class work.
