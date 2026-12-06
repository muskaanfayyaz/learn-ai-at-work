# Step 02: My checks

Report date: Monday, 2 November 2026. Amounts are in the source units.

## Three totals worked out from figures.csv

1. **Total open:** 19,521.96 + 12,722.96 + 5,304.66 + 1,414.76 + 0.00 + 1,084.06 disputed = **40,048.40**.
2. **Overdue in the age bands, excluding disputed:** 12,722.96 + 5,304.66 + 1,414.76 + 0.00 = **19,442.38**.
3. **Disputed:** **1,084.06**.

The overdue total used in the memo and slides includes the disputed invoice by its due date: 19,442.38 + 1,084.06 = **20,526.44**. The disputed invoice remains outside the age bands.

## Three ages worked out from due dates

| Invoice | Due date | Hand calculation to 2 November 2026 | Days overdue | Band |
|---|---|---|---:|---|
| INV-4247 | 4 November 2026 | Due in 2 days | -2 | not yet due |
| INV-4245 | 31 October 2026 | 2 days past due | 2 | 1-30 |
| INV-4141 | 22 August 2026 | 9 days in August + 30 in September + 31 in October + 2 in November | 72 | 61-90 |

## Check results

- **Grand total by hand:** The sum above matches `figures.csv` and the formula result represented by `Summary!B8` in the workbook. The memo and slides also show 40,048.40.
- **Reference-answer check: FAIL.** The Step 02 README's collapsed answer key expects total open of 36,878.25 if Riverside's 495.46 is left unapplied. The current figures total 40,048.40, a difference of 3,170.15. The band differences are 1,493.41 not yet due, 281.05 in 1-30, and 1,395.69 in 31-60. These amounts correspond to the 50.49 partial payment (PAY-9035), the 281.05 invoice balance with an overpayment needing a person (PAY-9036), and the 2,838.61 combined transfer needing a person (PAY-9038). Those payments remain unapplied, as instructed. No `step-01-first-whole-job/work/my-checks.md` was present to provide any additional checked notes. Do not mark the figures fully reconciled until this conflict is resolved.
- **Matched payments:** PASS for the spot check. INV-4200 and INV-4240 have matched payments and are absent from the open-invoice list.
- **Disputed invoice:** PASS. INV-4199, 1,084.06, is listed separately as `Disputed` and excluded from the band totals. It is included only in the memo/slides' overdue-by-date total.
- **Workbook formulas and layout:** PASS. The `Invoices` sheet has all 43 rows, a header filter, and descending days overdue. Summary cells B2:B7 use `SUMIF` formulas; B8 is `=SUM(B2:B7)`. The overdue total is derived from B3:B7 rather than shown in a separate subtotal cell.
- **Same figures in all three deliverables:** PASS by calculation. The workbook's formula totals, memo and slides agree on 40,048.40 open and 20,526.44 overdue including disputed. The workbook's band totals plus disputed amount reproduce the overdue total.
- **Memo policy claims:** PASS against the cited policy sections. The memo correctly makes the hold conditional on checking its status and Rosa's approval, and does not send reminders for the disputed invoice.

**Checked:** I independently added the grand total, worked out three invoice ages, and compared the figures across the workbook, memo and slides. Internal checks agree, but the README answer-key conflict above is unresolved, so the overall figure check is not yet a full pass.
