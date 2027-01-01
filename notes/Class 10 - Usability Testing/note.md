<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/class-10-usability-testing/ . Share with this credit and link; terms in LICENSE.txt -->

# Class 10: Usability testing

14 August 2026 · Arun Nandewal · Portal title: "Workshop: Usability Testing & Concept Validation"

## The class in one minute

- You know your product too well to judge it. Watch someone who doesn't.
- Write one clear guess of what users can do, then design screens around it.
- AI tools can turn five sentences into screens on a phone in under an hour.
- During the test, stay quiet. Every hint you give hides a problem.
- Five to eight people per task will show you most of what is wrong.

## Core ideas

### Why test

An **interview** finds out what people need. A **usability test** checks if they can use what you made. It answers four things: where do they struggle, what mistakes do they make, is it easy, and do they finish?

![The usability test in six steps](images/fig-1-test-steps.svg)
*The example is the app we designed in class: teach 8-year-olds about money with 5,000 virtual coins.*

You can test at any time: a sketch, a prototype, just before launch, or after launch with 0.5 to 1% of users. Earlier is cheaper, because nobody has written code yet.

### Start with one guess

A **hypothesis** here is one line about what the user will be able to do. For Uber: "Users can enter where they're going, choose a price, get a driver quickly and pay."

The class found it easy for Uber, since we've all used it. For the kids' app, most answers were wishes, such as "learn money in a fun way". You can't draw that. A better one: "Users can put 5,000 coins into different options, watch them grow or shrink, and understand why."

| Good | Weak |
|---|---|
| You can picture the screens | It could be any app |
| One path that most users take | Five ideas in one line |
| Says what the user does | Says what the app has |
| Has a time limit: "within 3 minutes" | No way to tell if it worked |

Then write five screens, each starting with "The user can…". Login doesn't count. Nobody opens an app to log in.

**Remember:** if someone reads your guess and can imagine the app, it's ready.

### From words to a phone in one evening

![From idea to phone](images/fig-2-idea-to-phone.svg)
*Google Stitch was free, with a limit on edits. It can also send screens to Figma.*

Don't take the first result. The class version had broken icons, buttons with three lines of text and a missing last screen. Point at one screen and say exactly what to change: "Buttons no longer than two lines, on all screens."

Tell the tool where each button leads. If you don't, it guesses, and half the buttons go nowhere. If the link shows an error, sharing isn't on yet.

**Remember:** fix the dead ends before you test. Otherwise you'll only learn that your buttons are broken.

### During the test, say less

| The user | Don't say | Say |
|---|---|---|
| Is stuck | "Click the blue button" | "What would you do if I weren't here?" |
| Asks what a button does | "It opens your savings" | "What do you think it does?" |
| Goes the wrong way | "No, not there" | Nothing. Write it down |
| Finishes | "Easy, right?" | "How was that for you?" |

Don't pull a face either. People notice.

![What users do and what it means](images/fig-3-signals.svg)
*Arun's list of things to watch for.*

**Moderated** testing means you sit with them. **Unmoderated** means you send a link and look at the recording later. Microsoft often uses the second. Always ask before you record. With children, ask a parent.

**Remember:** when it hurts to stay quiet, you're about to learn something.

### Who, and how many

Choose people who would really use it. For a new Swiggy feature: someone who ordered in the last 30 days and lives where you deliver. They don't have to be your biggest fans.

For the kids' app, a 17-year-old isn't right, and neither is a child who isn't allowed a phone.

![Finishing rate and new problems per person](images/fig-4-numbers.svg)
*Sample numbers. The 60 out of 100 is from class, the rest are mine to show the idea.*

Stop when new people tell you nothing new. That's usually after 5 to 8 people for each task. If you change the screens a lot, start a fresh round.

### What to measure

1. **Completion rate:** how many finished. The most important one.
2. **Time taken:** compare it with yours. If you need 3 minutes, they should manage in 5.
3. **Errors:** how many people made a mistake.
4. **Drop-off:** how many gave up.
5. **Help:** how many had to ask.
6. **Rating:** how they felt afterwards, out of 5.

My note: with 5 to 8 people, don't write "60% finished". Write "3 of 5". Small tests find problems. They don't give you percentages.

**Remember:** what they did comes first, what they said comes second.

## Worked example

### Testing the coin app

1. **Goal:** can a child invest coins without help?
2. **Task:** "You have 5,000 coins. Make them grow." Nothing more.
3. **Watch:** the child taps the picture of the toffee shop. It isn't a button. They tap it three times.
4. **Stay quiet.** They scroll, find the small "Select" button and go on.
5. **Ask:** "What did you expect when you tapped the shop?"
6. **Fix:** make the whole picture tappable. One fix, and the "Select" button isn't needed.
7. **Test again** with new children.

This session is made up to show the steps. The app and its toffee shop are from class.

**Applied to car loans** (my example). Give five people the document upload page and one task: "Send what the lender needs." Don't explain the list. If three of them stop at "last 3 months' bank statement" because the file has a password, you've found your first fix.

## Frameworks to reuse

### Test sheet

| | Person 1 | Person 2 | Person 3 |
|---|---|---|---|
| Finished? | ___ | ___ | ___ |
| Time | ___ | ___ | ___ |
| Where they stopped | ___ | ___ | ___ |
| Their exact words | ___ | ___ | ___ |
| Rating out of 5 | ___ | ___ | ___ |

### What to fix first

Can't finish: fix now. Finishes after a struggle: fix next. Small annoyance: later.

## Self-test

1. How is a usability test different from an interview?
2. What's wrong with "users will enjoy learning about money"?
3. A user asks, "Should I press this?" What do you say?
4. When have you tested enough people?
5. A user says "Ah, finally!" Is that good news?

### Answers

1. An interview finds the need. A test checks if people can use your answer to it.
2. You can't see any action or screen in it, and you can't tell if it worked.
3. "What do you think will happen if you do?"
4. When new people stop showing you new problems, often after 5 to 8.
5. No. It means the task was harder than it should be.

## Homework from this class

- Repair your prototype from start to end: every screen, every button.
- Let real people try it, and note where they struggle.

I'm using my UPI Recover prototype. The repairs are done, and the test with people is next.
