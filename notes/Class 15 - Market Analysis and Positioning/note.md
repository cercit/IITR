<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/class-15-market-analysis-and-positioning/ . Share with this credit and link; terms in LICENSE.txt -->

# Class 15: Roadmap, vision, market size and positioning

31 August 2026 · Arun Nandewal · Portal title: "Market Analysis & Product Positioning"

## The class in one minute

- A roadmap shows which team does what, and when. Plan it backwards from the launch date.
- AI can write a first roadmap in minutes. Your teams must still check every date.
- A vision says why you exist, who you serve, what's different and what you want to become.
- Market size has three levels: everyone, the people you can serve, and the people you can win.
- Positioning is one sentence that says why a customer should choose you.

## Core ideas

### Roadmap

![A roadmap by team](images/fig-1-roadmap.svg)
*Launch, UAT and beta dates come from the class. The bars are my sketch.*

| Checkpoint | Who uses it | Move on when |
|---|---|---|
| Alpha | Your own staff | The main flow works |
| Beta | A few invited users | The serious bugs are fixed |
| UAT (user acceptance testing) | Real users check it's what was asked for | No must-fix bug is open, and every team says yes |
| Launch | Everyone | You can also undo it if it goes wrong |

Arun described UAT as a release to 1% of users. Most teams call that a gradual or **canary** release, and it comes after UAT.

The word "roadmap" means different things at different levels:

| Role | Looks ahead | Plans |
|---|---|---|
| VP of product | 18–24 months | Direction and money goals |
| Director or group PM | 6–12 months | Which features ship |
| Senior PM | 3–6 months | Delivery of several features |
| PM or associate PM | 1–3 months | One or two features |

### Letting AI write the first draft

In class, one prompt turned the redBus PRD into a full plan. Notion AI then turned the plan into tasks and team views. The three follow-up prompts were:

1. "Looking at this roadmap, create tasks, dashboards, risks and priorities for all teams."
2. "Create a database for these tasks, with views I can use to run the project."
3. "Fill all the views with the right tasks, categories and filters."

"Can we trust it?" a student asked. "Of course not," Arun said. It's a start. It gets better if you give it your old projects, because then it knows how long your teams really take.

**Remember:** the AI writes the plan. The people doing the work confirm the dates.

### Vision

![Four parts of a vision](images/fig-2-vision.svg)
*If your company can't answer all four, ask why.*

"Uber for food delivery" is fine for today. But what about in ten years? For Swiggy, Arun suggested something bigger: handle everything about food, from the farmer to the leftovers.

A vision can change for four reasons: the market moves, the business changes, users push back, or a new technology arrives. Myntra is his favourite example:

| Years | Vision | What changed |
|---|---|---|
| 2007–10 | Custom fashion for everyone | Printed T-shirts and mugs. It couldn't grow large |
| 2011–14 | India's largest online fashion store | Sold many brands. Flipkart bought it in 2014 |
| 2015–18 | Fashion for all, through technology | A strong push on the app |
| 2019 on | Fashion that everyone in India can enjoy | Meesho was winning smaller cities with low prices |

Don't tie your vision to one technology. "Leader in crypto" ages badly.

**Two corrections.** The class heard that AI models from OpenAI or Google understand only English. They're trained on many languages, though they're usually best in English. It also heard that Meta's released models are "large concept models". That was a [research paper](https://arxiv.org/abs/2412.08821) from December 2024. Meta's well-known Llama models are ordinary language models.

### Market size

Ask this **before** you study competitors: is the problem worth solving at all?

The class sized a school pickup service by Uber, starting in Delhi.

![Total, serviceable and obtainable market](images/fig-3-market.svg)
*Numbers made up in class, to show the idea.*

- **TAM** (total addressable market): everyone with the need.
- **SAM** (serviceable available market): the part you can serve.
- **SOM** (serviceable obtainable market): the part you can win in the next year or so.

Arun's exam version: TAM is every book you carry to an open-book exam. SAM is the books that may have answers. SOM is the ones that do.

Which one should a PM use? Build for the SAM, because that's where your product can grow. Promise the SOM, because that's this year's target. Never put the TAM in a target.

### Positioning

![The positioning sentence](images/fig-5-positioning.svg)
*Fill the five boxes, then read it as one sentence.*

Positioning changes as you grow. Flipkart began as a shop for people who wanted books at home. Now it's for anyone who shops online, against Amazon and Meesho.

**Remember:** if a sentence fits your competitor too, it isn't positioning.

## Worked example

### Spotify's AI music tutor

![From five billion people to 3.75 million](images/fig-4-music-tutor.svg)
*The sums from the class slides.*

A top-down sum like this starts from a huge number and cuts it down. It's quick, but small mistakes multiply. If 10% try it and not 30%, the answer falls to 12.5 lakh.

So check it from the bottom too. For example: Spotify shows the tutor to 2 crore users, 10% open it and 1 in 5 of those keep using it. That's 4 lakh. The gap between 37.5 lakh and 4 lakh tells you which assumption to test first. (The bottom-up numbers are mine, for practice.)

**Applied to car loans** (my example). A lender wants to offer used-car loans inside a dealer's app. *TAM:* everyone buying a used car. *SAM:* buyers who need a loan, in towns where the lender works. *SOM:* buyers at the dealers who will sign up this year. *Positioning:* for used-car buyers who need money the same day, we offer a loan at the dealer's desk, unlike a bank branch, because the dealer already has the car's papers.

## Frameworks to reuse

### Market size in five lines

| Line | Number | Fact or guess? |
|---|---|---|
| People with the need (TAM) | ___ | ___ |
| Share we can serve (SAM) | ___% | ___ |
| Share we can win in year 1 (SOM) | ___% | ___ |
| Money per customer per year | ₹___ | ___ |
| The guess that changes the answer most | ___ | How I'll check it: ___ |

## Self-test

1. Why plan a roadmap backwards?
2. Name the four parts of a vision.
3. 100 schools, 40 in reach, 20 would say yes. Which is TAM, SAM and SOM?
4. Why is the TAM a bad target?
5. "For busy people who want food fast, we deliver quickly." What's wrong with it?

### Answers

1. The launch date is fixed, so testing and design must finish by certain dates before it.
2. Why we exist, who it's for, what's different, what we want to become.
3. 100, 40 and 20.
4. Most of those people can't or won't buy from you.
5. Swiggy, Zomato and Blinkit could all say it. There's no "unlike" and no "because".

## Homework from this class

- Work out TAM, SAM and SOM for Spotify's AI music tutor.
- Write a positioning sentence for Groww.
- Try the roadmap prompt on your own PRD.

My answers cover Spotify in India (paid music) and Groww against Zerodha.
