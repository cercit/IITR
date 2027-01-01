<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/class-16-mixpanel-funnels-and-retention/ . Share with this credit and link; terms in LICENSE.txt -->

# Class 16: What the app records, and how to read it

4 September 2026 · Arun Nandewal · Portal title: "Mixpanel Mastery: Funnels & Retention"

## The class in one minute

- Every tap in an app is saved as an **event**, with details about the person, the phone and the product.
- Some details come free with the tool. The useful ones exist only if the PM asked for them.
- Join one visit's events together and you can see exactly where that person left.
- Do that for everyone and you have a **funnel**: how many reach each step.
- Before trusting any number, ask what it counts: people, visits or taps.

**About the title.** This was the first of three classes. It used only Excel. Mixpanel and retention come next.

## Core ideas

### Why PMs need this

Arun opened with a real hiring task from a watch brand. Its product list page was redesigned, visits went up, but July sales were below plan. Find out why, in four hours, with eight slides.

It took his team of three about two and a half days. Two lessons from that: ask HR for more time if the task needs it, and don't send half an answer.

### A visit, step by step

![Six pages and four visitors](images/fig-1-session.svg)
*One row is one session: one visit from opening the app to leaving it.*

You'll hear short names for these pages. **PLP** is the product list page. **PDP** is the product display page, for one item.

When does a visit end? In class: when you close the app. In real tools, a rule decides. Google Analytics ends a session after 30 minutes with no activity, unless you change it. So an hour-long phone call would start a new one.

### What's inside one event

![Parts of an event](images/fig-2-event.svg)
*All the details sent with an event are called its payload.*

Use the same name everywhere. If the website saves "product size" and the app saves "size preference", you can't join them later.

The list of events and what each means is the **data dictionary**. Read it before you touch the data.

**Remember:** what isn't recorded can't be improved. But record it for a reason, not just because you can.

### Bad data

Bad data is a value you didn't expect: an empty box, a zero price, a word in place of a number, or a real email that belongs to someone else. The last one is the hardest to catch, because it looks fine.

### Funnels

![The joining funnel](images/fig-3-onboarding.svg)
*Practice data for Groww, counted in class with an Excel pivot table.*

Joining and investing need separate funnels:

![Two funnels](images/fig-4-two-funnels.svg)
*Mix them and the numbers make no sense: one person joins once but may buy fifty times.*

### Signs that people are struggling

![Six signs of struggle](images/fig-5-struggle.svg)
*The class made this list together.*

An interview question from class: people stay too long on Amazon's product page and then leave. What do you check?

1. Did the page finish loading?
2. How far down did they scroll: photos, reviews, offers, delivery date?
3. Did they type their pin code and see "not delivered here"?
4. Is it one product, one phone type or one city, or is it everywhere?

Ask about the data first. Suggest a fix last.

### What the tools really collect

Some things said in class were too strong. Here's what I'd say:

| Said in class | More exact |
|---|---|
| Every app gets your IMEI number | Ordinary apps can't read it on newer Android phones or on iPhones. They use other IDs |
| Google Analytics gives you email, birth date and phone number | Its rules ban sending such personal details. Those come from the company's own login data |
| Device plus IP address is always unique | Often a good guess, not proof. A family or an office can share an IP address |
| One site can see you jump to another site | It can see you leave its tab, not where you go. Ad trackers present on both sites can link them |

India's data protection law (the DPDP Act, 2023) also expects you to tell people what you collect and why.

**Remember:** if you'd be embarrassed to tell the user you record it, don't.

### Should you learn SQL?

AI can write the query for you. But you must know if the answer is right, and some interviews have no internet. One of Arun's students had three rounds of SQL for an associate PM job. For any job at all, learn Excel pivot tables.

## Worked example

### Why 11,113 app opens and only 1,000 sign-ups?

The pivot table showed 11,113 for "app open". Does that mean 10,000 people left?

No. The table counted **events**. One person opens the app many times. The 1,000 is close to a count of people, because each signs up once. You can't put these two in one funnel.

| You count | You get | Use it for |
|---|---|---|
| Events | Every tap | How busy the app is |
| Sessions | Visits | Where a visit goes wrong |
| Unique users | People | Funnels like joining |

Now read the funnel properly:

1. 1,000 start and 552 finish: 55.2%.
2. Step by step: 90%, 88%, 85%, 82%. Every step loses more than the one before.
3. The biggest loss is at the last step: 123 people who had already sent their papers.
4. Some were rejected in KYC and some gave up. Those are different problems, so split them before you suggest anything.

**Applied to car loans** (my example). *Funnel:* enquiry → documents → credit check → approval → money paid. *Count:* loan applications, not calls. *PM must define:* the reason a file is rejected, and who sent the customer. *Watch out:* one customer with two applications shouldn't count as two people.

## Frameworks to reuse

### Define an event before you build

| Part | Fill this in |
|---|---|
| Event name (same on web and app) | ___ |
| When exactly is it sent? | ___ |
| Details to save | ___ |
| The decision it helps with | ___ |
| Any personal data? Do we need it? | ___ |

## Self-test

1. What's the difference between an event and a session?
2. Which details does the PM have to define?
3. Why keep the joining and investing funnels apart?
4. 900 people reach a step and 720 pass it. What share is lost?
5. Visits to the product page went up, but "add to cart" fell as a share. Is the redesign good?

### Answers

1. An event is one action. A session is one whole visit.
2. Screens and buttons, product details, and where the person came from.
3. You join once. You invest many times.
4. 180 of 900: 20%.
5. You can't say yet. More people looked, but maybe less serious ones. Check how many actual orders came in.

## Homework from this class

- Build the pivot table and both funnels from the Groww file.
- Try the watch company's task in four hours.

I didn't have the Groww file, so I did the same exercise on the Quick Mart data from Class 39.
