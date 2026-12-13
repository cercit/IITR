# Workshop: Agentic AI for PMs: RAG, Dify and MCP
13 December 2026 · Arun Nandewal · Sunday workshop

## The class in one minute

- RAG (retrieval augmented generation) lets an AI answer from your own documents: it finds the relevant pieces first, then answers using only those.
- There are two halves. Prepare the documents once (collect, read, split into chunks, turn into numbers, store), then answer each question (find matching chunks, hand them to the AI, answer).
- The class built both halves in n8n, using each student's own resume as the document and Supabase as the store.
- The rules the agent follows when it retrieves (answer only from the documents, admit when they don't have enough) are the part a PM writes.
- Fast finishers built a second assistant in Dify, an HR policy bot that classifies the question, looks up the policy, reads the tone and escalates urgent cases.
- MCP was in the title but wasn't covered.

## Core ideas

### What RAG is and why PMs need it

An AI model only knows what it was trained on. It doesn't know your company's HR policy or your resume. RAG fixes that without retraining the model. Before answering, the system searches your documents for the passages that match the question, pastes them into the prompt with an instruction such as "base your answer on these", and only then asks the model to answer.

Arun showed Google's diagram of the process in nine steps: five to prepare the documents and four to answer a question. One point in the explainer video confuses many people. The search matches on numbers, but what comes back and goes into the prompt is the original readable text. The model that answers also doesn't have to be the model that turned the text into numbers.

**Remember:** RAG means look it up first, then answer, so the answer is grounded in your data.

### Preparing the documents: collect, parse, chunk, embed, store

Each student put a resume PDF in a Google Drive folder, with a plain file name and no hyphens or "v2". The first n8n workflow then ran four steps:
1. List the files in that folder.
2. Filter to the one file by its exact name.
3. Download it.
4. Extract its text.

Next, the text is cut into chunks of 800 characters, with 100 characters shared between neighbouring chunks so a sentence cut at the edge keeps its meaning. A Gemini embedding model turns each chunk into a list of numbers, and the chunks are stored in a Supabase table called `documents` with four columns: id, content, metadata and embedding.

Arun's rule of thumb: bigger chunks answer faster, smaller chunks answer more accurately. Most of the three hours went on getting accounts and keys right. The hardest step was the embedding model, which kept reporting a mismatch in vector size until Arun switched everyone to n8n's free built-in credit.

**Remember:** split the documents into overlapping chunks, turn each into numbers, store them once.

```mermaid
flowchart LR
  A["Resume PDF<br/>in Drive"] --> B["List, filter,<br/>download"]
  B --> C["Extract text"]
  C --> D["Chunks<br/>800 chars, 100 overlap"]
  D --> E["Embeddings<br/>(Gemini)"]
  E --> F["Supabase<br/>documents table"]
```

### Answering questions: the retrieval prompt

The second n8n workflow is an agent with two things attached: the Supabase store as a search tool, and a Gemini chat model to write answers. It must use the same embedding model as the first workflow, or the numbers won't match. Its instructions say to answer only from the knowledge base, always search before answering, and say plainly when the documents don't contain enough. Arun called this the retrieval prompt and said PMs have to write it for their own use case.

Testing showed why the data matters as much as the code. One resume made of icons and pictures returned nothing but metadata, because there was no text to read. Arun's side lesson: applicant tracking systems at big companies fail on such resumes for the same reason, so keep yours text-based.

**Remember:** the agent is only as good as the text it can retrieve and the rules you give it.

### Dify: a support assistant as a chain of steps

Dify is a visual builder for AI apps. Students uploaded a sample HR policy as the knowledge base, checked that retrieval worked, and then built a chatflow one node at a time. The nodes were:
- a **query classifier**, which works out what kind of question it is;
- **knowledge retrieval**;
- a **tone detector**;
- an **escalation detector**, which hands urgent cases to a person;
- an **output** node.

Each node got a prompt from the exercise guide, and Preview let them test each step. "Too many requests" errors on the free tier are temporary and go away if you wait.

**Remember:** a real support bot does more than retrieve: it sorts the question, reads the mood and knows when to hand over.

```mermaid
flowchart LR
  Q["Employee question"] --> C["Query classifier"]
  C --> K["Knowledge retrieval<br/>HR policy"]
  K --> T["Tone detector"]
  T --> X{"Urgent?"}
  X -- yes --> H["Escalate to a person"]
  X -- no --> O["Answer"]
```

## Worked example

Ask the finished agent "what skills are listed in my resume?". The question becomes numbers using the same Gemini model, Supabase returns the closest 800-character chunks as text, the agent adds them to the prompt under its rules, and Gemini lists only the skills those chunks mention. If the resume was image-only, the search returns nothing useful and the agent should say so instead of making up skills.

Applied to car loans: a credit officer at cercit could ask "what is the maximum FOIR for a salaried applicant?" and get the answer from the credit policy manual, with the clause quoted. The manual should be chunked by clause so that a rule isn't split in half. The retrieval prompt would say to answer only from the policy, cite the clause, and pass anything ambiguous to the credit head. The assistant explains the policy; the rules engine still makes the decision.

## Frameworks to reuse

| Phase | Step | What the class used |
| --- | --- | --- |
| Prepare | Collect | Resume PDF in a Drive folder |
| Prepare | Parse | List → filter → download → extract |
| Prepare | Chunk | 800 characters, 100 overlap |
| Prepare | Embed | Gemini embedding model |
| Prepare | Store | Supabase `documents` table |
| Answer | Retrieve | Same embedding model, similarity search |
| Answer | Generate | Gemini chat model under the retrieval prompt |

## Self-test

1. What does RAG add to a normal AI answer?
2. Does the search hand the AI numbers or text?
3. What chunk size and overlap did the class use, and what's the trade-off?
4. Why must both workflows use the same embedding model?
5. What are the five steps in the Dify chain?

### Answers

1. It first finds the relevant passages in your own documents and makes the AI answer from them.
2. Text. The numbers are only used to find the matches.
3. 800 characters with 100 overlap; bigger chunks are faster, smaller ones more accurate.
4. Different models produce numbers of different sizes and meanings, so a search across them fails.
5. Query classifier, knowledge retrieval, tone detector, escalation detector, output.

## Homework from this class

Sameer's to do. These are not done for you.

- Rebuild both n8n workflows from the recording with your own resume, and check that the chunks appear in Supabase.
- Rewrite the retrieval prompt for a different document set, such as a policy PDF, and test a question it can't answer.
- Build the Dify HR assistant to the end and test one urgent message to see that it escalates.
- Try a cercit version: load a synthetic credit-policy PDF and ask three rule questions.
- Post the build on LinkedIn with a short case study and link to the workflow on GitHub.
- Read up on MCP separately, since the workshop didn't cover it.
