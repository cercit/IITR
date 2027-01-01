<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/workshop-2026-10-04-sprint-planning/ . Share with this credit and link; terms in LICENSE.txt -->

# Workshop: From a PRD to a sprint

4 October 2026 · Sunday workshop · Title of the guide: "PRD to Sprint Backlog"

*There's no recording of this one. These notes come from the workshop's guide, its two Word files and its workbooks.*

## The class in one minute

- A PRD says what and why. A sprint plan says what we do on Monday.
- Split big stories until each one can be shown and tested.
- Give points for size. Points aren't hours.
- Limit the work in progress. Finishing beats starting.
- Let AI look for holes. You decide which holes are real.

## Core ideas

### Small stories

![Splitting](images/fig-1-split.svg)
*From the workshop's Copilot exercise.*

A good story is **INVEST**: Independent, Negotiable, Valuable, Estimable, Small, Testable. "As a…, I want…, so that…" is only the form. A story in the right form can still be far too big.

### When is it done?

| | For whom | Example |
|---|---|---|
| Acceptance criteria | This one story | **Given** the milk is out of stock, **when** the packer picks another, **then** I'm asked before I pay |
| Definition of Done | Every story | Tested on Android and iPhone, no serious bug, PM has seen it |

"Fast" and "good quality" aren't criteria. "Under 3 seconds for a file of 10,000 rows" is.

### How big?

![Sizes](images/fig-2-size.svg)
*A nine is never planned. It's split first.*

### The board

![Board](images/fig-3-board.svg)
*12 points is how much the team can do in one sprint. 3 and 2 are how many cards may be open at once.*

### AI as a strict engineer

Ask: "Find what's missing or unclear in this story. Quote the line for each finding." Then sort the answers.

| Finding | Real? |
|---|---|
| "The price may change between checkout and packing" | Yes. Add a rule |
| "What does 'same category' mean?" | Yes. Ask the business |
| "Consider security best practices" | No. It points to no line |

### Mistakes I found in the files

- One story has a total of 3 on one sheet and 1 on another.
- A story of twelve weeks sits in week 4 of a six-week plan.
- No names next to the work, so nobody owns it.

A neat sheet isn't a checked one.

## Worked example

### One price rule, checked with numbers

The rule in the guide: *if an item is out of stock, give another of the same kind, within 10% of the price. Never charge more than the first one.*

The first item costs ₹120.

- 10% of 120 is ₹12. So another item may cost **₹108 to ₹132**. *(If "within" means up and down. The guide doesn't say. Ask.)*
- The new one costs ₹130: allowed. The customer pays **₹120**.
- The new one costs ₹110: allowed. The customer pays **₹110**.
- The new one has nuts, and the first one hadn't: **no**. Give the money back.

Four lines, and you already have four tests.

**My own plan** was for *UPI Recover*. One story was too big. After I split it, I saw which work had to come first, and the plan went from **5 weeks to 9**. Better to learn that on paper. The review also found that a return payment would show the sender's UPI ID, which often holds a phone number. [See the plan](https://github.com/cercit/upi-wrong-payment-recovery/tree/main/sprint-planning).

**Applied to car loans** (my example). "Check the customer's papers" is too big. Split: **1.** upload a slip, **2.** read name and pay from it, **3.** show what can't be read, **4.** the officer corrects it. After story 3, it's already useful.

## Frameworks to reuse

### Story card

| Part | Fill this in |
|---|---|
| As a ___, I want ___, so that ___ | |
| Given ___, when ___, then ___ | |
| If it goes wrong: given ___, when ___, then ___ | |
| Effort ___ + risk ___ + impact ___ = ___ | Size ___ |
| Needs first | ___ |

### Before the sprint starts

No XL left · not more than 12 points · each card has a name · the risky one comes first · we know what we'll show at the end.

## Self-test

1. What's the difference between acceptance criteria and the Definition of Done?
2. Effort 3, risk 2, impact 3. Which size?
3. Three cards are at work, and you're free. What do you do?
4. "The page should load fast." Repair it.
5. The item costs ₹200. A replacement costs ₹225. Allowed?

### Answers

1. One is for this story, the other for all.
2. 8, so L.
3. Help finish one.
4. "It loads in under 2 seconds on 4G, for 95 of 100 visits."
5. No. 10% is ₹20, so ₹220 is the most.

## Homework from this class

- Eight stories, with criteria, sizes and a board.
- Let an AI check them, and fix what's real.

Done for UPI Recover: 8 stories, 48 criteria.
