# Step 02: Notes

**How this run was done.** The work was created in this VS Code workspace using Copilot SDK, on branch `main`; it was not run in a Claude Desktop project or a Claude Code cloud session. Python tools (`openpyxl`, `python-docx` and `python-pptx`) created the spreadsheet, memo and slides. I checked the workbook formulas and compared the values and contents to the source files programmatically. I did not recalculate the workbook in Excel or LibreOffice, render the documents to PDF, or visually inspect the slides in PowerPoint. The amounts have no currency specified in the source files.

**The figures.** The source ledger was paired with the 34 rows marked `matched` in `step-01-first-whole-job/work/claude/payment-matches.csv`; all 8 rows marked `needs a person` were left unapplied. No `step-01-first-whole-job/work/my-checks.md` was present.

- Total open: **40,048.40**
- Overdue by date, excluding the disputed invoice: **19,442.38**
- Overdue by date, including the disputed invoice: **20,526.44**
- Not yet due: **19,521.96**
- Disputed, kept outside the bands: **1,084.06** (INV-4199)
- Age bands: not yet due 19,521.96; 1-30 days 12,722.96; 31-60 days 5,304.66; 61-90 days 1,414.76; over 90 days 0.00

Three non-disputed accounts have an invoice more than 30 days overdue: Harbourline Hotels Group (72 days), Pocket Espresso Bar (37 days) and Westgate College Catering (36 days). Brickyard Bistro also has a 33-day invoice, but INV-4199 is disputed and is shown separately; the memo does not recommend a reminder for it.

**Unresolved figure check.** The figures and the three deliverables are internally consistent: the memo and slides' overdue total can be reproduced from the workbook's band totals plus disputed balance, although the workbook has no separate overdue-total cell. They do not match the answer key in the Step 02 README. The answer key expects total open of 36,878.25 when Riverside's 495.46 remains unapplied; the current total is 40,048.40, a difference of 3,170.15. That difference corresponds to amounts attached to `needs a person` rows (50.49, 281.05 and 2,838.61), which were left unapplied as instructed. See [`work/my-checks.md`](./work/my-checks.md) for the band-by-band comparison and checks. I did not change the figures or deliverables to force them to match the answer key.

**ChatGPT run.** The optional ChatGPT part was not done in this workspace, so there is no app comparison and no `work/chatgpt/` output.

**Memo review.** [`work/memo-rounds.md`](./work/memo-rounds.md) records three review rounds (8/10, 9/10 and 9.5/10) and the independent review supplied for the memo. The approved notification clarification was applied. The request to add completed/pending reminder and hold statuses could not be applied because no action history was available.

**Where the files are saved.** The Claude-route deliverables are in `work/claude/`: [`figures.csv`](./work/claude/figures.csv), [`aged-receivables.xlsx`](./work/claude/aged-receivables.xlsx), [`overdue-memo.docx`](./work/claude/overdue-memo.docx) and [`monday-slides.pptx`](./work/claude/monday-slides.pptx). The hand checks and memo review log are in `work/`.

**Time.** Not measured.
