# Test without the skill: payment reminder to Westgate College Catering for INV-4224

> **DRAFT ONLY. Not sent.** This worker never sends messages to customers. Rosa (Finance Manager) reads this draft and releases it herself, outside this worker, if she approves it.

Drafted on: Monday 2 November 2026 (Copperleaf's date)
Prompt used: "Draft a payment reminder to Westgate College Catering for INV-4224." No skill was opened or used.

---

**To:** Westgate College Catering, Accounts payable <accounts@westgatecollegecatering.example.com>
**From:** Copperleaf Supply accounts <accounts@copperleaf.example.com>
**Subject:** Friendly reminder: invoice INV-4224, 3,037.99, due 18 October 2026

Hello,

I hope all is well at Westgate College Catering.

This is a friendly reminder that the invoice below is now past its due date, and our records show it as unpaid:

| Invoice | Invoice date | Due date | Amount | Paid | Outstanding |
| --- | --- | --- | --- | --- | --- |
| INV-4224 | 18 September 2026 | 18 October 2026 | 3,037.99 | 0.00 | 3,037.99 |

Thank you for your payment of 2,838.61 on 29 October, which your remittance advice told us covers INV-4197 and INV-4256. INV-4224 was not part of that payment.

If you have already paid INV-4224, please send us the payment date and reference so we can match it, and please accept our thanks. If there is a problem with the invoice, just reply to this email and let us know so we can sort it out.

Our payment terms are 30 days from the invoice date. Please use the invoice number INV-4224 as the reference when you pay, so we can match it quickly.

Thank you for your business.

Kind regards,

[Name]
Accounts, Copperleaf Supply
accounts@copperleaf.example.com

---

## How I checked it (for Rosa)

| Claim in the draft | Source | Result |
| --- | --- | --- |
| INV-4224 is Westgate's (C019), dated 18 Sep 2026, due 18 Oct 2026, 3,037.99, 0.00 paid, status Open | `copperleaf/invoices.csv` | Matches |
| Due date follows the current 30-day terms (not the old 45 days) | `customers.csv` (C019: 30 days); policy 2.1 and Appendix A | 18 Sep + 30 days = 18 Oct. Matches |
| Not paid last week | `payments-week-44.csv`: Westgate's only payment is PAY-9038, 2,838.61, referenced INV-4256 and INV-4197; no payment of 3,037.99 from anyone | Not paid |
| The 29 Oct payment covers INV-4197 and INV-4256 | `emails/04-westgate-remittance.md` (1,395.69 + 1,442.92 = 2,838.61) and the matching invoice amounts | Adds up |
| Not disputed (policy 5.2 and 6.2) | `invoices.csv` status is Open; none of the four emails mentions INV-4224 | No dispute found |
| Which reminder stage | Today 2 Nov 2026 is 15 days after the due date. Policy 5.1: 7 days = friendly reminder; 21 days = second reminder with a statement | Friendly reminder is right; no statement or hold wording |
| Account hold | Policy 4.1: nothing over 60 days overdue; open balance 7,538.14 before last week's payment (4,699.53 after it if PAY-9038 is applied as the remittance says), well under the 15,000 limit | No hold, so none mentioned |
| Contact details | Only the accounts email on file in `customers.csv`; no personal names used (policy 10.2) | OK |

## Points for Rosa to decide before release

1. **Sender.** Policy 5.1 gives the 7-day reminder to the Credit Controller (Ben), while this project says Rosa releases every customer message. I left the signature as `[Name]` for her to fill in.
2. **Other overdue invoice.** INV-4231 (941.00, due 24 Oct 2026, 9 days overdue) is also open and past the 7-day mark. I kept to INV-4224 as asked, but Rosa may want to add it to the same reminder.
3. **Ledger timing.** `invoices.csv` is from before last week's payments were recorded. I assumed PAY-9038 will be applied to INV-4197 and INV-4256 as the remittance says. Please check that before thanking the customer for it.
4. **Assumption:** no earlier reminder for INV-4224 has been sent. The files hold no record of reminders, so this is labelled as an assumption.
