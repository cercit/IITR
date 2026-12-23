# UPI Recover: check and fixes before testing with people (Class 10)

The homework was to repair the prototype first, try every path, fix the buttons, and only then put it in front of people. This is the first half.

**What this is:** a walk through the whole [UPI Recover prototype](https://samsm.vercel.app/upi-wrong-payment-recovery/app/) on a phone-sized screen, with my own PRD open beside it. AI helped me run it and make the fixes.

**What this isn't:** a user test. Nobody else has tried it yet, so there are no completion rates here.

## The three tasks

1. You paid ₹4,500 to the wrong person. Try to get it back.
2. Find out who has your case now, and when you'll hear back.
3. Now be Ramesh, the person who got the money. Return it.

## What I found

The scale is the one from class: P0 can't finish, P1 major confusion, P2 finishes with a struggle, P3 small annoyance.

| # | Problem | Task | Level | Fixed |
|---|---|---|---|---|
| 1 | After Ramesh returned the money, the tracker still said "awaiting, 65%". The story had no ending | 3 | P1 | Yes |
| 2 | On a phone, my chat button sat on top of the Tracker tab | 2 | P1 | Yes |
| 3 | The first tap said "claim registered" before anything was sent | 1 | P1 | Yes |
| 4 | It promised a "reverse guarantee" and "94% success". My PRD says we can't guarantee anything | 1 | P1 | Yes |
| 5 | A help button dialled a real phone number | 2 | P1 | Yes |
| 6 | One case had two case numbers and two UPI IDs | 2 | P2 | Yes |
| 7 | Icons showed as words for about 9 seconds on slow mobile data | 1 | P2 | Yes |
| 8 | Ramesh could see Suresh's full name, a rating and an empty photo. The PRD allows a first name only | 3 | P2 | Yes |
| 9 | A pop-up message covered the send button | 1 | P2 | Yes |
| 10 | Nothing said that "Return" is the other person's phone | 3 | P2 | Yes |
| 11 | There was no way to say "this was a scam" | 1 | P2 | Yes |
| 12 | The receipt was dated October 2024, and some text was too small to read | All | P3 | Yes |

## After the fixes

- All three tasks can be finished, and both endings work: Ramesh returns the money, or says it wasn't a mistake.
- Every button was pressed on every screen. None is dead, and none is hidden behind something else.
- The layout holds on four screen sizes, from a small phone to a laptop.
- The icon file went from 3.9 MB to 7 KB, so icons now arrive with the page.

## What only real people can tell me

- Do they understand that Ramesh has to agree?
- Do they notice who has the case and by when, without being told?
- As Ramesh, would they trust this request, or take it for a scam?

The third one worries me most. The whole idea depends on it.

## Next

Five people, five minutes each, on their own phones: see the [5-minute test](UPI-Recover-5-minute-test.md). I'll add their results here.

## What I learned

The prototype looked finished. Walking through it like a stranger, with the PRD beside it, turned up 12 problems in one sitting. Four of them (1, 4, 8 and 11) broke rules I had already written in the PRD.
