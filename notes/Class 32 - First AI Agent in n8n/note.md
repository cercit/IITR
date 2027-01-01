<!-- Credit: notes by Sameer Shreenivas Mittimani, https://samsm.vercel.app/IITR/classes/class-32-first-ai-agent-in-n8n/ . Share with this credit and link; terms in LICENSE.txt -->

# Class 32: First AI agent in n8n

30 October 2026 · Arun Nandewal · Portal title: "Workshop: Connecting the OpenAI API (No-Code)". The class used Google's Gemini instead of OpenAI.

## The class in one minute

- We built two working agents in n8n, a tool where you join steps on a canvas instead of writing code.
- The first plans a trip from a chat message and emails you the plan. The second takes a form and emails a health summary.
- An agent is a model plus memory, tools and your instructions. The model alone can only reply.
- The mistake most people made: they typed "Paris" into the prompt, so every answer was about Paris.
- Free models have limits, so give the agent a second model to fall back on.

## Core ideas

### What makes it an agent

A language model (LLM) takes text in and gives text back. RAG, short for retrieval-augmented generation, looks through your documents first and then answers. An agent goes further: it decides what to do next and uses tools to do it. The slides call it "a digital intern who not only receives tasks but decides how to complete them".

![Plain model, RAG and agent compared](images/fig-1-model-rag-agent.svg)
*Same question, three set-ups. Only the agent can do something with the answer.*

In n8n, all of this sits in one box called **AI Agent**. Arun described its connectors as five tentacles and named the first three straight away: which model to call, what to remember, and which tools it may use. The fallback model came later in the class. An output format check is also there as a setting, but we didn't use it.

![The AI Agent node and what connects to it](images/fig-2-agent-sockets.svg)
*Everything you attach underneath changes what the agent can do.*

**Remember:** the model does the thinking. Tools are what let an agent act.

### The prompt has to read what the user typed

This was the best lesson of the evening, and it came from a mistake. Everyone pasted the travel prompt and asked for different cities. The answers kept coming back about Paris, because "Paris" was written in the prompt itself and nothing passed the user's message in. That's called **hard-coding**.

The fix is one line. Set the prompt field to **Expression**, then drag `chatInput` from the left panel into the prompt. n8n writes it as `{{ $json.chatInput }}`, and that spot is filled with whatever the user typed.

![Fixed prompt compared with a prompt that reads the chat](images/fig-3-fixed-or-dynamic-prompt.svg)
*The user asks for Goa both times. Only the second prompt ever sees it.*

**Remember:** if every answer looks the same, check whether the user's input is reaching the prompt.

### Plan for the free model to fail

Gemini's free key costs nothing but has a limit. The figure read out in class was 5 requests a minute, and later that evening one student hit it. Go over it and the call fails with a rate limit error. Limits change, so check Google's page before you rely on a number.

Turn on **Enable Fallback Model** in the AI Agent and a second model socket appears. We attached an open model, GPT-OSS 20B, running on Groq. Mind the spelling: **Groq** with a q runs models, while Grok with a k is a different company's model. One student added the wrong one.

![Fallback from Gemini to Groq](images/fig-4-fallback.svg)
*The user gets an answer either way.*

**Remember:** a fallback covers a model that is down or over its limit. It won't fix a wrong answer.

### Give it one tool, and name it exactly

To let the agent send email, we clicked the plus under **Tool** and added the **Gmail Tool**. Three settings decide whether it works:

- **Permissions.** When Google asks, tick the boxes that allow sending. Clicking Continue without ticking them was a common reason no email arrived.
- **Name.** The prompt said "send me an email using the attached email tool", so the tool had to be renamed to **email tool**. The two should match.
- **Who fills the fields.** Type your own address in **To**. For **Subject** and **Message**, press the small AI button so the model writes them.

Adding "make the email look very fancy, HTML body" to the prompt turned plain text into a designed email. To remove the "sent with n8n" line at the bottom, open the tool's options, add **Append n8n Attribution** and switch it off.

**Remember:** the agent only uses a tool if the prompt tells it to and the tool's name is clear.

## Worked example

### From travel planner to health form

For the second build we duplicated the first workflow and changed three things: the trigger, the prompt and the email address. The steps, in order:

1. Duplicate **My First Agent** and rename it **My Second Agent**.
2. Delete the chat trigger. Add **On form submission** with two questions: email address and disease.
3. Run the form once, then **pin** its output. Pinning reuses the same answers, so you don't refill the form for every test.
4. Connect the form to the AI Agent. The old `chatInput` turns red because it no longer exists. Delete it and drag in the two form answers.
5. In the email tool, clear your own address from **To** and press the AI button.
6. Unpin the data and run it from start to finish.

![The travel agent and the health agent side by side](images/fig-5-two-agents.svg)
*The orange boxes changed. The structure stayed the same.*

One test showed the limits in the prompt working. Asked about travel to Delhi, the health agent said it could only answer questions about diseases.

**A caution of my own:** this is a practice build. A real health product shouldn't send medical advice that no doctor has checked, and you should try it with made-up details only.

**Applied to car loans.** A dealer fills in a short form with the customer's name, car and job type. The agent prepares the list of documents needed and emails it to the credit officer, who checks it before it goes to the customer. The agent doesn't decide the loan.

## Frameworks to reuse

### When it doesn't work, check this first

| What you see | Likely cause | What to do |
|---|---|---|
| Every answer is about the same city | The prompt has a fixed value in it | Set it to Expression and drag in the user's input |
| `chatInput` is red | You changed or disconnected the trigger | Connect the new trigger, delete the old field, drag in the new one |
| "Too many requests" | You passed the free limit | Wait a minute, or add a fallback model |
| It answers but no email arrives | Prompt never mentions the tool, or Google permission is missing | Name the tool in the prompt, then sign in again and tick the permissions |
| Email has the wrong subject or no plan | You typed fixed values in Subject and Message | Press the AI button on both |
| The model gives an error | Wrong model or an incomplete key | Pick the model again and paste the key again |

Arun's two habits: run the whole workflow instead of one step at a time, and look at the prompt first when something goes wrong.

### A prompt to copy

```
You are a helpful [ROLE].
Help me [TASK] using this input:

{{ $json.chatInput }}

If anything else is asked, politely reply that you can only
answer questions about [TOPIC].
Send an email using the attached email tool.
```

### In the slides, not taught live

**ReAct** (reason and act) is the loop many agents follow: question, thought, action, what came back, and round again until there's a final answer. The slides also list six kinds of agent:

| Type | How it works | Example from the slides |
|---|---|---|
| Reactive | Responds at once, keeps no memory | Customer FAQ chatbot |
| Goal-based | Reasons before it acts | PRD assistant that weighs trade-offs |
| Learning | Improves from feedback | Recommendation system |
| Hybrid | Mixes quick replies and planning | Product experiment agent |
| Multi-agent | Several agents share the work | PM, developer and analyst team |
| Specialist | Built for one job | Research agent, roadmap agent |

## Self-test

1. What can an agent do that a plain model can't?
2. A user asks for Goa and gets Paris. What went wrong?
3. When does the fallback model step in, and what can't it fix?
4. The agent replies in the chat but sends no email. Name two things to check.
5. What does pinning do, and when should you unpin?

### Answers

1. Decide on a next step and use tools to carry it out, such as sending an email.
2. The city was typed into the prompt, and the user's message was never passed in.
3. When the first model fails or passes its limit. It can't fix an answer that is wrong.
4. Whether the prompt names the tool, and whether Google was given permission to send.
5. It reuses one saved input while you test. Unpin before you run it with live data.

## Homework from this class

- Build both agents again at home without the recording. Arun asked for this several times and said interviewers may ask you to build a workflow live.
- Finish the health form version if you didn't get through it in class.
- Complete the homework from the earlier n8n classes.

No submission link or deadline was mentioned.
