# Pricing teardown and AI Career Coach tiers (Class 17 practice)

## 17.1 Six products, one per pricing model

Prices marked ✅ were checked on 16 Nov 2026 from news or pricing pages (links at the end). Others describe the structure only; check the current price before quoting it.

| Model | Product | How it charges | Why this model fits | Where it can go wrong |
|---|---|---|---|---|
| **Cost-plus** | A new-car loan (my own field) | Interest rate = cost of funds + expected credit loss + operating cost + margin. cercit's grid: 8.99% for Approve, 9.9% for Maybe | Money is a commodity; the lender must cover what the money costs and what bad loans cost | Ignores what the customer would pay; a competitor with cheaper funds wins on price |
| **Value-based** | cercit, to lenders | ₹250 per appraisal file, against about ₹95 of officer time a file (cercit sizing, 9 Oct 2026) | The price follows what the lender gains: faster turnaround, fewer bad loans, an audit trail | ₹250 is above the labour saved, so the pitch must prove the other gains or it fails |
| **Freemium** | Spotify | Free with ads; Premium removes ads and adds offline play. 499 million ad-supported users vs 306 million Premium (Q3 2026) ✅ | Music costs little to serve per extra listener; free users become the funnel and earn ad money meanwhile | If the free tier is too good, nobody upgrades |
| **Subscription (tiered)** | Spotify Premium India | ₹139 individual, ₹179 Duo, ₹229 Family a month; Student ₹69 ✅ (cut in May 2026, Lite tier dropped) | Steady monthly revenue; family plans lock in a whole household | India is price-sensitive: Spotify raised prices in Aug 2025 and cut them again in May 2026 |
| **Usage-based** | Claude Haiku 5.5 API | $0.10 per million input tokens and $0.50 per million output, for prompts under 100K tokens; 5x above that ✅ | Customers' usage varies hugely; paying per token matches cost to value | Bills are hard to predict; the 100K-token price jump can surprise teams |
| **Hybrid** | Groww | Free account and direct mutual funds, with charges per stock or F&O order, plus margin and other paid products | Free entry wins first-time investors (29% of NSE active clients, Sep 2026 ✅); trading charges earn from the active few | Revenue swings with trading activity; SEBI's F&O curbs hit the paid part directly |

**What the six together show:** the model follows the cost shape. Where the marginal cost is near zero (music, software), free tiers and subscriptions work. Where every unit has a real cost (money, compute), price follows usage or cost.

---

## 17.2 AI Career Coach: Free, Pro and Premium

The class left this as an open worksheet. My answers:

- **Pricing model:** freemium, then subscription, plus a one-off pack for people who only need help before one interview.
- **Pricing unit:** a mock interview with feedback. That is the moment the product delivers value, and it maps to the AI cost (minutes of voice and tokens).

| | Free | Pro | Premium |
|---|---|---|---|
| **Price** | ₹0 | ₹199 / month, or a one-off ₹99 interview pack | ₹599 / month |
| **Mock interviews** | 2 a month, text only | 15 a month, voice, in English, Hindi or one regional language | Unlimited, voice, all languages |
| **Feedback** | Overall score | Score per question, with what a strong answer looks like | Plus a 30-day improvement plan that tracks progress |
| **Resume help** | Checklist | AI review against a job description, 3 a month | Unlimited, plus a tailored version per job |
| **Human touch** | None | None | One 30-minute review with a human mentor a month |
| **Who it's for** | Trying it out | Actively applying | Switching careers, needs a plan |

**Free → Pro trigger:** the user finishes both free mocks and has an interview date coming up. Show "Your interview is in 6 days. Unlock voice practice for ₹99." The one-off pack catches people who won't commit to a monthly plan.

**Pro → Premium trigger:** three or more mocks in a month with a score that has stopped improving. Show the plateau and offer the mentor session and the improvement plan.

**Why these numbers:** ₹199 sits near what Indian users already pay for music (₹139) and video subscriptions, so it doesn't feel like a big decision. Premium is priced around the mentor's time, which is the real cost driver. At about ₹2 to ₹4 of AI cost per voice mock (my rough estimate), Pro stays profitable even at 15 mocks.

**What would change it:** if most paying users buy the ₹99 pack and never subscribe, the product is a "before an interview" tool. Then price per interview, not per month.

---

Sources (checked 16 Nov 2026): [Spotify Q3 2026 results](https://www.hypebot.com/spotify-q3-2026-788m-users-and-306m-subscribers/), [Spotify India price cut, May 2026](https://www.businesstoday.in/technology/story/spotify-cuts-subscription-prices-in-india-discontinues-premium-lite-531507-2026-05-14), [Claude Haiku 5.5 pricing](https://apidog.com/blog/claude-haiku-5-5-pricing/), [Groww Sep 2026 market share](https://inc42.com/buzz/brokers-in-september-groww-strengthens-lead-angel-one-closes-in-on-zerodha/).
