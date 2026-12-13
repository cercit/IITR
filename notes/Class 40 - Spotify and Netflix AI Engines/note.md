# Class 40: Spotify and Netflix AI Engines, and RAG
11 December 2026 · Arun Nandewal · Academic Session 40

## The class in one minute

- Netflix's home page is many recommendation models, one per row, plus personalised thumbnails and descriptions, all tuned for a viewer who decides within 60–90 seconds.
- Spotify's weekly playlist of 30 new songs is how it finds the listeners with real taste; Arun framed it as exploit, explore, explain.
- LLMs only know what they were trained on. Patching that through uploads, prompts, retraining or fixing answers afterwards doesn't scale.
- RAG (retrieval-augmented generation) finds the few relevant pieces of your own data, adds them to the prompt and then answers, with sources.
- Building it means collecting, converting to text, chunking, embedding, storing, retrieving and generating; chunk size and overlap are the key tuning choices.

## Core ideas

### Netflix: a page of many models

The setup Arun gave, which he said came from a Google L6 interview: viewers spend 60–90 seconds on the home page before giving up, about 80% of viewing comes from recommendations, and better personalisation was worth around $1 billion a year. What would you do?

Classmates suggested short trailer-style reels by genre, top-three picks, regional ratings and vernacular content. Arun shared a stronger candidate's ideas: let viewers create their own ending, cut 30-second clips from the parts of a show that are trending as memes, and generate descriptions and banners for each viewer instead of static posters. He asked why almost nobody in class reached for generative AI.

What Netflix does, as he described it: every row on the home page is a separate model with its own team and PM, a foundation model launched in 2025 sits on top, and thumbnails and descriptions change by viewer and context and are A/B tested. The open problem he left: of 100 recommended items, 96 are seen as useful but only 88 get watched. Closing that gap, with a revenue case, is the kind of question to expect in interviews.

**Remember:** question why each part of a product behaves as it does; usually there is a separate model and team behind it.

### Spotify: exploit, explore, explain

Every Monday Spotify serves 30 songs you haven't heard. Arun said 70% of listeners saved at least one and 40 million came back the next week in the first year. Behind it are collaborative filtering (people who play the same tracks), language models that read how music is described online, and audio models that analyse the sound itself and tell lyric-listeners from music-lovers.

His framework: exploit the masses, who pay for premium; explore by showing unfamiliar music to find the few with real taste; explain by asking that group what comes next, so Spotify can find and sign artists early. He compared it to fashion, where fashion weeks set trends, fast followers copy them within a year and the mass market follows after that.

**Remember:** the users who shape the next product are rarely the ones who generate most of today's revenue.

### Why plain LLMs fall short

Arun had the class ask an LLM which school a classmate went to. It named the wrong college and offered an unrelated doctor. Models have fixed knowledge, limited context and fill gaps by guessing.

You could feed the data in at three points. At the input, by uploading files or pasting facts into every prompt: repetitive and risky. In the model, by retraining (costly, and knowledge changes) or growing fine-tuning instructions (they bloat, go stale and raise token cost). At the output, with code or scrapers that patch the answer: you can't code for everything and the answer reads broken.

**Remember:** adding knowledge by retraining or giant instructions breaks as soon as the facts change.

### What RAG does

RAG retrieves the relevant facts from your own store, augments the prompt with them, then generates. A good RAG system keeps data current, stays accurate, uses few tokens because only relevant chunks are sent, and earns trust by citing sources.

In the demo, Arun pasted live cricket commentary; it was split into six chunks, and for "who got Candler out?" only the one relevant chunk was used to answer "dismissed by Rana".

```mermaid
flowchart LR
  S["Sources"] --> P["Parse to text"] --> C["Chunk"] --> E["Embed"] --> V["Vector DB"]
  Q["Question"] --> R["Retrieve top-k"]
  V --> R --> A["Prompt + sources"] --> G["Answer with citations"]
```

On the RAG playground, retrieving the top two of 10,000 documents used about 753 tokens. Sending everything every time would blow the cost up. Without a "cite your sources in brackets" line in the retrieval prompt, the answer carries no citations.

**Remember:** retrieve, augment, generate, and always ask for citations.

### Chunking choices and limits

Large chunks are quicker but less precise; small chunks are precise but slower and need more storage. Overlap, the text shared between neighbouring chunks, keeps meaning from being cut mid-thought; Arun's rule of thumb is about 10% (500-character chunks, 50 overlapping).

Three strategies: fixed character (every N characters), recursive character (split at natural breaks like full stops) and parent-child (a hierarchy, such as match, team, bowler, overs, so a question about one bowler pulls only her overs).

Limits: retrieval adds delay; bad data gives bad answers; duplicates pile up unless removed; images and video aren't parsed; and RAG can't spot personal data, so whoever uploads must remove it. RAG reduces hallucination rather than causing it.

```mermaid
flowchart TD
  M["Match"] --> I["India"]
  I --> B1["Sneh Rana"]
  I --> B2["Kranti"]
  B1 --> O1["Over 1"]
  B1 --> O2["Over 3"]
  B2 --> O3["Over 2"]
```

**Remember:** small chunks with about 10% overlap, and clean the data before it goes in.

## Worked example

Yeshvi built a no-code RAG assistant live on Pinecone. She created an account, saved the API key, created an assistant, uploaded a document as text only (multimodal parsing would create extra chunks and cost), and asked questions about it. One file became five chunks; answers pointed to the exact page and line. Pinecone handles chunking, embedding and storage and charges for all of it. Dify, a low-code tool, lets you control chunking and storage; n8n makes you build each step yourself. Those two builds moved to the Sunday workshop.

Applied to car loans: a credit team could index its lending policy, product notes and RBI circulars. A credit officer asks for the maximum loan-to-value for a self-employed buyer of a new car and gets the answer with the policy clause cited. Parent-child chunking (policy, product, segment, rule) fits, the index must refresh when policy changes, and applicant files with personal data stay out.

## Frameworks to reuse

| Decision | Options |
| --- | --- |
| Sources | Files, web, APIs, live feeds |
| Chunking | Fixed, recursive, parent-child; about 10% overlap |
| Store | Pinecone, Supabase or another vector database |
| Retrieval | Top-k and a retrieval prompt asking for citations |
| Hygiene | Remove duplicates and personal data; refresh on change |

## Self-test

1. Why is each row on Netflix's home page handled separately?
2. What are exploit, explore and explain in Arun's Spotify framework?
3. Why is fine-tuning a poor way to add facts that change?
4. List the RAG preparation steps.
5. What does chunk overlap protect against?

### Answers

1. Each row is its own model with its own team, inputs and outputs.
2. Earn from the mass of users; find the few with real taste; ask them what comes next.
3. The instructions keep growing, go out of date and raise token cost.
4. Collect, parse to text, chunk, embed, store in a vector database.
5. Meaning being cut off at chunk boundaries.

## Homework from this class

Sameer's to do. These are not done for you.

- Make a table of fixed, recursive and parent-child chunking with pros, cons and best use cases, and turn it into this week's LinkedIn post.
- Write how you would close Netflix's gap between 96 items seen and 88 watched, with a revenue estimate.
- Build a Pinecone assistant on your own text documents.
- Get n8n and a vector database account ready, and join the Sunday 12–3 PM workshop.
- Fill in the feedback poll.
