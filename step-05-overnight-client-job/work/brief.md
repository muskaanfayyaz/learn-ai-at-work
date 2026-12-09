# Overnight overdue-account statement pack

## Outcome

For every Copperleaf customer with at least one invoice shown as past due in `step-02-three-deliverables/work/claude/figures.csv` on Monday 2 November 2026, prepare one Markdown account statement. Add a reminder draft beneath the statement only where the highest applicable reminder stage in section 5.1 of `copperleaf/policies/credit-and-collections-policy.md` calls for a written reminder. Prepare drafts for Rosa to check in the morning. This is preparation only: send nothing and contact nobody.

## Use only these source files

- `step-02-three-deliverables/work/claude/figures.csv` for open invoice amounts, due dates, overdue days and dispute status.
- `copperleaf/customers.csv` to match customer names to IDs and short names.
- `copperleaf/policies/credit-and-collections-policy.md` for the reminder schedule, dispute rules, approval roles and data restrictions.

Do not open or use any other file, infer missing facts, or change the source data. Use the figures as of Monday 2 November 2026. Use positive `days_overdue` to identify which customers belong in the pack. For each such customer, include every one of that customer's rows in `figures.csv` in the statement, including not-yet-due invoices, showing each invoice's due date, open amount and status/days overdue. Mark disputed rows “in dispute.” Group by exact customer name and retain each invoice number. If names do not match, fields conflict, or a required fact is missing, do not guess: record the customer/invoice and issue under **Needs a person** in the index.

## Reminder and approval rules

Use section 5.1's thresholds: 7 days (friendly reminder email), 21 days (second reminder with statement), 35 days (phone call), 45 days (final notice), and 60 days (account hold). Select the highest stage reached by an undisputed, unpaid overdue invoice on the account. State the stage and policy section in each draft, and identify the invoice(s) it concerns. Only write a reminder draft for the 7-, 21- or 45-day written-reminder stages. Do not write a phone script or make a call at 35 days; note the required person action in **Needs a person**. Never write a reminder for a disputed invoice, under section 6.2.

Apply both hold triggers in section 4.1: any invoice more than 60 days overdue, or an account balance more than 10 percent over its credit limit. Do not create or imply a hold. List an account meeting either trigger for a Credit Controller hold proposal and Finance Manager approval under sections 4.3 and 11, in **Needs a person**. A 45-day final notice must be clearly unsigned and identify that the Finance Manager must sign it under sections 5.1 and 11. Never automatically send any draft.

## Output

Create `step-05-overnight-client-job/work/statement-pack/` with:

1. One `<customer_id>-<short-name>.md` file per customer with an overdue invoice. Put the statement first. Include the account balance represented by the rows in `figures.csv` and a clear invoice-by-invoice table. Put any applicable reminder below the statement, headed **DRAFT, NOT SENT**, addressed to “Accounts Team”, and state its stage and policy section. Do not include contact names, email addresses, or other contact details. If no written reminder applies, include the statement only.
2. `step-05-overnight-client-job/work/statement-pack/index.md`, listing every customer file in a table with customer ID/name, statement balance, highest stage reached (or “No reminder stage reached”), and file name. Add a **Needs a person** section for any policy action requiring a person or any unresolved mismatch, with the relevant customer/invoice and policy section. Make clear no action has been taken.

## Checks before finishing

Reconcile each statement total to its included open invoices, avoid double-counting, and verify that each customer with a positive overdue balance appears exactly once in the index and has one matching file. Check disputed invoices appear on statements but not reminders; verify reminder wording, stage and section against the policy; check the 35-day person action, both 60-day hold triggers and required approvals, and the Finance Manager sign-off requirement for final notices. Confirm that every letter is addressed only to “Accounts Team”, every reminder is marked **DRAFT, NOT SENT**, and nothing was sent, anyone contacted, any hold placed, or any source file changed. Report any check that cannot be completed under **Needs a person** instead of claiming success.
