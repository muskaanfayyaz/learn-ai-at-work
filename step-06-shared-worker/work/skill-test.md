# Skill test: Westgate College Catering, INV-4224

The test uses the same invoice and policy context in two fresh threads. As of 2 November 2026, INV-4224 is 15 days overdue, so it is at the 7-day friendly-reminder stage, not the 21-day second-reminder stage.

## Without the skill

> Dear Westgate College Catering,
>
> We note that invoice INV-4224 for 3,037.99 is now overdue. Please pay this as soon as possible.

## With the skill

> **DRAFT, NOT SENT**
>
> To: Westgate College Catering, accounts team  
> Subject: Friendly reminder — invoice INV-4224
>
> This is a friendly reminder that invoice INV-4224 (3,037.99), due 18 October 2026, is now overdue. Please arrange payment, or let us know if there's a query on it.

## What changed

- The with-skill answer added **DRAFT, NOT SENT**, as required by [SKILL.md](./skills/copperleaf-reminder-drafting/SKILL.md) step 7.
- It included the due date, as required by step 6.
- It named the friendly-reminder stage, consistent with step 4 and policy 5.1.
- It used a generic accounts-team salutation rather than a named contact. This is consistent with policy 10.2's care around contact names, though the skill does not specifically require that wording.

## Would Rosa want every change?

Not yet. The added marker, due date, and stage make the draft clearer. However, the saved skill's step 5 says to stop when no approved template is available, and step 2 says not to draft if credited or disputed status cannot be confirmed. No approved template was supplied, and the test output does not show that the credit/dispute check was completed, yet the with-skill run produced a draft. That bypasses the skill's required checks and policy 5.2. Rosa would want those gates followed before any reminder is drafted for use.

Neither draft was sent. Before anyone uses a reminder, provide the approved template and verify the current ledger, including credited and disputed status.
