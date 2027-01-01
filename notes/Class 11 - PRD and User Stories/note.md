<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/class-11-prd-and-user-stories/ . Share with this credit and link; terms in LICENSE.txt -->

# Class 11: Writing a PRD, part one

17 August 2026 · Arun Nandewal · Portal title: "From Research to Requirements: PRD & User Stories"

## The class in one minute

- A PRD (product requirement document) gets everyone to agree on what to build before money is spent.
- It isn't only for engineers. Miss one team and that's where the product fails.
- Write the problem without hiding a solution inside it.
- Non-goals matter more than goals. They keep the work small.
- Add real numbers to your persona. That's what turns an average PRD into a great one.

## Core ideas

### Who reads it, and why

New PMs think a yes from engineering and design is enough.

![Who reads the PRD](images/fig-1-who-reads-it.svg)
*Each reader opens the same document with a different question.*

A **stakeholder** is anyone whose work the product depends on. Don't mix it up with a **shareholder**, who owns part of the company and won't read your PRD.

Arun told a story for each team that was left out:

| Team left out | What happened |
|---|---|
| Business | Myntra's try and buy: customers loved it, but delivery cost per order went from about ₹50 to ₹173. The PM lost the job |
| Engineering | Uber Pool: matching took long detours in traffic, and one-star ratings grew |
| Design | Myntra's "press and hold to see similar items": nobody was told, so hardly anyone found it |
| Marketing | Zomato Legends, food from other cities: good food, but in our class nobody had tried it |
| Testing | One type of American Express card failed at Myntra for three months. It cost about ₹4 to 4.5 crore, and it was his own feature |

Stories and figures are as told in class.

**Remember:** every team you skip will find the problem later, and it will cost more.

### Getting leaders to say yes

This is the hard part of the job. When Netflix came to India, users wanted to download shows. In Arun's telling, the CEO said no, with three good reasons: data was getting cheap, public Wi-Fi was coming, and people finished what they started.

The team went back and followed users through a whole day. The internet broke three or four times: walking to the cab, on the road, in a power cut. People didn't stop watching. The video stopped on them.

They won because they brought something leaders didn't have: what the day looks like for a real person. (I'd check the dates before using this story. Netflix added downloads around the world in late 2016.)

He also asked: would you fix something for 99% of cases or for 1%? Everyone said 99%. But if that 1% brings most of the revenue, or happens to everyone once a day, fix it.

**Remember:** leaders bring market numbers. You bring the user's day. A good PRD has both.

### Three documents

![BRD, PRD and FRD](images/fig-2-three-documents.svg)
*From the company's goal down to each detail.*

When should you write a PRD? Whenever you have an idea to pitch, a problem to solve or a product to improve. Once people sign it, the work goes into **Jira** as tasks. If you start in Jira, nobody has agreed to anything.

After sign-off, it shouldn't change. If it keeps changing, people hadn't decided what they wanted. New laws and security problems are the exception.

Approval used to take his team two and a half to three months. With AI doing first reviews and reminders, it takes about three weeks.

### Part 1: the problem

The class wrote one PRD together. A user has booked on redBus and misses the bus.

![A three-part problem statement](images/fig-3-problem-statement.svg)
*Fill in: "I can't ___. So I ___. So the business loses ___."*

**Remember:** if a feature shows up in your problem statement, take it out.

### Part 2: goals and non-goals

![Goals and non-goals](images/fig-4-goals-fence.svg)
*Inside: what we'll solve. Outside: what we've decided not to.*

A non-goal is something a sensible person might expect, and you're saying no for now. Two mistakes from the class:

- **Writing a solution as a goal.** "Show food under 150 calories" is a feature. "People can find food that suits their health" is a goal.
- **Using a non-goal as an excuse.** "We won't guarantee a visa" isn't a non-goal, just a fact.

**Remember:** a non-goal saves arguments three weeks later.

### Part 3: persona, with proof

Four parts: who they are, what they feel, how they use technology, and what drives them.

Technology habits are useful. If your user ignores email but opens phone notifications, you know where to reach them.

If AI writes your persona, ask it for sources and check them. Don't copy numbers you can't trace.

![Persona with and without proof](images/fig-5-persona-proof.svg)
*The first two proofs are from class. The last two are my examples.*

The class stopped here. The rest of the PRD came in the next session.

## Worked example

### Three more fences

| Product | Goal | Not now |
|---|---|---|
| Zomato, healthy food | People can find and order food that suits their health | Checking each ingredient. Zomato can't look inside a restaurant's kitchen |
| MakeMyTrip, visas | Tourist visas for trips up to 90 days | Work visas, and countries that need fingerprints |
| redBus, missed bus | Reach within 24 hours | Trips you planned to move |

Look at the reasons on the right. Each one is something the company can't control, or a different kind of customer.

**Applied to car loans** (my example). *Problem:* a buyer who has been approved can't tell when the money will reach the dealer. They call three people a day, and the dealer starts sending buyers to another lender. *Goal:* the buyer knows the payment date within one hour of approval. *Not now:* faster approval, used cars, loans for dealers.

## Frameworks to reuse

### First page of a PRD

| Part | Fill this in |
|---|---|
| Problem | ___ can't ___. So they ___. So we lose ___ |
| Goals (2 or 3) | ___ |
| Non-goals (3 or 4) | ___, because ___ |
| Persona | ___. Proof: ___ |
| Who must agree | ___ |

### Before you send it

1. Can someone outside the team explain the problem back to you?
2. Is there any solution hiding in the first page?
3. Does each claim about users have a number or a source?
4. Which of the nine readers haven't you spoken to?

## Self-test

1. What's the difference between a stakeholder and a shareholder?
2. How is a PRD different from an FRD?
3. "As a user, I can't get cashback when I miss my bus." What's wrong?
4. Why would you write down what you *won't* do?
5. When should you fix a problem that affects only 1% of cases?

### Answers

1. A stakeholder's work affects the product. A shareholder owns shares in the company.
2. The PRD says what the user needs and why. The FRD says how each part will work.
3. Cashback is a solution. The problem is that they can't reach their destination.
4. It keeps the work small, and nobody builds or expects the wrong thing.
5. When it brings most of the revenue, or when most users go through it at some point.

## Homework from this class

- Write a problem statement, goals, non-goals and a persona for a product you choose. Do it yourself before using an AI prompt.

Mine is the UPI Recover PRD: getting money back after paying the wrong person.
