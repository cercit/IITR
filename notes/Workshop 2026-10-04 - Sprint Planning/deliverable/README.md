# UPI Recover: from PRD to sprint plan

In this workshop I turned my UPI Recover PRD into work a team could start on a Monday.

| What | Where |
|---|---|
| 8 user stories, each checked against INVEST | [Stories](https://github.com/cercit/upi-wrong-payment-recovery/blob/main/sprint-planning/user-stories-v2.md) |
| 48 acceptance criteria, 6 for each story | [Criteria](https://github.com/cercit/upi-wrong-payment-recovery/blob/main/sprint-planning/acceptance-criteria.md) |
| Size, risk and impact for each story | [Sizing](https://github.com/cercit/upi-wrong-payment-recovery/blob/main/sprint-planning/sizing.md) |
| What worked, and what the review caught | [Learnings](https://github.com/cercit/upi-wrong-payment-recovery/blob/main/sprint-planning/LEARNINGS-and-HANDOVER.md) |
| Everything in order | [Sprint planning folder](https://github.com/cercit/upi-wrong-payment-recovery/tree/main/sprint-planning) |

**What planning changed:** one story was too big, so I split it in two, which makes 9 in the plan. The split showed which work had to come first, and the plan went from 5 weeks to 9.

**What the review caught before any code:** a return payment would have shown the sender's UPI ID, which often contains a phone number. The fix was to show a masked name.
