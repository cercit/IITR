<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/class-13-design-sprint/ . Share with this credit and link; terms in LICENSE.txt -->

# Class 13: From a PRD to a sprint plan

24 August 2026 · Arun Nandewal, with Rohit · Portal title: "Workshop: End-to-End Design Sprint"

## The class in one minute

- A PRD is still only an idea. A sprint plan says who does what, and by when.
- Break big work down in steps: epic, story, scenario, task. Then say how you'll check it.
- Every task needs a parent. "Get material" means nothing until you know what for.
- The people doing the work give the time estimate. You don't guess it for them.
- Plan again every two weeks, because something always slips.

**About the title.** A "design sprint" usually means a five-day workshop to test an idea. This class was about something else: planning delivery in two-week sprints.

## Core ideas

### Breaking big work into small work

Arun used his own wedding. Rohit used downloading songs on Spotify.

![Five levels of a plan](images/fig-1-ladder.svg)
*The same five levels work for a wedding and for an app.*

How do you know something is an epic? Ask three questions:

1. Will it take more than one sprint?
2. Does it need several teams?
3. Would people lose track of it without a plan?

Buying a kilo of sugar isn't an epic. "All Amazon payments are secure" is.

Companies use these words differently. Some say feature where others say story, or skip scenarios. The bottom level, tasks, is the same nearly everywhere.

**Remember:** if a task has no parent, ask "what is this for?" before anyone starts it.

### Say how you'll check it

**Acceptance criteria** are the checks you'll run before you say "done". Write them before the work starts. A common format:

![Given, when, then](images/fig-2-given-when-then.svg)
*Rohit's Spotify example. The user story itself is one line: "As a Premium user, I want to download songs, so I can listen without internet."*

Cover two kinds of need:

| Kind | Question | Example for downloads |
|---|---|---|
| Functional | What should it do? | Pause, continue, delete |
| Non-functional | How well should it do it? | Starts within 2 seconds, can't be copied, clear to use |

### If you stop too early

"Build a healthy-food subscription for people who go to the gym." What will each team do with that one line? They'll guess, and every team will guess something different.

So go down to the task level, even if you aren't technical. If you don't know the answer, write the result you need and ask engineering for the options.

### Who gives out the work

The PM gives tasks to the **head** of each team. The engineering manager picks the engineer. In small companies the PM may do it directly.

And the person doing the work says how long it takes. Arun asked a student to make a wedding guest list in two days. Fine. In three minutes? No. He can decide the task. He can't decide the time.

### The two-week sprint

![A sprint loop](images/fig-3-sprint-loop.svg)
*The length stays the same. What goes into it changes.*

| If this happens | Do this |
|---|---|
| One task isn't finished | Move it to the next sprint. Say why |
| A new request comes in | Take something else out. A senior person decides |
| A new law or bank rule | Do it. There's no choice |
| The same person is late every time | Check the estimates and the blockers first, then talk to them |

The last answer is mine. In class it was simply "they'll lose their job". It's better to find the cause first, because people who are afraid hide delays.

### What it costs

![Three costs](images/fig-4-cost.svg)
*Numbers from class. ₹2 lakh × 6 months = ₹12 lakh.*

**Scope creep** is when the work keeps growing after everyone agreed. "Wash my clothes" becomes wash, iron and put them in the cupboard. Nobody lied. Nobody wrote it down either.

Keep some spare time, but not too much. If engineers finish in February and you launch in December, they'll be unhappy. If you promise four months and finish in one, people stop trusting your estimates.

**Remember:** deliver on the date you gave, or just before it.

### Does the sprint plan go into the PRD?

Arun said yes. If you're away, people should still know what to do. In many companies the PRD keeps the epics and dates, and the tasks sit in a tool like Jira with a link. Either way, keep them in one place, not two.

## Worked example

### Put 14 cards in order

The class ended with a game: 14 jobs, and no fixed right answer.

![Fourteen cards in order](images/fig-5-order.svg)
*My order. Teams often do cards side by side.*

Three choices that need a reason:

- **Goals before the PRD.** Otherwise you write features first and look for a number later.
- **Test plan before building.** It's the same list as the acceptance criteria.
- **Support and sales before launch.** They get the first questions.

**Applied to car loans** (my example). *Epic:* customers upload their own documents. *Story:* as a buyer, I want to send my papers from my phone, so I don't visit the branch. *Scenario:* the photo is blurred. *Task:* build a check for blurred photos. *Acceptance:* given a blurred photo, when I upload it, then I'm asked to take it again before I leave the page.

## Frameworks to reuse

### One story, fully broken down

| Part | Fill this in |
|---|---|
| Epic | ___ |
| Story | As a ___, I want ___, so that ___ |
| Scenarios | Normal: ___ / Goes wrong: ___ / Unusual: ___ |
| Tasks, with a team | ___ (engineering), ___ (design), ___ (marketing) |
| Check | Given ___, when ___, then ___ |
| Risk or something we wait for | ___ |

## Self-test

1. Name the levels from biggest to smallest.
2. "Improve load time by five seconds." What's missing?
3. Who decides how long a task takes?
4. A new request comes in the middle of a sprint. What do you do?
5. What is scope creep? How do you prevent it?

### Answers

1. Epic, story, scenario, task. Acceptance criteria check the result.
2. The parent. Which load time, for which user, and why?
3. The person or team doing it.
4. Usually it waits. If it's urgent, take something out and get a senior person's yes.
5. Work that keeps growing after you agreed. Write down what's in and what's out.

## Homework from this class

- Break one product feature down from epic to acceptance criteria.
- Put the 14 cards in order.

I did the first one for UPI Recover: two epics, nine stories and 48 tasks in Jira.
