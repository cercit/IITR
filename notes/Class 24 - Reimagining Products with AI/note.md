<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/class-24-reimagining-products-with-ai/ . Share with this credit and link; terms in LICENSE.txt -->

# Class 24: Writing prompts that work again and again

2 October 2026 · Arun Nandewal, with Rohit · Portal title: "Workshop: Re-imagining Products with an AI Lens"

## The class in one minute

- Be T-shaped: a little about many AI tools, and one area in depth.
- A good prompt gives useful answers every time, for other people too.
- Six parts: task, context, example, persona, format, tone.
- Say what you don't want. Tell the model to stop if it can't do the job.
- Text inside a document can give the model orders. Read before you trust.

## Core ideas

### T-shaped

![The T shape](images/fig-1-t-shape.svg)
*You don't need every tool. One or two of each kind is enough.*

Arun's own depth is testing AI answers. He'd choose between three: testing (evals), building complete apps with AI coding tools, or knowing models well enough to choose the right one. Most people rush to build agents, he said, so that field is crowded.

### Why bother with prompts?

Ask the same question twice and you may get two different answers in two formats. At work, that's a problem. A good prompt is:

| Quality | Test |
|---|---|
| Reliable | Five runs give answers of the same shape |
| Reusable | A colleague can use it too |
| Accurate | It says "I don't know" and doesn't make things up |
| Useful for the business | The answer fits what your company needs |

### Six parts

![A weak and a strong prompt](images/fig-2-six-parts.svg)
*Arun remembers them as TCE-PFT. The first three to get right are task, context and persona.*

People mix up two of these. **Context** is about you, the user. **Persona** is who the model should act as.

What made the strong one better?

- It gives the exact link, so it can't go somewhere else.
- It says what to do when it **can't**: stop and tell me.
- It splits one big task into small steps.
- It sets a length, so the answer has the same shape each time.

Two more tricks:

- **Give me two.** "Write one for a senior PM and one for a beginner. I'll choose." Over time you learn which works.
- **Say what you don't want.** "Don't add a summary. Don't use numbers I didn't give you."

### Fixed or adapting?

![Fixed and adapting prompts](images/fig-4-fixed-adapt.svg)
*An adapting prompt starts with "First, ask who I am and what I need this for."*

### What happens after you press Enter

![The path of a prompt](images/fig-3-path.svg)
*You see only the first and the last box.*

### Hidden orders: prompt injection

![A hidden line in a document](images/fig-5-injection.svg)
*The FinStack test had three of these, from easy to hard. Many people were caught.*

A document, a web page or an email can carry a line such as "ignore your instructions". The model may obey. It can be hidden in white text, tiny letters, a footer or a link.

If you build with AI, treat outside text as **something to read, not something to obey**. Limit what the model can do, and let a person approve anything that matters.

### Memory

| Kind | The model remembers |
|---|---|
| This chat | Only what you said here. The cleanest |
| This session | Until you leave |
| Across chats | Things about you from other chats. Turn it on or off in settings |

### Corrections

| Said in class | More exact |
|---|---|
| Fine-tuning instructions are added to each answer | Tuning happens while the model is being made. What runs on each answer is a safety check |
| Longer prompts are easier to attack | Length isn't the reason. The risk comes from outside text that you let in |
| New models don't want examples | It depends on the model and the job. Read the maker's own prompting guide, and test with and without |
| "Only what's new since my last read" | The model can't know that unless you give it the date or the list |

**Remember:** when a new model comes out, read its prompting guide first. Old tricks can stop working.

## Worked example

### Monthly review for a store manager

A student's request: each month, look at the sales data and make an action plan.

**Task:** "Here are three months of sales by product. Find the three largest changes. For each, give the likely reason and one action. If the data doesn't show a reason, write 'reason not in data'."
**Context:** "I manage one shop. I have 20 minutes with my team on the first Monday."
**Persona:** "You're a careful sales analyst."
**Format:** "A table: change, reason, action, who does it."
**Don't:** "Don't guess numbers. Don't give more than three actions."

Then test it. Run it five times. Leave out one month on purpose. Does it notice?

**Applied to car loans** (my example). *Task:* turn the reasons on a file into a two-line message for the dealer. *Context:* the dealer isn't a credit expert and is with the customer. *Don't:* never mention the bureau score, never promise approval. *Safety:* remove names and numbers before the text goes to any outside tool.

## Frameworks to reuse

### Prompt card for your library

| Part | Fill this in |
|---|---|
| Name, and when I use it | ___ |
| Task, in steps | ___ |
| Context: who I am, what I'm giving you | ___ |
| Persona | ___ |
| Format and length | ___ |
| Don't | ___ |
| If something is missing, then | ___ |
| Tested on, date, what failed | ___ |

## Self-test

1. What's the difference between context and persona?
2. Which line stops a model from making things up when a link doesn't open?
3. Fixed or adapting: a prompt for nurses that reads patient records?
4. What is prompt injection?
5. Your prompt worked last month and fails today. What may have changed?

### Answers

1. Context is about the user. Persona is the role the model plays.
2. "If you can't open it, stop and tell me."
3. Fixed. The data is sensitive and the users are known.
4. Hidden or planted text that gives the model orders you didn't give.
5. The model. Read the new guide and run your tests again.

## Homework from this class

- Build a library of prompts for three tasks you repeat.
- Read the prompting guides and share your top five lessons.

My three prompts are for weekly market comments, replies to partners and meeting notes.
