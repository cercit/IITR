# Events data practice: pivot, funnel and diagnosis (Class 16)

**Data used:** the Quick Mart checkout test that Arun shared in Class 39. The Groww events file from Class 16 was only posted in the live chat and I don't have it, so I did the same exercise on this one. It has 1,000 checkout sessions: 500 saw the current checkout (Control) and 500 saw the new one (Treatment).

**Counting unit:** one row is one session, and all 1,000 session IDs are unique. Nothing in the file identifies a person, so I say "sessions" and never "customers".

## 1. Checks before any insight

| Check | Result |
|---|---|
| Duplicate sessions | None |
| Split between versions | 500 and 500 |
| Reached checkout | "Yes" on every row, so this file only covers checkout onwards |
| Order value on sessions that didn't buy | Always 0, so it must be left out of an average order value |
| Device mix (Android) | 346 of 500 in Control, 337 of 500 in Treatment. Close enough |
| Age 18 to 24 | 136 against 156. A small tilt towards Treatment |
| Dates | None in the file, so I can't check for a festival week or a weekday effect |
| **Drop-off step on sessions that didn't buy** | **"None" on 185 of 347. More than half the losses have no recorded step** |

## 2. Pivot

| | Control | Treatment | Difference |
|---|---:|---:|---|
| Sessions | 500 | 500 | |
| Orders | 308 | 345 | +37 |
| **Conversion** | **61.6%** | **69.0%** | **+7.4 points** (95% range: 1.5 to 13.3) |
| Average order value, buyers only | ₹432 | ₹440 | +₹8, within noise (±₹17) |
| Median order value, buyers only | ₹440 | ₹435 | −₹5 |
| Revenue per session | ₹266 | ₹304 | +₹37 (±₹28) |
| Average time in checkout | 95 sec | 61 sec | 34 seconds faster |

The conversion gap would come up by chance about 1 time in 70 if the two versions were really the same (p = 0.014).

## 3. Funnel

The steps are in journey order, as used in class: address, payment, review, order.

| Step | Control: sessions left | Lost here | Treatment: sessions left | Lost here |
|---|---:|---:|---:|---:|
| Reached checkout | 500 | | 500 | |
| After address | 471 | 29 | 482 | 18 |
| After payment | 430 | 41 | 458 | 24 |
| After review | 396 | 34 | 442 | 16 |
| **No step recorded** | | **88** | | **97** |
| Order placed | **308** | | **345** | |

```mermaid
xychart-beta
    title "Sessions lost at each step (first bar Control, second Treatment)"
    x-axis ["Address", "Payment", "Review", "Not recorded"]
    y-axis "Sessions lost" 0 --> 100
    bar [29, 41, 34, 88]
    bar [18, 24, 16, 97]
```

## 4. Diagnosis

**What the data shows.** The new checkout gets more orders. Losses fall at all three recorded steps, from 104 sessions to 58, and people finish faster. Payment is the biggest recorded leak in both versions.

**It doesn't trade away order value.** My class notes say Control had the higher average order. Recalculated from the file, the averages are ₹432 for Control and ₹440 for Treatment, which is the other way round. Control is only ahead on the median (₹440 against ₹435). The honest reading is that order value did not change, and revenue per session went up because more sessions ended in an order.

**What I can't explain.** The sessions with no recorded step went slightly up, from 88 to 97. If many of those were really payment failures, the improvement at the payment step would be smaller than it looks. This doesn't change the overall conversion result, but it does mean I can't yet say *which* step the redesign fixed.

**Segments.** The gain shows on both Android (59.5% to 67.4%) and iOS (66.2% to 72.4%). It looks larger for ages 18 to 24 and close to nothing for 35 to 44, and Ahmedabad and Pune show no gain at all. The city groups have only 42 to 101 sessions each, so I treat these as questions to test. They aren't findings.

## 5. What I'd do next

1. **Fix the tracking first.** Record a step and an error reason for every abandoned checkout, including "closed the app" and "payment timed out". Target: under 5% unrecorded.
2. **Check the calendar.** Confirm the test ran at least two full weeks and had no sale or festival in it.
3. **Roll out to half of traffic** if the calendar check is clean. Watch revenue per session as the main measure, with refunds, payment failures and support contacts as guardrails.
4. **Then look at payment**, the largest recorded leak. Split it by method and by failure reason before designing anything.

## What I learned

The pivot itself was the easy part. The two useful finds came from checking: reading what "None" meant in the drop-off column, and recalculating a number that was already in my class notes.

*Method: conversion compared with a two-proportion z-test; ranges are 95% confidence intervals. The working file with formulas is on my laptop. The raw data belongs to the course, so it isn't published here.*
