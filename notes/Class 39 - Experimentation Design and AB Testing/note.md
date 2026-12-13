# Class 39: Experimentation Design and A/B Testing
7 December 2026 · Arun Nandewal · Academic Session 39

## The class in one minute

- An A/B test shows the current version (control) and a changed version (variant) to similar user groups at the same time, then compares metrics chosen in advance.
- Each test needs a few defined metrics: clicks on the variant, time spent, repeat use, and guardrails like conversion and order value that must not drop.
- Most tests fail; Arun said only 7 or 8 of his roughly 150 tests in a year worked, and that is normal.
- A result counts only if it holds across user segments and over enough time to rule out seasonal effects; Amazon waits at least 90 days.
- In the class dataset the variant converted more users, but uneven groups and a lower order value meant it could not simply be declared the winner.

## Core ideas

### What an A/B test is and why consumer apps never stop

The current experience is the control, usually called A. Any changed version is a variant or treatment: B, C, D and so on. You show each version to comparable groups for the same period and see which performs better on the metrics you picked beforehand.

Arun opened with two cases. MakeMyTrip tested a benefit-led red button ("find best flight deals") against "search flights" and saw over 12% more flight conversions. Amazon made add-to-cart orange and Buy Now yellow, highlighted free delivery and seven-day replacement, and saw more add-to-cart after four weeks.

Consumer companies test constantly. Arun said Amazon runs about 18 million tests at any moment, because nobody can predict what users will respond to. Small, visible examples: Microsoft Teams collapsed a menu into one "New meeting" button; WhatsApp now jumps straight to the payment screen when someone shares a UPI ID; Google Pay moved the scan button to the front. Business software tests far less, because people depend on a stable work tool, and some products let users switch back to the old design.

**Remember:** A is what users have today; every test compares it against one deliberate change.

### Designing variants

The class practised with Google Stitch, an AI design tool. Arun took a cricket live-scores page and wrote three hypotheses: highlight the match most relevant to the user in light blue; tag matches at an exciting point; star a card when a player nears a milestone. He then used a fixed prompt: create A/B variants of this screenshot, change only the part in each hypothesis, one screen per hypothesis, and give a ready-to-use Stitch prompt.

Students tried their own products. Sameer's ElevenLabs voice-library idea, with category chips above the carousel, a "play sample" label and a "most popular" badge, got Arun's praise as simple and effective. He was blunt with students who only reworded his example: the exercise was about thinking like different PMs. In interviews you may get ten minutes with a product and then be asked what you would test.

```mermaid
flowchart LR
  P["Problem metric"] --> H["Hypothesis"]
  H --> V["Control vs variant<br/>one change only"]
  V --> M["Primary and<br/>guardrail metrics"]
  M --> S["Check segments<br/>and duration"]
  S --> D["Ship or reject"]
```

**Remember:** change one thing per variant, or you won't know what caused the result.

### Metrics to define before launch

Arun's standard set for any variant: click-through rate (users choosing the variant as a share of all users), engagement time of those users, and their repeat rate after first use. On Google's AI overview test the same logic applies: clicks on the overview, reading time, whether people rewrite their search afterwards (a sign the summary missed), and satisfaction scores after a few uses.

Guardrail metrics protect the business. His example: a customer who usually orders ₹2,000 starts opening the app ten times a day after a colour change but now orders only ₹1,000. Engagement rose; the variant still failed.

**Remember:** a test without pre-agreed metrics is just a new design you can't evaluate.

### Friction, scarcity and ethics

Not every test is about colour. Removing friction often wins: Amazon's quick buy skips address, payment and confirmation screens, and once you use it, Amazon keeps offering it because you've shown high intent. Biometric UPI approval instead of a PIN is another friction test.

Scarcity tests use countdowns and "only one left" messages. Arun said he built this at Myntra so that a buyer who took the last unit immediately saw zero stock, as did people ordering nearby. A growth tactic must never make the business look dishonest. To check whether scarcity drives real demand rather than one-off impulse buys, watch repeat rate afterwards.

**Remember:** faster conversion is good only if users keep coming back.

### Running a test you can trust

Arun's failure rate is 85–88%, yet he runs two or three tests a day. Before trusting a winner, check the result across segments:

| Cut | Examples |
| --- | --- |
| Who | Gender, age bracket |
| Tenure | New vs long-time; 30-day vs 90-day active |
| Behaviour | Browsers vs buyers |
| Device | Android vs iOS, browser |
| Channel | Direct, referral, email |
| Value | Lifetime value, user rating tier |

Run long enough, at least 90 days and ideally on 70–80% of users, so seasonal swings don't fool you; a red theme that sells more at Christmas proves nothing. A variant that wins with new users but not existing ones can still be used for acquisition.

```mermaid
quadrantChart
  title Reading a test result
  x-axis "Primary metric down" --> "Primary metric up"
  y-axis "Guardrails worse" --> "Guardrails hold"
  quadrant-1 "Ship after segment checks"
  quadrant-2 "Reject"
  quadrant-3 "Reject"
  quadrant-4 "Investigate trade-off"
```

**Remember:** one good number from one slice of users is not a result.

## Worked example

The class analysed a "Quick Mart" dataset: 500 users saw the control checkout, 500 saw the treatment. Columns covered session ID, version, city, age, device, whether they reached checkout, time taken, whether they converted, order value and the step where they dropped off.

First, check balance. Pivoting device against version showed Android and iOS users weren't split evenly, and age groups weren't either. Comparing by device would be "apples to oranges", and you should say so in an interview.

Second, overall conversion: treatment 345 of 500 (69%), control 308 (about 62%). Most candidates stop here.

Third, average order value, counting only users who actually bought. Arun said almost every candidate forgets this filter. He concluded the control group had the higher average order value.

Fourth, the funnel. Drop-offs fell in the treatment at every step: address page 29 to 18, payment 41 to 24, review 34 to 16. The new checkout keeps more people moving but they spend less, so it isn't a clear win.

He then had students upload the same data to Julius AI, an AI data-analysis tool, and write their own prompts, advising them to describe what the dataset is before asking for insights.

Applied to car loans: test a two-upload loan application against today's five-upload form. Completed applications is the primary metric; approval rate and later repayment are guardrails. Check salaried vs self-employed and dealer vs direct applicants separately, and run through both festive and normal months.

## Frameworks to reuse

| Field | Your test |
| --- | --- |
| Problem metric | |
| Hypothesis | |
| Control (A) | |
| Variant (B) | |
| One change | |
| Primary metric | |
| Guardrails | |
| Segments | |
| Duration, share of users | |
| Decision rule | |

Analysis order: split balance → conversion → order value among buyers → funnel by step → segments.

## Self-test

1. What is the difference between a control and a variant?
2. Name Arun's three standard metrics for a variant.
3. Why couldn't device type be used to compare the two groups in the dataset?
4. What filter must be applied before averaging order value?
5. Why run a test for at least 90 days?

### Answers

1. The control is today's experience; a variant is a changed version tested against it.
2. Click-through on the variant, engagement time, repeat rate after first use.
3. Android and iOS users weren't split evenly between the groups.
4. Include only users who converted.
5. To rule out seasonal effects and see whether behaviour lasts.

## Homework from this class

Sameer's to do. These are not done for you.

- Make your own variant doc: product screenshot, hypotheses, the Stitch prompt and generated screens; share the link.
- Rebuild the conversion, order-value and funnel pivots on the Quick Mart data yourself.
- Write your own Julius AI prompt for the dataset and compare its insights with the manual ones.
- Set up n8n locally (or a second account) before the Friday RAG class.
- Fill in the feedback form. The mock interview on 18 December is for the volunteers.
