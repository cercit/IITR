<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/class-30-building-app-uis-with-softr/ . Share with this credit and link; terms in LICENSE.txt -->

# Class 30: A website on top of your database, with Softr

23 October 2026 · Arun Nandewal · Portal title: "Workshop: Building App UIs with Glide"

## The class in one minute

- Front end is what people see. Back end is where the data lives.
- A change on the website should show up in the database, and the other way round.
- A token is the key between the two. Give it only what's needed, and keep it secret.
- After each change, publish again.
- Ask who may log in, and what each person may see. The class app let anyone in.

**About the title.** Glide's AI isn't free, so the class used Softr. Both do the same job.

## Core ideas

### Front end and back end

![Front end and back end](images/fig-1-front-back.svg)
*The clinic app from class: Softr in front, last week's Airtable base behind.*

### Why not just share the database?

![Six reasons](images/fig-2-why.svg)
*In an interview, give three of these.*

If a gym changes the end date of your plan straight in the database, you'll never know why. On the website, there's a rule and a record.

### The key: a token

![Token](images/fig-3-token.svg)
*Many students couldn't edit because their token could only read.*

What you allow is called a **scope**: read rows, write rows, see the table structure, change the table structure. For this app, the last one isn't needed.

### Six steps

![Six steps](images/fig-4-steps.svg)
*The prompt in step 4 describes each page: who sees it, what it lists, what can be changed.*

When it went wrong, this is what helped:

| Problem | Cause | Fix |
|---|---|---|
| Can't make a token | Airtable email not confirmed | Confirm it first |
| Only one table shows | Wrong base chosen | Connect the right one |
| "No permission" on save | Token can't write | New token, connect again, publish |
| No edit button | You didn't ask for one | "Let users edit patients and cases" |
| The change doesn't show | Not published | Publish, then refresh |

### Corrections

| Said in class | More exact |
|---|---|
| Set the base to "anyone on the web" so the token works | A token doesn't need a public link. For real patient data, that would be a serious leak. Keep the base private |
| Anyone can sign up with an email | Fine for practice. In a real clinic app, only invited staff may log in, and a patient sees only their own page |
| Databases scale, websites don't | Both must scale. Companies keep copies of each. Where data may be stored can depend on a country's law |
| Never change the database directly | A good rule for daily work. Engineers do run large changes there, with a tested script, a backup and a second person checking |

**Remember:** logging in answers "who are you?". It doesn't answer "what may you see?". You need both.

## Worked example

### Friends order lunch together

The homework: a Swiggy-style app where several friends put food into one order. Before any screen, decide the tables.

| Table | One row is | Points to |
|---|---|---|
| Users | A person | |
| Menu items | A dish with its price | |
| Group orders | One shared lunch: place, closing time, status | Who started it |
| Order lines | One dish for one person | Group, user, dish |
| Delivery events | Placed, picked up, delivered | Group |

The key is **order lines**. Many friends, many dishes, one lunch: that's the table in between.

With the practice data, lunch G1 has Asha (₹180), Ravi (₹260, not paid) and Meena (₹150). Total ₹590. The app must work out each share by itself. Nobody should type it.

I had already built a fuller version of this idea by myself: [Ownly Together](https://ownly-together.vercel.app).

**Applied to car loans** (my example). *Dealer's page:* his own files, with the missing papers. *Officer's page:* all open files, oldest first. *Hidden from the dealer:* income, bureau score, notes. Same database, two views. Test it by logging in as dealer A and trying to open dealer B's file.

## Frameworks to reuse

### Prompt for the front end

"Build an app on my connected tables. It must work on a phone first." Then add:

| Part | Fill this in |
|---|---|
| Who uses it (only invited emails can log in) | ___ |
| Page 1: a list of what, sorted how | ___ |
| Page 2: details of one item, with what | ___ |
| What each user can edit | ___ |
| What each user can't see | ___ |
| Home page: what needs attention now | ___ |

### Test before you share

| Test | Passed? |
|---|---|
| Change a value on the site. Is it in the database? | ___ |
| Add a row in the database. Is it on the site? | ___ |
| Log in as another user. What can they see? | ___ |
| Type something silly in every box | ___ |
| Open it on a phone | ___ |

## Self-test

1. Which part of an app checks your password?
2. The site shows data but can't save. What do you check first?
3. You pasted your token in a group chat. What now?
4. Why does "order lines" need its own table?
5. What's the difference between logging in and permission?

### Answers

1. The back end.
2. The token's scope. Can it write?
3. Delete it at once and make a new one.
4. Many people order many dishes in one group. Each pair needs its own row.
5. Logging in says who you are. Permission says what you may see and do.

## Homework from this class

- Build a group-ordering app like Swiggy's, with a database and a website.

The tables, sample data and prompt are ready. Ownly Together is my finished version of the idea.
