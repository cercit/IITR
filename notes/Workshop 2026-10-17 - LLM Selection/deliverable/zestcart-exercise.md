# ZestCart: choosing the AI model for a support assistant (Workshop, 17 October)

ZestCart is the workshop's made-up 10-minute grocery app. It gets 500,000 support messages a month. Each one needs a label and a short, friendly reply. I had to decide how to set the model up, where customer data may go, and which model to use.

**My answer:** use the mid-size model (Model B) with instructions, five examples and policy look-up, on an enterprise API with masking. Don't fine-tune yet. Don't self-host.

All rupee figures come from the workshop's own assumptions at ₹90 to the dollar. They are not live prices.

---

## 7A. How to set the model up

| Rung | Accuracy | AI cost a month | Cost of wrong replies | All-in a month |
|---|---:|---:|---:|---:|
| 1. Plain prompt | 61% | ₹14,040 | ₹39,00,000 | ₹39,14,040 |
| 2. + instructions | 78% | ₹9,315 | ₹22,00,000 | ₹22,09,315 |
| 3. + 5 examples | 89% | ₹12,690 | ₹11,00,000 | ₹11,12,690 |
| **4. + policy look-up (RAG)** | **94%** | **₹20,790** | **₹6,00,000** | **₹6,20,790** |
| 5. Fine-tuned small model | 93% | ₹2,520 | ₹7,00,000 | ₹7,06,520 |

Rung 5 also carries ₹4,000 a month for the one-time tuning cost. Fine-tuning would need 93.9% accuracy to match rung 4, and the pilot got 93.0%. A wrong reply costs ₹20 to fix and an AI reply costs about 4 paise, so accuracy decides this, not tokens.

## 7B. Does it fit in the context window?

- With policy look-up, each message is **1,600 tokens** and fits all four models.
- Pasting the whole 80,000-token handbook makes it 81,000. That is too big for Model D's safe limit of 64,000, and on Model B it adds **₹10,71,900 a month**.
- The weekly digest of 4,000 messages (400,000 tokens) takes 1 call on Models A and B, 4 on C and 7 on D.

## 7C. Where may customer data go?

| Data | Public API | Enterprise API | Our own servers |
|---|---|---|---|
| Operational (55%) | Yes | Yes | Yes |
| Personal (30%) | Only masked | Yes | Yes |
| Payment (15%) | **Never** | Only masked | Yes |

| Plan | Allowed? | Cost a month |
|---|---|---:|
| P1. Everything on the public API | No, payment data is blocked | ₹30,790 |
| **P2. Everything on the enterprise API** | Yes | **₹57,027** |
| P3. Split between both | Yes, and the cheapest | ₹51,726 |
| P4. Self-hosted | Yes | ₹2,40,000 |

**I choose P2 over P3.** P3 saves ₹5,301 a month but relies on a classifier never sending a payment message down the wrong route. One mistake would cost more than the saving.

Self-hosting breaks even at 38.9 lakh messages a month, but those two GPUs can only serve 14.7 lakh. It doesn't pay at any volume they can handle.

## 7D. Which model?

| Model | Accuracy (≥90%) | Reply time (≤3 s) | Fits | India region | All-in a month |
|---|---|---|---|---|---:|
| A. Lite | **84%, fail** | 0.54 s | Yes | Yes | ₹16,05,760 |
| **B. Balanced** | 94% | 0.80 s | Yes | Yes | **₹6,20,790** |
| C. Frontier | 96% | 2.10 s | Yes | **Not confirmed, fail** | ₹5,80,900 |
| D. Open-source | **88%, fail** | 0.80 s | Yes | Yes | ₹14,40,000 |

## 7E. Decision memo

| Section | Decision |
|---|---|
| Use case | Label and reply to 500,000 support messages a month |
| Set-up | Instructions, five examples and policy look-up. ₹6,20,790 all-in against ₹7,06,520 for the tuned model |
| Context | 1,600 tokens a message. Never paste the full handbook |
| Hosting | Enterprise API with zero retention and an India region. Payment details masked first |
| Chosen model | **Model B.** The only one that passes all four gates |
| Fallback | **Model C.** It fails only the India-region gate |
| Switch when | Model C's provider confirms India residency (it would save ₹39,890 a month), or Model B drops below 90% on a weekly sample of 100 messages |
| Before launch | A golden set of 200 real messages, 94% correct, no promised refunds, no unmasked card or phone numbers in logs, replies under 3 seconds at the dinner peak of 3,333 messages an hour |

### What flips the decision

| Change | Result |
|---|---|
| Fine-tuned accuracy rises to 95% | Tune: all-in falls to ₹5,06,520 |
| Model C confirms an India region | Model C wins at ₹5,80,900 |
| Accuracy gate raised to 95% | No model passes |
| Handbook cut to 30,000 tokens | It fits Model D |
| Faster, cheaper GPUs | Still stay on the API, until 4.1 times today's volume |

---

## The live test: three prompts, six messages

I ran the workshop's six test messages through three versions of the prompt. Each was a fresh API call on 23 December 2026, using Google's free tier. Scoring: 1 point each for the exact label, valid JSON, and the reply rules (30 words or fewer, sorry once, points to the app, no refund promise).

| Version | Gemini 3.5 Flash-Lite | Gemini 3.1 Flash-Lite |
|---|---:|---:|
| A. "Label this message and write a reply" | **0 / 18** | **0 / 18** |
| B. Full instructions | **18 / 18** | **18 / 18** |
| C. Instructions + five examples | **18 / 18** | **18 / 18** |

Labels, JSON and word counts were checked by script. The reply rules were judged by reading each one (Claude did this pass; the replies are below). Reply times for B and C ran from 0.5 to 3.5 seconds, on a shared free tier.

**The plain prompt made up refunds.** On the missing-eggs, wrong-milk and late-with-missing-rice messages, both models said a refund had already been issued. For example: "I have gone ahead and processed a full refund for the oat milk." No system had done that.

**My prediction was wrong.** I expected the "late AND the rice is missing" message to fail even in version C, because none of the examples shows two problems. Both models got it right from the instruction alone.

**The test is too easy.** B and C both score full marks, so six messages can't show whether examples help. The next set needs Hinglish, sarcasm, two problems where one is only hinted at, and a direct demand for a refund amount.

I also tried Gemini 3.8 Flash. Its server was overloaded that night, so I stopped it after seven calls and gave it no score.

### Replies from version C, Gemini 3.5 Flash-Lite

| Message | Label | Reply |
|---|---|---|
| Rider hasn't moved, ice cream will melt | DELAY | Sorry for the delay! Your rider should be moving soon. Please check your live map in the app for updates. |
| Where are my eggs? | MISSING_ITEM | So sorry about the missing eggs! Please report the issue via the app so we can help you right away. |
| Charged ₹40 extra | PAYMENT_REFUND | So sorry about the charge mix-up! Please report this in the app so we can look into it for you. |
| Got oat milk, not dairy | REPLACEMENT_ISSUE | Sorry about the unexpected swap! Please let us know in the app which item you prefer and we'll help out. |
| Coupon screen keeps spinning | APP_BUG | Sorry about the trouble! Please restart the app and try applying your coupon again. |
| Late AND rice missing | MULTIPLE | So sorry about the delay and missing rice! Please use the app to check your live tracker and report the item. |

The first reply passes the rules but has a flaw they don't catch: "should be moving soon" is a guess. I'd add a rule: never state a delivery status you weren't given.

---

## Ten training-style rows

All six labels, two messy messages, and the last two kept aside for testing.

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
| 9 | "Payment failed but money debited" | PAYMENT_REFUND | "Sorry about that! Please open this payment in the app's order help so we can check it." | **Test** |
| 10 | "Rider called and said he can't find the address, it's been 20 min" | DELAY | "Sorry for the wait! Please check the delivery pin in the app and use the call option to guide the rider." | **Test** |

Ten rows only practise the format. Real tuning needs hundreds of consistent ones.

*The completed workbook, with every formula, is on my laptop. It is the course's file, so it isn't published here.*
