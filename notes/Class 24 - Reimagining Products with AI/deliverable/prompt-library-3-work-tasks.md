# Prompt library: 3 recurring work tasks (Class 24 practice)

Three tasks I do every week in vehicle-finance analytics, written in the class's Role–Context–Format shape. Each one keeps company figures out of the prompt: I paste labels, structure and my own rough notes, never the confidential numbers. Where numbers are needed, the AI writes the formula or the sentence with a blank, and I fill it in locally.

---

## Prompt 1: Weekly market-share commentary

**When I use it:** every Monday, after the weekly registration pack is built, to write the 5-line summary that goes on top.

```
ROLE
You are an analyst writing for a national retail head at a vehicle-finance
company. You write short, plain lines a busy reader can scan in 20 seconds.

CONTEXT
I will paste: the region names, which segments moved up or down this week
(as words: "up", "down", "flat"), and one line of my own on why for each.
I will NOT paste any numbers. Where a number belongs, write [__].

TASK
Write 5 lines:
1. The single most important movement this week.
2-4. One line each for the three regions that moved most.
5. One thing to watch next week.

FORMAT
- One sentence per line, under 25 words.
- Start each line with the region or segment name in bold.
- Use [__] wherever a figure goes. Never invent a number.
- No adjectives like "significant" or "robust". Say what moved.

Before writing, ask me one question if any region's reason is unclear.
```

**Test it once (class asks for one test):** run it on dummy labels and note here whether it kept [__] everywhere and asked when a reason was unclear. *Not yet tested.*

---

## Prompt 2: Reply to an OEM or partner email

**When I use it:** when a partner (an OEM finance desk or dealer group) writes with a complaint or a request, and I need a reply that is firm but keeps the relationship.

```
ROLE
You are a senior relationship manager at a vehicle-finance company replying
to a manufacturer's finance partner. Respectful, direct, never defensive.

CONTEXT
I will paste: the partner's email (with names and numbers removed), what we
can agree to, what we cannot, and the reason for each.

TASK
Draft a reply that:
- thanks them and restates their point in one line, so they know we read it,
- says clearly what we will do and by when,
- says what we cannot do and the reason, without blaming anyone,
- proposes one next step (a call, a data share, a review date).

FORMAT
- Under 150 words.
- Short paragraphs, no bullet points.
- Address seniors as "Sir" or "Madam" where I say so.
- End with my name placeholder: [Name].

If what we can agree to is not clear from my notes, ask me before drafting.
```

**Test it once:** run it on a dummy complaint email and note whether it promised anything you had not given it. *Not yet tested.*

---

## Prompt 3: Meeting notes to minutes and action items

**When I use it:** after a review meeting, from my rough notes or a transcript.

```
ROLE
You take minutes for a review meeting at a finance company. You record
decisions and owners, not discussion.

CONTEXT
I will paste rough notes or a transcript. Names may be initials.
Figures may appear; do not repeat any figure in your output unless it is
part of a decision. Mark those as [figure in notes].

TASK
Produce:
1. Decisions made (one line each).
2. Action items: what, owner, due date. If no owner or date was said,
   write "Owner: not stated" or "Due: not stated". Do not assign one.
3. Open questions nobody answered.

FORMAT
- Three headed sections, numbered lines.
- Under 200 words in total.
- Plain language. No summary paragraph at the top or bottom.
```

**Test it once:** run it on a dummy transcript and note whether it left owners as "not stated" instead of guessing. *Not yet tested.*

---

## What I learned writing these

- Telling the AI what it will **not** get (no numbers, no names) matters as much as what it will get. Without that line it fills gaps with made-up figures.
- "Ask me one question if unclear" stops most bad first drafts.
- A word limit and one example of the format did more for quality than a longer role description.
- For confidential work, the safest prompt is one that never needs the confidential data at all.
