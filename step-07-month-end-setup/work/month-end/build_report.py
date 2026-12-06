"""Copperleaf month-end receivables report.

Follows instructions.md in this folder. Run it from anywhere with the run date:
    python build_report.py 2026-11-02
It reads the inputs, changes none of them, and writes october-report.md here.
"""
import csv
import re
import sys
from datetime import date
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]  # the repo root, so the script works wherever it is run from
INVOICES = ROOT / "copperleaf" / "invoices.csv"
PAYMENTS = ROOT / "copperleaf" / "payments-week-44.csv"
CUSTOMERS = ROOT / "copperleaf" / "customers.csv"
POLICY = ROOT / "copperleaf" / "policies" / "credit-and-collections-policy.md"
CORRECTIONS = HERE / "corrections.csv"
REPORT = HERE / "october-report.md"

BANDS = ["Not yet due", "1 to 30", "31 to 60", "61 to 90", "Over 90"]
NEEDED = {
    INVOICES: {"invoice_no", "customer_id", "due_date", "amount", "amount_paid", "status"},
    PAYMENTS: {"payment_id", "payer_name", "amount", "reference"},
    CUSTOMERS: {"customer_id", "name", "credit_limit"},
    CORRECTIONS: {"payment_id", "invoice_no", "confirmed_by", "date", "note"},
}


def stop(problem):
    # Instructions section 6: say what is wrong rather than guess.
    sys.exit(f"STOPPED: {problem}")


def read_csv(path):
    if not path.exists():
        stop(f"missing input file {path.relative_to(ROOT)}")
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        missing = NEEDED[path] - set(reader.fieldnames or [])
        if missing:
            stop(f"{path.relative_to(ROOT)} has no column(s) {', '.join(sorted(missing))}")
        return list(reader)


def money(text):
    # Decimal, not float, so amounts match to the cent.
    return Decimal(text.strip())


def fmt(amount):
    return f"{amount:,.2f}"


def band_for(days_overdue):
    if days_overdue <= 0:
        return "Not yet due"
    if days_overdue <= 30:
        return "1 to 30"
    if days_overdue <= 60:
        return "31 to 60"
    if days_overdue <= 90:
        return "61 to 90"
    return "Over 90"


def main():
    if len(sys.argv) != 2:
        stop("give the run date, for example: python build_report.py 2026-11-02")
    run_date = date.fromisoformat(sys.argv[1])

    invoices = {r["invoice_no"]: r for r in read_csv(INVOICES)}
    payments = read_csv(PAYMENTS)
    customers = {r["customer_id"]: r for r in read_csv(CUSTOMERS)}
    # One payment can have several rows when a person confirmed it pays several invoices.
    correction_rows = read_csv(CORRECTIONS)
    corrections = {}
    for r in correction_rows:
        corrections.setdefault(r["payment_id"].strip(), []).append(r)
    if not POLICY.exists():
        stop("missing the credit and collections policy")
    found = re.search(r"\|\s*Version\s*\|\s*([^|]+?)\s*\|", POLICY.read_text(encoding="utf-8"))
    effective = re.search(r"\|\s*Effective from\s*\|\s*([^|]+?)\s*\|", POLICY.read_text(encoding="utf-8"))
    policy_version = found.group(1) if found else "NOT FOUND, check the policy header"

    # Payer must be the invoice's own customer, so map names to customer IDs.
    customer_by_name = {c["name"].strip(): cid for cid, c in customers.items()}

    balance = {no: money(r["amount"]) - money(r["amount_paid"]) for no, r in invoices.items()}

    def is_open(no):
        return no in invoices and invoices[no]["status"] not in ("Paid", "Disputed") and balance[no] > 0

    applied, unallocated = [], []
    for p in payments:
        amount, ref = money(p["amount"]), p["reference"].strip()
        payer_id = customer_by_name.get(p["payer_name"].strip())

        # Rule 1: payer, reference and amount all match one open invoice exactly.
        if is_open(ref) and invoices[ref]["customer_id"] == payer_id and amount == balance[ref]:
            balance[ref] -= amount
            applied.append((p, ref, "exact match"))
            continue

        # Rule 2: a person confirmed it (policy 8.1); the confirmation is the authority, not the data.
        fixes = corrections.get(p["payment_id"].strip())
        if fixes:
            left = amount
            for fix in fixes:
                target = fix["invoice_no"].strip()
                if not is_open(target):
                    # Don't move money to an invoice that isn't open; leave it for a person.
                    continue
                # Each confirmed invoice takes up to its open balance, so a part payment
                # leaves the rest open and a split payment settles each invoice in turn.
                used = min(left, balance[target])
                balance[target] -= used
                left -= used
                applied.append((p, target, f"correction confirmed by {fix['confirmed_by']} on {fix['date']}"))
            if left > 0:
                # Policy 8.1: money beyond what the confirmed invoices owe is never guessed onto others.
                targets = ", ".join(f["invoice_no"].strip() for f in fixes)
                extra = dict(p, amount=str(left))
                unallocated.append((extra, f"left over after the confirmed correction to {targets}"))
            continue

        # Everything else waits for a person; say why so Ben knows whom to call.
        if payer_id is None:
            reason = "payer is not a customer in customers.csv"
        elif ref not in invoices:
            reason = "reference is not one invoice number"
        elif invoices[ref]["customer_id"] != payer_id:
            reason = "reference is another customer's invoice"
        elif not is_open(ref):
            reason = f"{ref} is not open (already paid, settled or disputed)"
        elif amount < balance[ref]:
            reason = f"part payment of {ref} (open balance {fmt(balance[ref])})"
        else:
            reason = f"overpayment of {ref} (open balance {fmt(balance[ref])})"
        unallocated.append((p, reason))

    # Age what is still open as of the run date, never today's date.
    open_rows, disputed_rows = [], []
    for no, r in invoices.items():
        if r["status"] == "Disputed" and balance[no] > 0:
            disputed_rows.append((no, r, balance[no]))
        elif is_open(no):
            days = (run_date - date.fromisoformat(r["due_date"])).days
            open_rows.append((no, r, balance[no], days))

    band_totals = {b: Decimal("0") for b in BANDS}
    for no, r, bal, days in open_rows:
        band_totals[band_for(days)] += bal
    total_open = sum(band_totals.values())
    check_open = sum(bal for _, _, bal, _ in open_rows)
    disputed_total = sum(bal for _, _, bal in disputed_rows)
    unallocated_total = sum(money(p["amount"]) for p, _ in unallocated)

    # A customer's balance is everything it owes (policy Appendix B), so disputed counts here.
    owed = {}
    for no, r, bal, _ in open_rows:
        owed[r["customer_id"]] = owed.get(r["customer_id"], Decimal("0")) + bal
    for no, r, bal in disputed_rows:
        owed[r["customer_id"]] = owed.get(r["customer_id"], Decimal("0")) + bal

    # Policy 4.1: over 60 days overdue, or more than 10 percent over the limit.
    holds = {}
    for no, r, bal, days in open_rows:
        if days > 60:
            holds.setdefault(r["customer_id"], []).append(f"{no} is {days} days overdue")
    for cid, total in owed.items():
        limit = money(customers[cid]["credit_limit"])
        if total > limit * Decimal("1.10"):
            holds.setdefault(cid, []).append(f"balance {fmt(total)} is over 110% of limit {fmt(limit)}")

    # Policy 5.1: 45 days is the final notice; from 61 the account goes to the hold list instead.
    final_notice = [(no, r, bal, days) for no, r, bal, days in open_rows if 45 <= days <= 60]

    def name(cid):
        return customers[cid]["name"] if cid in customers else f"{cid} (not in customers.csv)"

    out = []
    out.append(f"# Copperleaf month-end receivables report, run date {run_date.isoformat()}")
    out.append("")
    out.append("> DRAFT for Rosa, Finance Manager. Nothing in this report has been sent to anyone. "
               "Holds and final notices below are for a person to decide.")
    out.append("")
    out.append("## Inputs")
    out.append("")
    for path in (INVOICES, PAYMENTS, CUSTOMERS, POLICY, CORRECTIONS):
        out.append(f"- `{path.relative_to(ROOT).as_posix()}`")
    out.append(f"- Policy version: {policy_version}"
               + (f", effective {effective.group(1)}" if effective else ""))
    out.append(f"- Corrections applied: {len(correction_rows)} rows for {len(corrections)} payments")
    out.append("")
    out.append("## Totals")
    out.append("")
    out.append("| Band (days overdue) | Amount |")
    out.append("| --- | ---: |")
    for b in BANDS:
        out.append(f"| {b} | {fmt(band_totals[b])} |")
    out.append(f"| **Total open, without the disputed invoice** | **{fmt(total_open)}** |")
    out.append(f"| Disputed, kept out of the bands | {fmt(disputed_total)} |")
    # Shown both ways so the total can be compared with lists that include disputed invoices.
    out.append(f"| **Total open, with the disputed invoice** | **{fmt(total_open + disputed_total)}** |")
    out.append("")
    out.append(f"- Disputed, kept out of the bands: {fmt(disputed_total)} "
               f"({', '.join(no for no, _, _ in disputed_rows) or 'none'})")
    out.append(f"- Unallocated payments: {fmt(unallocated_total)} ({len(unallocated)} payments)")
    adds_up = total_open == check_open
    out.append(f"- Check: the bands add up to the open invoices one by one: "
               f"{'yes' if adds_up else 'NO, ' + fmt(check_open) + ' by invoice'}")
    out.append("")
    out.append("## Unallocated payments (policy 8.1: Ben to contact the customer within 5 working days)")
    out.append("")
    out.append("| Payment | Payer | Amount | Reference | Why not applied |")
    out.append("| --- | --- | ---: | --- | --- |")
    for p, reason in unallocated:
        out.append(f"| {p['payment_id']} | {p['payer_name']} | {fmt(money(p['amount']))} | {p['reference']} | {reason} |")
    out.append(f"| | **Total** | **{fmt(unallocated_total)}** | | |")
    out.append("")
    out.append("## Five largest balances against credit limits")
    out.append("")
    out.append("| Customer | Balance (incl. disputed) | Credit limit | Used |")
    out.append("| --- | ---: | ---: | ---: |")
    for cid, total in sorted(owed.items(), key=lambda kv: kv[1], reverse=True)[:5]:
        limit = money(customers[cid]["credit_limit"])
        used = f"{total / limit * 100:.0f}%" if limit else "no limit"
        out.append(f"| {name(cid)} | {fmt(total)} | {fmt(limit)} | {used} |")
    out.append("")
    out.append("## Accounts that meet the hold rule (policy 4.1), for Rosa to approve")
    out.append("")
    if holds:
        for cid, why in sorted(holds.items()):
            out.append(f"- {name(cid)}: {'; '.join(why)}")
    else:
        out.append("- None")
    out.append("")
    out.append("## Invoices at the final-notice stage (policy 5.1: 45 to 60 days overdue)")
    out.append("")
    if final_notice:
        for no, r, bal, days in sorted(final_notice, key=lambda x: -x[3]):
            out.append(f"- {no}, {name(r['customer_id'])}: {fmt(bal)}, {days} days overdue")
    else:
        out.append("- None")
    out.append("")
    out.append("Disputed invoices are left out of the hold, final-notice and reminder lists (policy 6.2); "
               "a person decides on them.")
    out.append("")

    REPORT.write_text("\n".join(out), encoding="utf-8")
    print(f"Wrote {REPORT.relative_to(ROOT).as_posix()}")


if __name__ == "__main__":
    main()
