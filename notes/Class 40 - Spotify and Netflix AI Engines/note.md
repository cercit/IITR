<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/class-40-spotify-and-netflix-ai-engines/ . Share with this credit and link; terms in LICENSE.txt -->

# Class 40: Netflix, Spotify, and how RAG works

11 December 2026 · Arun Nandewal · Portal title: "Case Study: Spotify & Netflix AI Engines"

## The class in one minute

- A Netflix page isn't one algorithm. Each row has its own.
- Good recommendations mix what you love with something new, and say why.
- RAG: find the right pieces of your own papers, add them to the question, then answer.
- How you cut the papers into pieces decides much of the quality.
- Bad papers in, bad answers out. RAG can't fix that.

## Core ideas

### Netflix

Interview question from class: "You have 60 to 90 seconds before the viewer gives up. Improve the page." That time comes from Netflix's own paper of 2015. It also says that recommendations shape about 80% of the hours watched, search the other 20%, and that the whole system saves more than $1 billion a year ([paper](https://gwern.net/doc/reinforcement-learning/exploration/2015-gomezuribe.pdf)).

"Continue watching" is one job. "Top picks for you" is another. Even the picture on a film changes from person to person.

![Netflix numbers](images/fig-1-netflix.svg)
*From a paper by Netflix and university researchers, 2025 ([arXiv](https://arxiv.org/abs/2511.07280)).*

### Spotify

Every Monday, *Discover Weekly* brings 30 songs you haven't played. It uses three clues: **people like you**, **words written about a song**, and **the sound itself**. The last one helps a brand-new song that nobody has played yet.

![Explore, exploit, explain](images/fig-2-eee.svg)
*The idea comes from a Spotify research paper of 2018.*

Why does the business want this? New artists you'd find only there keep you from leaving. In the same way, a clothes site earns more on its own brands.

### RAG, step by step

![RAG](images/fig-3-rag.svg)
*In the demo, live cricket commentary went in. The question found the right ball out of six pieces.*

Why not just paste everything into the prompt? It costs more each time, and the important line gets lost. Why not train the model? It's costly, and next week the facts change.

### Cutting into pieces

![Three ways to cut](images/fig-4-chunks.svg)
*The overlap keeps a thought from being cut in two. In class: about 1 letter in 10.*

### Corrections

| Said in class | More exact |
|---|---|
| Netflix shows 100 items, 96 are useful and 88 are watched. Close that gap | These numbers mean something else. Today's system is 100. An older method gives 96, and a popular list 88. See the picture above |
| Recursive cutting: a new piece at every full stop | It tries big breaks first (paragraphs), then smaller ones, until the piece is small enough |
| Embeddings keep the data secret, since they're only numbers | No. Someone can guess much of the text back from them. Protect them like the papers |
| The latest data always flows in by itself | Only if you build that. When a paper changes, prepare it again and delete the old pieces |
| RAG can't use images | It can, if you turn them into text first, or use a model that reads images |

**Remember:** RAG lowers made-up answers. It doesn't end them. Always ask it to say "I couldn't find it".

## Worked example

### "Improve Netflix's page": my answer in two minutes

1. **Ask first:** which viewer? I take a couple at 10 PM, after work, who can't agree.
2. **Problem:** each of them has a different list. They scroll, and stop.
3. **Idea:** a button "Tonight, for two". Pick two profiles and a time, such as 40 minutes. It shows **three** films with a reason: "Funny like the ones Asha saves, short like Ravi's."
4. **Main number:** share of evenings when something starts within 90 seconds and is watched past half.
5. **Must not get worse:** hours watched in a month, and people who cancel.
6. **Test:** half the homes with two profiles, for four weeks.
7. **Biggest risk:** one person's private taste shown to the other. So hide what's marked private.

**Applied to car loans** (my example). A dealer's app shows ten schemes. *Exploit:* the scheme this dealer uses most. *Explore:* one new scheme that fits this customer. *Explain:* "Because the customer is salaried and pays 20% down." For loans, the reason isn't only nice. It must be true, and a person must be able to check it.

## Frameworks to reuse

### Plan a RAG helper

| Question | Fill this in |
|---|---|
| Which papers, and who keeps them up to date? | ___ |
| Who may see which paper? | ___ |
| How do I cut them? Size, overlap | ___ |
| How many pieces for each question? | ___ |
| What if nothing fits? | ___ |
| 20 test questions with the right page | ___ |

## Self-test

1. What do R, A and G stand for?
2. Why keep a small overlap between pieces?
3. A new song has no plays. Which clue can still recommend it?
4. The leave policy changed yesterday, and the bot tells the old rule. Why?
5. Explore or exploit: a food app shows your usual biryani first?

### Answers

1. Retrieve, augment, generate.
2. So a thought at the edge isn't lost.
3. The sound itself, or words written about it.
4. Nobody prepared the new paper, or the old pieces are still there.
5. Exploit.

## Homework from this class

- Make a table of the three ways to cut text. Post it.
- Close Netflix's gap, with a revenue guess.
- Build a Pinecone assistant on your own papers.

The table and the Netflix answer are done. Pinecone needs my own login.
