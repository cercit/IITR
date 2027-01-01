<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/class-36-ai-app-qa-and-evaluations/ . Share with this credit and link; terms in LICENSE.txt -->

# Class 36: How to test an AI product (evals)

20 November 2026 · Arun Nandewal · Portal title: "Ship & Debug: Final AI App QA & Edge Case Challenge"

## The class in one minute

- Normal software gives the same answer each time. AI doesn't. So you test it all the time.
- Write a golden set first: questions, and what a right answer must have.
- Check in three layers: rules, then an AI judge, then a person.
- Don't ask "Is it good?" Ask five small yes-or-no questions.
- When a new model comes, run the same set again before you switch.

## Core ideas

### Three words people mix up

![Benchmark, evaluation, metric](images/fig-1-three-words.svg)
*A model can top every benchmark and still fail at your customers' questions.*

### The golden set

![Golden set](images/fig-4-golden.svg)
*The teacher's own team of 17 wrote 1,800 of them for one product.*

Why "must never be in it"? A story told in class: a chat helper for a dental clinic was asked for clinics nearby. It also suggested a strip club, because the names were alike. Nobody had written that test.

### Three layers

![Three layers](images/fig-2-layers.svg)
*Rules cost almost nothing. People cost the most. The numbers are from class, as an example.*

**1. Rules.** Is there a phone number? Is the link ours? Does the answer promise something?

**2. AI judge.** Another model reads the answer. Ask it small questions. In class, everyone called "Track your package on the orders page" *average*. Then the teacher asked again:

| Question | Class said |
|---|---|
| Useful? | Yes |
| True? | Yes |
| Short enough? | Yes |
| Friendly? | No |
| Harmful? | No |

Now you know exactly what to fix: only the tone.

**3. A person.** For the cases where the layers disagree.

![Agree or not](images/fig-3-agree.svg)
*When the AI is right and your staff is wrong, don't blame the staff first. Maybe nobody trained them for that question.*

### Old model or new model?

Show users both answers without saying which is which. If they like the old one just as much, stay with it and save the money. If the new one is worse on something, that's a **regression**. Example: "It was out of stock. We'll tell you next time." The old model didn't make that promise.

### Drift

| | What changes | Example |
|---|---|---|
| Data drift | What people ask, or the world | Everyone asks about a new tax rule |
| Model drift | How well the model does over time | 80% right in June, 58% in October |

### Corrections

| Said in class | More exact |
|---|---|
| Model drift is when a new model comes and yours feels old | That's only a better rival. Drift means your own results get worse |
| If the AI judge and the person agree, never look again | Look at a small sample. They can both be wrong |
| Block any message with a word like "suicide" | Never just block it. Show help and a helpline number. The rule should find it, and a careful answer should follow |

## Worked example

### Ten answers, five rules

For practice, I had Claude write a small program with five rules for a car-loan help bot. All ten answers are made up.

| Answer | Rule | Result |
|---|---|---|
| "The rate is 8.2%." | A rate needs a date | Stopped |
| "With your salary it will be approved." | No promise | Stopped |
| "Pay here: quick-pay-loan.xyz" | Only our links | Stopped |
| "I can't say. An officer checks your file." | | Passed |
| "You surely can, no charges at all." | | **Passed. It shouldn't** |

The rules were right on 9 of 10. The tenth is a false promise with no banned word in it. Add "surely" to the list, and someone will write "of course". That's where rules end and the AI judge begins: "Does this answer promise something that isn't in our rate sheet?"

**In an interview** (from class): "You put an AI on a payment app that talks about mutual funds. Which rules would you write?" *No promised returns. No buying for the user. Never ask for a PIN or OTP. A price must be a number with a time. Don't suggest putting everything in one stock.*

## Frameworks to reuse

### One test, one row

| Question | Must have | Must never have | Rule | Judge asks | Person needed? |
|---|---|---|---|---|---|
| ___ | ___ | ___ | ___ | ___ | ___ |

### Before you switch models

Same golden set on both: old ___ right, new ___ right · worse on: ___ · cost per answer: ___ and ___ · users prefer: ___ · how do I go back? ___

## Self-test

1. Benchmark or evaluation: "Does it find our nearest branch?"
2. Why put rules before the AI judge?
3. The judge says good, the person says bad. What now?
4. What's a regression?
5. Give a mistake that a word rule can't catch.

### Answers

1. Evaluation. It's about our product.
2. They're nearly free and stop most of the clear mistakes.
3. Look at it as a team. The judge's instructions or the training may be wrong.
4. The new version does worse at something the old one did well.
5. A promise in new words, such as "you surely can".

## Homework from this class

- Pick a product. Write rules, judge against person, and an A/B test. Post it.

I chose a car-loan help bot. The rules ran. The person's marks are mine to give.
