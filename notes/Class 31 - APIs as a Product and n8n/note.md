<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/class-31-apis-as-a-product-and-n8n/ . Share with this credit and link; terms in LICENSE.txt -->

# Class 31: APIs, and your first n8n flows

26 October 2026 · Arun Nandewal · Portal title: "APIs-as-a-Product & Automation with Zapier"

## The class in one minute

- An API lets one app ask another for something, by fixed rules.
- Some companies sell their data this way: every call costs a little.
- Learn to read three things: the method, the address and the answer code.
- n8n joins apps in a flow: something starts it, then steps run one after another.
- Test with your own email first. Never with a real doctor's or customer's.

**About the title.** We used n8n, not Zapier. Zapier's free plan runs out fast. n8n can also run on your own laptop for free.

## Core ideas

### The waiter

![The waiter](images/fig-1-waiter.svg)
*API means Application Programming Interface.*

### APIs as a business

Trivago doesn't own hotels. Skyscanner doesn't own planes. They ask many companies through APIs and show the best price. Swiggy and Uber pay for map data the same way.

Why give an API away for free? More people try it, more people find its faults, and you learn what they want. And sometimes a rival already gives it.

**Not everything goes out.** Prices and products can be public. Passwords and people's details can't.

### Reading an API call

![Parts of a call](images/fig-2-anatomy.svg)
*Type wttr.in/Chennai in your browser and you've used an API.*

| Method | Means | In the clinic |
|---|---|---|
| GET | Read | Show all cases |
| POST | Add | A new doctor |
| PUT / PATCH | Change | Correct a surname |
| DELETE | Remove | Delete a test entry |

The data usually travels as **JSON**: names and values, such as `{"city": "Delhi", "temp": 20}`.

![Answer codes](images/fig-3-codes.svg)
*The neighbour story is from class. I added 429.*

### When a crowd comes

![Four ways](images/fig-4-traffic.svg)
*Limits also stop bad behaviour, like someone ordering all your stock and cancelling it later.*

### n8n

![A flow](images/fig-5-flow.svg)
*The flow we ran. It found three critical results and sent three mails.*

A **credential** is where n8n keeps your Gmail sign-in or Airtable token. A red mark on a step means something is missing. Open each step and look at what came in and what went out. That's how you find the fault.

### Corrections

| Said in class | More exact |
|---|---|
| Load balancing: 10,000 people want 100 seats | That's a shortage. Load balancing spreads the requests over many machines |
| Universal Resource Locator | *Uniform* Resource Locator |
| Log in with GET | Passwords go with POST. What's in a GET address can end up in logs |
| Data is always JSON | Mostly. The weather call above gives plain text |
| Airtable holds a million records | It depends on the plan. The free one holds far fewer. Check their page |
| This API is now fully free | Often only a part is. Read the price page before you plan on it |

## Worked example

### Four calls, four answers

I had Claude make four real calls on 23 December 2026:

| Call | Answer | What it means |
|---|---|---|
| Weather in Delhi (wttr.in) | 200, +20°C | Works |
| Weather in Chennai (open-meteo.com) | 200, 28.8°C, no rain | Works, in JSON |
| The joke API from class | 503 | Their side is down today |
| Airtable without a key | 401 | Who are you? |

The joke one is the best lesson. It worked in class and not today. So each flow needs an answer to "**what if this step fails?**" Try again, use a backup, or tell a person. Don't let it stop silently.

**Applied to car loans** (my example). *Start:* every morning at 9. *Read:* loan files. *Filter:* a paper missing for more than two days. *Send:* one mail to the officer with the list, not one mail for each file. *If it fails:* mail me. *Never in the mail:* PAN or income.

## Frameworks to reuse

### Plan a flow before you open n8n

| Question | Fill this in |
|---|---|
| What starts it? | ___ |
| What does it read, and from where? | ___ |
| Which ones go on? (the filter) | ___ |
| What does it do at the end? | ___ |
| What if it runs twice? | ___ |
| What if a step fails? | ___ |
| Whose address do I test with? | ___ |

### Before you build on someone's API

Price per call and free limit · what happens above the limit · how old the data is · what if they shut it down · may I store the data?

## Self-test

1. What's the difference between throttling and load balancing?
2. You get 401. Whose fault, and what do you check?
3. You get 503. What should your app do?
4. Which method adds a new patient?
5. Name four ways to start a flow.

### Answers

1. Throttling limits one user. Load balancing spreads everyone over many machines.
2. Mine. The key is missing, wrong or expired.
3. Wait, try again a few times, then use a backup or tell the user.
4. POST.
5. By hand, on a time, on an app event, by a form (also: a webhook, another flow).

## Homework from this class

- Run the nine ready flows from the class folder, and fix what breaks.

These are in my own n8n account.
