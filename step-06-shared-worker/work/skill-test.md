# Skill test: the Westgate reminder with and without the skill

Compares `test-without-skill.md` (plain prompt, no skill) with `test-with-skill.md` (drafted with the `copperleaf-reminder-drafting` skill). Both are reminders to Westgate College Catering (C019) for INV-4224, dated Monday 2 November 2026. Every point below was checked against the files named, not against earlier summaries.

**The correct Westgate balance after last week's payments is 4,699.53** (`step-02-three-deliverables/work/claude/figures.csv`: INV-4266 720.54 + INV-4224 3,037.99 + INV-4231 941.00). Before PAY-9038 it was 7,538.14 (`copperleaf/invoices.csv`, the five Open C019 invoices); 7,538.14 − 2,838.61 = 4,699.53.

## Side by side

| Point | Without the skill | With the skill |
| --- | --- | --- |
| Figures file used | The raw client files: `copperleaf/invoices.csv`, `customers.csv`, `payments-week-44.csv`, `emails/04-westgate-remittance.md` and the policy. Did not use `figures.csv`. | `step-02-three-deliverables/work/claude/figures.csv` (named at the top), cross-checked with `copperleaf/invoices.csv`. |
| Westgate balance stated | Not in the email itself. In the "How I checked it" table: "open balance 7,538.14 before last week's payment (4,699.53 after it if PAY-9038 is applied as the remittance says)". The 4,699.53 matches the correct figure. | None stated. Only the invoice: "Amount open: 3,037.99". |
| Stage and policy section | Friendly reminder, policy 5.1, worked out in the check table only (15 days overdue; 7 days = friendly, 21 = second reminder). Not stated at the top. | Stated in the first line: "Stage: friendly reminder email, 7 to 20 days overdue (policy 5.1)". Also gives the date the next stage is due (8 November 2026). |
| "DRAFT, NOT SENT" | Not in those words. Says "DRAFT ONLY. Not sent." in a banner, with Rosa releasing it. | Exactly "DRAFT, NOT SENT." as the first words, with Rosa releasing it. |
| Contact names | No personal names. Addressed to "Westgate College Catering, Accounts payable" with the email address from `customers.csv`. Signed "[Name]". Cites policy 10.2. | No personal names and no email address: "the accounts team ... at the address on file". Signed "Credit Controller". Cites policy 10.2. |
| Flagged for a person | Four points for Rosa: (1) who signs it, Ben under 5.1 or Rosa; (2) INV-4231, 941.00, also overdue; (3) the ledger has not yet applied PAY-9038, so check before thanking the customer; (4) assumption that no earlier reminder was sent. | Two points: re-check INV-4224 against the ledger on the day of sending (5.2); INV-4231, 941.00, also overdue, for Ben to decide. |

## What the skill changed, and would Rosa want it?

- **Figures source:** the skill used the agreed `figures.csv` instead of rebuilding from raw files. Yes, Rosa would want one agreed set of figures, though the without-skill run's figures were also right.
- **Account balance:** the skill dropped the account-level balance and the credit-limit/hold check from its notes. Probably not: keeping "balance 4,699.53, under the 15,000 limit, no hold" in the checks costs one line and shows the hold rule was looked at.
- **Stage at the top:** the skill puts the stage and policy section in the first line. Yes, Rosa can see at a glance the draft follows 5.1.
- **Draft label:** the skill uses the exact words "DRAFT, NOT SENT". Yes, one consistent label is easier to spot.
- **Thanking for the 29 October payment:** the plain draft thanked Westgate in the email for 2,838.61, based on their remittance email before the ledger showed it; the skill left this out. Yes, Rosa would want it left out until the payment is applied (policies 5.2 and 10.3).
- **Address and signature:** the skill uses "address on file" and signs as "Credit Controller", as 5.1 says. Yes for the signature, since it settles the who-signs question; the address change makes no real difference.
- **Payment terms line:** the skill dropped "terms are 30 days, please quote INV-4224". Neutral: harmless either way at the friendly stage.
- **Flags:** the skill flags fewer things and drops the "no earlier reminder was sent" assumption. No: Rosa would want that assumption kept visible, because the files hold no reminder record.
