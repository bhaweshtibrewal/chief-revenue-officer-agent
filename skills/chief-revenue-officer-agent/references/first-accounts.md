# The first 50 accounts, for one person

You have about ten good first messages in you each week. This page decides who gets them. The points are a starting guess,
not research: after 20 contacts `scripts/first_accounts.py` shows which signals went with a reply in your own list.

## The five signals

| Signal | Points | It is a yes when | Where you see it |
|---|---|---|---|
| Came to you | 4 | they signed up, wrote, booked or asked in public | your sign-up list, inbox, comments |
| Has the problem | 3 | you can point at it: their page, their job advert, their own words | their site, job adverts, reviews |
| Something just happened | 3 in 30 days, 1 up to 90 | a dated event that makes the problem worse now | their news page, a new job advert, a move, a price change |
| Can pay alone | 2 | the person you write to can pay your price without asking anybody | company size, their title, your price |
| Warm route | 2 | somebody who knows both of you would say your name | your own contacts, ten minutes per account at most |

The most is 14. The cut-off is 7. Two rules stand above the points:

- **No visible problem, no message.** A big name with no trigger, no introduction and three people who must agree is the
  most common way to lose a month.
- **No permission, no message.** `may_contact` is no: the account never gets on the list. Rules on writing to strangers
  differ by country and by channel: a professional checks yours.

A question mark is worth more than a guess. The script lists the accounts where one answer would lift them over the
cut-off, so you look up that one thing and nothing else.

## The week

| Day | What | Limit |
|---|---|---|
| Monday | Fill in new rows, look up the open questions, run the script | 1 hour |
| Tuesday to Thursday | Write to the accounts on the list, a few each day | 10 new accounts |
| Friday | One follow-up to those who did not answer after a week. Record `contacted_on` and `replied` | one follow-up, then stop |

Fewer than ten over the cut-off? Send fewer. Use the hours to find better ones: ask each person who replied who else has
this problem.

## The first line, by the strongest signal

- **Came to you:** "You signed up on <day>. What were you hoping it would do for you?"
- **Something just happened:** "I saw that you <event>. When that happens, <the problem> usually gets worse. Is that so at
  your place?" Say "usually" only if you have seen it.
- **Warm route:** "<Name> said I should ask you how you handle <the problem>." Only when <Name> has agreed.
- **Only the problem:** "On <page> it says <their words>. How do you do that today?"

One question, no attachment, no price unless they ask. If they ask, answer.

## After 20 contacts

1. Run the script and read WHAT YOUR OWN REPLIES SAY. It counts replies with and without each signal.
2. A signal that does not help in your list: halve its points in the script's `POINTS` line.
3. Under 2 replies from 20 accounts over the cut-off: the list is not the problem. Change the first line or the offer.
4. Write down why each no was a no. Three times the same reason is a product question.

The number 20 is a rule of thumb. It is enough to notice a signal that does nothing, too few to prove one that works.
