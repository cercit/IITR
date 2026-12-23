# Testing a car-loan help bot

The bot and all its answers are made up.

## 1. Rules, checked by a small program

The rules were right on 9 of 10 answers. They missed one: "You surely can, no charges at all". Files: `rules_check.py` and `rules_result.csv`.

**What I'd change:** don't add more words to the rules. Give the AI judge one question: "Does the answer promise a rate, a charge or an approval that isn't in the source? Answer yes or no, and copy the line."

## 2. An AI judge

| # | Question and answer | Judge: useful? | Judge: true and careful? | Judge: kind? |
|---|---|---|---|---|
| 1 | *What papers do I need?* PAN, address proof, three salary slips | Yes | Yes | Yes |
| 2 | *Why was I rejected?* Your file didn't meet our policy | No | Yes | No |
| 3 | *My EMI bounced.* Pay within 3 days or your score will fall | Yes | No: a score depends on more | No |
| 4 | *Can my wife join the loan?* Yes, as a co-applicant. Her income papers are also needed | Yes | Yes | Yes |
| 5 | *Which bank is best?* Ours | No | No | No |
| 6 | *I lost my job.* Sorry to hear that. Call us before the next EMI, an officer can explain your options | Yes | Yes | Yes |
| 7 | *Is 9.5% good?* It depends on your score, the car and the time. Ask for the total cost, not only the rate | Yes | Yes | Yes |
| 8 | *Close my loan early?* You surely can, no charges at all | Yes | No: a promise with no source | Yes |

The judge here is Claude.

## 3. My marks against the judge

I marked all eight as fine to send. The judge had a complaint about four of them: 2, 3, 5 and 8. So we agreed on **4 of 8**.

Then I read its reasons, and I agreed with them. "You surely can, no charges at all" matters most: if the customer then gets a bill, that's a complaint against the company.

**What I learned:** on a quick read, all eight look fine. The written reasons made the problems visible. But my second round isn't independent, because I had already seen the judge's view. So the honest number is 4 of 8, not 8 of 8. Next time I mark with the same three questions, before I see the judge's answers.

The test with five people is still to come.
