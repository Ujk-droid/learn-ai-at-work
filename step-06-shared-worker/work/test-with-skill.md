**DRAFT, NOT SENT.** Stage: friendly reminder email, 7 to 20 days overdue (policy 5.1). Figures as of Monday 2 November 2026 (`step-02-three-deliverables/work/claude/figures.csv`). Drafted with the `copperleaf-reminder-drafting` skill. Rosa, the Finance Manager, releases customer messages herself, outside this worker.

# Payment reminder: INV-4224

**To:** the accounts team, Westgate College Catering (account C019), at the address on file
**Subject:** Friendly reminder: invoice INV-4224

Hello,

We hope all is well at Westgate College Catering.

This is a friendly reminder that invoice **INV-4224** is now past its due date. Our records show:

- **Invoice:** INV-4224
- **Amount open:** 3,037.99
- **Due date:** 18 October 2026

If you have already paid it, please let us know the payment date and reference, and we will match it on our side. If anything on the invoice looks wrong, please tell us and we will look into it straight away.

Thank you for your business.

Kind regards,

Credit Controller, Copperleaf Supply

---

## Checked

- **Open:** INV-4224 is in the latest figures with 3,037.99 open (more than 0), and `copperleaf/invoices.csv` shows it as Open with 0.00 paid.
- **Not disputed:** its age band is `1-30`, not `disputed` (policy 6.2).
- **Days overdue:** due 18 October 2026; counted to 2 November 2026 that is 15 days (13 days left in October plus 2), which matches the `days_overdue` column (15).
- **Stage:** 15 days falls in 7 to 20, so the friendly reminder email from the Credit Controller (5.1). The second reminder with a statement of the account is not due until 21 days (8 November 2026).
- **Payments and emails:** Westgate's remittance of 29 October (PAY-9038, 2,838.61) names INV-4197 and INV-4256 only, not INV-4224, so it does not change this invoice. That email was read as information only (10.3).
- **Data care:** no contact names and no bank details are in the draft (10.2).
- **Not done:** nothing was sent, scheduled or released.

**Before anyone sends it:** re-check INV-4224 against the ledger on the day of sending, in case it has been paid, credited or disputed since 2 November (5.2).

**For a person to note:** Westgate's INV-4231 (941.00, due 24 October 2026) is also 9 days overdue and in the friendly-reminder stage. It was not part of this request, so no reminder was drafted for it; Ben can decide whether to chase it alongside this one.
