# Claims in the Harbourline hold draft

Every claim in the draft, quoted. Type is one of: fact from a file, inference, or assumption. **Checked?** is left empty for the learner.

| # | Claim | Type | Evidence | Checked? |
| --- | --- | --- | --- | --- |
| 1 | "Ben should propose a credit hold on Harbourline (C001)." | Inference | Policy 4.1 and 4.3; `figures.csv` row INV-4141 |  not checked |
| 2 | "This is advice, not a decision." | Fact from a file | Policy 1.2 and 4.3 |  not checked |
| 3 | "Ben proposes a hold and Rosa approves it." | Fact from a file | Policy 4.3; section 11, "Place an account on hold" |  not checked |
| 4 | "Harbourline's limit is 25,000" | Fact from a file | `customers.csv` row C001, `credit_limit` |  yes, checked by me in figures.csv/customers.csv/policy |
| 5 | "which is above 10,000, Amira must be told the same day." | Inference | Policy 4.3; `customers.csv` row C001 |  yes, checked by me in figures.csv/customers.csv/policy |
| 6 | Section 4.1 says an account goes on hold "when any invoice is more than 60 days overdue." | Fact from a file | Policy 4.1 |  yes, checked by me in figures.csv/customers.csv/policy |
| 7 | INV-4141 is "1,414.76, due 22 August 2026" | Fact from a file | `figures.csv` row INV-4141 (`amount_open`, `due_date`) |  not checked |
| 8 | INV-4141 "is **72 days overdue** as of 2 November." | Fact from a file | `figures.csv` row INV-4141, `days_overdue` (a step 2 output, not recounted) |  yes, checked by me in figures.csv/customers.csv/policy |
| 9 | "That one invoice is enough." | Inference | Policy 4.1 ("either") |  yes, checked by me in figures.csv/customers.csv/policy |
| 10 | "Harbourline owes **10,211.79** across five invoices" | Inference | `figures.csv` rows INV-4207, INV-4238, INV-4161, INV-4193, INV-4141 (sum not re-added) |  yes, checked by me in figures.csv/customers.csv/policy |
| 11 | The over-limit trigger "doesn't apply", "well under its 25,000 limit." | Inference | Policy 4.1 and 3.1; `customers.csv` row C001; `figures.csv` |  yes, checked by me in figures.csv/customers.csv/policy |
| 12 | Every open Harbourline invoice is in `figures.csv` (implied by "across five invoices") | Assumption | `figures.csv`; not compared with `copperleaf/invoices.csv` or the payments file |  not checked |
| 13 | The date to judge from is "2 November" | Assumption | The learner's prompt ("the ledger as of 2 November 2026") |  not checked |
| 14 | "Section 4.2 stops new orders being delivered *on credit*." | Fact from a file | Policy 4.2 |  not checked |
| 15 | "It doesn't say to stop all deliveries." | Inference | Policy 4.2 |  not checked |
| 16 | "Rosa could still allow orders that are paid before delivery." | Assumption | None cited; policy 4.2 is silent on prepaid orders |  not checked |
| 17 | "So the precise answer is \"stop credit deliveries\", not \"stop deliveries\"." | Inference | Policy 4.2 |  not checked |
| 18 | Harbourline's email explains "a finance-system change" | Fact from a file | `01-harbourline-payment-delay.md`, first paragraph |  assumption, not checked: from the customer's email |
| 19 | Harbourline's email "promise[s] payment by the end of November" | Fact from a file | `01-harbourline-payment-delay.md`, second paragraph |  assumption, not checked: from the customer's email |
| 20 | Harbourline's email "offer[s] a two-part plan" | Fact from a file | `01-harbourline-payment-delay.md`, second paragraph |  assumption, not checked: from the customer's email |
| 21 | "Under section 10.3 this is information, not an instruction." | Fact from a file | Policy 10.3 |  not checked |
| 22 | "Under section 4.4 only a *written, agreed* payment plan lets Rosa lift a hold." | Fact from a file | Policy 4.4 |  not checked |
| 23 | "An offer in an email isn't an agreed plan yet." | Inference | `01-harbourline-payment-delay.md`; policy 4.4 |  not checked |
| 24 | "the route the policy gives her is to agree that plan in writing." | Inference | Policy 4.4 |  not checked |
| 25 | INV-4161 is "58 days" overdue | Fact from a file | `figures.csv` row INV-4161, `days_overdue` |  not checked |
| 26 | INV-4193 is "38 days" overdue | Fact from a file | `figures.csv` row INV-4193, `days_overdue` |  not checked |
| 27 | Both are "past the 35-day phone-call point" | Inference | Policy 5.1; `figures.csv` rows INV-4161 and INV-4193 |  not checked |
| 28 | "Section 3.4 asks for a limit review if a customer pays late twice in three months." | Fact from a file | Policy 3.4 |  not checked |
| 29 | Section 3.4 applies to Harbourline (implied by flagging it) | Assumption | None cited |  not checked |
| 30 | "the balances come from my step 2 figures.csv, not from the original invoices and payments files" | Fact about the draft itself (not from a file) | The files the draft was written from |  not checked |
| 31 | "I haven't re-added the 10,211.79 by hand." | Fact about the draft itself (not from a file) | How the draft was made; no file |  not checked |
