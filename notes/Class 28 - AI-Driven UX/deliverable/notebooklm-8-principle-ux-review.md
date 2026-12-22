# UX review: NotebookLM against the 8 AI UX principles (Class 28)

**Product:** NotebookLM, now labelled Gemini Notebook. **Task:** turn my resume and seven pages from my website into an audio resume, a video resume and a mind map.

**Evidence:** my own notebook. The two videos were made on 19 October 2026. The audio and mind map were made on 23 December 2026, when Claude operated the screen for me and noted what it showed. This is one user and one task. It is a review, not a usability study.

## The three problems I'd fix first

1. **It forgot my instruction.** I told it to leave out all company names. The video followed that. The mind map, made in the same notebook, put my employer's name in the second box.
2. **It used an old page without saying so.** My sources were added on 19 October. I retired one of those projects on 14 December, and the mind map still lists it as current.
3. **It overstated me.** The video calls me a "product leader". My resume doesn't. It also illustrates Indian vehicle registration data with a map of the United States.

A resume is the worst place for these. I'm the one who gets asked about it in an interview.

## All eight principles

| Principle | What I saw | Problem | Fix | Metric |
|---|---|---|---|---|
| **Transparency** | Chat answers carry numbered links to the source. The mind map only has a general "View 7 sources" button | I can't see which page a box came from, or how old that page is | Click a box to see the sentence behind it. Show "added 65 days ago" beside each source, with a refresh button | Share of outputs where the user opens a source before downloading |
| **Human in the loop** | Before making audio I could choose format, language, length, sources and focus | After it's made, the menu offers share, rename, download, view prompt, open and delete. There is no "correct this line" | Let me edit the script, then regenerate only that part | Full regenerations per finished output |
| **Progressive disclosure** | Ten output types appear at once, all the same size, two marked "New!" | A first-time user has to work out the difference between a report, a slide deck and an infographic | Show the three that suit the sources, with "more" for the rest | Time from opening the notebook to the first output started |
| **Graceful failure** | In class the instructor hit the daily limit midway through. I had no failure in my own session | The limit shows up when you are already in the middle of the task | Say what is saved, when the limit resets, and what still works | Share of users who come back and finish after hitting a limit |
| **Latency management** | "Generating Audio Overview... Come back in a few minutes" | "A few minutes" could be two or twenty | Give a range based on recent jobs, and show the stage: reading, writing, recording | Share of users who leave before it finishes and never play it |
| **Permission and consent** | It asks before sending notifications, and "Not now" is a clear choice. A usage bar shows how much this will use | The bar has no number, so I can't tell how many I have left | "This uses 1 of your 20 today" | Limit-related complaints per 1,000 users |
| **Contextual memory** | My October chat was still there 65 days later | It remembered the conversation but not the rule I gave in it | Offer to save a rule for the notebook: "Leave out company names in everything?" Keep it visible and removable | Repeated instructions per notebook |
| **Trust through design** | A line at the bottom says it can make mistakes, so double-check | The warning is the same for a study quiz and a resume. Both my videos also have the same title | For anything about a named person, list the claims to confirm before download | Share of outputs edited or deleted within a day |

The numbers inside the suggested messages, such as "1 of 20", are examples of wording. They aren't NotebookLM's real limits.

## Intuitive or intrusive?

- **Intuitive:** mostly yes. Pick a tile, choose options, press Generate.
- **Non-intrusive:** partly. Two promotional banners and a notification request sit above the thing I came to use.

## What I'd ship first

A **"check before you share" step** for outputs about a person. It lists each factual claim with its source and a tick or a cross. Crossing one out regenerates that line only.

- **Main metric:** share of these outputs downloaded without a later correction.
- **Guardrail:** time to download must not go up by more than a minute.
- **Test:** 5 people make a resume video from their own CV. One wrong claim is planted. Count how many catch it with the step and without it.

## Link to my own work

cercit writes a short note for the credit officer about each loan file. The same three failures would be serious there: ignoring a standing rule, reading an old document, or overstating a fact. So each line in that note should point to its document and that document's date.
