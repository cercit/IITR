<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/class-20-capstone-and-llm-fundamentals/ . Share with this credit and link; terms in LICENSE.txt -->

# Class 20: The HireMate project, and how an LLM works

18 September 2026 · Arun Nandewal · Portal title: "S1 Capstone Project Briefing"

## The class in one minute

- The mini project: plan the launch of HireMate, an AI app for practice interviews.
- An LLM (large language model) writes one small piece of text at a time.
- It turns your words into numbers, looks at how they relate, and picks a likely next piece.
- **Temperature** sets how adventurous that pick is. It doesn't decide what's true.
- The idea behind all this is a 2017 Google paper: "Attention Is All You Need".

## Core ideas

### The mini project

You're the PM of a small company with little money and six months.

![The HireMate brief](images/fig-5-hiremate.svg)
*It isn't graded. It's practice for the final capstone, and a good portfolio piece.*

Arun's advice, in short:

- Choose **one** type of user. "A child who belongs to everyone belongs to no one."
- Most people answer "subscription" without thinking. Who else could pay: a college, an employer, only people who get the job?
- Don't give your main feature away. Give something smaller, like a resume check.
- Build what you'd use yourself.

### What happens when you send a prompt?

![Six steps for each next word](images/fig-1-steps.svg)
*Every word you see has been through all six steps.*

### 1. Tokens

A model can't read letters. It cuts text into **tokens**: whole words, parts of words, or signs. Each one has a number. You also pay by the token.

### 2. Embeddings

Each token becomes a long list of numbers, called an **embedding**, that holds its meaning. Words with similar meanings get similar numbers. Think of a map where related words live close by.

![A map of meaning](images/fig-2-meaning-map.svg)
*In class, some placed "desert" with food and others with places. More words around it settle the question.*

### 3. Position

"Dog bites man" and "man bites dog" have the same words. **Positional encoding** tells the model the order.

### 4. Attention

![Attention](images/fig-3-attention.svg)
*The same word, two meanings. The words around it decide.*

Older models, called recurrent neural networks, read one word after another and forgot the start of a long text. The **transformer** looks at all the words at once. That's a lot of sums at the same time, and Nvidia's chips are good at it. That's a big reason the company grew so much. (They aren't the only ones. Google makes its own chips, called TPUs.)

The **context window** is how much text the model can look at in one go. Arun compared it to the RAM in your phone.

### 5 and 6. Scores, temperature and the pick

The model gives every possible next token a score. **Softmax** turns the scores into chances that add up to 100%. Then it picks one.

![Temperature](images/fig-4-temperature.svg)
*"I need a cup of…" The scores are the same each time. Only the temperature changes.*

| Use a low temperature | Use a higher temperature |
|---|---|
| Reading bills, sorting requests, code | Slogans, stories, many ideas |

### Corrections

Some class explanations were simplified so far that they became wrong. In an interview, use the right-hand side.

| Said in class | More exact |
|---|---|
| Low temperature means factual | It means predictable. A wrong answer can come out the same way every time |
| Positional encoding is where a word is stored on the meaning map | That's the embedding. Position is the word's place in the sentence |
| Attention looks through the whole internet | It looks at the text in the context window. What it learned earlier is inside the model as numbers |
| A context window is 1,20,000 characters | It's counted in tokens, not characters |
| Reasoning tokens cost less than output tokens | Most companies charge "thinking" at the same price as output |

**Remember:** a model predicts likely text. Likely and true are often the same, but not always.

## Worked example

### Explain it to your family

The homework was to explain this to four or five people. Here is a version without hard words:

"It's like the phone keyboard that suggests your next word, but trained on a huge amount of text. You type a question. It cuts it into pieces and turns them into numbers. It checks which words matter to each other. Then it asks: what usually comes next? It adds one piece and asks again, very fast. It isn't looking the answer up. So it can sound sure and still be wrong."

Try this too, if you like numbers. The scores for three words are 2, 1 and 0. Softmax gives 67%, 24% and 9%. At temperature 0.5, the first rises to 87%. At 2, it falls to 51%.

**Applied to car loans** (my example). Use a low temperature to read a salary slip, so the same slip gives the same result. That still doesn't make it right. Check the amount against the bank statement, and send unclear slips to a person.

## Frameworks to reuse

### Before you use an LLM in a product

| Question | Your answer |
|---|---|
| What goes into the context, and does it fit? | ___ |
| Same answer each time, or new ideas? | Temperature ___ |
| How will we know if the answer is wrong? | ___ |
| Who checks when it's unsure? | ___ |
| Tokens per request × price | ___ |

### Words from Arun's quiz

| Short form | Meaning |
|---|---|
| GPT | Generative pre-trained transformer |
| RAG | Retrieval-augmented generation: fetch documents first, then answer |
| RLHF | Reinforcement learning from human feedback: people compare answers, and the model learns |
| HITL | Human in the loop: a person checks or decides |

Hugging Face is a site where people share open models and data. And a chat doesn't change the model while you use it, though a company may train on chats later if its terms allow.

## Self-test

1. What is a token?
2. Why does the model need to know the order of words?
3. What does attention do?
4. Your invoice reader makes the same mistake each time at temperature 0. Why?
5. Why choose one user group for HireMate?

### Answers

1. A small piece of text with its own number.
2. The same words in another order can mean something else.
3. It lets each word use the other words in the text to find its meaning.
4. Low temperature makes it consistent, not correct. Improve the prompt or the input, and add a check.
5. Price, channels and features all depend on who it's for.

## Homework from this class

- Write the HireMate launch strategy as a PDF.
- Explain how a transformer works to four or five people.

My HireMate is for freshers who want bank and lending jobs, because I know that field.
