<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/class-02-day-in-the-life-of-a-pm/ . Share with this credit and link; terms in LICENSE.txt -->

# Class 02: A day in the life of a PM

16 July 2026 · Rohit Roy (J.P. Morgan) and Arun Nandewal (Microsoft) · Portal title: "A Day in the Life: The PM's Toolkit"

## The class in one minute

- A PM works out what to build, why, and how to tell if it worked. Then they get other teams to build it.
- Nobody hands you a feature on day one. You get a problem and find your way to a feature.
- No two days are alike. Some go to customers, some to planning, some to a launch that is going wrong.
- Users will do things you never planned for. Good PMs think about that before release.
- Pick three things to finish each day, or meetings and messages will pick for you.

## Core ideas

### What the job is

Rohit's version has four questions: what are you delivering, why, how, and how is it doing after delivery?

It isn't always a screen that customers see. One of his projects moved a couple of million customer documents from a 15-year-old system to a new one. No user would notice. Still, he had to plan by country, because some don't let customer data leave, and by type of customer. It could never be moved in one go.

![Six stages of the product cycle](images/fig-1-product-cycle.svg)
*Rohit's example from work on selling ACs online: the sale was easy, fitting the AC was the real product.*

**Remember:** start with the problem you were given, not the feature you'd like to build.

### Finding the real problem

- **Look for the pattern.** If 4,900 of 5,000 complaints are about payments, you know where to dig. Then ask which payments: credit card, debit card or UPI? Is it your fault or the payment partner's?
- **Talk to people.** After a slow launch in the US, Rohit's team set up 15 to 20 minute calls. Users were stuck at one step and had no idea what to do next.
- **Read what they write.** Reviews, surveys and support tickets are free research. Arun's team at Microsoft reads user requests every morning.

A **job to be done** is the goal the user came with. People open Excel with data and want to know what it means. The formula is only a way to get there.

**Remember:** a complaint tells you where it hurts. You still have to find out why.

### Working with everyone else

Rohit explained the PM's place by comparing it to getting a house built.

![House building compared with product building](images/fig-2-house.svg)
*The drawing matters because half the people in the room picture something else until they see it.*

The **PRD** (product requirement document) holds it together. It says what the problem is, who has it, and what will and won't be built. If you launch with three AC brands and someone expected all of them, the PRD settles it. Arun calls it a love letter to your engineers and testers. His test is to give it to someone outside work. If they don't follow it, the team won't either.

**Remember:** if engineers come back more than three times to ask what you meant, the requirement wasn't clear.

### What fills the days

![Four kinds of PM day](images/fig-3-four-days.svg)
*Most days are a mix, but one of these usually takes the biggest share.*

On launch day, the first question typed into Excel's Copilot had nothing to do with Excel, and other people asked for recipes and concert tickets. The crisis version of that day is worse. He recalled a friend at Paytm who woke up to news of a central bank order. My note: the RBI placed those curbs on Paytm Payments Bank on 31 January 2024. The class gave an earlier date and called it a licence ban.

### Users will break it

The path where everything goes right is called the **happy path**. Arun wants you to break apps you use and ask why each odd rule exists. Why does a payment app limit your first payment to a new person?

![Three ways people broke a product](images/fig-4-edge-cases.svg)
*Stories told in class about Domino's, UPI Lite and shop QR codes. I haven't checked them.*

Should the PM be fired for these losses? The class was split. Nobody ships a product without bugs, so aim to catch the costly ones first.

**Remember:** for every step, ask what happens if someone does it wrong, or on purpose.

### Protecting your time

![What to do when something urgent lands](images/fig-5-interruptions.svg)
*Most interruptions fall into one of these four.*

| A good day | A bad day |
|---|---|
| You know your top three tasks before you start | You answer messages until evening |
| Every meeting has a purpose, and you turn some down | Calls every half hour with no result |
| Decisions come from what customers do | Decisions come from one person's opinion |
| You warn people about a risk early | They find out after it breaks |

To say no, bring data and leave emotion out of it. And ask for help early. Arun spent two years thinking it would make him look foolish.

**Remember:** choose which meetings to skip as carefully as which to attend.

## Worked example

### WhatsApp has a billion users. Now what?

1. **Goal from the top:** the company already has the users. Now it wants to earn from them.
2. **Easy answer:** charge everyone ₹1. With a billion users, that's a billion rupees.
3. **The snag:** Indians took to UPI because it's free. Charge ₹2 a payment and many would stop.
4. **So look around:** who else earns from a large free user base, and how?
5. **Check the cost:** an idea that costs more to build than it brings in goes back on the shelf.
6. **Pick a number to watch:** the one that shows if the plan is working.

**Applied to car loans** (my example). Say many customers drop out after they're asked for documents. A discovery day means sitting with a dealer and a few customers to see which document stops them. The edge case might be a self-employed buyer with no salary slip. The number to watch is how many complete their documents on the first try.

## Frameworks to reuse

### Words used in the class

| Word | Plain meaning |
|---|---|
| North star metric | The one number that best shows customers get value |
| KPI | Key performance indicator: a number you track regularly |
| OKR | Objective and key results: a goal, and the numbers that prove you got there |
| Persona | A picture of the typical user you're building for |
| Scope | What is included this time, and what isn't |
| Tech debt | Old code you put off fixing until it slows you down |

### Start-of-day card

Today's three: ___, ___, ___. A meeting I can skip: ___. A risk to raise today: ___. A customer comment I read: ___.

### Weekly habit

Open the app store page of one product you like and read "What's new". Ask why they built it. Interviewers often ask about your favourite product.

## Self-test

1. What did the document move show about a PM's work?
2. Most complaints are about failed payments. What do you ask next?
3. What is the happy path, and why isn't it enough?
4. A rival launches a feature. What do you do first?
5. How do you turn down a request without upsetting people?

### Answers

1. The work can be invisible to users and still need careful planning.
2. Which kind of payment is failing, for whom, and where the fault lies.
3. The route where all goes well. Real users make mistakes, and some cheat.
4. Check it against your own customers and plan before you copy it.
5. Show the data and which number you're trying to move. Keep emotion out.

## Homework from this class

- Make a "day in the life of a PM" image for a company you like, using the Zomato, Microsoft and J.P. Morgan examples. Post it on LinkedIn.
- Keep one folder for the course, week by week. It becomes your portfolio later.

![My homework: a day in the life of a PM at CARS24](images/my-homework-cars24.jpg)
*My homework, made with ChatGPT: a PM's day at CARS24.*
