<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/class-35-ai-safety-privacy-and-risk/ . Share with this credit and link; terms in LICENSE.txt -->

# Class 35: Private data, made-up facts, and how to check AI

16 November 2026 · Sarvana Jaikumar · Portal title: "AI Safety, Privacy & Risk Assessment Workshop"

## The class in one minute

- Before you upload a company file, ask: which plan is this, and what does its contract say?
- For more privacy, keep the papers in your own store. For the most, run the model yourself too.
- AI picks likely words. So it can be wrong and sound sure.
- Better prompts help. A system with separate checkers helps more.
- AI never makes risk zero. A person stays responsible.

## Core ideas

### Keep the data private

![Three ways](images/fig-1-privacy.svg)
*You can mix them: private papers with your own model, simple writing with a business plan.*

Private isn't only names and phone numbers. It's also plans, prices and ideas not yet public.

Personal plans often have a switch for "don't train on my chats". Business plans promise it in the contract. Writing "please don't use my data" in the chat changes nothing.

### RAG, as told in class

Someone at a big firm asks a stranger about the firm's leave policy. The stranger can only guess. Now the firm gives him a shelf with all its policies: "Look here, answer, and don't take it home." That's RAG: **find the right pages, then answer from them.**

### Why it makes things up

![Next word](images/fig-2-next-word.svg)
*This is called hallucination.*

A model also stops learning on some date, its **cutoff**. In class, the same question about a recent event failed with web search off and worked with it on. If your app needs today's facts, switch search on, or give it the facts.

### Prompt, RAG, fine-tuning

![Coffee maker](images/fig-3-coffee.svg)
*The coffee story is from class. The yellow rule is mine.*

### Build the checks into the system

![Review panel](images/fig-4-panel.svg)
*In the live demo, the fact checker stopped the first draft: its sources didn't support the claim.*

After every rewrite, the whole panel looks again. A fix can bring a new mistake. The system also checks "Did I say this before?" and "Does it fit my views?"

### Corrections

| Said in class | More exact |
|---|---|
| Jupiter has the most moons, 146 | It's Saturn, with 293 confirmed moons in August 2026 ([NASA](https://science.nasa.gov/saturn/moons/)). 146 was Saturn's own count in 2023, not Jupiter's |
| With such a system, the risk is close to zero | Lower, not zero. If all checkers use the same model, they can miss the same thing |
| Claude Opus has 700 billion to a trillion parameters | Anthropic doesn't publish this. It's a guess |
| Let the system post to LinkedIn by itself | LinkedIn's rules don't allow bots that post through the browser. Let it write, and post yourself |

**Remember:** the moon mistake is the best example of the class. A confident answer from anyone, person or AI, needs a source.

## Worked example

### A policy helper for an office (invented)

Staff ask: "How many days of leave can I carry forward?" Follow one question:

| Step | What can go wrong | The check |
|---|---|---|
| 1. A person asks | Types a colleague's private details | Warn, and hide IDs before sending |
| 2. System finds pages | Finds last year's policy | Only current papers in the store, with dates |
| 2. (also) | Finds a page this person may not see | Search only what this person may open |
| 4. Model answers | Adds a rule that isn't there | Answer only from the pages, show the page number |
| 5. Nothing found | It guesses | "I couldn't find it. Ask HR at ___" |
| 6. Log is kept | Logs hold private questions | Delete after a fixed time |

**Applied to car loans** (my example). A dealer asks for the lowest rate. The answer must come from today's rate sheet, with its date. If the sheet is older than a day, the helper says so and doesn't quote. Customers' files never go to a public AI chat.

## Frameworks to reuse

### Before you paste anything into an AI tool

| Question | Answer |
|---|---|
| Whose data is it? | ___ |
| Which plan, and does it train on my data? | ___ |
| Where is it kept, and for how long? | ___ |
| Would I be fine if this got out? | ___ |
| Can I take the names and numbers out first? | ___ |

### Build a checker

One checker, one job. Give it: what to check ___ · what to compare with ___ · what to answer: yes, or no with the exact line · what happens on "no" ___ · how many rounds before a person is called ___.

## Self-test

1. Why is a business plan safer than a personal one?
2. Rates change every week. RAG or fine-tuning?
3. What is a cutoff date?
4. Why should the whole panel check again after a small fix?
5. Three checkers, same model. What's the weak point?

### Answers

1. The contract says your data won't train the model.
2. RAG. You change the sheet, not the model.
3. The day the model's knowledge stops.
4. A fix can add a new mistake.
5. They can share the same blind spot. Use a real source, another model or a person.

## Homework from this class

No homework was set. For practice, the office policy helper is worked out above.
