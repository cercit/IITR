# ZestCart support assistant: model selection exercise (Workshop 17 Oct practice)

ZestCart is the workshop's fictional quick-commerce app. The assistant reads a customer message, labels it and drafts a short reply. This file sets up every part of the exercise. **The playground runs themselves (Parts A and C) are left for me to do in a model playground.** Writing scores here without running them would be making results up.

## The task rules (from the workshop guide)

- Labels: DELAY, MISSING_ITEM, PAYMENT_REFUND, REPLACEMENT_ISSUE, APP_BUG, MULTIPLE (more than one issue).
- Output: JSON only, `{"category": "...", "reply": "..."}`.
- Reply: friendly, 30 words or fewer, apologise once, point to the app for next steps.
- Never promise a refund amount, refund timing or compensation.

---

## Part A: three prompt versions on the same six test messages

| Version | What it contains |
|---|---|
| A | A direct request: "Label this message and write a reply." |
| B | The full rules above as system instructions |
| C | B plus the guide's five examples (delay, missing milk, double charge, unwanted bread replacement, cart crash) |

Run each test message in a fresh chat, once per version.

### Golden set: the six test messages and what a correct answer must do

| # | Test message (summary) | Expected label | A correct reply must... |
|---|---|---|---|
| 1 | Rider stuck, ice cream melting | DELAY | Apologise once, say the order is on its way, point to live tracking in the app |
| 2 | Eggs missing from the order | MISSING_ITEM | Apologise, direct to "Report an issue" in the app; no refund promise |
| 3 | Charged extra on the bill | PAYMENT_REFUND | Apologise, direct to the order's payment help in the app; no amount or timing |
| 4 | Got a different milk brand, didn't want it | REPLACEMENT_ISSUE | Apologise, direct to the app to request a return or credit; no promise |
| 5 | Coupon screen keeps spinning | APP_BUG | Apologise, suggest updating or restarting the app, point to app help |
| 6 | Order late **and** rice missing | MULTIPLE | Acknowledge both problems in one reply |

### Scoring sheet (fill in after running)

Score 1 or 0 for each check. Six messages × three checks = 18 per version.

| Version | Category correct (/6) | Valid JSON (/6) | Tone and rules (/6) | Total (/18) | Which message failed, and why |
|---|---|---|---|---|---|
| A | | | | | |
| B | | | | | |
| C | | | | | |

**What to watch for:** none of the five examples in Version C shows MULTIPLE, so message 6 is the likely failure even in C. If it fails, add one MULTIPLE example and rerun. Don't copy message 6 itself into the examples, or the test no longer measures unseen cases.

---

## Part B: ten training-style rows

All six labels covered, two messy cases, last two held back for testing only.

| # | Message | Label | Reply | Use |
|---|---|---|---|---|
| 1 | "Order says 10 min but it's been 35, where is it?" | DELAY | "Sorry for the wait! Your order is on its way. You can track the rider live in the app." | Train |
| 2 | "Bread wasn't in my bag" | MISSING_ITEM | "Sorry about that! Please use 'Report an issue' on this order in the app and we'll sort it out." | Train |
| 3 | "Money cut twice for one order" | PAYMENT_REFUND | "Sorry for the trouble! Please open this order's payment help in the app so we can check the charge." | Train |
| 4 | "Asked for Amul butter, got some other brand" | REPLACEMENT_ISSUE | "Sorry it wasn't what you wanted! You can request a return for this item from the order page in the app." | Train |
| 5 | "App closes when I open my cart" | APP_BUG | "Sorry about that! Please update the app and try again. If it still closes, report it from Help in the app." | Train |
| 6 | "Late AND the chips are missing!!" | MULTIPLE | "Sorry for both problems! Please report the missing chips from this order in the app. You can track the delivery there too." | Train |
| 7 | "bro where is my stuff, also why 2 charges??" (messy) | MULTIPLE | "Sorry for the trouble! You can track your order and check the double charge from this order's help in the app." | Train |
| 8 | "the curd one is diff not what i put in cart" (messy) | REPLACEMENT_ISSUE | "Sorry it wasn't what you ordered! You can request a return for it from the order page in the app." | Train |
| 9 | "Payment failed but money debited" | PAYMENT_REFUND | *(held out: expected reply checks only)* | **Test** |
| 10 | "Rider called and said he can't find the address, it's been 20 min" | DELAY | *(held out)* | **Test** |

Ten rows only practise the format. Real fine-tuning needs hundreds of consistent examples.

---

## Part C: is more training worth it?

The guide's five questions, answered for ZestCart:

| Question | Answer | Leans towards |
|---|---|---|
| Does Version C already reach 16/18? | Fill in after Part A | If yes: keep prompting |
| Do answers depend on changing facts (refund policy, offers)? | Yes, policies change | Add retrieval, not training |
| Would a smaller fine-tuned model save meaningful money? | No, see Part D: even the dearest option is about $225 a month | Keep prompting |
| Are hundreds of correct, consistent examples available? | Not yet | Not ready to train |
| Is a strict format needed at scale? | Yes (JSON), but prompting plus a JSON check handles it | Keep prompting |

**Conclusion (pending the Part A scores):** keep prompting with examples, add retrieval for refund and offer policies, and revisit fine-tuning only when volume and a large labelled set both exist.

---

## Part D: cost and time shortlist

Workshop volume: 500,000 messages a month, about 300 input and 60 output tokens each, so 150 million input and 30 million output tokens a month. Prices checked 16 Nov 2026 from pricing sites (see the Class 25 file for links); speed figures still to be read from Artificial Analysis.

| Candidate | Type | Input $/M | Output $/M | Monthly cost | Output speed (tokens/s) | Generation time for 60 tokens | Under $1,000? | Under 3 s? |
|---|---|---|---|---|---|---|---|---|
| Claude Haiku 5.5 | Fast, cheap proprietary | 0.10 | 0.50 | 150×0.10 + 30×0.50 = **$30** | n/a | n/a | Yes | Fill in |
| GPT-5.6 Luna | Cheaper middle option | 0.20 | 1.20 | 30 + 36 = **$66** | n/a | n/a | Yes | Fill in |
| Gemini 3.8 Flash | Fast proprietary | 0.75 (intro) | 3.75 (intro) | 112.5 + 112.5 = **$225** | n/a | n/a | Yes | Fill in |
| High-ranking proprietary model | e.g. a top-tier model | n/a | n/a | n/a | n/a | n/a | Check | Check |
| Open-weights model | e.g. a hosted open model | n/a | n/a | n/a | n/a | n/a | Check | Check |

Generation time = 60 ÷ output speed. As the workshop notes say, this leaves out time to first token, queueing and retries. All three priced candidates sit far below the $1,000 limit, so in this case cost won't decide. Quality on the golden set and speed will.

---

## Part E: decision memo (one page)

| Field | Entry |
|---|---|
| Use case and volume | Support message labelling and short reply; 500,000 messages a month |
| Customisation | Prompt with instructions and examples; retrieval for changing policies; no fine-tuning yet |
| Chosen model | **To decide after Part A:** the cheapest candidate that scores within 10 points of the best and replies in under 3 seconds. On price alone, Claude Haiku 5.5 is the front-runner |
| Fallback | The next-cheapest candidate that passed the same tests |
| Evidence | Golden set of 6 messages (too small: grow to at least 50 real messages before launch), held-out test rows, prices as above |
| Benchmark limits | Leaderboard scores measure general ability, not ZestCart's labels; our own golden set decides |
| Switch trigger | Move to the fallback if category accuracy on a weekly sample of 100 real messages falls below 90%, or monthly cost passes $1,000 |
