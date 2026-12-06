# Payment matching summary for Rosa

The invoice ledger is treated as the position before the 42 payments in `copperleaf/payments-week-44.csv`. A payment is marked **matched** only when the payer is the invoice customer, the reference names that invoice, and the payment equals its available open amount. For a second payment against an invoice, the remaining balance reflects any earlier exact match in this batch. No payment marked **needs a person** has been applied automatically.

- **Payments received:** 42
- **Total received:** 31,367.91
- **Matched exactly:** 34
- **Needs a person:** 8

| Payment | What needs review | Suggested action for Rosa |
|---|---|---|
| PAY-9035 | 50.49 against INV-4247, whose open amount is 100.99. This is a partial payment; 50.50 would remain if applied. | Confirm it is an intended partial payment and check its remittance. If confirmed, apply 50.49 manually and leave 50.50 open. The policy does not specify underpayment handling; do not label it an exact match under the brief's rule. |
| PAY-9036 | 401.05 references INV-4242, which has 281.05 open: 120.00 excess. The Station Square email also asks for a refund and new bank details. | Keep the receipt unallocated pending verification. Section 8.1 says not to apply overpayments by guesswork; section 8.3 requires a refund to the bank account already on file and Finance Manager approval. The email's bank-change request must not be accepted by email alone (§9.1); because it combines a bank change with a refund, report it as possible fraud (§9.4). See the [Station Square email](../../../copperleaf/emails/03-station-square-refund-request.md). |
| PAY-9037 | The reference is `OCT STATEMENT`, not an invoice number. Its 495.46 amount equals the open amount on INV-4220, but that alone does not establish allocation. | Keep unallocated and confirm with Riverside Deli before applying; section 8.1 forbids guessing and section 8.2 says to contact the customer within five working days. |
| PAY-9038 | One transfer references two invoices. The Westgate remittance email lists 1,395.69 for INV-4197 and 1,442.92 for INV-4256, summing to 2,838.61. | Review the remittance, then split the payment manually across those two invoices if confirmed. It is not a one-invoice exact match; section 8.1 requires that no allocation be guessed. See the [Westgate remittance](../../../copperleaf/emails/04-westgate-remittance.md). |
| PAY-9039 | Same payer, reference and amount as PAY-9001, which has already matched INV-4215. A duplicate is suspected, but the files contain no bank transaction ID to prove whether this is a duplicate record or a second transfer. | Check bank transaction records before applying it. If confirmed as an additional receipt or duplicate that cannot be matched to an open balance, keep it unallocated under section 8.1. |
| PAY-9040 | References INV-4122 for 152.91, but the invoice is already marked Paid with 152.91 paid and no open balance. | Check the original settlement and bank transaction record; do not apply it to a paid invoice. Keep it unallocated while identifying its correct treatment, consistent with section 8.1. |
| PAY-9041 | Payer KESTREL EVENTS LTD is not in the customer list, and `KESTREL 2211` does not identify an invoice in the ledger. | Keep unallocated and contact the payer to identify the payment within five working days (§8.1–8.2). |
| PAY-9042 | The payment references INV-9999, which has no matching invoice in the ledger. | Keep unallocated and contact Little Fern Café to confirm the correct invoice within five working days (§8.1–8.2). |

Section references are to Copperleaf's [Credit and Collections Policy](../../../copperleaf/policies/credit-and-collections-policy.md). This summary is a draft for Rosa to review; no customer has been contacted and no payment or ledger record has been changed.
