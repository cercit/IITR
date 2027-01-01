<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/class-28-ai-driven-ux/ . Share with this credit and link; terms in LICENSE.txt -->

# Class 28: Designing AI products that people trust

16 October 2026 · Arun Nandewal · Portal title: "AI-Driven UX Design & Ethical AI Interfaces"

## The class in one minute

- AI answers can vary and can be wrong. The design has to help people cope with that.
- Eight principles cover most of it. Learn them for interviews.
- Keep the user in control: show the change, ask first, allow undo.
- When something fails, say what's saved, when it's back and what to do now.
- Many people leave an AI app after one bad try, and don't return.

## Core ideas

### What's different from normal software?

![Three differences](images/fig-1-three-differences.svg)
*A calculator doesn't need to earn trust again each time. An AI does.*

Your first try decides a lot. Most students had left Grok or Perplexity after one poor answer, and never looked again, even though the tools improved. That's how strong a habit is.

### Eight principles

![Eight principles](images/fig-2-eight.svg)
*Arun's list. In an interview, use six to eight of these with one example each.*

| Principle | A good example from today's tools |
|---|---|
| Transparency | Links to sources, as in Perplexity |
| Human in the loop | Claude gives choices and waits |
| Show progress | "Image 40% done" |
| Fail gently | A retry button |
| Manage waiting | "Come back in ten minutes. We'll tell you" |
| Permission | "Allow once" or "Always allow" |
| Memory | What you said last week, if you agreed |
| Trust by design | The tax website shows every figure before you confirm |

### Who's in control?

Arun asked: Copilot cleans your Excel sheet. Should it change your data, or make a copy?

![Silent and shown change](images/fig-3-control.svg)
*People watch the sheet, not the chat. So show the change in the sheet.*

### When it fails

![Three limit messages](images/fig-4-limit.svg)
*An exact time feels more honest than "try again later".*

Arun gave the same idea for salaries. Ask for a round ₹16 lakh and you'll be offered a round ₹14 lakh. Ask for an exact figure, and people assume you worked it out. Only do this if you really did.

### Intuitive or intrusive?

![Intuitive and intrusive](images/fig-5-intuitive.svg)
*The class tested Gamma live. The complaints: no back button, and too much text.*

The same rules apply away from the screen. In a car, safety comes before everything. A smart speaker should do more than wait for orders, but it must not nag. And think of people who can't see colours well, can't hear, or don't read English.

### Corrections

| Said in class | More exact |
|---|---|
| AI tells you what you want to hear, and that builds trust | It's a known fault, called **sycophancy**. It feels nice and does harm. Good design allows the AI to disagree |
| No AI tool ever changes your original data | Many can, if you let them. That's why the change must be shown and easy to undo |
| "Affordability" is when a product works on every device | The design word is **affordance**: a thing shows you how to use it, like a button that looks pressable |
| Your laptop heats up because its memory holds the AI | ChatGPT and Claude run on the company's servers. Heat comes from a heavy web page, or from a model you run on your own laptop |
| $1 spent on design returns $100 | Often repeated, but the source is weak. Don't quote it in an interview |

**Remember:** if the user can't check it, undo it or stop it, don't let the AI do it alone.

## Worked example

### NotebookLM and my resume

For homework I gave NotebookLM my resume and some pages from my website. It made a video, an audio and a mind map. Then I judged it with the eight principles.

| What happened | Principle broken | What I'd change |
|---|---|---|
| I asked it to leave out company names. The video did. The mind map didn't | Memory | "Use this rule for everything in this notebook?" |
| It showed a project I had already closed | Transparency | Show each source's date, with a refresh button |
| It called me a "product leader". My resume doesn't | Human in the loop | A list of claims to accept or reject before download |
| "Come back in a few minutes" | Waiting | Give a range, and the step it's on |

The voice was so smooth that I almost missed the mistakes. Smooth isn't the same as right.

**Applied to car loans** (my example). An AI writes a note on a loan file. Each line links to the paper it came from, with its date. The officer can cross out one line, and only that line is written again. The AI never approves. If it can't read a page, it says which page.

## Frameworks to reuse

### Check any AI product

| Principle | What I saw | Fix |
|---|---|---|
| Can I see where it came from? | ___ | ___ |
| Does it ask before it acts? | ___ | ___ |
| Do I know what it's doing now? | ___ | ___ |
| What happens when it fails? | ___ | ___ |
| Do I know how long to wait? | ___ | ___ |
| What may it read, send and remember? | ___ | ___ |
| Would I trust it with my mother's phone? | ___ | ___ |

## Self-test

1. Why do AI products need sources more than a calculator does?
2. Make this better: "Something went wrong."
3. An assistant deletes old mails by itself to help you. Which principle is broken?
4. What is sycophancy?
5. Is a login page before the first try intuitive or intrusive?

### Answers

1. Its answers can vary and can be wrong, so people need a way to check.
2. For example: "We couldn't read page 3. The rest is saved. Upload page 3 again?"
3. Human in the loop, and permission.
4. When an AI agrees with you or praises you, even if you're wrong.
5. Intrusive, unless there's a good reason, such as a bank.

## Homework from this class

- Audio and video resume with NotebookLM.
- A picture with Napkin AI.
- A deck on "AI PM in 2027" with Gamma.
- Eight principles on your favourite AI product.

All four are done. The LinkedIn post about NotebookLM is written and waits.
