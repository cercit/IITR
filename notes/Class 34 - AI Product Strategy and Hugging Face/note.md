<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/class-34-ai-product-strategy-and-hugging-face/ . Share with this credit and link; terms in LICENSE.txt -->

# Class 34: AI product strategy, and Hugging Face

13 November 2026 · Arun Nandewal · Portal title: "Workshop: Build-along: Complete & Ship Your AI App"

## The class in one minute

- AI can be hidden inside a product, added to it, or be the product itself.
- Adding AI? Use the trust and users you already have, and don't change how they work.
- Building AI-native? Let people steer, try again, and be remembered.
- The price must cover heavy users too.
- On Hugging Face, read the licence before you fall in love with a model.

**About the title.** The build was finished in Class 33. This class was about strategy and Hugging Face.

## Core ideas

### Embedded, added, native

![Three types](images/fig-1-three-types.svg)
*Quick test: take the AI away. What's left?*

The edges aren't sharp. The teacher put Notion AI in two groups. Use the test and explain your answer.

### Added or native?

![Added and native](images/fig-2-added-native.svg)
*A startup can't win on users and trust. A big company can't easily throw its old screens away.*

Same feature, right and wrong place: making a picture fits PowerPoint. Inside a Word report, few people want it.

### Pricing: the Copilot story

![Four prices](images/fig-3-pricing.svg)
*Each AI answer costs money. One heavy user can eat the profit from ten light ones.*

### Hugging Face

![Choosing a model](images/fig-4-hugging-face.svg)
*Think of it as a big public library of models.*

A **base** model only continues text. An **instruct** model follows what you ask. For an app, you usually want the second.

### Corrections

| Said in class | More exact |
|---|---|
| MIT and Apache licences need a payment for business use | Both allow free business use. Keep the licence note with it. Other licences do have limits |
| ZeroGPU runs on your own computer | It uses shared computers at Hugging Face |
| NVIDIA acquired Hugging Face | It announced the deal in September 2026, for about $12.9 billion ([NVIDIA](https://blogs.nvidia.com/blog/2026/09/03/nvidia-to-acquire-hugging-face/)). I couldn't confirm that it has closed |

## Worked example

### Two model cards, read on 23 December 2026

| | Qwen3-0.6B | gpt-oss-20b |
|---|---|---|
| Made by | Qwen (Alibaba) | OpenAI |
| Size | 0.75 billion parameters | 20.9 billion |
| Licence | Apache 2.0 | Apache 2.0 |
| Likes | 1,889 | 5,362 |
| Downloads shown | 277.7 million | 116.2 million |

The small one has far more downloads, and the big one has more likes. So one number alone tells you little. I'd use the small one for sorting short messages on a laptop, and the bigger one for writing answers. But only after a test on my own examples.

**Applied to car loans** (my example). *Embedded:* a check that spots a blurred salary slip. *Added:* a button "What's missing in this file?" *Native:* a dealer just writes "Customer wants a Swift, salaried, 20% down", and the file builds itself, with questions. Start with the first two. They're useful tomorrow, and no one has to learn a new screen.

## Frameworks to reuse

### Added or native: five questions

| Question | Your answer |
|---|---|
| Do we already have the users and their trust? | ___ |
| Does the job have fixed steps, or does it change each time? | ___ |
| Can a wrong answer be corrected cheaply? | ___ |
| Does it get better if it remembers the user? | ___ |
| What does one heavy user cost us in a month? | ___ |

### Model card check

Task ___ · licence ___ · size ___ · languages ___ · last updated ___ · my 10 test examples: ___ right

## Self-test

1. Netflix without its AI still plays films. Which type is it?
2. Give two principles for adding AI to an existing product.
3. Why is one flat price risky for an AI feature?
4. You want a model for your company. What do you check before quality?
5. Base or instruct: which one for a chat app?

### Answers

1. Embedded.
2. Use the users and trust you have. Don't change how people work.
3. Each answer costs money, so heavy users can cost more than they pay.
4. The licence.
5. Instruct.

## Homework from this class

- Redesign a product as AI-native, with a PRD.
- Try a Space on Hugging Face and save what it makes.

I chose mParivahan, the government's vehicle app, because closing a car loan doesn't end at the bank.
