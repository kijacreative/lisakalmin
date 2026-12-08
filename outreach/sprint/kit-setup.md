# Setting up the sprint emails in Kit

Eleven emails, Dec 8 to 14. Files are in `outreach/emails/5-sprint-masterclass/`, `6-sprint-main-list/` and `7-sprint-buyers/`. Each has an `.html` (the designed email) and a `.txt` (subject lines, preview text, send time, audience and the plain-text copy).

## Broadcasts, not a sequence

Set these up as **11 scheduled broadcasts**, not a Kit sequence:

- They go out on **fixed dates** (Tue Dec 8 at 9 am, and so on). A sequence sends relative to when each person joined it, so people added on different days would get "We begin tomorrow" on the wrong day.
- A Kit sequence uses **one send time** for all its emails. These go at 8 am, 9 am, 10 am, 11 am, 2 pm, 3 pm, 4 pm and 5:30 pm.
- A scheduled broadcast works out who it goes to **when it sends**, so anyone who buys during the week (tag `mwm-buyer`) drops out of the later emails automatically.

## Before you start (once)

1. **Time zone:** Settings > General: the account time zone is **Pacific Time**. Every time below is Pacific.
2. **Discount code:** MIRACLE200 is active in Kit until Mon Dec 14, 5:30 pm PT.
3. **Turn off the old emails:** in Send > Broadcasts, unschedule (or delete the drafts of) `mc-5`, `mc-6`, `mc-7`, `main-4`, `main-5`, `clicker-1`, `clicker-2`, `clicker-3` and `last-call`. If any of them sit in a sequence instead, remove them from the sequence or turn those emails off.
4. **Buyer automation:** check the rule "purchase of Money Wealth and Miracles > add tag `mwm-buyer`" is on, and that all 9 current buyers have the tag.

## Step 1: make each email's template

Each `.html` file is a full Kit custom template for that one email (the copy is built in, with `{{ message_content }}` where Kit needs it).

1. Open the `.html` file in a text editor and copy all of it.
2. In Kit: **Send > Email Templates > New email template**, choose the HTML (code your own) option.
3. Name it with the file name, for example `sp-a1`, paste, and save.
4. Repeat for all 11.

## Step 2: create each broadcast

For each row in the table below:

1. **Send > Broadcasts > New broadcast.**
2. **Template:** choose the matching one (`sp-a1`, and so on).
3. **Body:** leave the editor body empty.
4. **Subject:** use Subject A from the `.txt` file. **Preview text:** from the `.txt` file.
5. **A/B test** (optional, only where the table says so): add Subject B. Kit tests both on part of the list for 4 hours, then sends the winner. Don't A/B test the Sunday and Monday emails; they're time-critical.
6. **Recipients:** set the filters from the audience list below.
7. **Send a test to yourself.** Check the name, the $597 card, the buttons, and (for the friend emails) that the friend link opens the course page with $597.
8. **Schedule** for the date and time in the table.

## Audiences

| Name | Filters in Kit |
|---|---|
| **Masterclass** (Series 5) | Subscribers with **any** of the tags `masterclass-nov19`, `masterclass-dec3`. **Exclude** tag `mwm-buyer`. |
| **Main list** (Series 6) | All subscribers. **Exclude** tags `masterclass-nov19`, `masterclass-dec3`, `mwm-buyer` and `quiz-lead`. |
| **Buyers** (Series 7) | Tag `mwm-buyer`. |

Tip: save the first two as Kit segments, so each broadcast only needs the segment picked.

## The schedule

| Day | Time (PT) | Email | Audience | A/B test? |
|---|---|---|---|---|
| Tue Dec 8 | 9:00 am | `sp-a1` One week from tonight | Masterclass | Yes |
| Tue Dec 8 | 10:00 am | `sp-b1` Who would you bring with you? | Buyers | No (small list) |
| Tue Dec 8 | 11:00 am | `sp-m1` Six evenings, starting Monday | Main list | Yes |
| Thu Dec 10 | 9:00 am | `sp-a2` Your questions, answered | Masterclass | Yes |
| Fri Dec 11 | 9:00 am | `sp-m2` "Why didn't anyone tell me this before?" | Main list | Yes |
| Sat Dec 12 | 10:00 am | `sp-a3` Who would you bring? | Masterclass | Optional |
| Sun Dec 13 | 4:00 pm | `sp-m3` We begin tomorrow | Main list | No |
| Sun Dec 13 | 5:30 pm | `sp-a4` 24 hours from now | Masterclass | No |
| Mon Dec 14 | 8:00 am | `sp-a5` Tonight, 5:30 pm PT | Masterclass | No |
| Mon Dec 14 | 2:00 pm | `sp-m4` Doors close at 5:30 pm PT | Main list | No |
| Mon Dec 14 | 3:00 pm | `sp-a6` 2½ hours | Masterclass | No |

## Check before Tuesday morning

- Send > Broadcasts shows 11 scheduled, and none of the 9 old ones.
- Every time is Pacific, and the dates match the table.
- The tests look right on a phone, in light and dark mode.
- Replies go to an inbox Lisa reads every day. Replies are the point of these emails.

## During the week

- Each evening, note seats, clicks and replies in the Seat Scorecard.
- On Mon Dec 14 after 5:30 pm PT, check nothing course-related is still scheduled.
