# Copperleaf Month-End Receivables Report

**DRAFT — not for sending.**

- **Run date:** 2026-11-02
- **Inputs used:**
  - `copperleaf/invoices.csv`
  - `copperleaf/payments-week-44.csv`
  - `copperleaf/customers.csv`
  - `copperleaf/policies/credit-and-collections-policy.md`
  - `step-07-month-end-setup/work/month-end/corrections.csv`
- **Policy version:** 4.0

## Summary

| Measure | Amount |
| --- | --- |
| Total open, including disputed invoices | 39,552.94 |
| Disputed invoices, shown separately | 1,084.06 |
| Unallocated payments | 5,087.91 |

## Open invoices by age band

| Age band | Amount |
| --- | --- |
| Not yet due | 19,521.96 |
| 1–30 days overdue | 12,227.50 |
| 31–60 days overdue | 5,304.66 |
| 61–90 days overdue | 1,414.76 |
| Over 90 days overdue | 0.00 |

## Unallocated payments — human review needed

| Payment | Payer | Reference | Amount | Reason |
| --- | --- | --- | --- | --- |
| PAY-9040 | Quarry Lane Café | INV-4122 | 152.91 | Referenced invoice is paid. |
| PAY-9035 | Bluebell Tea House | INV-4247 | 50.49 | Amount does not exactly match the open balance. |
| PAY-9041 | KESTREL EVENTS LTD | KESTREL 2211 | 640.00 | Payer does not identify exactly one customer. |
| PAY-9036 | Station Square Kiosks | INV-4242 | 401.05 | Amount does not exactly match the open balance. |
| PAY-9038 | Westgate College Catering | INV-4256 INV-4197 | 2,838.61 | Reference does not identify an invoice. |
| PAY-9042 | Little Fern Café | INV-9999 | 212.40 | Reference does not identify an invoice. |
| PAY-9039 | Sunny Side Diner | INV-4215 | 792.45 | Amount does not exactly match the open balance. |

**Unallocated total:** 5,087.91

## Corrections needing review

None.

## Five largest customer balances vs. credit limits

| Customer | Balance | Credit limit | Limit used |
| --- | --- | --- | --- |
| Harbourline Hotels Group | 10,211.79 | 25,000.00 | 40.8% |
| Westgate College Catering | 7,538.14 | 15,000.00 | 50.3% |
| The Lantern Room | 6,484.91 | 7,000.00 | 92.6% |
| Maple Court Care Home | 2,417.84 | 7,000.00 | 34.5% |
| Saltmarsh Inn | 2,157.01 | 10,000.00 | 21.6% |

Balances include open and disputed invoices; credit limits come from `customers.csv`.

## Accounts meeting a policy 4.1 hold trigger

| Account | Balance | Trigger |
| --- | --- | --- |
| Harbourline Hotels Group | 10,211.79 | over 60 days overdue: INV-4141 |

A listed trigger is not approval to place or lift a hold; follow policy sections 4.3–4.4.

## Invoices at the 45-day final-notice stage

| Invoice | Customer | Balance | Due date | Days overdue | Next step |
| --- | --- | --- | --- | --- | --- |
| INV-4161 | Harbourline Hotels Group | 1,115.12 | 2026-09-05 | 58 | Draft only; Finance Manager must sign |

Final notices are drafts for the Finance Manager to sign under policy section 11. No messages were sent and no records were changed.
