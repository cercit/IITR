<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/class-04-user-interviews/ . Share with this credit and link; terms in LICENSE.txt -->

# Class 04: The art of the user interview

23 July 2026 · Arun Nandewal, with Rohit Roy · Portal title: "Workshop: The Art of the User Interview"

## The class in one minute

- An interview should feel like a chat with a friend, not a police inquiry.
- Ask about the last time something happened. Don't ask what people would do.
- The user talks for 70 to 80% of the time. You pick up what they say and go deeper.
- Most bad questions already have the answer inside them. That's called bias.
- AI can write a good first draft of your questions. You still have to talk to real people.

## Core ideas

### Start with the person, not the product

Arun asked the class for their most memorable trip with Google Maps. People told him about getting lost, a beach with no road, and a detour that saved them an hour. Then he asked where the opportunity for a PM lies: in the good stories or the bad ones?

In the bad ones. But people share those best when they're relaxed. So warm up with an easy question about their life, then bring in the product.

![Six steps of an interview](images/fig-1-interview-steps.svg)
*Plan for 8 to 10 questions. After 45 minutes, people stop paying attention.*

Before the first question, say who you are, what you're working on and how the answers will be used. Ask if you may record. If time runs out, ask for a second call instead of rushing.

**Remember:** happy people will tell you what frustrates them. Annoyed people want to leave.

### Get the whole day, not a summary

A **user journey** is what someone does, step by step, including when and how they feel. To get one, don't list your features and ask which they use. Say: "Walk me through how you use it."

![Flat and full user journeys for Blinkit](images/fig-2-user-journey.svg)
*Written in class for a bachelor who uses Blinkit. The yellow boxes only show up when you follow the whole day.*

Look across the day and there's a pattern too. This person only thinks of Blinkit in a panic. Nobody plans with it. That's a bigger finding than any single complaint.

But don't trust it yet. Ask: "It looks like you browse evening snacks but don't order. What's happening there?" Maybe he doubts the samosa is fresh. Or maybe he goes to the gym and only likes looking. The first is a problem to solve. The second isn't.

**Remember:** a journey gives you guesses. Your next question tests them.

### Follow what they say

In a practice round, Arun played the PM for LinkedIn search and a student played the user. He had no list of questions. Each one came from the answer before it.

![Follow-up questions about LinkedIn search](images/fig-3-follow-ups.svg)
*Shortened from the practice interview in class.*

Two questions work near the end:

- **"Which other app does this well?"** People named Amazon's filters and Instagram's speed. You learn what "good" looks like to them.
- **"What did we not cover?"** People brought up searching without a paid plan, and how recruiters use search. That's a new topic you didn't know to ask about.

If someone suggests a feature, don't write it down as the answer. Ask what they were trying to do.

**Remember:** build on their last sentence, not on your next question.

### Six ways a question goes wrong

| Bias | A bad question | A better one |
|---|---|---|
| **Leading:** pushes them to good or bad | "Google Maps always gets it wrong, right?" | "How was your last trip with Google Maps?" |
| **Solution:** tests your idea, not their problem | "Would a front gate and back gate option help?" | "What happened when you reached the hospital?" |
| **Confirmation:** you want them to agree | "What do you love most about UPI apps?" | "How did you last pay someone?" |
| **Social:** there is a polite answer | "Do you always pay friends back on time?" | "How did you last split a bill with friends?" |
| **Double or jargon:** two questions, or trade words | "Is Zomato strong in B2B and B2C?" | One thing, in everyday words |
| **Recent:** you assume your news is theirs | "What do you think of Meta AI?" | "What did you last use to look something up?" |

Fixing a biased question isn't always possible. Sometimes you just drop it.

Three more rules from the class:

- **Use "what" and "how".** They open people up. "Do you" gets a yes or no.
- **Be careful with "why".** Arun says never use it, because it sounds like blame. My view: you still need the reason, so ask "What made you do that?"
- **Don't ask for sums.** Nobody knows what percentage of their Maps trips went wrong.

**Remember:** if you'd be disappointed by one of the answers, the question is probably biased.

### Let AI draft it

Rohit ran a ready-made prompt in Gemini to improve Excel. Its first question about big files was "Can you walk me through the last time Excel crashed or slowed down?" He said a new PM would need six or seven months to ask that.

![How AI helps with an interview guide](images/fig-4-ai-guide.svg)
*The prompt asks for the product first, then the type of research.*

If AI has the wrong idea of your user, correct it before it writes any questions. You can also ask it to play the customer so you can practise. That's good training, but it isn't evidence.

**Remember:** AI prepares you for the interview. It can't be the interview.

## Worked example

### "I don't like the look of Excel"

Rohit gave the class this complaint and asked how they would improve Excel. Almost everyone suggested features. That was the trap.

1. **He says** he doesn't like the interface.
2. **Ask:** "What did you last find hard on that screen?" He can't remember how to write VLOOKUP.
3. **Ask:** "What was the data like?" Untidy, and with about 2 million rows.
4. **Ask:** "What happened when you opened it?" It hung for ten minutes, then crashed.
5. **So** the complaint was about looks, but the trouble was size and formulas.
6. **Check with others.** One person with 2 million rows is a story. Many people with the same trouble is a reason to build.

**Applied to car loans** (my example). A dealer says "your app is slow". Don't promise a faster app. Ask: "Walk me through the last file you sent us." You may find the app is fine, and the wait came from one document sent back twice.

## Frameworks to reuse

### Interview guide to fill in

| Step | Your words |
|---|---|
| Open | I'm ___, working on ___. May I record this? |
| Relax | Tell me about ___ (their life, not the product) |
| Last time | Walk me through the last time you ___ |
| Dig | You said ___. What happened next? |
| Compare | Which app or service handles ___ well? |
| Close | What should I have asked that I didn't? |

### Before and after

1. Test your questions on a friend or teammate first.
2. Ask everyone the same main questions, or you can't compare answers.
3. Don't look for patterns after one interview. Arun suggests 20 to 40 people. His team aims for 70 to 80, shared between PMs.
4. Rewrite the guide as you learn.

## Self-test

1. Why start an interview with something that isn't about your product?
2. What's wrong with "Do you use our no-highways option?"
3. Name the bias: "Would you help a friend who is short of money?"
4. A user says "add a reminder". What do you do?
5. What can AI do for your interviews, and what can't it do?

### Answers

1. It relaxes people, and relaxed people talk more openly about what goes wrong.
2. It names a feature and gets a yes or no. Ask how they used the app last time.
3. Social. Almost everyone will say yes.
4. Ask what they were trying to do, and what happened without it.
5. It can draft questions, spot bias and let you practise. It can't tell you what real users do.

## Homework from this class

- Run the interview prompt on a product you choose, and read the questions and the biases it finds.
- Save your prompts and results for your portfolio.

I ran it for Xbox Game Pass, then took ten weak questions about Zepto and fixed each one. Both are with my class work.
