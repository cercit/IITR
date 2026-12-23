# Cutting text for RAG, and what 1% is worth to Netflix

## 1. Three ways to cut text

| | Fixed size | By natural breaks (recursive) | Parent and child |
|---|---|---|---|
| **How** | Every 500 letters, repeat the last 50 | Paragraphs first, then sentences, then words | Search in small pieces, hand over the big one they belong to |
| **Good** | Simple, quick, same size | Thoughts stay whole | Exact search, and the story around it |
| **Bad** | Cuts words, tables and rules in half | Pieces differ in size. Messy scans have no clear breaks | More to store and set up. Longer prompts |
| **Best for** | Logs, chats, a first try | Articles, notes, most text | Policies, contracts, manuals |
| **Not for** | Contracts | A table: keep each row with its heading | Short FAQs |

**Messy scans:** clean them first. No way of cutting saves a badly read page.

I also built this as [a small tool](https://github.com/cercit/AI-Skills/tree/main/automations): it cuts a text in all three ways and shows which piece a question finds.

## 2. Netflix: what is 1% worth?

**What we know:** 2025 revenue about $45.2 billion ([shareholder letter](https://s22.q4cdn.com/959853165/files/doc_financials/2025/q4/FINAL-Q4-25-Shareholder-Letter.pdf)), over 325 million paid members. That's about $139 for each member in a year.

**What the research says:** going back to an older method would lose 4% of viewing. So today's system is already good. The next win is small, and hard.

**My guess for "Tonight, for two":**

| Step | Number | |
|---|---|---|
| Members | 325 million | Known |
| Kept because of the button | 0.1%, so 325,000 | **My guess** |
| How much longer they stay | Half a year | **My guess** |
| Money | 325,000 × $139 ÷ 2 = **about $23 million** | |

If the guess is 0.05%, it's half of that. So first test the 0.1%, before building it for the world.

## 3. Six of my course notes in a Pinecone assistant

| Question | Answer | Right? |
|---|---|---|
| Do embeddings keep our data secret? | No, much of the text can be guessed back | Yes, with the right file as source |
| What was Spotify's revenue in 2025? | "The search results do not provide information" | Yes, it didn't guess |
| Netflix shows 100, 96 are useful, 88 are watched. How to close that gap? | Says the numbers mean something else, then advises how "to close the gap" anyway | **Half.** There is no such gap |
| My bot gives an old rule. What do I check, and how do I test it? | Delete the old pieces, then a golden set, rules, AI judge, person | Mostly. It mixes up a golden set with an A/B test |

**Lesson:** the bot found the right correction and still followed the wrong question. When a question starts from a wrong fact, the answer should stop there.

*Made with Claude's help, December 2026.*
