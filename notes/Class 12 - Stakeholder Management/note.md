<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/class-12-stakeholder-management/ . Share with this credit and link; terms in LICENSE.txt -->

# Class 12: Finishing the PRD, and working with people

21 August 2026 · Arun Nandewal · Portal title: "Stakeholder Management: Communication, Alignment & Case Study"

## The class in one minute

- The second half of a PRD: journey, pain points, features, measures, data flow and risks.
- Pick one pain point as the top one. If everything is urgent, nothing is.
- Have one main number, and one that tells you when to stop.
- Spend your time on people with both power and interest. Inform the rest.
- You own the result, but other people do much of the work. Say clearly who does what.

## Core ideas

### Where we were

In Class 11 the class started a PRD: a redBus user misses a bus. Problem, goals and persona were done. Here is the rest.

### Part 4: the journey

![The missed bus journey](images/fig-1-missed-bus.svg)
*What they do at each step, and what hurts (in red).*

Every pain point turns into a question: "How might we show the next options at once, before they open another app?"

Arun also used the **pirate funnel (AARRR)**, which describes how someone becomes a loyal customer: awareness, acquisition, activation, retention, referral, revenue. On Blinkit, you see an advert, create an account, place a first order, order again, then tell a friend.

### Part 5: rank the pains

| Level | Meaning | The class chose |
|---|---|---|
| P0 | Must have. Without it we lose people | "I can't tell if I'll miss my bus" |
| P1 | Good to have | "I can't see other ways to travel" |
| P2 | Maybe | "Last-minute seats are few and costly" |
| P3 | Can live without it | Trouble after booking the other trip |

One student marked three things as P0. Arun said that in an interview it would show you can't decide.

Notice what won. The biggest pain wasn't finding another bus. It was not missing the first one.

**Remember:** if it's everyone's baby, it's no one's baby.

### Part 6: choose features

Give each idea two scores: how much it helps, and how easy it is to build.

![Ideas by impact and ease](images/fig-2-impact-ease.svg)
*Placed roughly as the class voted. GPS tracking and arrival time went ahead.*

If another PM wants a different idea, don't argue louder. Bring data, customer comments and a leader who supports it.

### Part 7: how you'll know it worked

![A metric tree](images/fig-3-metric-tree.svg)
*Built on the class example. Battery complaints are my addition.*

A **north star** is the one number that shows the business is healthy. His test: if all your family's savings were in this company, which number would you watch?

| Company | North star from class |
|---|---|
| Amazon | Revenue: orders × average order value |
| Meta | Engagement: daily users and time spent |
| IndiGo | Flights that arrive on time |
| Masai | Students who get the job they wanted |

Why not "number of students who joined"? That's an **output**. The job is the **outcome**.

Star ratings make weak main numbers. He's had "best teacher ever" with 3 out of 5. You can't act on that without asking.

**Remember:** a feature without a counter metric can do harm while its main number looks great.

### Part 8: data flow

This shows engineers what moves where. The most useful box is the one people forget: what happens when it fails.

![Data flow for bus arrival time](images/fig-4-data-flow.svg)
*Made in class with an AI diagram tool (DiagramGPT), redrawn here.*

### Part 9: risks

| Risk | What we'll do |
|---|---|
| Google Maps service is down | Use maps saved on the phone |
| People don't share their location | Explain in one line what they get in return |

### Short papers before the long one

A **concept note** or **one-pager** comes first: one or two pages on the problem, the market and why it's worth solving. Leaders say yes or no. About 1 in 10 becomes a full PRD at Microsoft, he said. The PRD can then run to 5 to 20 pages.

### People: power and interest

![Power and interest grid](images/fig-5-power-interest.svg)
*Power: can they stop or help it? Interest: do they care about it?*

Update your leaders once a week, even when all is well. And don't manage designers and testers day by day. Agree on dates, then ask them to tell you if something slips.

### Who does what: RACI

| Letter | Meaning | How many people |
|---|---|---|
| **R**esponsible | Does the work | One or more |
| **A**ccountable | Owns the result. Answers if it fails | Exactly one |
| **C**onsulted | Is asked before it's decided | A few |
| **I**nformed | Is told afterwards | Anyone affected |

| Task | PM | Engineering | Design | Marketing |
|---|---|---|---|---|
| Write the PRD | A, R | C | C | I |
| Write the code | C | A, R | I | I |
| Final screens | C | C | A, R | I |
| Launch | A | R | C | R |

**A correction.** For coding, the class said the engineering manager is responsible and the person writing the code is accountable. It's the other way round: the coder does the work (R), and the manager answers for it (A).

**Remember:** "I'm accountable, you're responsible" offends nobody and makes things clear.

## Worked example

### Why say no to good ideas

A student asked: if a non-goal would also help us, why not do it? Arun did the sum.

1. Four engineers at ₹50 lakh a year cost ₹2 crore.
2. Ask them for eight features and the team spends four months arguing.
3. That's a third of the year: about ₹66 lakh spent on talk.
4. With two clear features, that money goes into building.

**Applied to car loans** (my example). The feature is a promised payment date for the buyer. *North star:* share of loans paid on the promised date. *L1:* loans given a date, files complete the first time. *Counter:* loans that go bad early, because speed must not lower quality. *Power and interest:* the credit head and compliance come first, long before the design is ready.

## Frameworks to reuse

### Second page of a PRD

| Part | Fill this in |
|---|---|
| Journey | Step ___, feeling ___, pain ___ |
| Top pain (only one P0) | ___ |
| Features, scored 1 to 5 | ___: helps ___, easy ___ |
| North star, L1, counter | ___ / ___ / ___ |
| If the data fails | We show ___ |
| Risk and answer | ___ → ___ |

## Self-test

1. Why should there be only one P0?
2. What is a counter metric? Give one for Amazon.
3. Which box is most often missing in a data flow?
4. Compliance has high power and low interest. How do you work with them?
5. In RACI, who is accountable for a launch, and who is responsible?

### Answers

1. It forces a decision. Three "top" problems means nobody chose.
2. A number that warns you of harm, such as returns or cancelled orders.
3. What happens when something fails or the data is old.
4. Keep them satisfied: bring them in early and get their yes before you build.
5. The PM is accountable. Engineering and marketing are responsible.

## Homework from this class

- Finish at least two PRDs: one written by you, one with the shared prompt.
- Draw customer journeys and data flows for five or six products, for practice.

My two PRDs are UPI Recover and HDFC Xpress Assist. The journeys cover Spotify, Swiggy and cercit.
