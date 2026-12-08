# Fact check: bank summary

Checked against `step-02-three-deliverables/work/claude/figures.csv` and `copperleaf/policies/credit-and-collections-policy.md`. The requested snapshot date and Rosa's interpretation are also checked against the Step 04 instructions and the user's confirmation in this conversation.

## Figures and snapshot

- **Snapshot: Monday 2 November 2026. Confirmed.** This is the date specified in the Step 04 task and `work/goal.md`. The CSV's due dates and `days_overdue` values are consistent with that date; for example, INV-4141 was due 22 August and is 72 days overdue, while INV-4247 is due 4 November and is not yet due by 2 November.
- **Scope: all open customer invoices. Confirmed.** The CSV has 43 rows, each with an `amount_still_open` value. The summary total includes every row, including the disputed invoice and invoices not yet due.
- **Total open: 40,048.40. Confirmed.** Sum of all 43 `amount_still_open` values in the CSV.
- **Overdue: 20,526.44. Confirmed.** Sum of open amounts with positive `days_overdue`, including the disputed invoice.
- **Not yet due: 19,521.96. Confirmed.** Sum of the 25 rows marked `not yet due`; this plus the overdue amount equals 40,048.40.
- **Currency: not identified in the two source files. Confirmed as a limitation.** The CSV gives numeric amounts without a currency denomination, and the policy does not state one. The summary correctly avoids naming a currency and says to confirm the denomination before sending it to the bank.

## Aging and disputed amount

- **1–30 days: 12,722.96. Confirmed.** Sum of the 12 CSV rows in this age band.
- **31–60 days: 6,388.72, including the disputed invoice. Confirmed.** The four rows labeled `31-60` total 5,304.66. INV-4199, Brickyard Bistro, is marked `Disputed`, has 1,084.06 open and is 33 days overdue; adding it gives 6,388.72.
- **61–90 days: 1,414.76. Confirmed.** Sum of the one CSV row in this age band, INV-4141.
- **Total overdue by age: 20,526.44. Confirmed.** The three age-band amounts above add to 20,526.44. The disputed 1,084.06 is included once in the 31–60-day band.

## Largest customer balance

- **Harbourline Hotels Group: 10,211.79 across five open invoices. Confirmed.** The CSV amounts for INV-4141 (1,414.76), INV-4161 (1,115.12), INV-4193 (2,583.78), INV-4207 (2,852.39) and INV-4238 (2,245.74) sum to 10,211.79. Grouping all customer rows confirms this is the largest customer total; Westgate College Catering is next at 7,538.14.

## Credit and collections policy

- **Standard payment term: 30 days from invoice date. Confirmed.** Policy sections 2.1–2.2.
- **Reminders at 7, 21, 35 and 45 days, with the stated actions and final-notice signer. Confirmed.** Policy section 5.1 specifies a friendly reminder at 7 days, a second reminder with a statement at 21, a phone call at 35, and a final notice signed by the Finance Manager at 45.
- **Reminders are checked against the ledger and sent by a person. Confirmed.** Policy sections 5.2–5.3.
- **Hold at 60 days overdue. Confirmed by the user's instruction for this summary, not unambiguously by the policy alone.** Section 5.1 schedules a hold at 60 days. Section 4.1 separately says an account is held when an invoice is more than 60 days overdue or the balance is more than 10% over its credit limit. The user confirmed that the schedule controls. This interpretation is not recorded in the policy itself.
- **More than 10% over the credit limit is a hold condition. Confirmed.** Policy section 4.1.
- **Credit Controller proposes a hold; Finance Manager approves it. Confirmed.** Policy sections 4.3 and 11.
- **No new orders are delivered on credit while an account is on hold. Confirmed.** Policy section 4.2.

## Source line

The summary names both files used for its receivables figures and policy statements: `step-02-three-deliverables/work/claude/figures.csv` and `copperleaf/policies/credit-and-collections-policy.md`.
