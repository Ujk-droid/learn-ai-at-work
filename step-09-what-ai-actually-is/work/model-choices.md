# Model choices for Copperleaf jobs

**Date:** 6 December 2026

These are my proposed picks, to test in instruction 11 before I rely on them. Models and settings change, so this list is only true for the date above.

## What my apps show today

| Account | Models | Effort setting shown |
|---|---|---|
| Claude, Pro account | Opus 5.5, Haiku 5.5 | Medium (on Opus 5.5) |
| Claude, Free account | Sonnet 5.5, Haiku 5.5 | None listed |

I'm not using ChatGPT for this step, so there is no ChatGPT column.

## My choices

| Copperleaf job | Pro account | Free account | Why |
|---|---|---|---|
| Matching payments | Opus 5.5, Medium | Sonnet 5.5 | The rules are strict (policy 8.1: no match by guesswork, anything unclear goes to unallocated), and the week's payments include partial, combined and duplicate ones, so I want the stronger model to hold the rule. |
| The month-end report | Haiku 5.5 | Haiku 5.5 | The arithmetic is done by a Python script, not the model, so the faster model is enough to run it and lay out the results, and I check the totals myself. |
| Drafting a reminder | Opus 5.5, Medium | Sonnet 5.5 | The draft goes to a customer once Rosa releases it, so the tone and the facts have to be right first time. |
| Summarising a customer email | Haiku 5.5 | Haiku 5.5 | A short email is quick to check against the original, and the summary decides nothing (I still read the email itself, in case it asks for something it shouldn't). |
| A decision note for Amira | Opus 5.5, Medium | Sonnet 5.5 | It is a judgment that weighs the policy, the figures and the risk, and Amira acts on it, so it needs the most capable model I have. |

## Tested

I ran both jobs on Haiku 5.5 and on Sonnet 5.5.

**Job A, counting C001's open invoices with code.** Haiku 5.5 got 5, the same as Sonnet 5.5 and the same as my own count in Excel. It was right, and it was fast.

**Job B, Harbourline, using only the policy.** Haiku 5.5 and Sonnet 5.5 both cited sections 4.1, 4.3, 4.4, 3.5, 5.1 and 10.3 correctly. Both said they would need the invoice ages, the balance and the credit limit before deciding. Sonnet 5.5 went further: it listed what the policy does not say (who signs a payment plan), and it said that longer terms are the Owner's call (section 2.4).

**What I take from this.** Haiku is good enough for simple, checkable, repeated work, such as counting with code and looking up rules. A judgment for Amira, or anything that leaves the company, needs the stronger model and a person to check it. Always picking the strongest model would cost Copperleaf more time and more usage on jobs that a cheaper model does just as well. And no model can know what is not in its training or in front of it.
