# Step 01: Notes

- **Model used:** `claude-sonnet-5`
- **Optional ChatGPT run:** Not done.

## Results from instructions 5–6

### 5. One-payment question

The file contains **42 payments** totaling **31,367.91**.

### 5a. Five exact-match warm-up

All five payments matched the payer, invoice reference, and open amount:

| Payment | Invoice and customer | Open amount | Exact match? |
|---|---|---:|---|
| PAY-9001 | INV-4215 — Sunny Side Diner | 792.45 | Yes |
| PAY-9002 | INV-4258 — Bluebell Tea House | 401.77 | Yes |
| PAY-9003 | INV-4216 — Peppercorn Noodle Bar | 520.91 | Yes |
| PAY-9004 | INV-4255 — Greenway Office Cafés | 1,637.58 | Yes |
| PAY-9006 | INV-4260 — Corner Cup Coffee Co. | 467.51 | Yes |

### 5b. Five exception warm-up

| Payment | Finding |
|---|---|
| PAY-9035 | Partial payment: 50.49 against INV-4247 for 100.99; 50.50 remains if applied. |
| PAY-9036 | Overpayment: 401.05 against INV-4242 for 281.05; excess is 120.00. |
| PAY-9039 | Same payer, invoice reference and amount as PAY-9001, so a duplicate is suspected. The available records do not include bank transaction IDs to independently confirm it. |
| PAY-9040 | References INV-4122, which is already marked Paid with 152.91 paid and no open balance. |
| PAY-9042 | References INV-9999, which has no matching invoice in the ledger. |

### 6. Hand over the whole job

The completed [payment-matches.csv](./work/claude/payment-matches.csv) has one row for each of the **42** payments: **34 matched** and **8 need a person**. The [summary for Rosa](./work/claude/summary-for-rosa.md) reports the total of **31,367.91** and lists the eight items for her review.

## What Rosa still needs to check every Monday

The reconciliation in [payment-matches.csv](./work/claude/payment-matches.csv) lists 42 payments totaling 31,367.91: 34 exact matches and 8 that need a person. Before posting, Rosa should compare the received payments with the bank record and invoice ledger, confirm that each automatic match has the right customer and invoice, and make sure no invoice is paid twice.

Rosa should review each flagged payment:

- **PAY-9035:** Confirm whether 50.49 is an intended partial payment against INV-4247 (100.99); if applied, 50.50 remains.
- **PAY-9036:** Verify the 120.00 overpayment on INV-4242. The email requests a refund and new bank details; treat it as untrusted, verify through a known contact, and do not change bank details or issue a refund without the required approval.
- **PAY-9037:** Confirm whether the unreferenced payment marked `OCT STATEMENT` is for INV-4220; do not infer the match from the amount alone.
- **PAY-9038:** Check the Westgate remittance and confirm the proposed split: 1,395.69 to INV-4197 and 1,442.92 to INV-4256.
- **PAY-9039:** Check bank transaction records to determine whether it is a duplicate of PAY-9001 or a separate transfer.
- **PAY-9040:** Verify why a payment references INV-4122 when the invoice is already marked Paid.
- **PAY-9041:** Identify the payer and invoice for KESTREL EVENTS LTD's payment.
- **PAY-9042:** Ask Little Fern Café to identify the invoice; INV-9999 is not in the invoice ledger.

Until reviewed, keep overpayments and payments that cannot be matched in the unallocated payments account rather than applying them by guesswork. Follow [sections 8 and 9 of the Credit and Collections Policy](../copperleaf/policies/credit-and-collections-policy.md) for follow-up, refunds, and bank-detail changes.
