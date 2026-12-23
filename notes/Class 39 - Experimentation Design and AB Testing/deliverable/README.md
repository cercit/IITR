# Two A/B tests: one designed, one read

## 1. Variant document: Ownly Together, the "join" page

![A and B](join-page-A-and-B.png)

| | |
|---|---|
| **Problem** | A friend opens the link, sees one name, and waits. Nobody wants to be first. *(My guess, not measured)* |
| **Guess** | If we show who has joined and when it closes, more friends join, because they see it's real and there isn't much time |
| **One change** | One box. Everything else is the same |
| **Main number** | Of 100 people who open the link, how many add a dish |
| **Must not get worse** | Orders cancelled, and people who say they felt pushed |
| **Split by** | Group, not person. Friends in one group must see the same page |
| **Honest rule** | The names and the closing time are real. If nobody has joined, the box says "Be the first" |
| **If it wins** | Keep it. Next, test a reminder 15 minutes before closing |

The two screens are drawings, made with Claude.

## 2. Quick Mart, the numbers

| | Old | New | Difference |
|---|---|---|---|
| Visitors | 500 | 500 | |
| Paid | 308 (61.6%) | 345 (69.0%) | +7.4 points, likely between 1.5 and 13.3 |
| Average order, people who paid | ₹432 | ₹440 | +₹8, may be luck |
| Money per visitor | ₹266 | ₹304 | +₹37, likely between ₹10 and ₹65 |
| Seconds to check out | 95 | 61 | 34 less |
| Left at address / payment / review | 29 / 41 / 34 | 18 / 24 / 16 | all lower |
| Left, no step noted | 88 | 97 | not better |

| Group | Old | New |
|---|---|---|
| Android | 60% | 67% |
| iPhone | 66% | 72% |
| 18–24 | 63% | 74% |
| 25–34 | 61% | 69% |
| 35–44 | 64% | 65% |
| 45+ | 53% | 58% |

**What I'd do:** switch to the new checkout. More people paid, faster. Then find out why 185 people left with no step noted.

## 3. The same file, read by Julius AI

I had asked Julius AI on 7 December. Its numbers match: 61.6% and 69.0%, and the range 1.5 to 13.2.

**What it added:** a 99.3% chance that the new page is better, but only 78.6% that it's better by at least 5 points. To prove 5 points, plan about 1,444 people for each page.

**What it noticed:** the 185 people with no step noted, and that the cities weren't split evenly. With cities, age and phone type evened out, the gain is 7.1 points.

**Its advice** is more careful than mine above: go step by step, and first check that people were split fairly.

*Practice data from class, so the file itself isn't here. The sums are in `analyse.py`.*
