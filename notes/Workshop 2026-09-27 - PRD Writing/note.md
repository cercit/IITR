<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/workshop-2026-09-27-prd-writing/ . Share with this credit and link; terms in LICENSE.txt -->

# Workshop: Writing a PRD with AI

27 September 2026 · Sunday workshop · Portal title: "How Flipkart's PMs Write PRDs That Actually Ship" (from the plan)

*There's no recording of this one. These notes come from the workshop's plan and its sample PRD, so they show what was planned, not each word said.*

## The class in one minute

- "We need a wishlist" isn't a problem. Say who hurts, how much, and how you know.
- Ask the AI what's missing *before* you ask it to write.
- Each story needs three checks: normal, blocked, already done.
- A sorted list of ideas isn't a decision. You must still say why.
- A guess in a PRD is fine if it's marked. A hidden guess isn't.

## Core ideas

### From a wish to a problem

![Wish and problem](images/fig-1-wish-problem.svg)
*The numbers are from the workshop's practice case. They aren't Flipkart's real ones.*

Two kinds of numbers: an **early** one (do people use the wishlist?) and a **late** one (do fewer people leave?). If the first goes up and the second doesn't, the idea didn't solve the problem.

### Gaps first

![Gaps first](images/fig-2-gaps-first.svg)
*AI writes a smooth PRD from almost nothing. That's the danger.*

### Three checks for a story

![Three checks](images/fig-3-three-checks.svg)
*"As a shopper, I want to save an item, so that I can find it again."*

Also think of: no internet, the item is sold out, the user taps twice quickly.

### RICE

**Reach × Impact × Confidence ÷ Effort.** If two people give very different numbers for the same idea, they don't mean the same thing. Talk about the idea first, not about the numbers. And something you *must* do, like a rule from the regulator, may have a low score.

### What I'd fix in the sample PRD

The sample was a plan for a "Copilot that does things for you".

| In the sample | Problem |
|---|---|
| Ideas ranked as High, Medium, Low, and called RICE | There are no numbers. And number 2 looks better than number 1, with no reason given |
| Main goal: "use" in one place, "income" in another | Pick one |
| "Little rework", "simple task" | Nobody can test that. Say how much |
| A persona called Aditi, made by AI | A guess. Nobody was interviewed |
| "Show the AI's chain of thought" | Show a list of what it did, step by step. That can be checked |

## Worked example

### Is 23 to 15 a big change?

The goal says: from 23 to under 15 of 100 shoppers who leave.

- In points: 23 − 15 = **8 points**
- As a share: 8 ÷ 23 = **about 35% fewer** people leave

Both are right. Write which one you mean. "We'll cut it by 35%" sounds much bigger than "by 8 points".

**What I wrote in this workshop** was the PRD for *UPI Recover*: you sent money to the wrong person, and there's no clear way to ask for it back. The first decision I'd defend: the person who got the money must agree to give it back. So the product **can't promise a refund**, and the PRD says so. [Read it here](https://github.com/cercit/upi-wrong-payment-recovery/blob/main/docs/PRD.md).

**Applied to car loans** (my example). *Wish:* "We need a document app." *Problem:* "Salaried customers stop at the step where they upload papers." *Normal:* the slip is uploaded and read. *Blocked:* the login ends in the middle, and the file must not be lost. *Already done:* the slip is there, so show the date and ask "Replace it?"

## Frameworks to reuse

### Two prompts

**First:** "Here is a brief: ___. Don't write the PRD yet. List what I still need for the problem, the goal, how we measure it, and the scope. Separate what I told you from what's missing."

**Then:** "Now write only the parts we agreed on. Mark every guess with [GUESS]. Don't make up proof, numbers or goals. Put open questions in a list at the end."

### Check a PRD in five minutes

| Look at | Ask | Problem found |
|---|---|---|
| Problem | Who, what hurts, what proof? | ___ |
| Goal | From what, to what, by when? | ___ |
| Scope | What are we *not* doing? | ___ |
| Stories | Blocked? Already done? | ___ |
| Guesses | Is each one marked, and who will check it? | ___ |

## Self-test

1. What's missing in "We need dark mode"?
2. What's the first thing to ask the AI?
3. Name the three checks.
4. The wishlist is used a lot, but as many people leave as before. What did you learn?
5. 40 to 30 of 100: how many points, and what share?

### Answers

1. Who needs it, what hurts, and the proof.
2. What's missing. Not "write it".
3. Normal, blocked, already done.
4. The early number moved and the late one didn't. The wishlist didn't solve it.
5. 10 points, and 25% fewer.

## Homework from this class

None was set. My PRD from the workshop is UPI Recover.
