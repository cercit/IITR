<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/class-33-ai-app-with-lovable-and-n8n/ . Share with this credit and link; terms in LICENSE.txt -->

# Class 33: A website in front, an AI agent behind

2 November 2026 · Arun Nandewal · Portal title: "AI App Architecture & Build-along: Setup"

## The class in one minute

- Users don't want to see a flow with boxes and arrows. Give them a simple website.
- A webhook is the door between the two: the website knocks, n8n answers.
- Use the production address, not the test one. Then publish both sides.
- Test one step at a time and pin the good answers.
- In the clinic, AI writes a summary and a risk level. A doctor still decides.

## Core ideas

### The travel planner

![Round trip](images/fig-1-round-trip.svg)
*You type "Shimla, 15 to 30 January, family". The plan appears on the page. The AI behind it stays hidden.*

A **webhook** is a web address that starts your flow when someone sends data to it. In Class 31 we asked other people's APIs. Now we made our own.

Four settings matter:

| Where | Setting | Why |
|---|---|---|
| Webhook | Method: POST | The website sends data |
| Webhook | Respond: using "Respond to Webhook" | Wait for the AI, don't answer at once |
| AI agent | Fallback model on | If the first model is busy, the second takes over |
| Last step | "Respond to Webhook", not "Webhook" | They look alike in the list |

### Two addresses

![Two addresses](images/fig-2-address.svg)
*The most common mistake of the evening. At least six people pasted the test address.*

### When the page shows raw code

After we asked for a prettier answer, the page showed HTML tags as plain text. The flow was fine. The website didn't know the answer was HTML. Both sides must agree on the **shape** of the answer. Write it down before you build:

`{"success": true, "days": [{"day": 1, "morning": "…", "evening": "…"}]}`

Then the website draws the cards, and the AI only fills in the words.

### The clinic gets an AI helper

![Clinic flow](images/fig-3-triage.svg)
*Each case carries its own status, so the flow knows where it stopped.*

### Test like this

![Pinning](images/fig-4-pin.svg)
*Pin the AI step, and you don't pay each time you fix the step after it.*

The teacher hid one mistake for us: the flow wrote to "AI summary case", but the column was called "AI summary". Names must match exactly here too.

### Corrections

| Said in class | More exact |
|---|---|
| Authentication: none | Fine for one evening. After that, anyone with the address can use up your AI credits. Add a key and a limit |
| Underscores don't work in web addresses | They do. The address just has to match. Hyphens are the usual habit |
| A detailed prompt controls hallucination | It keeps the *look* the same. Facts can still be wrong: check that the restaurant exists |
| Show the AI's HTML on the page | Risky. A bad instruction could slip in code. Send plain data and let the site draw it |

**Remember:** a medical risk score from a general AI model isn't a diagnosis. Use made-up patients only.

## Worked example

### Paste a job post, get three case studies

A classmate went much further, and the design is worth learning:

1. The user pastes a job post. A webhook starts the flow.
2. The flow reads a list of skills from Airtable, so the AI uses those names and doesn't invent new ones.
3. The AI picks three skills. Temperature is 0, so the answer hardly changes.
4. **Is there already a case study for this skill?** Yes: use it. No: write one, save it, and let a person check it.
5. The user gets three case studies. Marking points are saved but not shown.

Step 4 is the clever one. The library grows, and the AI is used less each time.

**Applied to car loans** (my example). A dealer types a customer's question on a page. The flow looks in the approved answers first. If it finds one, it sends it. If not, the AI writes a draft, and an officer approves it before anyone sees it. The next dealer gets it at once.

## Frameworks to reuse

### Agree on this before you build two sides

| Question | Fill this in |
|---|---|
| What does the website send? (field names) | ___ |
| What comes back? (shape, with an example) | ___ |
| What does the page show while waiting? | ___ |
| What does it show if it fails? | ___ |
| Who may call it, and how often? | ___ |
| What must a person approve? | ___ |

### If nothing comes back

1. Is the n8n flow published?
2. Is the address the production one?
3. Open "Executions". Did a request arrive?
4. If yes, which step is red?
5. If all are green, the problem is on the website.

## Self-test

1. What does a webhook do?
2. The flow runs when you test, but the live site gets nothing. Name two likely causes.
3. Why mark a case "Processing" before the AI reads it?
4. Why pin the AI step?
5. Your page shows `<h2>Day 1</h2>`. What's wrong?

### Answers

1. It's a web address that starts a flow when data arrives.
2. The site uses the test address, or the flow isn't published.
3. So that a second run doesn't take the same case.
4. You can fix later steps without paying for the AI each time.
5. The page treats HTML as text. Agree on plain data and let the page draw it.

## Homework from this class

- Make the travel answer look good on the page.
- Run the clinic flow from start to end, without pins.
- Try the other flows from the class folder.

These are in my own n8n and Lovable accounts.
