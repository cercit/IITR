<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/class-01-introduction-to-product-management/ . Share with this credit and link; terms in LICENSE.txt -->

# Class 01: Product management with AI

13 July 2026 · Prof. Saravana Jaikumar · Portal title: "Introduction to Product Management & the PM Ecosystem"

## The class in one minute

- AI changes a product manager's work in three layers: your own productivity, the knowledge inside the product, and how the product gets built.
- A task-based model is trained for one job. A foundation model is trained once and can do many.
- Keep three words apart: OpenAI is a company, GPT is a model, ChatGPT is a product.
- A language model picks what is likely to come next. Give it more context and the answer changes.
- Building an app is now easy. Knowing what is worth building, and proving it works, is the PM's value.

## Core ideas

### The three layers

The professor uses this framework for the whole course. Each later class fits into one or more of these layers.

![Three layers of PM work](images/fig-1-three-layers.svg)
*Ask who gets the benefit: you, your customer, or the build.*

**Productivity amplifier.** Rewriting an email in ChatGPT is the small version. The bigger one is a system that checks competitors, promotions, sales and customer issues overnight and leaves a pack on your desk. He said about 80% of the daily work could be ready by then. That was an illustration, and you still have to check the pack.

**Product intelligence.** This is the knowledge a product needs to give a useful answer.

**Full-stack creation.** AI can help from the first idea to the live app. One prompt won't do it, though. You decide where the checks go and where a person must approve.

The layers aren't connected parts of a system. They are three ways of looking at the job, and one feature request can touch all three.

**Remember:** intelligence is becoming cheap and common. Knowing how to use it is not.

### What AI does to a product's knowledge

A pet owner enters a pet's breed, age and weight, and the app says what to feed and when to vaccinate. A few years ago the coding was the easy part. The slow part was collecting that knowledge for hundreds of breeds and checking it.

![Pet-care app before and now](images/fig-2-pet-care.svg)
*The slow step goes away. Checking the answer stays your job.*

There's a catch. That knowledge used to set the app apart, because nobody else had put in the work. Now every competitor can ask the same model, so a plain nutrition or meditation app is hard to sell.

**Remember:** if a customer can get the same answer from ChatGPT, your app needs another reason to exist.

### Task-based models

Before foundation models, most business AI was **machine learning**: showing a computer past examples until it finds the pattern. He compared it to a child who calls a cat a dog, gets corrected, and slowly learns the difference.

His example is a PM at a telecom company who has to keep subscribers. What would help most on the first of the month? A list of who is about to leave.

![Offers with and without a prediction](images/fig-3-telecom.svg)
*The model is useful because it tells you whom to act on. The numbers are teaching examples.*

To build it, you feed in past customers with their details (age, income, occupation) and what happened (stayed or cancelled). But it only does this one job. To predict customer lifetime value, you train another model.

**Remember:** start with the action you want to take, then ask for the prediction.

### Foundation models

The next idea was to put everything into one model: websites, books, journals, data sets. It's trained in advance, so you can hand it a new task without training it again.

![Many task models compared with one foundation model](images/fig-4-task-or-foundation.svg)
*Small models still have a place. They are simpler and cheaper to run.*

He gave a sense of scale: 30 to 40 terms in a small prediction model against something like 350 billion in a foundation model. That's why it needs so much computing power. It also has a cut-off date, because it doesn't keep learning by itself.

### Company, model, product

He once watched an interview end early because the candidate called ChatGPT a model. So he covers this in every first class.

![Company, model and product](images/fig-5-company-model-product.svg)
*Names mentioned in July 2026. They change often, so learn the three columns.*

Two that confuse people: **Gemini** is the name of both a model and a product, and **Copilot** is a product that runs on other companies' models. A company can also use someone else's model. Perplexity pays for image models it doesn't make.

**Remember:** ask who made it, which model answers, and what the person opens.

### How a language model answers

It works by **probability**, not by looking up a stored answer. Finish this sentence: a class 5 student walks in, sits down and opens a… Book, school bag and water bottle are all fair guesses.

![Context changes the likely next word](images/fig-6-context.svg)
*The scores were made up in class to explain the idea. Only the ranking matters.*

It also can't tell you where it learned "book", just as you can't. And it explains why the same model answers differently in Claude and in Copilot: each has a different memory of you, so the context is different.

**Remember:** give it context first, then check the facts yourself.

### Choosing and using a model

Test two or three models on your real task and weigh **accuracy and cost** together. The best model at every step gives you a great product that costs too much to run.

| Way to use a model | What it means | Watch for |
|---|---|---|
| API | Your app sends a question to the company's model and gets a reply | You pay per use and never own the model |
| Open model | You download it (Qwen, DeepSeek) and run it yourself | You need strong hardware |
| RAG | Your data stays outside, and the model looks it up when needed | Cheaper than fine-tuning |
| Fine-tuning | You train the model further on your own data | Costs more. His example was Amazon's shopping assistant, Rufus |

## Worked example

### The pet-care app, layer by layer

1. **Need:** the owner of a six-month-old Labrador wants advice for that dog, not dogs in general.
2. **Intelligence:** the app sends the pet's details to a foundation model.
3. **Checks:** guardrails stop wrong or unsafe advice from reaching the owner.
4. **Creation:** AI helps to design, build and test the screens.
5. **Productivity:** each morning the PM gets a summary of customer issues.
6. **The open question:** why would the owner use this app instead of asking ChatGPT? The class left this for later sessions.

**Applied to car loans** (my example). The credit officer's morning pack of new applications is productivity. "What EMI fits my salary?" answered in the app is intelligence. Building the screens is creation. Everyone has general loan knowledge, so the edge is knowing how a dealer, a customer and a credit officer really work together.

## Frameworks to reuse

### Sort any AI idea by layer

| Layer | Fill this in |
|---|---|
| Productivity | My task: ___. What AI prepares: ___. What I check: ___ |
| Intelligence | The user's question: ___. Where the knowledge comes from: ___. The guardrail: ___ |
| Creation | The stage: ___. What AI does: ___. Who approves: ___ |

### Before asking for a prediction model

Fill in five things: the business goal, the date you need the list by, the past data you have, what you will do with the list, and how you'll know it was right.

## Self-test

1. Name the three layers and say who each one helps.
2. Which is right: OpenAI is a model, ChatGPT is a product, or GPT is a company?
3. Why does the telecom PM want the list on the first of the month?
4. What's the difference between RAG and fine-tuning?
5. The same model answers differently in two apps. What do you check first?

### Answers

1. Productivity amplifier (you), product intelligence (your customer), full-stack creation (the build).
2. ChatGPT is a product. OpenAI is the company and GPT is the model.
3. To send offers to the people likely to leave, before they leave.
4. RAG looks up data kept outside the model. Fine-tuning changes the model itself.
5. The context and memory each app is sending along with your question.

## Homework from this class

- In the break: list the companies, their models and their products. The company, model and product picture above covers it.
- Read the slides, the whiteboards and his framework paper once they are shared.

Nothing had to be submitted.
