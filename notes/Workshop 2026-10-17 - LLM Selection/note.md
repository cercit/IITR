<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/workshop-2026-10-17-llm-selection/ . Share with this credit and link; terms in LICENSE.txt -->

# Workshop: Which AI model for the job?

17 October 2026 · Sunday workshop · Title of the guide: "LLM Selection, Fine Tuning, Benchmarks"

*There's no recording of this one. These notes come from the workshop's guide, slides and workbook. ZestCart and SheetMitra are made-up companies, and all prices are practice numbers, not today's.*

## The class in one minute

- There's no best model. There's the right one for this job.
- Try better instructions and examples before you think about training.
- Most of what you pay for isn't the user's question. It's everything you send with it.
- A mistake usually costs far more than the AI does.
- First throw out the models that fail a must. Then compare the cost.

## Core ideas

### The ladder

![Ladder](images/fig-1-ladder.svg)
*ZestCart: a grocery app with 5 lakh support messages a month.*

Facts that change belong in step 4, look-up (RAG). Training is for one narrow job, many times a day, with hundreds of clean examples.

### What you really send

A user asks a question of 27 tokens. The system adds instructions and parts of a sheet, and sends **3,027**. So 99 of 100 tokens aren't the user's. Want a smaller bill? Shorten what you add.

**Cost of one call** = input ÷ 10 lakh × input price + output ÷ 10 lakh × output price

**How long does it take?** The model waits 2 seconds, then writes 800 tokens at 100 a second. That's 2 + 8 = **10 seconds**. But the user sees the first word after 2. For a chat, the first word matters. For a night job, only the end does.

### Cheap can be expensive

![Mistakes](images/fig-2-mistakes.svg)
*SheetMitra: sorting expenses, 2 lakh rows a day.*

### Your own exam

A model that's best in public tests can still be wrong at your job. Take 50 to 200 real cases. And look at three things apart: is the **form** right, is the **answer** right, is it **helpful**?

In one test, a model read 13 of 15 fields right (87%), but only 3 of 5 *whole* bills (60%). The user needs the whole bill.

**Send each job to the right model.** Easy rows go to the small model, 20 at a time. If it isn't sure, the middle one tries. Hard questions go to the best one. Each answer is checked before it's written anywhere.

## Worked example

### My choice for ZestCart

![Gates](images/fig-3-gates.svg)
*C is a little better and cheaper in total. But nobody could confirm that the data stays in India.*

| Decision | My answer |
|---|---|
| How to set it up | Rules, five examples and policy look-up. All-in ₹6.21 lakh a month |
| Train a model? | Not yet. ₹7.07 lakh, and 93% right |
| Where may data go? | A business contract, with card details hidden first. ₹57,027 a month |
| Model | **B**, with C as the backup |
| I'd change my mind if | C proves that data stays in India, or B falls under 90% in a week |

**Then I tested it for real** (with Claude's help, 23 December 2026): six messages, three prompts, two small Google models.

| Prompt | Marks, of 18 |
|---|---|
| "Label this message and write a reply" | **0** |
| With full rules | 18 |
| With rules and five examples | 18 |

Two surprises. The short prompt **made up refunds**: "I have gone ahead and processed a full refund." Nobody had. And my test was too easy: rules alone got full marks, so I still can't say if examples help.

**Applied to car loans** (my example). Reading a salary slip: one wrong digit in the pay spoils the whole file. So I'd count whole slips read right, not fields. And a slip where the total doesn't match the parts goes to a person.

## Frameworks to reuse

### Choose a model on one page

| Question | Fill this in |
|---|---|
| The job, and when it's "right" | ___ |
| At least ___ of 100 right | ___ |
| Where may the data go? | ___ |
| What does one mistake cost? | ___ |
| My choice, and the backup | ___ |
| I'll switch when | ___ |

**All-in cost** = AI cost + (share wrong × cost of one mistake)

## Self-test

1. Prices change every day. Train the model, or look them up?
2. 3 seconds of waiting, 600 tokens at 200 a second. How long?
3. AI costs ₹1, 95% right, a mistake costs ₹40. All-in?
4. 100% right on six test messages. What do you do next?

### Answers

1. Look them up.
2. 3 + 3 = 6 seconds.
3. 1 + 0.05 × 40 = ₹3.
4. Make harder ones: mixed Hindi and English, two problems in one, an angry customer.

## Homework from this class

Choose a model for ZestCart, test three prompts, write ten rows. All done, with my class work.
