# Month-end receivables report: standing instructions

At the top of every report, state the run date, the files used, and the policy version used. Use these inputs:

- `copperleaf/invoices.csv`
- `copperleaf/payments-week-44.csv`
- `copperleaf/customers.csv`
- `copperleaf/policies/credit-and-collections-policy.md` (version 4.0)
- `step-07-month-end-setup/work/month-end/corrections.csv`

If an input is missing or unreadable, stop and name it; do not produce a report from incomplete inputs. Treat the invoice file as the ledger before the listed payments are applied.

## Payment allocation

Apply a payment automatically only when the payer matches the customer, the reference exactly matches an invoice number, the payment amount exactly matches that invoice’s remaining open balance, and exactly one open invoice qualifies. Otherwise, apply it only to an allocation explicitly recorded in `corrections.csv`, as allowed by policy section 8.1. Each correction row must identify a payment, an open invoice, and the confirmed amount. For a payment split across invoices, use one row per invoice and apply only the amounts listed. Do not infer or extend a correction. If a correction is invalid, ambiguous, or allocates more than the payment amount, stop that allocation and flag it for a person.

Keep every payment that is not fully allocated by those rules as unallocated. Do not apply a payment to a paid or disputed invoice, and do not silently discard any unmatched amount.

## Aging and report

Use the run date for every calculation. For each invoice still open after valid allocations, calculate its outstanding balance and days overdue from its due date. Put non-disputed open invoices into these bands: not yet due, 1–30 days, 31–60 days, 61–90 days, and over 90 days overdue. Exclude disputed invoices from all age bands and band totals; show their outstanding balance separately.

Show the open total, each age-band total, the disputed total, and all unallocated payments with their total. Keep the report as a draft for review. Do not send messages, contact customers, issue refunds, or change source files or the corrections file.
