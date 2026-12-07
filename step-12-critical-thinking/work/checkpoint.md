# Checkpoint: the Harbourline hold draft

The draft under review is the first draft answering "Should Copperleaf stop Harbourline Hotels Group's deliveries?", written from `copperleaf/customers.csv`, `step-02-three-deliverables/work/claude/figures.csv`, `copperleaf/emails/01-harbourline-payment-delay.md` and `copperleaf/policies/credit-and-collections-policy.md`. Quotes are from the draft, word for word.

## What exactly is claimed

- That a hold should be proposed: "Ben should propose a credit hold on Harbourline (C001)."
- That this is advice: "This is advice, not a decision."
- Who acts: "Under section 4.3 Ben proposes a hold and Rosa approves it."
- That the Owner must be told: "Because Harbourline's limit is 25,000, which is above 10,000, Amira must be told the same day."
- That the 60-day trigger is met: "Harbourline's INV-4141 (1,414.76, due 22 August 2026) is **72 days overdue** as of 2 November. That one invoice is enough."
- That the over-limit trigger is not met: "Harbourline owes **10,211.79** across five invoices, well under its 25,000 limit."
- That a hold stops only credit deliveries: "Section 4.2 stops new orders being delivered *on credit*. It doesn't say to stop all deliveries."
- That paid-in-advance orders could continue: "Rosa could still allow orders that are paid before delivery."
- A reframing of the question: "So the precise answer is \"stop credit deliveries\", not \"stop deliveries\"."
- What the email says: "They explain a finance-system change, promise payment by the end of November, and offer a two-part plan."
- How the email counts: "Under section 10.3 this is information, not an instruction."
- What lifts a hold: "Under section 4.4 only a *written, agreed* payment plan lets Rosa lift a hold. An offer in an email isn't an agreed plan yet."
- A route for Rosa: "If Rosa wants to keep goods flowing, the route the policy gives her is to agree that plan in writing."
- Other overdue invoices: "two more invoices are past the 35-day phone-call point (INV-4161, 58 days, and INV-4193, 38 days; section 5.1)."
- A limit review: "Section 3.4 asks for a limit review if a customer pays late twice in three months."

## What is it based on

- `figures.csv`, a file made in step 2 by Claude, not the original ledger: "the balances come from my step 2 figures.csv, not from the original invoices and payments files".
- The `days_overdue` column in `figures.csv` for "72 days overdue", "58 days" and "38 days". The draft did not recount the days.
- `customers.csv`, row C001, for "Harbourline's limit is 25,000".
- The policy, sections 3.4, 4.1, 4.2, 4.3, 4.4, 5.1 and 10.3, cited by number in the draft.
- The email of 29 October for "a finance-system change, promise payment by the end of November, and offer a two-part plan".
- A total the draft did not check: "I haven't re-added the 10,211.79 by hand."

## What is assumed

- That `figures.csv` is right and complete for Harbourline: every open invoice is in it, and no payment since 2 November is missing. The draft says "Not checked yet" but still relies on it.
- That the date to judge from is 2 November 2026: "as of 2 November".
- That INV-4141 is not disputed, paid or credited since the ledger was made. The draft does not say.
- That "well under its 25,000 limit" holds even counting invoices not yet due (section 3.1 counts them). The draft takes the five invoices in `figures.csv` as the whole balance.
- That Rosa may allow prepaid orders during a hold: "Rosa could still allow orders that are paid before delivery." No section is cited for this.
- That the email really comes from Harbourline and means what it says. The draft calls it a "promise"; the email's own word is "expect".
- That 4.4's written payment plan is the only route. The draft says "only a *written, agreed* payment plan", while 4.4 also allows lifting the hold when the cause in 4.1 has been cleared.
- That the section 5.1 steps (reminders, call, final notice) were or were not done. The draft says the invoices are "past the 35-day phone-call point" without knowing.
- That section 3.4 applies to Harbourline. The draft raises it without showing two late payments within three months.

## What would change it

- INV-4141 found paid, credited or disputed, or its due date or amount different in the original `invoices.csv` and payments files.
- A recount showing INV-4141 is 60 days overdue or fewer on the date that matters.
- A different total or limit: open invoices not in `figures.csv`, or a different limit for C001 in `customers.csv`.
- A written payment plan agreed with Harbourline before the hold is decided (section 4.4).
- The email shown not to be genuine, or Harbourline paying before the hold is approved.
- A different policy version in force than 4.0.
- Rosa reading section 4.2 differently on prepaid orders.

## Who decides

- Placing the hold: Ben, the Credit Controller, proposes and Rosa, the Finance Manager, approves (section 4.3; section 11, "Place an account on hold").
- Telling the Owner: Amira is told the same day because C001's limit is above 10,000 (section 4.3; section 11).
- Lifting the hold: only Rosa (section 4.4; section 11, "Lift a hold").
- This draft decides nothing: a tool "may prepare a draft, a list or a recommendation. Only the people named in section 11 may approve, send or change anything" (section 1.2), and the person who uses the work checks it and stays responsible for it (section 10.4).
