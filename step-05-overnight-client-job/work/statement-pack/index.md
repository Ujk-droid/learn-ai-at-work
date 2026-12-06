# Statement pack: Copperleaf Supply, 2 November 2026

Drafts for Rosa (Finance Manager) to check and sign. Nothing in this pack has been sent.

## Customers in the pack

| Customer ID | Name | Balance | Overdue amount | Stage reached | File |
| --- | --- | ---: | ---: | --- | --- |
| C001 | Harbourline Hotels Group | 10211.79 | 10211.79 | 60-day hold, policy 4.1, 4.3 and 5.1 | [C001-harbourline-hotels.md](C001-harbourline-hotels.md) |
| C005 | Morning Tide Coffee | 1539.89 | 202.72 | None (statement only) | [C005-morning-tide.md](C005-morning-tide.md) |
| C009 | Pocket Espresso Bar | 339.22 | 339.22 | 35-day phone call, policy 5.1 | [C009-pocket-espresso.md](C009-pocket-espresso.md) |
| C010 | Riverside Deli | 1144.43 | 495.46 | 7-day friendly reminder, policy 5.1 | [C010-riverside-deli.md](C010-riverside-deli.md) |
| C019 | Westgate College Catering | 4699.53 | 3978.99 | 7-day friendly reminder, policy 5.1 | [C019-westgate-college.md](C019-westgate-college.md) |
| C024 | Maple Court Care Home | 2417.84 | 1487.44 | 7-day friendly reminder, policy 5.1 | [C024-maple-court.md](C024-maple-court.md) |
| C025 | Fig & Honey Patisserie | 1316.03 | 708.88 | 7-day friendly reminder, policy 5.1 | [C025-fig-honey.md](C025-fig-honey.md) |
| C030 | Seven Bridges Hostel | 341.14 | 341.14 | 7-day friendly reminder, policy 5.1 | [C030-seven-bridges.md](C030-seven-bridges.md) |
| **Total** | **8 customers** | | **17765.64** | | |

## Needs a person

- C004 Brickyard Bistro: INV-4199 (1084.06, 33 days overdue) is in dispute and is the account's only past-due invoice, so the customer has no file in the pack. A person decides what, if anything, to do (policy 6.2).
- C001 Harbourline Hotels Group: 60-day stage reached (INV-4141, 72 days overdue). Hold proposal for the Finance Manager to approve or reject, and a final notice for the Finance Manager to sign; credit limit above 10,000, so the Owner must be told the same day if the hold is approved. See C001-harbourline-hotels.md.
- C001 Harbourline Hotels Group: account status in customers.csv is "Active - under review", which the policy does not explain. A person should check whether this changes how the account is chased.
- C009 Pocket Espresso Bar: 35-day stage reached (INV-4196, 37 days overdue). The Credit Controller needs to make the phone call; a call note is in C009-pocket-espresso.md.
- All customers with a draft letter: there is no approved reminder template in the files this job could read (policy 5.2 refers to one). The letters are plain drafts, and their wording must be checked against the approved templates before anything is sent.
- All customers: policy 5.2 says reminders are checked against the ledger before they are sent, and never sent for an invoice that has been paid, credited or disputed. This pack uses only figures.csv as at 2 November 2026; a person should check each chased invoice against the ledger first.

## Run notes

**Run finished:** 13:49 UTC on 6 December 2026 (the time on the machine that ran the job, in UTC; the brief's working date is 2 November 2026).

**Files read** (the three the brief names, plus the brief itself):

- `step-05-overnight-client-job/work/brief.md`
- `step-02-three-deliverables/work/claude/figures.csv`
- `copperleaf/customers.csv`
- `copperleaf/policies/credit-and-collections-policy.md`

No other file was opened. Files written: `index.md` and the 8 customer files in this folder; no other file was changed.

**Checks made:** every days-overdue figure in figures.csv was recomputed from its due date and 2 November 2026, and all matched; every due date is 30 days after its invoice date. Balances, overdue amounts and reminder totals were added up from figures.csv, and the overdue total in the table (17765.64) was re-added by hand. No customer in the pack has a balance more than 10 percent over its credit limit.

**Things I wasn't sure of:**

- C001 Harbourline Hotels Group: the files say nothing about which earlier reminders (7, 21, 35 days) were actually sent. The final notice therefore does not claim that earlier reminders were sent. Rosa may want to check the history before signing.
- C001 Harbourline Hotels Group: the final notice chases four invoices (7 or more days overdue), including INV-4193 (38 days) and INV-4207 (29 days), which on their own would be at earlier stages. I followed the brief: one letter at the highest stage, covering every invoice 7 or more days overdue. INV-4238 (5 days) is on the statement only.
- C009 Pocket Espresso Bar: INV-4206 (29 days) would on its own be at the 21-day second-reminder stage, but the brief asks only for the highest stage, so there is a call note and no letter.
- Statements list open invoices only. Policy Appendix B says a statement also shows payments and credits, but figures.csv has none, so none are shown.
- C004 Brickyard Bistro: besides the disputed INV-4199 it has INV-4283 (796.19, not yet due). It has no file, as the brief says, so no statement shows this balance.
- I don't know your time zone, so the finish time is in UTC.
