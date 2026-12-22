# Class 42: PM Career and Interview Practice
18 December 2026 · Arun Nandewal · Academic Session 42 · portal title "Workshop: PM Career, Portfolio & Pitch" (the class was interview practice; portfolio advice came in the 21 December session)

## The class in one minute

- Arun took a live mock interview from Claude for a senior payments role and scored about 2.5 to 3 out of 4, with the whole class watching.
- A PM interview is 30–45 minutes: introduction, one case, then questions. The case should be finished within 35 minutes.
- For root cause questions, follow a fixed order: metric, segments, external causes, internal causes, user journey.
- For guesstimates, the method is what counts: state assumptions, keep the maths simple and get the units right.
- Interviewers reward one clear decision. A long list of possible reasons reads as avoiding the question.

## Core ideas

### What the mock interview showed

Arun gave Claude a job description and his resume, asked it to grill him in voice mode, and answered live. The questions covered his fit for the role, sign-up drop-off, failed bank linking and what to build first.

The feedback is the useful part:
- **Numbers drifted.** He gave three versions of one figure. Learn each number once and say it once.
- **Guesses sounded like facts.** Call an estimate a hypothesis and say how you would check it.
- **Lists replaced decisions.** Asked to pick one fix, he gave three. Choose one, say why, and name the number it moves.
- **Asking "did I miss anything?"** hands your job to the interviewer.
- **What worked:** splitting causes into customer side, bank side and app side, and one specific, shippable fix.

He said real interviews are slower and kinder than this. He practises two or three questions every other day this way.

**Remember:** lead with the decision, then the reason, then the metric.

### How the interview is built

| Part | Time |
| --- | --- |
| Introduction and past work | 12–15 min |
| Case study | 20–25 min, 35 at most |
| Summary and your questions | about 10 min |

The case can be a guesstimate, root cause analysis, product design, product improvement, metrics, technical, AI or behavioural question. With 5–8 years of experience, expect strategy and GTM too.

Interviewers check seven things:
1. Holding a calm 45-minute conversation.
2. Putting structure on an unfamiliar problem.
3. Fresh ideas that still serve the main metric.
4. Spotting risks before being asked.
5. Going both broad and deep.
6. Staying comfortable when facts are missing.
7. Getting work done without authority.

The last one is what he called execution bias: PMs control very little and still have to deliver.

**Remember:** you steer the interview, because each question builds on what you just said.

### Root cause analysis in a fixed order

The practice question was: Uber ride cancellations rose 5% across India in a month, so why? Three classmates and Rohit worked through it. The class found plenty of external reasons (maps failing, payments, traffic, housing societies closing gates, rivals' offers) but nobody questioned the metric itself.

```mermaid
flowchart TD
  M["1. Metric<br/>definition, tracking, timing"] --> S["2. Segments<br/>city, user, device, version"]
  S --> E["3. External<br/>rivals, partners, law, strikes"]
  E --> I["4. Internal<br/>pricing, releases, operations"]
  I --> J["5. User journey<br/>which step loses people?"]
```

The answers Arun had ready were a changed definition of "cancellation", 5% of tracking data being lost, and the government cancelling vehicle licences so bookings were cancelled automatically.

Lessons from the attempt:
- Ask one question at a time, and make it specific.
- If the question already says "all India", assume all tiers are affected and move on.
- Define the metric out loud. Here a cancellation starts once a driver is matched and ends when the ride starts with an OTP.
- Summarise what you know every few minutes.

**Remember:** check whether the number is real before explaining why it moved.

### Guesstimates are about method

The class tried "how many hairs on a human head?". Someone offered 1.5 million straight away, which only shows a remembered figure. Then a head was given a radius of 30–60 cm, and circumference, area and volume got mixed up. Arun stopped to say that wrong units get people rejected.

His rules: three or four clarifying points at most, phrased as assumptions; simple maths; and know which shape you are measuring. A head is closer to half a sphere than a flat circle.

```mermaid
flowchart LR
  A["Clarify as assumptions"] --> B["Pick the shape or funnel"]
  B --> C["Write the formula"]
  C --> D["Fill in round numbers"]
  D --> E["Sense-check the answer"]
```

**Remember:** say the formula before you say any number.

## Worked example

The class ran out of time on the hair question, so this finish was worked out for these notes.

1. Assume an average adult and scalp hair only.
2. Treat the hairy part as half a sphere. A 60 cm circumference divided by 6.28 gives a radius of about 9.5 cm.
3. Area = 2 × 3.14 × 9.5 × 9.5, about 570 square cm.
4. Assume 150–200 hairs per square cm.
5. Answer: roughly 85,000 to 115,000 hairs.

Sense check: about one lakh is believable, and 1.5 million is not.

Applied to car loans: "Our approvals fell 10% this month, why?" Start with the metric (did we change what counts as approved, or did a data feed fail?). Then segments (one state, one dealer group, self-employed only?), external causes (rate change, festival timing), internal causes (new policy rule, system release), and last the file's journey from login to decision.

## Frameworks to reuse

| Root cause step | First question to ask |
| --- | --- |
| Metric | How is it defined, and did tracking change? |
| Timing | Sudden or gradual? Seasonal? |
| Segments | Which city, user type, device or version? |
| External | Did a rival, partner or rule change? |
| Internal | Did price, product or operations change? |
| Journey | At which step do people leave? |

Prompt for your own mock interview: "Act as an interviewer for this job. Here are the job description and my resume. Ask one question at a time, push back on weak answers, and score me when I say I'm done."

## Self-test

1. How long should the case take?
2. Why start root cause analysis with the metric?
3. What should you do when you don't have the real number?
4. What are the last two steps of root cause analysis?
5. Why was "1.5 million hairs" a poor start?

### Answers

1. About 20–25 minutes, never more than 35.
2. A changed definition or lost tracking can create a fake drop.
3. Call it a hypothesis and say how you would check it.
4. Internal causes, then the user journey.
5. It gave a number with no method behind it.

## Homework from this class

Sameer's to do. These are not done for you.

- Solve four guesstimates with units shown: hairs on a head, golf balls in a school bus, pizza slices to cover the Earth, ants climbing an elephant's tail.
- Practise 8–10 questions in each category.
- Run one mock interview with an AI, using a real job description and your own resume.
- Revise 2D and 3D shapes: area, surface area, volume and units.
- Fill in the online or offline choice form for the final evaluation before its deadline.
