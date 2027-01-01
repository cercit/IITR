<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/class-23-ai-foundations-for-pms/ . Share with this credit and link; terms in LICENSE.txt -->

# Class 23: What AI is, and what an AI PM does

28 September 2026 · Arun Nandewal, with Rohit · Portal title: "AI Foundations for Product Managers"

## The class in one minute

- AI is a wide field. ChatGPT-style AI is one small part of it.
- Use the cheapest method that solves the problem well enough.
- A transformer can also sort, suggest and predict. It doesn't have to write.
- Passing for a human (the Turing test) isn't the same as general intelligence (AGI).
- An AI PM is judged by what they've built and tested, not by the tools they name.

## Core ideas

### AI inside AI

![AI, machine learning, deep learning, generative AI](images/fig-1-nested.svg)
*Every generative model is AI. Most AI isn't generative.*

Machine learning learns in three ways:

| Way | How | Example |
|---|---|---|
| Supervised | You show examples with the right answer | "This mail is spam, this one isn't" |
| Unsupervised | You give data with no answers. It finds groups | Customers who buy alike |
| Reinforcement | It tries, and gets a reward or a penalty | A robot learning to walk |

You already use a lot of it:

| Kind | In daily life |
|---|---|
| Reading text in pictures | FASTag cameras, KYC papers |
| Finding objects | Cleaning robots, driver-assist in cars |
| Knowing faces | DigiYatra, Google Photos |
| Speech | Alexa, call transcripts |
| Feeling in text | Is this review happy or angry? |

### Cheapest first

Arun gave someone ₹50 to buy milk. Coming back with milk and a ₹10 chocolate is fine. Coming back with an iPhone isn't. Your CEO thinks the same way about AI.

![Start cheap](images/fig-2-ladder.svg)
*Times are rough. Calling a ready LLM is quick to start, but you pay every time it's used.*

One question helps: does the answer need **new** text or pictures? If not, you probably don't need generative AI.

### One design, four jobs

![What a transformer can do](images/fig-3-transformer-uses.svg)
*"We use a transformer" doesn't mean "we use ChatGPT".*

### Turing test and AGI

![Turing test and AGI](images/fig-4-turing-agi.svg)
*Arun remembers AGI as GACC: general, adaptable, common sense, creative.*

One well-known test for general thinking is [ARC-AGI](https://arcprize.org): small picture puzzles with no instructions. The class tried one together and lost. People don't agree on what AGI means, so be careful when a company says it has it.

A **benchmark** is a set of test questions. Models can be trained to do well on one, so the test makers keep changing them.

### Three kinds of AI PM

![Three kinds of AI PM](images/fig-5-three-pms.svg)
*Arun's pay ranges: 6–8 lakh for the first, 15–40 for the second, 60–80 for the third. That's his view, not a survey.*

Most people who write "AI PM" on LinkedIn are in the first group, he said. To move to the second, learn these words by using them: **golden set** (questions with the answers you'd accept), **evals** (tests that score the model), **traces** (a record of each step), **fine-tuning**, model choice.

What if your company doesn't build AI? Choose a new tool, ask an AI for five free project ideas in your field, and build one over a weekend. Show it at work. That's how Arun got his own team to try a new way of building.

| Role | Main question |
|---|---|
| Product manager | What should we build, and why? |
| AI engineer | How do we build it, and keep it working? |

### Corrections

| Said in class | More exact |
|---|---|
| A transformer is many CNNs and RNNs in parallel | It's a different design. It replaced them for text because attention looks at all words at once |
| Generative AI is part of language processing | They overlap. Models that make pictures or music are generative too |
| Sorting reviews into happy and sad is generation, and unsupervised | It's **classification**. It's usually trained with labelled examples |
| Machine learning has two types | Reinforcement learning is usually counted as a third |

## Worked example

### Uber: when will the car arrive?

[Uber wrote about this](https://www.uber.com/blog/deepeta-how-uber-predicts-arrival-times/) on its engineering blog.

1. **Problem.** The map gives a time. It's often a little wrong. Fares, matching and food delivery all depend on it.
2. **First answer.** A map-based estimate, corrected by ordinary machine learning.
3. **Next.** They compared seven kinds of neural network.
4. **Choice.** A lighter kind of transformer. It was accurate, and fast enough to answer in a few milliseconds.
5. **What it does.** It doesn't replace the map. It predicts **how wrong** the map's time will be, and corrects it.

What a PM learns: they kept the part that worked, fixed the gap, compared options, and speed was part of the choice. No text was generated anywhere.

**Applied to car loans** (my example). Four jobs, four tools:

| Job | Tool |
|---|---|
| Is the loan above 90% of the car's price? | A rule |
| How likely is this buyer to miss payments? | Machine learning on past loans |
| Read a scanned salary slip | Deep learning that reads documents |
| Explain the decision in simple words | An LLM, with a person checking |

If someone wants an LLM for the first one, that's the iPhone.

## Frameworks to reuse

### Do we need AI, and which kind?

| Question | Your answer |
|---|---|
| What's the problem, and what does it cost today? | ___ |
| Could a rule solve most of it? | ___ |
| Do we have past examples with right answers? | ___ |
| Do we need new text or pictures? | ___ |
| How good and how fast must it be? | ___ |
| Cheapest option that passes | ___ |

## Self-test

1. Put these from widest to narrowest: deep learning, AI, generative AI, machine learning.
2. Spam filter: does it generate anything?
3. What does the Turing test check?
4. Why did Uber care about milliseconds?
5. What does an AI PM measure that an ordinary PM may not?

### Answers

1. AI, machine learning, deep learning, generative AI.
2. No. It puts mail into two groups.
3. Whether a judge can tell a machine from a person in a chat.
4. The time is needed for every request, while people wait.
5. How often the model is right, its cost and its speed, using a fixed set of test questions.

## Homework from this class

- Collect AI PM job posts, list the skills they ask for, and mark your gaps.
- Write your own crawl, walk, run plan.
- Make your own map of where you see each kind of AI.

I went through nine job posts, most of them in lending.
