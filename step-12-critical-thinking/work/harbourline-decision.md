# Decision Note: Harbourline Hotels Group

## Decision and authority

Copperleaf should place Harbourline's account on hold and stop new deliveries on credit. The Credit Controller proposes the hold, the Finance Manager approves it, and Amira (the Owner) must be told the same day because Harbourline's credit limit is above £10,000. This follows policy sections 4.1 to 4.3.

## Facts

- Harbourline owes £10,211.79 across five open invoices (`step-02-three-deliverables/work/claude/figures.csv`).
- Its credit limit is £25,000, so its balance is below the limit (`copperleaf/customers.csv`; `step-02-three-deliverables/work/claude/figures.csv`).
- The oldest invoice, INV-4141, is due 22 August 2026 and is 72 days overdue on 2 November 2026 (`step-02-three-deliverables/work/claude/figures.csv`).
- Harbourline's account status is “Active - under review” (`copperleaf/customers.csv`).
- Harbourline says a new finance system has held supplier payments and proposes payment in full by the end of November or a written plan split between November and December (`copperleaf/emails/01-harbourline-payment-delay.md`).
- The account is not triggered solely by its balance: it owes less than 10 percent over its £25,000 limit. It is triggered because one invoice is more than 60 days overdue (policy section 4.1).

## Options

1. **Hold now.** Policy section 4.1 requires a hold because INV-4141 is more than 60 days overdue. Section 4.2 stops new credit deliveries while the hold remains.

2. **Hold with a route to lift it.** Place the hold now, agree a specific written payment plan, and ask the Finance Manager to lift the hold when the policy cause is cleared or the written plan is agreed (policy section 4.4). Section 4.4 gives only the Finance Manager authority to lift the hold.

3. **Keep delivering on credit.** This conflicts with policy sections 4.1 and 4.2 unless the hold trigger has been cleared or the proper written plan has been approved. Harbourline's status and email do not themselves lift the hold.

## Recommendation

The Credit Controller should propose the hold now and the Finance Manager should approve it. Copperleaf should stop normal credit deliveries immediately. It should continue the conversation and offer a route to resume: agree a specific, written payment plan, record it, and let the Finance Manager decide whether to lift the hold under section 4.4. The hold does not need to become the final treatment, but it is the required interim treatment.

This recommendation follows the policy. It does not depart from it.

## Assumptions

- The ledger's five open Harbourline invoice balances remain correct as of 2 November 2026.
- INV-4141 has not been paid, credited or disputed since the ledger was produced.
- Harbourline's email is a proposal, not an already agreed written payment plan.

## What would change the recommendation

- Proof that INV-4141 was paid or credited and that no other invoice remains more than 60 days overdue would clear the policy's first hold trigger.
- A documented dispute on INV-4141 would stop reminders for that invoice while the dispute is settled, but would not clear the hold on its own if other invoices remain overdue (policy section 6.2).
- A specific written payment plan agreed with the authority to lift the hold would allow the Finance Manager to consider lifting it under section 4.4.
- Evidence that the ledger, due date or open balance is wrong would require the decision to be recalculated.

## Objections considered

- **“The customer has a good reason for paying late.”** The reported finance-system delay explains the position but does not clear the 60-day trigger. It supports asking for and considering a negotiated plan, not continuing credit during the hold.

- **“Harbourline owes less than its credit limit.”** Correct. The policy is not triggered by being 10 percent or more over the £25,000 limit, but it is triggered independently by INV-4141 being more than 60 days overdue.

- **“Harbourline promises to pay by the end of November.”** A promise is not a payment or an agreed written plan. It does not, by itself, clear section 4.1 or allow the hold to be lifted.

- **“Copperleaf should keep delivering to preserve the relationship.”** This is not permitted under the policy while the hold remains. Credit deliveries must remain stopped until the Finance Manager lifts the hold under section 4.4.

- **“Station Square is another old account.”** This would be a mistake: Station Square's INV-4118 was paid on 29 October 2026, no longer appears open in the ledger, and is not a current overdue account (`copperleaf/payments-week-44.csv`; `step-02-three-deliverables/work/claude/figures.csv`; `copperleaf/invoices.csv`).
