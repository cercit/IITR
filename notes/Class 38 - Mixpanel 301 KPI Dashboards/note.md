<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/class-38-mixpanel-301-kpi-dashboards/ . Share with this credit and link; terms in LICENSE.txt -->

# Class 38: Dashboards in Mixpanel and Google Analytics

4 December 2026 · Arun Nandewal · Portal title: "Workshop: Mixpanel 301: KPI Dashboards"

## The class in one minute

- The tool collects clicks. You decide which question each chart answers.
- For any chart, say three things: what's across, what's up, and one thing you see.
- A funnel shows where people leave. A path chart shows where they went instead.
- A dashboard answers "How is the business doing?" before anyone asks.
- Practise in the free demo accounts. No company gives you a week to learn this.

## Core ideas

### From a click to a decision

![From click to decision](images/fig-1-click-to-decision.svg)
*If nobody sends an event for a button, the tool can't show it later.*

**Standard events** come with the tool: page opened, phone or laptop, country. **Your own events** need your team: size chosen, coupon used, video watched to 95%. Your own usually tell you more.

### Read any chart in three lines

1. Across: time, by day.
2. Up: number of people who asked the AI something.
3. I see: 463 people on 1 May. The day before, fewer. *Why? Look for a campaign or a holiday.*

Change days to hours, and you may see a peak between 4 and 6 PM.

### The funnel

![Funnel](images/fig-2-funnel.svg)
*Real numbers from Mixpanel's demo company, as shown in class.*

Then split it: phone or laptop, new or old users, one country. One bad step often hides in one group.

### The path chart

![Path chart](images/fig-3-path.svg)
*Good for finding out what went wrong, step by step.*

### Two tools

![Two tools](images/fig-4-two-tools.svg)
*Many companies use both.*

In Google Analytics we opened: where users come from, phone against laptop, the buying steps, and **Explore**, where you make your own chart by dragging things in.

### Corrections

| Said in class | More exact |
|---|---|
| Mixpanel doesn't let you export | It does: a chart as CSV, and raw data for the technical team. What you can do depends on the plan |
| These tools collect the phone's IMEI and battery level | A website can't read an IMEI. Google also forbids sending names, emails or phone numbers to Analytics |
| A user ID isn't personal data, so GDPR is fine with it | If it can be linked back to a person, GDPR still counts it as personal. You need a clear reason, and often consent |
| Run ads when your users are most active | A fair first guess, not proof. Try two times of day and compare the sales |

**Remember:** tracking someone's face or eyes needs a clear yes first. "The user won't know" isn't a plan.

## Worked example

### "How are we doing?" An answer in one minute

Use the funnel above. The boss asks before a board meeting.

1. **What happened:** 2,479 visits. 1,671 opened the AI. 1,634 asked something.
2. **Where's the leak:** the first step. One in three never opens it.
3. **What it isn't:** the AI itself. 98 of 100 who open it use it.
4. **What I'd do:** put a question box on the first screen, for half the users.
5. **How I'll know:** if the share goes from 67% to 75%, that's about 188 more people for each 2,479 visits. I also watch that they come back next week.

**Applied to car loans** (my example). *Steps:* enquiry, papers complete, approved, paid out. Split by dealer and by car type. If papers get stuck for one dealer only, a new app won't help. A phone call might.

## Frameworks to reuse

### Plan a dashboard on paper

| Question the boss will ask | Chart | Events needed | Who acts if it's bad? |
|---|---|---|---|
| Are more people using it? | ___ | ___ | ___ |
| Where do they leave? | ___ | ___ | ___ |
| Do they come back? | ___ | ___ | ___ |
| What do we earn, and spend? | ___ | ___ | ___ |

If nobody acts on a chart, take it off.

## Self-test

1. 1,000 open the page, 400 add to cart, 100 pay. Which step loses the larger share?
2. Funnel or path chart: "Where do people go instead of paying?"
3. Give one event you'd have to add yourself in a clothes shop.
4. Visits doubled and sales stayed the same. What do you check first?
5. What should never go into Google Analytics?

### Answers

1. Cart to pay: 75% leave. Page to cart: 60% leave.
2. Path chart.
3. "Chose a size", or "Used a coupon".
4. Where the new visits came from. They may not be buyers.
5. Names, emails, phone numbers.

## Homework from this class

- Do the practice tasks in both demo accounts, one screenshot and one line for each.
- Build a page that shows the user's path, step by step.

The path page is built, with made-up data. The demo accounts need my own login.
