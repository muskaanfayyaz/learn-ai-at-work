import argparse
import csv
import re
from collections import defaultdict
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path


ZERO = Decimal("0")


def read_csv(path, required):
    with path.open(newline="", encoding="utf-8-sig") as source:
        reader = csv.DictReader(source)
        missing = set(required) - set(reader.fieldnames or ())
        if missing:
            raise ValueError(f"{path}: missing columns {', '.join(sorted(missing))}")
        return list(reader)


def decimal(value, label):
    try:
        amount = Decimal(value.strip())
    except (InvalidOperation, AttributeError) as error:
        raise ValueError(f"{label}: invalid amount {value!r}") from error
    if not amount.is_finite():
        raise ValueError(f"{label}: amount must be finite")
    return amount


def date_value(value, label):
    try:
        return date.fromisoformat(value.strip())
    except (ValueError, AttributeError) as error:
        raise ValueError(f"{label}: expected YYYY-MM-DD, got {value!r}") from error


def index(rows, field, label):
    result = {}
    for row in rows:
        value = (row.get(field) or "").strip()
        if not value or value in result:
            raise ValueError(f"{label}: blank or duplicate {field} {value!r}")
        result[value] = row
    return result


def money(value):
    return f"{value:,.2f}"


def markdown_table(headers, rows):
    lines = ["| " + " | ".join(headers) + " |",
             "| " + " | ".join("---" for _ in headers) + " |"]
    lines.extend("| " + " | ".join(map(str, row)) + " |" for row in rows)
    return lines


def main():
    parser = argparse.ArgumentParser(description="Create Copperleaf's draft month-end report.")
    parser.add_argument("run_date", type=date.fromisoformat, help="Run date: YYYY-MM-DD")
    run_date = parser.parse_args().run_date

    folder = Path(__file__).resolve().parent
    root = folder.parents[2]
    paths = {
        "invoices": root / "copperleaf" / "invoices.csv",
        "payments": root / "copperleaf" / "payments-week-44.csv",
        "customers": root / "copperleaf" / "customers.csv",
        "policy": root / "copperleaf" / "policies" / "credit-and-collections-policy.md",
        "corrections": folder / "corrections.csv",
    }

    customers = index(
        read_csv(paths["customers"], ("customer_id", "name", "credit_limit")),
        "customer_id", "customers.csv",
    )
    names = defaultdict(list)
    for customer_id, customer in customers.items():
        customer["name"] = customer["name"].strip()
        customer["limit"] = decimal(customer["credit_limit"], customer_id)
        if customer["limit"] <= ZERO:
            raise ValueError(f"{customer_id}: credit limit must be positive")
        names[customer["name"].casefold()].append(customer_id)

    invoices = index(
        read_csv(paths["invoices"],
                 ("invoice_no", "customer_id", "due_date", "amount", "amount_paid", "status")),
        "invoice_no", "invoices.csv",
    )
    for invoice in invoices.values():
        invoice["customer_id"] = invoice["customer_id"].strip()
        invoice["status"] = invoice["status"].strip()
        if invoice["customer_id"] not in customers or invoice["status"] not in (
            "Open", "Paid", "Disputed"
        ):
            raise ValueError(f"{invoice['invoice_no']}: invalid customer or status")
        invoice["due"] = date_value(invoice["due_date"], invoice["invoice_no"])
        total = decimal(invoice["amount"], invoice["invoice_no"])
        paid = decimal(invoice["amount_paid"], invoice["invoice_no"])
        invoice["balance"] = total - paid
        if total < ZERO or paid < ZERO or invoice["balance"] < ZERO:
            raise ValueError(f"{invoice['invoice_no']}: invalid invoice balance")
        if invoice["status"] == "Paid" and invoice["balance"] != ZERO:
            raise ValueError(f"{invoice['invoice_no']}: marked Paid with balance remaining")

    payments = index(
        read_csv(paths["payments"],
                 ("payment_id", "date_received", "payer_name", "amount", "reference")),
        "payment_id", "payments-week-44.csv",
    )
    for payment in payments.values():
        payment["received"] = date_value(payment["date_received"], payment["payment_id"])
        payment["payer_name"] = payment["payer_name"].strip()
        payment["reference"] = payment["reference"].strip()
        payment["amount_value"] = decimal(payment["amount"], payment["payment_id"])
        if payment["amount_value"] <= ZERO:
            raise ValueError(f"{payment['payment_id']}: amount must be positive")

    correction_rows = read_csv(
        paths["corrections"],
        ("payment_id", "invoice_no", "amount", "confirmed_by", "date", "note"),
    )
    corrections, invalid, correction_issues, seen = defaultdict(list), defaultdict(list), [], set()
    for number, row in enumerate(correction_rows, start=2):
        payment_id, invoice_no = row["payment_id"].strip(), row["invoice_no"].strip()
        errors = []
        if payment_id not in payments:
            errors.append(f"unknown payment {payment_id!r}")
        if invoice_no not in invoices:
            errors.append(f"unknown invoice {invoice_no!r}")
        try:
            amount = decimal(row["amount"], f"corrections.csv row {number}")
            if amount <= ZERO:
                errors.append("amount must be positive")
        except ValueError as error:
            amount, errors = ZERO, errors + [str(error)]
        if not row["confirmed_by"].strip():
            errors.append("confirmed_by is blank")
        try:
            date_value(row["date"], f"corrections.csv row {number}")
        except ValueError as error:
            errors.append(str(error))
        if (payment_id, invoice_no) in seen:
            errors.append("duplicate payment/invoice row")
        seen.add((payment_id, invoice_no))
        if errors:
            message = f"Row {number}: {'; '.join(errors)}."
            if payment_id in payments:
                invalid[payment_id].append(message)
            else:
                correction_issues.append(message)
        else:
            corrections[payment_id].append((invoice_no, amount))

    for payment_id, allocations in corrections.items():
        total = sum((amount for _, amount in allocations), ZERO)
        if total > payments[payment_id]["amount_value"]:
            invalid[payment_id].append("Confirmed amounts exceed the payment.")

    unallocated = []
    for payment in sorted(payments.values(), key=lambda row: (row["received"], row["payment_id"])):
        payment_id, amount = payment["payment_id"], payment["amount_value"]
        if payment_id in invalid:
            unallocated.append((payment, amount, "Correction needs review: " + " ".join(invalid[payment_id])))
            continue
        if payment_id in corrections:
            allocations = corrections[payment_id]
            problems = [
                f"{invoice_no} is not open for the confirmed amount"
                for invoice_no, allocation in allocations
                if invoices[invoice_no]["status"] != "Open"
                or invoices[invoice_no]["balance"] < allocation
            ]
            # Validate the approved split before changing any invoice balance.
            if problems:
                unallocated.append((payment, amount, "Correction needs review: " + "; ".join(problems)))
                continue
            for invoice_no, allocation in allocations:
                invoices[invoice_no]["balance"] -= allocation
            remainder = amount - sum((allocation for _, allocation in allocations), ZERO)
            if remainder:
                unallocated.append((payment, remainder, "Only the listed amounts were confirmed."))
            continue

        customer_ids = names.get(payment["payer_name"].casefold(), [])
        invoice = invoices.get(payment["reference"])
        if (
            len(customer_ids) == 1 and invoice is not None
            and invoice["status"] == "Open"
            and invoice["customer_id"] == customer_ids[0]
            and invoice["balance"] == amount
        ):
            invoice["balance"] -= amount
            continue
        if len(customer_ids) != 1:
            reason = "Payer does not identify exactly one customer."
        elif invoice is None:
            reason = "Reference does not identify an invoice."
        elif invoice["status"] != "Open":
            reason = f"Referenced invoice is {invoice['status'].lower()}."
        elif invoice["customer_id"] != customer_ids[0]:
            reason = "Payer does not match the invoice customer."
        else:
            reason = "Amount does not exactly match the open balance."
        unallocated.append((payment, amount, reason))

    with paths["policy"].open(encoding="utf-8-sig") as source:
        match = re.search(r"^\|\s*Version\s*\|\s*([^|]+)\|", source.read(), re.MULTILINE)
    if not match:
        raise ValueError(f"{paths['policy']}: policy version not found")
    version = match.group(1).strip()

    open_rows = [
        row for row in invoices.values()
        if row["status"] in ("Open", "Disputed") and row["balance"] > ZERO
    ]
    disputed = [row for row in open_rows if row["status"] == "Disputed"]
    disputed_total = sum((row["balance"] for row in disputed), ZERO)
    total_open = sum((row["balance"] for row in open_rows), ZERO)
    bands = dict.fromkeys(
        ("Not yet due", "1–30 days overdue", "31–60 days overdue",
         "61–90 days overdue", "Over 90 days overdue"), ZERO
    )
    overdue = {}
    for invoice in open_rows:
        days = (run_date - invoice["due"]).days
        overdue[invoice["invoice_no"]] = days
        # Disputed balances remain open but stay outside the aging bands.
        if invoice["status"] == "Disputed":
            continue
        band = (
            "Not yet due" if days <= 0 else
            "1–30 days overdue" if days <= 30 else
            "31–60 days overdue" if days <= 60 else
            "61–90 days overdue" if days <= 90 else
            "Over 90 days overdue"
        )
        bands[band] += invoice["balance"]
    if sum(bands.values(), ZERO) + disputed_total != total_open:
        raise ValueError("Age-band totals do not reconcile; report not written")

    balances, account_rows = defaultdict(lambda: ZERO), defaultdict(list)
    for invoice in open_rows:
        key = invoice["customer_id"]
        balances[key] += invoice["balance"]
        account_rows[key].append(invoice)
    largest = sorted(
        (key for key, balance in balances.items() if balance > ZERO),
        key=lambda key: (-balances[key], customers[key]["name"].casefold()),
    )[:5]
    largest_rows = [
        (customers[key]["name"], money(balances[key]), money(customers[key]["limit"]),
         f"{balances[key] / customers[key]['limit'] * 100:.1f}%")
        for key in largest
    ]

    holds, final_notices = [], []
    for key, rows in account_rows.items():
        customer, balance = customers[key], balances[key]
        reasons = []
        late = [row["invoice_no"] for row in rows if overdue[row["invoice_no"]] > 60]
        if late:
            reasons.append("over 60 days overdue: " + ", ".join(sorted(late)))
        if balance > customer["limit"] * Decimal("1.10"):
            reasons.append("balance more than 10% over credit limit")
        if reasons:
            holds.append((customer["name"], money(balance), "; ".join(reasons)))
        for invoice in rows:
            days = overdue[invoice["invoice_no"]]
            if invoice["status"] == "Open" and 45 <= days < 60:
                final_notices.append(
                    (invoice["invoice_no"], customer["name"], money(invoice["balance"]),
                     invoice["due"].isoformat(), days, "Draft only; Finance Manager must sign")
                )

    unallocated_total = sum((amount for _, amount, _ in unallocated), ZERO)
    lines = [
        "# Copperleaf Month-End Receivables Report", "",
        "**DRAFT — not for sending.**", "",
        f"- **Run date:** {run_date.isoformat()}", "- **Inputs used:**",
    ]
    lines.extend(f"  - `{path.relative_to(root).as_posix()}`" for path in paths.values())
    lines.extend([f"- **Policy version:** {version}", "", "## Summary", ""])
    lines.extend(markdown_table(
        ["Measure", "Amount"],
        [("Total open, including disputed invoices", money(total_open)),
         ("Disputed invoices, shown separately", money(disputed_total)),
         ("Unallocated payments", money(unallocated_total))],
    ))
    lines.extend(["", "## Open invoices by age band", ""])
    lines.extend(markdown_table(["Age band", "Amount"], [(key, money(value)) for key, value in bands.items()]))
    lines.extend(["", "## Unallocated payments — human review needed", ""])
    lines.extend(markdown_table(
        ["Payment", "Payer", "Reference", "Amount", "Reason"],
        [(row["payment_id"], row["payer_name"], row["reference"], money(amount), reason)
         for row, amount, reason in unallocated] or [("None", "—", "—", "0.00", "—")],
    ))
    lines.extend(["", f"**Unallocated total:** {money(unallocated_total)}", "", "## Corrections needing review", ""])
    lines.extend([f"- {issue}" for issue in correction_issues] or ["None."])
    lines.extend(["", "## Five largest customer balances vs. credit limits", ""])
    lines.extend(markdown_table(
        ["Customer", "Balance", "Credit limit", "Limit used"],
        largest_rows or [("None", "0.00", "0.00", "—")],
    ))
    lines.extend([
        "", "Balances include open and disputed invoices; credit limits come from `customers.csv`.",
        "", "## Accounts meeting a policy 4.1 hold trigger", "",
    ])
    lines.extend(markdown_table(
        ["Account", "Balance", "Trigger"],
        holds or [("None", "—", "No account meets either trigger.")],
    ))
    lines.extend([
        "", "A listed trigger is not approval to place or lift a hold; follow policy sections 4.3–4.4.",
        "", "## Invoices at the 45-day final-notice stage", "",
    ])
    lines.extend(markdown_table(
        ["Invoice", "Customer", "Balance", "Due date", "Days overdue", "Next step"],
        final_notices or [("None", "—", "—", "—", "—", "—")],
    ))
    lines.extend([
        "", "Final notices are drafts for the Finance Manager to sign under policy section 11. "
        "No messages were sent and no records were changed.", "",
    ])
    output = folder / "october-report.md"
    output.write_text("\n".join(lines), encoding="utf-8")
    print(f"Draft report written to {output}")


if __name__ == "__main__":
    main()
