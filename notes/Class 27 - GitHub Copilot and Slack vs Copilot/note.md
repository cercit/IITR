<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/class-27-github-copilot-and-slack-vs-copilot/ . Share with this credit and link; terms in LICENSE.txt -->

# Class 27: Build something with GitHub Copilot

12 October 2026 · Arun Nandewal · Portal title: "AI Product Teardown: Slack AI vs. Microsoft Copilot"

## The class in one minute

- You can change real code by describing what you want in plain words.
- Clone a project, understand it, write a PRD, build, play, push.
- You can copy anyone's public repo. You can push only to your own.
- Never trust "done". Open it and try it yourself.
- A GitHub page with your own small projects shows more than a line on a resume.

**About the title.** Slack AI and Microsoft Copilot weren't compared. The class was hands-on with GitHub Copilot, and Arun fixed students' screens one by one.

## Core ideas

### Words you need

| Word | Meaning |
|---|---|
| VS Code | The program where you open and edit code |
| Repository (repo) | A project folder with its full history |
| Clone | Copy a repo to your laptop |
| Commit | Save a step, with a short note on what changed |
| Push | Send your commits to GitHub |
| Remote | The address on GitHub that your folder points to |
| Fork | Your own copy of someone's repo, on GitHub |
| README.md | The first page people read. `.md` is plain text with simple signs for headings and lists |

### Copy, change, push

![Clone and push](images/fig-1-clone-push.svg)
*Most of the class got stuck at the red arrow.*

### Three modes

![Ask, edit, agent](images/fig-2-modes.svg)
*If Copilot only gives instructions and does nothing, it's in Ask mode.*

The agent asks before it runs something. Read the question. "Allow everything" is quick, but the agent can delete files and send data. Work in one project folder, not in your whole Documents folder.

### The six steps

![Six steps](images/fig-3-loop.svg)
*This is what "vibe coding" looks like when it's done with care.*

Why write a **context file** first? The AI forgets between chats. The file tells it what the project is, every time. It helps you too.

Why a **PRD** for such a small change? It says what must **not** change. "Without breaking anything" is the most useful line.

In class, Copilot tested the game by itself. It used **Playwright**, a tool that opens a browser and clicks. That's a good start, but it checks only what someone thought of. One student's cards didn't match for one word. Only a person playing noticed.

**Remember:** for an error, send a picture and one line: "This card doesn't match its pair. Fix the logic."

### Your portfolio

Make one repo with a folder for each piece of work. Before it goes public:

1. Remove names, phone numbers, chats and company data. Look in pictures and spreadsheets too.
2. Leave out class slides and recordings. They aren't yours.
3. Check for passwords and keys. If one was ever pushed, change it. Deleting the file isn't enough, because the history keeps it.
4. Write a README: what it is, who it's for, how to open it.

Start with a **private** repo. Make it public after you've looked at it on GitHub yourself.

## Worked example

### What I built

![My two games](images/my-two-games.png)
*Left: the memory game with the dark theme I added. Right: Snakes and Ladders, from an empty file.*

1. **Memory game.** I got the class game, wrote a PRD for a dark theme, and had Copilot add it. The rule was: don't touch the game itself. The theme stays after you refresh the page.
2. **Snakes and Ladders.** I asked for childhood games that fit in one file, and chose this one because everybody here knows the rules. The PRD had to settle small things. Do you need the exact number to finish? What does a six do?

What I learned: the code took minutes. Deciding the rules and playing it to the end took longer.

**Applied to car loans** (my example). Branch staff work out the monthly payment by hand. *Context:* one page, works without internet. *PRD:* loan amount, rate and months go in, and the payment comes out. *Must not:* save any customer detail. *Test:* compare ten cases with the official table before anyone uses it.

## Frameworks to reuse

### Prompts for any small build

| Step | Prompt |
|---|---|
| Understand | "Read this project and explain it in context.md: what it does, for whom, main files." |
| Plan | "Write a PRD for ___. List what must not change." |
| Build | "Make the change from the PRD. Tell me which files you changed." |
| Check | "List ten things I should try by hand, also the odd ones." |
| Fix | "Here's a picture. I expected ___. I got ___." |
| Before going public | "Find names, numbers, keys or private files in this folder. Only list them. Don't delete." |

## Self-test

1. What's the difference between commit and push?
2. You cloned a friend's repo and push fails with "no permission". Why?
3. Which mode do you use to understand code without changing it?
4. The agent says "all tests pass". What do you do next?
5. You pushed a password by mistake and deleted the file. Is that enough?

### Answers

1. Commit saves a step on your laptop. Push sends it to GitHub.
2. The folder still points to your friend's repo. Point it to your own.
3. Ask.
4. Open it and use it yourself.
5. No. It's still in the history. Change the password now.

## Homework from this class

- Finish the memory game: context, PRD, dark theme, play, push.
- Do the same with another childhood game.
- Build your portfolio repo.

All three are done.
