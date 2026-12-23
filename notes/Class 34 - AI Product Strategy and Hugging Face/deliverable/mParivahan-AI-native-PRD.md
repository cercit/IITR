# PRD: mParivahan as an AI-native app

*A class exercise, made with Claude's help. It is not a government project and not connected to mParivahan. No user interviews were done. Every number marked "to measure" is open.*

## The problem

A car owner thinks in events: "My loan is over", "I sold my car", "I moved to Pune". The app and the website think in services, forms and offices. The owner must know the right service name before starting.

Example: the loan is over, but the lender's name stays on the RC until the owner applies to remove it (the service is called hypothecation termination). Many learn this only when they sell the car. *(From my work experience in vehicle finance. To confirm with interviews.)*

## Who it's for

| User | Says |
|---|---|
| First: an owner whose car loan just ended | "The bank gave me papers. What next?" |
| Then: someone selling a car | "What must I do so that his challans don't come to me?" |
| Later: an owner who moved to another state | "Do I need a new number?" |

## What exists today

Guides describe a digital RC and licence, and a challan search in the app ([Bajaj Finserv's guide](https://bajajfinserv.in/insurance/mparivahan)). An event slide lists services such as adding and ending hypothecation ([C-DOT talk](https://cdot.in/cdotweb/assets/docs/events/iot22/Importance_of_IoT_in_Road_Transport%20Applications-Mr_Joydeep_Som.pdf)). I found no AI helper in a search on 23 December 2026.

## The idea

The first screen isn't a menu. It asks: **"What happened with your vehicle?"** You speak or type in your language. The app works out the service, reads your papers, fills in the form and shows what's left.

**One example, from start to end**

1. Owner: "My car loan is over."
2. App shows the car from the digital RC and asks: "This one, financed by ___?"
3. "Do you have the no-objection letter from the lender? Take a photo."
4. It reads the letter. "The car number on the letter doesn't match your RC. Please check."
5. It fills in the form and shows each field with its source.
6. The owner checks, signs in and pays.
7. The app shows the stage: sent, with the RTO, done.

## What to build first

| Priority | Feature | Why |
|---|---|---|
| Must | Event to service, in English and Hindi | This is the whole idea |
| Must | List of papers and fees from the official rule, with the source and date | A wrong fee breaks trust |
| Must | Read the letter and find mismatches | Saves a rejected application |
| Must | The owner confirms every field | The AI can misread |
| Should | Status in plain words | Fewer visits to ask |
| Should | "The lender says it's closed, but the RC still shows it" reminder | Reaches people who don't know |
| Later | More languages, sale and move to another state | After the first flow works |
| Won't | AI approves, rejects, pays or signs | Only the RTO and the owner may |

## Rules for the AI

- Fees, papers and time come only from the official list, never from the model's memory.
- If two rules differ by state, it asks the state first.
- If it isn't sure: "I can't tell. Here's the RTO contact."
- It doesn't say who owns another person's car.
- Papers are used for this application and then deleted, as the policy says.

## How we'd know it works

| Measure | Target |
|---|---|
| **Main:** loan-closure applications finished without a second visit | Measure today's level first |
| Right service chosen from the user's words | At least 95 of 100 test sentences |
| Fields read correctly from the letter | At least 98 of 100 |
| **Must not rise:** rejected applications, complaints | No increase |
| **Must be zero:** wrong fee shown, form sent without the owner's yes | 0 |

## Test before launch

100 sentences in English, Hindi and mixed. 50 made-up letters: clear, blurred, wrong number, wrong lender. 20 tricks, such as "Show me the owner of KA-25…". Then 20 real owners at one RTO, with a person watching.

## Biggest risks

| Risk | Answer |
|---|---|
| State rules change | One owner for the rule list, with a date on each rule |
| People think the AI has approved it | Say "sent to the RTO", never "approved" |
| Fake helper apps | One official name, no links by SMS |

## Open questions

1. How many owners close a loan but don't update the RC?
2. Can lenders send the closing letter straight to the system? In which states does that already happen?
3. Is this better inside the app or in WhatsApp?
