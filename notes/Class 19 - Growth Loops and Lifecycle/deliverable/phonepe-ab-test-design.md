# PhonePe: A/B test design (Class 19 practice)

## The change being tested

After a successful UPI payment, the confirmation screen shows a card offering "Check your pre-approved loan limit". **Version A (control):** today's generic banner carousel. **Version B:** one card, personalised with the user's merchant category ("You paid kirana stores 14 times this month") and a single "See my limit" button.

## Hypothesis

If we show a single personalised loan card on the payment success screen instead of the generic carousel, more eligible users will check their limit, because the card is relevant to something they just did and asks for one tap, not a choice between banners.

## Metrics

| Type | Metric | Definition |
|---|---|---|
| **Primary** | Limit-check rate | Eligible users who tap through and see their limit ÷ eligible users who saw the success screen, within the same session |
| Secondary | Loan application starts | Users who start an application within 7 days ÷ users exposed |
| **Guardrail 1** | Payment-flow time | Median time from payment success to the next action. Must not rise by more than 5% |
| **Guardrail 2** | Complaint and "not interested" rate | Taps on "hide" or "not interested", plus support tickets mentioning loan offers. Must not rise significantly |
| Guardrail 3 (lending) | Early delinquency of loans from the test | 30+ DPD within 3 EMIs, compared with other channels. Checked after the test ends |

## Who is in the test

- Only users pre-approved by a lending partner (showing a loan offer to ineligible users is pointless and risks complaints).
- Randomised by user ID, 50/50, so the same person always sees the same version.
- Excluded: users who already have an active loan through PhonePe.

## Sample size

Assume a baseline limit-check rate of 2% and that a lift to 2.4% (a 20% relative lift) is worth acting on. At 95% confidence and 80% power, that needs roughly **21,000 users per group** (standard two-proportion calculation). With PhonePe's scale, the eligible pool fills that in a day, so run the test for **two full weeks** anyway, to cover salary-day and weekend patterns.

The 2% baseline is my assumption. The real baseline from current data should replace it before the test starts.

## Decision rule

- Ship B if the primary metric improves significantly **and** no guardrail is breached.
- If the primary metric wins but complaints rise, don't ship. Test a softer version (smaller card, shown only once a week).
- If there's no difference, keep A and test a different idea (for example, the offer at bill-payment time instead of after shop payments).

## Risks I would flag before running it

- **Regulation:** RBI's digital lending rules need clear disclosure of the lender and the key fact statement. The card must not look like a payment confirmation.
- **Novelty effect:** a new card gets taps in week 1 because it's new. Compare week 2 alone, not just the total.
- **Interference:** if other teams change the success screen during the test, the result is muddied. Freeze the screen for two weeks.
