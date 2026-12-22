# LinkedIn post: my top 5 prompting lessons

*Written for the class. Not posted on LinkedIn yet.*

---

A customer writes: "Got 3 items instead of 4, where are my eggs?"

I gave that to two small Gemini models with a one-line prompt: label this message and write a reply. Both replied that they had already issued a refund.

Nobody had issued a refund. There was no refund system. The model wrote what a helpful support reply usually sounds like.

This was a workshop exercise for a made-up grocery app. Six messages, two models. The one-line prompt scored 0 out of 18 on both. With clear instructions, both scored 18 out of 18.

Five things I took from it, and from writing prompts for my own weekly work:

1. Say what it must never do. "Never promise a refund amount, a refund time or compensation" fixed the biggest problem in one line.

2. Give the exact labels. Left alone, it invented its own: "Delivery Issue", "Order Issue", "Complaint". All reasonable, and none of them usable by a system.

3. Tell it what you're holding back. My weekly report prompt says no numbers are coming, write [__] instead. It kept the blanks.

4. Let it ask. I gave it four regions and left out the reason for one. It stopped and asked me about that one.

5. Read the small words. A reply to a partner was good, except it offered a call "tomorrow". I had never said tomorrow.

The last one worries me most. A fake refund is easy to spot. A polite "tomorrow" isn't.

What's the smallest thing an AI has slipped into your work?

---

**Evidence:** scores are in the ZestCart write-up (Workshop, 17 October). Prompt tests are in `prompt-library-3-work-tasks.md`. All test inputs were made up; no company data was used.
