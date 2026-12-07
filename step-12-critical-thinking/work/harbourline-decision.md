# Harbourline Hotels Group (C001): credit hold decision

**For:** Amira, Owner and Managing Director · **Prepared by:** the Receivables Worker, as a draft for Ben and Rosa · **Ledger date:** 2 November 2026 · **Status:** draft advice, not a decision, and not sent to anyone

## The decision and who makes it

The decision is whether to place Harbourline's account on credit hold. Ben, the Credit Controller, proposes a hold and Rosa, the Finance Manager, approves it (policy 4.3 and section 11). Because Harbourline's limit is above 10,000, you are told the same day (4.3). Only Rosa may lift a hold (4.4). This note doesn't decide anything: a tool may only prepare a recommendation (1.2).

## The facts (only those marked checked in `claims.md`)

| Fact | Source |
| --- | --- |
| Harbourline's credit limit is 25,000. | `copperleaf/customers.csv`, row C001 |
| Harbourline owes 10,211.79 on 5 open invoices. | `step-02-three-deliverables/work/claude/figures.csv`, the five C001 rows |
| So the account is not over its limit, and the 10-percent-over trigger is not met. | `customers.csv` C001; `figures.csv`; policy 4.1 |
| Its oldest invoice, INV-4141, is 72 days overdue. | `figures.csv`, row INV-4141 |
| An account goes on hold when any invoice is more than 60 days overdue, so 4.1 calls for a hold. | Policy 4.1 |
| The limit is above 10,000, so the Owner is told the same day. | `customers.csv` C001; policy 4.3 |

## The options

1. **Hold now.** This follows 4.1, which is met. While the hold is on, no new orders are delivered on credit (4.2). Ben proposes, Rosa approves and you are told (4.3).
2. **Hold now, with a route to lift it.** This is the same hold as option 1, but Rosa also tells Harbourline what lifts it. Under 4.4, Rosa may lift the hold when the cause in 4.1 is cleared (INV-4141 paid) or when a written payment plan has been agreed. Harbourline's email offers a two-part plan. Rosa would have to agree that plan in writing before it counts.
3. **Keep delivering on credit.** **This departs from the policy.** Section 4.1 says the account "is placed on hold", and the policy gives no exception for a customer's promise or for a large account. Choosing this would mean overriding the policy you approved.

## Recommendation

Option 2. It follows the policy (4.1 to 4.4). It also gives Harbourline a clear, fast way back to normal terms that is written down, so no promise is taken on trust.

## Assumptions (not checked)

- *Assumption:* `figures.csv` holds every open Harbourline invoice, and nothing has been paid since 2 November.
- *Assumption:* INV-4141 is not disputed or credited.
- *Assumption, from the customer's email:* Harbourline's reason (a new finance system), its plan to pay by the end of November, and its two-part plan offer. None of these has been confirmed.
- *Assumption:* Rosa may still allow orders paid before delivery during the hold. Section 4.2 only stops deliveries on credit, and the policy doesn't say this either way.

## What would change the recommendation

- INV-4141 found paid, credited or disputed in the original invoice and payment files, or fewer than 61 days overdue on the date that matters.
- A written payment plan agreed before the hold is decided (4.4).
- More open Harbourline invoices than `figures.csv` shows, which could also change the limit check.
- Harbourline's other overdue invoices, which aren't checked yet. If one of them passes 60 days, paying INV-4141 alone would not clear the cause for long.
