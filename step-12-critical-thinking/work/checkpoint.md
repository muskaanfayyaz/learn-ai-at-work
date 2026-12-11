## What exactly is claimed

- The draft claims that Harbourline currently owes a total balance of **£10,211.79**.
- The draft claims that Harbourline is below its £25,000 credit limit.
- The draft claims that invoice INV-4141 is **72 days overdue**.
- The draft claims that the account should be placed on hold.
- The draft claims that no new orders should be delivered on credit while the account is on hold.
- The draft claims that a written payment plan may allow the Finance Manager to lift the hold.
- The draft claims that Harbourline's email alone does not clear the hold trigger.

## What is it based on

- “Harbourline currently owes **£10,211.79** across five open invoices” is based on the open amounts in the ledger: £1,414.76 + £1,115.12 + £2,583.78 + £2,852.39 + £2,245.74.
- “below its £25,000 credit limit” is based on Harbourline's credit limit in `copperleaf/customers.csv`.
- “one invoice (INV-4141) is **72 days overdue**” is based on the `days_overdue` value for INV-4141 in `step-02-three-deliverables/work/claude/figures.csv`.
- “the account to be placed on hold” is based on policy section 4.1, which requires a hold when any invoice is more than 60 days overdue.
- “no further orders should be delivered on credit” is based on policy section 4.2, which says no new orders are delivered on credit while an account is on hold.
- “A formal written plan could allow the Finance Manager to lift the hold” is based on policy section 4.4, which allows a hold to be lifted when a written payment plan has been agreed.
- “Harbourline's offer to pay by the end of November or propose a payment plan should not be treated as a reason to ignore the policy” is based on the draft reading the policy's written-plan requirement and the customer's email proposal.

## What is assumed

- The draft assumes that the ledger is complete and that all five listed Harbourline open invoices remain unpaid as of 2 November 2026.
- The draft assumes that the customer owes no unrecorded, disputed, credited or otherwise adjusted balance that would change the current balance.
- The draft assumes that the ledger's 72-day figure is correct and has been calculated against the policy's 60-day threshold.
- The draft assumes that Harbourline's account is not already on hold or that, if it is already on hold, the hold should remain in place.
- The draft assumes that the customer email is a proposal rather than an agreed written payment plan.
- The draft assumes that Copperleaf will receive enough detail for a specific, written payment plan before the hold is reconsidered.

## What would change it

- A completed payment or an approved credit affecting one or more Harbourline invoices could change the balance and whether the 60-day trigger remains met.
- A documented dispute on INV-4141 or another open invoice could require reminders to stop for that invoice under policy section 6.2, although it would not itself clear other overdue invoices.
- A confirmed Harbourline balance or invoice status that differs from the ledger could remove or add the policy trigger.
- An approved written payment plan agreed with the Finance Manager could allow the Finance Manager to lift the hold under policy section 4.4.
- Evidence that Harbourline's account is already on hold and that the hold has been properly approved would confirm the hold as an existing decision rather than a proposed decision.
- An order that would take Harbourline over its £25,000 limit could trigger the over-limit review and delivery stop in policy section 3.5, even if the 60-day trigger were cleared.

## Who decides

- The **Credit Controller** proposes the hold, and the **Finance Manager** approves it, as required by policy section 4.3.
- Because Harbourline's credit limit is above £10,000, the **Owner** must be told the same day, as required by policy section 4.3.
- Only the **Finance Manager** may lift a hold, including after the cause is cleared or a written payment plan is agreed, as required by policy section 4.4.
