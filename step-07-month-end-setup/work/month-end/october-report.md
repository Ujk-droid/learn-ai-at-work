# Copperleaf month-end receivables report, run date 2026-11-02

> DRAFT for Rosa, Finance Manager. Nothing in this report has been sent to anyone. Holds and final notices below are for a person to decide.

## Inputs

- `copperleaf/invoices.csv`
- `copperleaf/payments-week-44.csv`
- `copperleaf/customers.csv`
- `copperleaf/policies/credit-and-collections-policy.md`
- `step-07-month-end-setup/work/month-end/corrections.csv`
- Policy version: 4.0, effective 1 March 2026
- Corrections applied: 5 rows for 4 payments

## Totals

| Band (days overdue) | Amount |
| --- | ---: |
| Not yet due | 18,028.55 |
| 1 to 30 | 11,946.45 |
| 31 to 60 | 3,908.97 |
| 61 to 90 | 1,414.76 |
| Over 90 | 0.00 |
| **Total open, without the disputed invoice** | **35,298.73** |
| Disputed, kept out of the bands | 1,084.06 |
| **Total open, with the disputed invoice** | **36,382.79** |

- Disputed, kept out of the bands: 1,084.06 (INV-4199)
- Unallocated payments: 1,917.76 (5 payments)
- Check: the bands add up to the open invoices one by one: yes

## Unallocated payments (policy 8.1: Ben to contact the customer within 5 working days)

| Payment | Payer | Amount | Reference | Why not applied |
| --- | --- | ---: | --- | --- |
| PAY-9040 | Quarry Lane Café | 152.91 | INV-4122 | INV-4122 is not open (already paid, settled or disputed) |
| PAY-9041 | KESTREL EVENTS LTD | 640.00 | KESTREL 2211 | payer is not a customer in customers.csv |
| PAY-9036 | Station Square Kiosks | 120.00 | INV-4242 | left over after the confirmed correction to INV-4242 |
| PAY-9042 | Little Fern Café | 212.40 | INV-9999 | reference is not one invoice number |
| PAY-9039 | Sunny Side Diner | 792.45 | INV-4215 | INV-4215 is not open (already paid, settled or disputed) |
| | **Total** | **1,917.76** | | |

## Five largest balances against credit limits

| Customer | Balance (incl. disputed) | Credit limit | Used |
| --- | ---: | ---: | ---: |
| Harbourline Hotels Group | 10,211.79 | 25,000.00 | 41% |
| The Lantern Room | 6,484.91 | 7,000.00 | 93% |
| Westgate College Catering | 4,699.53 | 15,000.00 | 31% |
| Maple Court Care Home | 2,417.84 | 7,000.00 | 35% |
| Saltmarsh Inn | 2,157.01 | 10,000.00 | 22% |

## Accounts that meet the hold rule (policy 4.1), for Rosa to approve

- Harbourline Hotels Group: INV-4141 is 72 days overdue

## Invoices at the final-notice stage (policy 5.1: 45 to 60 days overdue)

- INV-4161, Harbourline Hotels Group: 1,115.12, 58 days overdue

Disputed invoices are left out of the hold, final-notice and reminder lists (policy 6.2); a person decides on them.
