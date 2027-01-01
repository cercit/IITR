<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/class-22-capstone-mentoring-and-image-models/ . Share with this credit and link; terms in LICENSE.txt -->

# Class 22: Project reviews, and how AI makes pictures

25 September 2026 · Arun Nandewal · Portal title: "S1 Project Workshop: Comprehensive Mentoring"

## The class in one minute

- Three students showed their HireMate work. The strong ones had real users and numbers.
- Early image models could only name a picture. Today's can make one.
- A GAN is a forger against an inspector. Diffusion starts with noise and cleans it.
- A good picture prompt says who, what, feeling, place and how it's shot.
- For many PMs, the harder job is finding fake pictures, not making them.

## Core ideas

### What the project reviews taught

Before you submit, check that you have all of these:

- One clear customer, and how many of them there are.
- What competitors do, and why that isn't enough.
- The path from 0 to 1,000, to 5,000, to 10,000 users.
- The MVP and the price.
- What you learned from real people, even when it proved you wrong.

I showed my own version in this class. In my survey, one of my guesses failed: I expected field staff to want practice in Hindi or a local language, but most chose English. That's worth saying out loud. Only 14 people finished the survey in the end, so it's a hint, not proof.

### From naming to making

![How image models changed](images/fig-1-timeline.svg)
*Years are rough. The older kinds are still in daily use.*

### GANs: a forger and an inspector

GAN stands for generative adversarial network. "Adversarial" means the two parts work against each other.

![A GAN](images/fig-2-gan.svg)
*In class, three students played this as a drawing game.*

Weak points: it can be slow or hard to train, and it copies its examples. If most animal memes are cats and dogs, you won't get a cow.

### Diffusion: cleaning up noise

![Diffusion in four steps](images/fig-3-diffusion.svg)
*In training, the model sees good pictures being covered in noise. It learns to undo that.*

| | GAN | Diffusion |
|---|---|---|
| How | Forger and inspector | Remove noise, step by step |
| Making one picture | Very fast | Slower, many steps |
| Variety | Often less | More |
| Often used for | Faces, swaps | Pictures from a text prompt |

### Writing a picture prompt

![Prompt recipe](images/fig-4-recipe.svg)
*Based on a prompt shown in class.*

![Six things to change](images/fig-5-dials.svg)
*Change one at a time and you'll see what each one does.*

Try reading the ready-made prompts behind ChatGPT's picture styles. If the 1980s photo changes your hair, it's because the prompt says so. Edit that line: "Keep my hair as it is."

**Remember:** if you don't say it, the model decides for you.

### Finding fake pictures

People have sent food apps AI photos of insects in their meals, to get money back. Arun also told of an official who got an award with AI pictures of water projects that weren't there.

What to look for:

| Look at | Often wrong |
|---|---|
| Light | Shadow and sun don't agree |
| Counting | Fingers, or three chimneys on the Titanic instead of four |
| Patterns | Spots or leaves too even |
| Reflections | Too perfect |
| Text and small things | Strange letters, objects that melt together |

These signs get weaker every month. So a product shouldn't depend on eyes alone. Ask for a photo taken inside the app, compare it with past claims, look for hidden marks such as Google's **SynthID**, and send unclear cases to a person.

Rules for your own pictures: don't use a real person's face without their yes, and never use one to claim something false.

### Corrections

| Said in class | More exact |
|---|---|
| Diffusion fills one pixel at a time, from the top | It cleans the **whole** picture in each step. ChatGPT's newer image tool does appear from the top, because it [works in a different way](https://openai.com/index/introducing-4o-image-generation/), closer to writing word by word |
| The drawing part of a GAN has seen the real picture | It never does. It only hears from the inspector |
| Google Photos and DigiYatra use GANs | They **recognise** faces. That's matching, not drawing |

## Worked example

### One dinner photo, one refund request

You're the PM at a food app. A customer asks for ₹600 back with a photo of a fly on their rice.

1. **The cost of being wrong.** Refuse an honest customer and you may lose them. Pay every fake one and the word spreads.
2. **Cheap checks first:** is it a new photo or a saved one? Has this account claimed often?
3. **Then a model:** it gives a score, not a decision.
4. **Rules:** low doubt, pay at once. Some doubt, ask for a second photo from another side. High doubt, a person looks.
5. **Measure two things:** fake claims paid, and honest customers refused.

**Applied to car loans** (my example). A photo of a salary slip, a car or a signature can be made by AI too. Don't try to win by looking harder. Check the salary against the bank statement, take the car photo inside the app with time and place, and ask for the original when two papers don't agree.

## Frameworks to reuse

### Picture prompt

| Part | Fill this in |
|---|---|
| Who or what (three at most) | ___ |
| Doing what, touching what | ___ |
| Feeling | ___ |
| Place and time | ___ |
| Style, camera, light, colours | ___ |
| Must not change, must not appear | ___ |

## Self-test

1. What are the two parts of a GAN?
2. What does a diffusion model start with?
3. What's wrong with "a speeding boat on perfectly still water"?
4. Is DigiYatra making pictures or recognising them?
5. Why isn't a "fake photo detector" enough for refunds?

### Answers

1. One that makes pictures and one that judges them.
2. Random noise.
3. The two facts disagree, so the picture will look false.
4. Recognising: it matches your face with one saved earlier.
5. It makes mistakes in both directions, and fakes improve. You need rules, other checks and a person.

## Homework from this class

- Finish the HireMate project.
- Make 20 to 40 pictures with different styles, and save each prompt with its picture.

I've made 12 so far, one for each project on my website.
