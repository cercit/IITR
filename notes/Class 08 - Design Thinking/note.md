<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/class-08-design-thinking/ . Share with this credit and link; terms in LICENSE.txt -->

# Class 08: Design thinking for product managers

6 August 2026 · Prof. Saravana Jaikumar · Portal title: "Design Thinking for PMs"

## The class in one minute

- Follow the user's whole job, from the first step to the last. The AI part is only one step.
- If your product removes one task but adds another, people won't use it.
- List all the options first, then choose. Don't fall for the first idea.
- Before you build everything, test the two or three parts that could kill the product.
- Let AI do the heavy work and let a person decide where AI isn't sure.

## Core ideas

### One product, designed live

The professor didn't start with theory. He took one problem and designed the product with the class: 80 MBA students write a case exam by hand, about 10 pages each. Marking 800 pages takes him two to three months next to his other work. Can AI help?

He has built this tool, and faculty at his institute use it. The theory came at the end:

![Four steps of design thinking](images/fig-1-four-steps.svg)
*The four steps, and what each one meant for this product.*

### Why not just use ChatGPT?

You could upload the question paper and one answer sheet. But then:

- the marks change with the prompt, the day and the account;
- you'd do it 80 times by hand;
- one unfair mark could end in a legal fight.

A chat can answer. A product has to give the same fair result each time.

**Remember:** anyone can call an AI model. Understanding the user's work is what sets you apart.

### Follow the whole job

The class jumped straight to marking. The professor kept pulling them back. Where does an exam begin? What happens in the hall? Who gets the result?

![The whole journey](images/fig-2-whole-journey.svg)
*Marking is step 5. If steps 1 to 4 are weak, it can't work.*

Two choices show the thinking:

- **Any question paper should work.** Some have short answers, others one long case. AI splits the paper into questions, types and marks. Then the teacher checks it.
- **Any input should work.** To make the marking guide, a teacher can upload model answers, slides, a class recording, or nothing at all.

A **marking guide (rubric)** lists the points a good answer has, with marks for each. It looks for ideas, not exact words.

**Remember:** be flexible in what you accept, and strict in what you produce.

### The trap: new work for the user

All 800 pages can be scanned in one go. But whose page is whose? The class suggested barcodes and QR codes.

![Three ways to label pages](images/fig-3-new-work-trap.svg)
*The best answer was the least clever one.*

**Remember:** fit into how people already work. Every new step you ask for loses users.

### Let AI choose the cheaper way

Reading handwriting can be done in two ways. **OCR** (optical character recognition) is cheap but struggles with joined-up writing. **AI vision** reads far more but costs more per page.

![Handwriting route](images/fig-4-handwriting.svg)
*In his example, 75 papers were read by AI and 5 went to the teacher.*

The teacher can raise the limit from 90% to 95%.

My note: a model that says "I'm 90% sure" may still be wrong. Test that number on papers you've read yourself before you rely on it.

### Don't trust one judge

![Three models and a supervisor](images/fig-5-council.svg)
*He calls this an LLM council. Every step is automatic except the red flags.*

Why not take the average of three marks? If one model wrongly gives zero, it drags the mark down. The supervisor looks at *why* they disagree.

Cheaper models mark first, and the costly one only supervises. Students get a reason for each mark, so fewer of them ask for re-marking.

**Remember:** when models disagree, that's useful. It shows a person where to look.

### Build the risky parts first

Two things could kill this product: reading handwriting and marking fairly. So he built and tested those two alone, before any login page or report.

To test the marking, the same 50 papers are marked by AI, by the teacher and by a teaching assistant. Where they differ, find out why, fix it, and run it again.

If handwriting never gets good enough, launch for typed exams first and keep working on it.

**Remember:** a prototype should answer the question that scares you most.

### Three questions before you go on

| Question | For the exam checker |
|---|---|
| **Desirable:** do people want it? | It saves months, but some teachers don't trust AI |
| **Feasible:** can we build it? | Only if both risky parts pass the test |
| **Viable:** does it pay for itself? | AI cost per exam against the teacher's time |

For people who don't trust AI, talking won't help. Start with those who are open to it, collect results, and let the results do the convincing.

## Worked example

### The same steps, with the reasons

1. **Empathise:** follow one exam from the hall to the student's inbox. Note each pain.
2. **Define:** "Teachers need to mark long answers fairly in days, not months, without changing how exams are held."
3. **Ideate:** barcodes, booklets, one scan, 80 separate files.
4. **Choose:** 80 separate files first, because it's simplest. One big scan comes later.
5. **Prototype:** handwriting alone, marking alone.
6. **Test:** AI against teacher against assistant.
7. **Repeat** until the gap is small, then build the rest.

**Applied to car loans.** I did this for a new-car loan. The obvious AI task is reading the salary slip. But follow the whole job and the delay is elsewhere: papers arrive blurred, incomplete, or twice. So the first thing to build is a check that tells the buyer "page 3 is missing" while they're still holding the phone.

## Frameworks to reuse

### Whole-job map

| Step | Who does it today | What goes wrong | What AI could do | Who checks |
|---|---|---|---|---|
| 1 | ___ | ___ | ___ | ___ |
| 2 | ___ | ___ | ___ | ___ |
| 3 | ___ | ___ | ___ | ___ |

### The new-work test

For each idea ask: does the user need a new machine, a new habit or a new rule? If yes, look for another way.

## Self-test

1. Why did the professor reject barcodes?
2. What does a marking guide do for AI?
3. Why send one page to AI before choosing OCR or AI vision?
4. Why use a supervisor and not the average of three marks?
5. What two things did he test before building the rest?

### Answers

1. Every exam hall would need a printer, so it adds work while trying to remove it.
2. It makes every paper get judged on the same points.
3. To use the cheap reader when the writing is neat, and pay more only when needed.
4. One wrong zero would ruin the average. The supervisor looks into the disagreement.
5. Reading handwriting, and marking close to the way a teacher does.

## Homework from this class

- Pick another process. Map its users and steps, find ideas for each step, then simplify it.
- Read the design thinking material he promised to share.

Mine covers collecting documents for a new-car loan. It's with my class work.
