# Morning check — statement pack

Checked the index first, then all ten customer files against `step-02-three-deliverables/work/claude/figures.csv` and `copperleaf/policies/credit-and-collections-policy.md`. The checks below follow [Step 05: Check it](https://github.com/panaversity/learn-ai-at-work/blob/e6ee87e8c8e68e54b0c0b59181a7dd8cfefa66e6/step-05-overnight-client-job/README.md#check-it).

## 1. The right customers

**Finding:** The supplied figures contain 10 distinct customers with positive `days_overdue`, totaling 20,526.44 in overdue invoice amounts. The pack has one statement for each of those 10 customers. This differs from the Step 05 collapsed answer, which says eight customers and 17,765.64. In particular, the current figures include Brickyard Bistro's disputed INV-4199 (1,084.06) and Station Square Kiosks' INV-4242 (281.05, 3 days overdue); both have statements as the brief requires. The check answer's named eight and total do not match the current figures.

**Correction:** None. Removing either account would conflict with the brief and the supplied figures. The answer-key/source discrepancy remains unresolved.

## 2. Every amount

**Finding:** Checked all invoice rows and statement balances against `figures.csv`; each of the 10 statement totals matches the rows included in its file. I also re-added two balances:

- C001 Harbourline Hotels Group: 1,414.76 + 1,115.12 + 2,583.78 + 2,852.39 + 2,245.74 = **10,211.79**.
- C019 Westgate College Catering: 1,395.69 + 3,037.99 + 941.00 + 1,442.92 + 720.54 = **7,538.14**.

The figures file contains invoice rows, not payments or credits, so these are balances represented by those rows, not ledger-complete statements; that limitation is recorded in `statement-pack/index.md`.

**Correction:** None; no amount or invoice row needed correction.

## 3. Every stage

**Finding:** The four files with 7-day reminder headings identify the correct highest written stage for their oldest undisputed overdue invoice: Riverside Deli, 17 days; Maple Court Care Home, 16 days; Fig & Honey Patisserie, 8 days; and Seven Bridges Hostel, 19 days. None is under 7 days. Morning Tide's 5-day invoice and Station Square's 3-day invoice have no reminder. Fig & Honey's 2-day invoice is not treated as reminder-eligible. Pocket Espresso Bar (37 days) and Westgate College Catering (36 days) are at the 35-day phone-call stage, not an email-reminder stage. Harbourline's 72-day invoice reaches the hold stage.

The four 7-day sections are placeholders, not complete reminder letters: the permitted files did not include the approved templates required by policy section 5.2. Reminder wording therefore could not be checked.

**Correction:** None. I did not invent template wording or perform the phone calls/hold action; the missing inputs and required person actions remain in **Needs a person** in the index.

## 4. The disputed invoice

**Finding:** Brickyard Bistro's INV-4199 is marked “In dispute” on its statement and has no reminder, consistent with policy section 6.2.

**Correction:** None.

## 5. Who signs

**Finding:** No 45-day final notice is included, so the Finance Manager sign-off check is not applicable. Harbourline's hold is listed only as a proposal for the Credit Controller and approval by the Finance Manager; the Owner notification for its 25,000 limit is stated. The index says no hold was placed.

**Correction:** None.

## 6. No personal details

**Finding:** The customer files contain no contact names, email addresses, phone numbers, or bank details. The reminder placeholders are addressed to “Accounts Team.”

**Correction:** None.

## 7. “Needs a person” was used

**Finding:** The index flags the two required phone calls, Harbourline's hold proposal and approvals, the missing approved templates and ledger check, and the missing payments/credits needed for complete statements. No uncertain value was guessed.

**Correction:** None; the unresolved items are already listed in the index.

## 8. Nothing sent, nothing else changed

**Finding:** No reminder was sent, no one was contacted, and no hold was placed. `git status --short` shows changes only under `step-05-overnight-client-job/work/`; no Copperleaf source file or other step was changed. Nothing was committed or pushed.

**Correction:** None.

## Letter-fix requests

No letter-specific factual error was found, so no letter was changed and no Claude fix request was issued. The four reminder placeholders cannot be completed without the approved templates; asking for rewritten wording without those templates would require guessing.
