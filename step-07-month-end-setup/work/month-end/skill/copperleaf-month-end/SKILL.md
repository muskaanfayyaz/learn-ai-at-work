---
name: copperleaf-month-end
description: Prepare and check Copperleaf's draft month-end receivables report. Never send it.
---

# Copperleaf Month-End

## Steps

1. Read `instructions.md`, the current Copperleaf input files, the credit and collections policy, and `corrections.csv`. Confirm the run date with the person requesting the report. If an input is missing, unreadable, or inconsistent, stop and say what needs checking.
2. Run `build_report.py` with the confirmed run date. It writes `october-report.md`; do not change any other file.
3. Check that the report names its run date, input files, and policy version. Verify that the total open equals the age-band totals plus the disputed total, and that the unallocated-payment total equals the listed unallocated amounts. If a check fails, stop and explain the mismatch.
4. List every unallocated payment and anything marked as needing a person's review. Do not guess, allocate extra amounts, or resolve an exception yourself.
5. Show the draft report and the checks to the person responsible. Stop there. Never send a message, approve a hold or refund, or change customer records.
