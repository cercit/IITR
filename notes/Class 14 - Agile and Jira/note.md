<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/class-14-agile-and-jira/ . Share with this credit and link; terms in LICENSE.txt -->

# Class 14: Agile and Jira

27 August 2026 · Saravana Jaikumar · Portal title: "Agile in Practice: Jira Ceremonies & Execution"

## The class in one minute

- Agile means showing the customer small working parts early, not everything at the end.
- Build the riskiest part first. If it fails, you want to know in week two.
- Five regular meetings keep a team together. Each answers one question.
- Plan with what you really finished last time, not with what you hope for.
- Jira is where the work lives. If a decision isn't written there, it didn't happen.

## Core ideas

### Waterfall and agile

The example is a tool that marks handwritten exam papers.

![Waterfall and agile](images/fig-1-waterfall-agile.svg)
*In agile, a mistake costs you one part. In waterfall, it can cost you the whole product.*

Agile has a price too. The customer keeps asking for changes, so you must agree on what's included before you start. Waterfall can still suit work where nothing may change, such as a fixed legal form.

**A note on words.** In class each part was called a "microservice". That's a way to build software. You can work in small parts without it.

### Which part first?

The class guessed the easy one. The answer was the one most likely to break the product.

![Build the risky parts first](images/fig-2-risky-first.svg)
*Red: test these first.*

Sometimes you don't know if a thing can be done at all. Then plan a **spike**: a short, fixed time to find out. It ends with a decision, not a feature. For example: "In two days, find out if a free model can read this handwriting."

### Five meetings, five questions

Agile teams call these **ceremonies**. The word just means a regular meeting with one job.

| Meeting | The question | Who | How long |
|---|---|---|---|
| Backlog grooming | Is this clear enough to start? | PM and a few of the team | Mid-sprint |
| Sprint planning | What can we really finish? | Everyone doing the work | 1–2 hours |
| Daily stand-up | Is anyone stuck? | The team | 15 minutes |
| Sprint review | Did we build the right thing? | Team and stakeholders | 1 hour |
| Retrospective | How do we work better? | The team only | 45 minutes |

![A two-week sprint](images/fig-4-two-weeks.svg)
*Two weeks is ten working days.*

With five people in one room you can skip some of these, because everyone hears everything. With 20 people in three countries, you can't.

**Good to know:** grooming is also called refinement. The official Scrum Guide treats it as ongoing work, not as a separate meeting.

### 1. Grooming

![A ticket before and after grooming](images/fig-3-grooming.svg)
*Tiffin Track, the class example: students order lunch the night before.*

Grooming isn't about typing. It's about finding the question nobody asked.

"The system marks correctly" isn't a check. This is: "On 30 sample papers, the tool and the teacher agree within one mark. No question is wrong by more than four."

### 2. Planning, with points and velocity

A **story point** measures how big a job is compared with other jobs. Choose one small job everyone understands and call it 1. Something three times as big is a 3. Teams mostly use 1, 2, 3, 5, 8.

Why not hours? A senior may need one hour and a new person six. The job is the same size.

**Velocity** is how many points the team finished in a sprint.

![Velocity over four sprints](images/fig-5-velocity.svg)
*Promise 50, finish 36, and the rest follows you for months.*

Don't compare two teams' velocity. Each team has its own idea of what "1" means.

### 3. The stand-up

It isn't a report to the boss.

- **Wasted:** "I worked on three tickets. I'll do two more today."
- **Useful:** "TFN-43 is blocked. The payment company hasn't sent the test login since Tuesday. Who can call them today?"

A **blocker** is something outside the team that stops the work. It should come up within a day, with a name next to it.

### 4 and 5. Review and retrospective

The review shows only finished work, to the people who asked for it. Almost done doesn't count. The retrospective is private, so people can be honest. Leave with one change to try next time.

### Jira in plain words

![The five columns of the board](images/fig-6-board.svg)
*Two of these columns, "Ready for sprint" and "In review", are ones you add yourself.*

| Word | Meaning |
|---|---|
| Issue (now "work item") | Any piece of work: a feature, a bug, a small job |
| Epic | A big group of stories, such as Payments |
| Backlog | Everything we might do one day |
| Key | The short code on every ticket: TFN-1, TFN-2 |

To set it up: free account, Scrum template, team-managed, a name and a key. Turn on story points. Add the two columns. Create your epics. Kanban has no sprints, so it doesn't fit this exercise.

**Remember:** don't fill in Jira on Friday afternoon. Work from it every day.

## Worked example

### "Make search better"

One line, from a user. The class turned it into a ticket.

1. **What do they mean?** Someone types "bhindi", another "lady's finger". Both want the same thing.
2. **Story:** as a student, I want search to understand what I mean, so I find my lunch quickly.
3. **Checks:** the right item is in the first three results. Results come in under three seconds. It works in more than one language.
4. **Epic:** Ordering. **Points:** 5.
5. **One more question:** can we search in several languages today? If not, that's a separate story, and it comes first.

Jira's AI (Rovo) can tidy the wording. It can't know which question was missed.

**Applied to car loans** (my example). The request: "Make the documents page better." After grooming: "As a dealer, I want to see which papers are missing, so I call the customer once." *Checks:* it lists each missing paper by name, and updates within a minute of an upload. *Risky part first:* can we tell a salary slip from a bank statement by itself? Do a two-day spike.

## Frameworks to reuse

### Ready for sprint?

| Check | Yes or no |
|---|---|
| Can someone start tomorrow without asking anything? | ___ |
| Is each check a number or a clear yes/no? | ___ |
| Does it say what happens when it goes wrong? | ___ |
| Does it have an epic and points? | ___ |
| Are we waiting for anyone outside the team? | ___ |

## Self-test

1. Why build the handwriting reader before the reports page?
2. The team finished 26, 29, 32 and 36 points. Someone promises 50. What do you say?
3. Turn this into a useful stand-up line: "Still working on payments."
4. Why don't stakeholders join the retrospective?
5. How is a spike different from a story?

### Answers

1. If it can't read handwriting, there's no product. Find that out early.
2. About 38 is realistic. Ask what would come out to make room for more.
3. For example: "TFN-43 is blocked since Tuesday. I need the test login. Who can call the company today?"
4. So the team can speak openly about how it works.
5. A spike ends with a decision. A story ends with something that works.

## Homework from this class

- Open a free Jira account and set up Tiffin Track.
- Set up a second project of your own.

I skipped Tiffin Track. I use Jira on two real projects instead: cercit and UPI Recover.
