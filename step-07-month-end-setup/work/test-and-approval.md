# Month-end report test and approval

**Run checked:** 2 November 2026  
**Policy:** Credit and Collections Policy, version 4.0

## First-run figures check (before the correction)

Compared the first report run, before any correction row was present, with Step 02's [`figures.csv`](../../step-02-three-deliverables/work/claude/figures.csv) and [`my-checks.md`](../../step-02-three-deliverables/work/my-checks.md).

| Measure | Initial report | Step 02 checked figures | Result |
| --- | ---: | ---: | --- |
| Total open, including disputed | 40,048.40 | 40,048.40 | Match |
| Not yet due | 19,521.96 | 19,521.96 | Match |
| 1–30 days | 12,722.96 | 12,722.96 | Match |
| 31–60 days | 5,304.66 | 5,304.66 | Match |
| 61–90 days | 1,414.76 | 1,414.76 | Match |
| Over 90 days | 0.00 | 0.00 | Match |
| Disputed (INV-4199), outside the bands | 1,084.06 | 1,084.06 | Match |

The initial report's age bands total 38,964.34; adding the separate disputed balance gives the 40,048.40 open total. The overdue age-band total, excluding disputed, is 19,442.38.

## Conflicting Step 02 answer key

The collapsed answer key in the [Step 02 README](../../step-02-three-deliverables/README.md) instead expects total open of 36,878.25, with 18,028.55 not yet due, 12,441.91 in 1–30 days, and 3,908.97 in 31–60 days. Compared with that key, this report is higher by 3,170.15: 1,493.41 not yet due, 281.05 in 1–30 days, and 1,395.69 in 31–60 days. The 61–90, over-90 and disputed amounts agree.

The difference is accounted for by payments Step 01 marked as needing a person: PAY-9035's 50.49 partial payment and PAY-9038's 1,442.92 and 1,395.69 split allocations. The answer key also assumes applying 281.05 of PAY-9036 to INV-4242. Step 01's [summary for Rosa](../../step-01-first-whole-job/work/claude/summary-for-rosa.md) says those items need review and were not applied automatically; no Rosa approval rows are present in `corrections.csv`.

Step 02 instruction 3 says to apply only rows marked `matched` and leave every `needs a person` payment unapplied. Policy 8.1 also prohibits guessing an allocation for an overpayment or an unmatched payment. Therefore, for the first run with an empty corrections file, the report and Step 02 `figures.csv`/`my-checks.md` are the consistent results. The Step 02 README answer key is inconsistent with those instructions and records; it should be checked by the bootcamp maintainer. I did not change that bootcamp-owned README.

## Confirmed correction rerun

Added the confirmed correction for PAY-9037 to INV-4220 in [`month-end/corrections.csv`](./month-end/corrections.csv) and reran the report for 2 November 2026. Step 02's checked figures showed INV-4220 open at 495.46; the correction allocates that full amount, so the invoice is no longer open.

| Measure | Before correction | After correction | Change |
| --- | ---: | ---: | ---: |
| Total open, including disputed | 40,048.40 | 39,552.94 | −495.46 |
| 1–30 days | 12,722.96 | 12,227.50 | −495.46 |
| Unallocated payments | 5,583.37 | 5,087.91 | −495.46 |

PAY-9037 no longer appears in the unallocated list. Comparing the two reports showed no other content changes beyond these totals and removing that payment from the unallocated list. The report's corrected total remains 3,170.15 above the Step 02 answer key's post-Riverside figure of 36,382.79; the answer-key inconsistency remains unresolved.

## Policy 4.1 hold check

Aggregated the open invoices in Step 02's [`figures.csv`](../../step-02-three-deliverables/work/claude/figures.csv) by customer and compared the balances with [`customers.csv`](../../copperleaf/customers.csv) and policy 4.1 in the [credit and collections policy](../../copperleaf/policies/credit-and-collections-policy.md). The only invoice more than 60 days overdue is INV-4141 for Harbourline Hotels Group, at 72 days; the corrected report lists that account. No customer's balance is more than 10 percent over its credit limit. Applying the correction reduces Riverside's balance but does not change any hold trigger, so the corrected report's hold list is complete.

## Rosa's approval

Rosa approved the month-end setup on 10 December 2026. Her approval covers:

- [`instructions.md`](./month-end/instructions.md)
- [`SKILL.md`](./month-end/skill/copperleaf-month-end/SKILL.md)
- [`build_report.py`](./month-end/build_report.py)
- [`corrections.csv`](./month-end/corrections.csv)
