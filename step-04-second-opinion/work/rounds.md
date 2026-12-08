# Round 1

I checked the figures against `step-02-three-deliverables/work/claude/figures.csv` and the policy statements against `copperleaf/policies/credit-and-collections-policy.md`.

## 1. Total owed — 3 (exceeds)

> “As of Monday 2 November 2026”
>
> “All open customer invoices total **40,048.40** in Copperleaf's local currency. Of this amount, **20,526.44 is overdue** and **19,521.96 is not yet due**.”

The date and scope are clear. I verified the total and both subtotals in the CSV; the overdue and not-yet-due amounts add to 40,048.40. No currency symbol is added.

## 2. Overdue amounts by age — 3 (exceeds)

> “1–30 days | 12,722.96”
>
> “31–60 days, including the disputed invoice | 6,388.72”
>
> “61–90 days | 1,414.76”
>
> “The disputed invoice is **1,084.06** and is included in the 31–60-day amount.”

Each band matches the CSV when the disputed invoice, 33 days overdue, is included in the 31–60-day band. The bands add to 20,526.44, and the disputed balance is identified without being counted twice.

## 3. Largest customer balance — 3 (exceeds)

> “Harbourline Hotels Group has the largest customer balance: **10,211.79 across five open invoices**.”

I verified the five Harbourline amounts total 10,211.79. This is the largest customer total; Westgate College Catering is next at 7,538.14.

## 4. What the policy says about late payments — 3 (exceeds)

> “Copperleaf's standard payment term is 30 days from the invoice date. It schedules reminders at 7 days, a second reminder with an account statement at 21 days, a phone call at 35 days and a final notice signed by the Finance Manager at 45 days.”
>
> “The policy schedules an account hold at 60 days overdue ... It also says an account is put on hold when an invoice is **more than 60 days overdue** or its balance is **more than 10% over its credit limit**. Rosa should resolve this difference before signing off the summary.”

These statements match the current policy and accurately surface its different day-60 wording. The summary also correctly says reminders are checked and sent by a person.

## 5. Clear and ready for the bank — 2 (meets)

> “All open customer invoices total **40,048.40** in Copperleaf's local currency. ... The source figures do not specify a currency symbol.”
>
> “Sources: `step-02-three-deliverables/work/claude/figures.csv`; `copperleaf/policies/credit-and-collections-policy.md`.”

The summary is concise, clearly labelled and has a source line. I held back an exceeds score because neither allowed source names a specific currency, so “local currency” may still leave the bank needing the denomination. Also, the policy difference is transparently flagged but must be resolved before Rosa signs off the bank copy.

## Three changes that would most improve it

1. Replace “in Copperleaf's local currency” with a precise denomination only after Rosa confirms it from an approved source. Until then, state that the source files do not identify the currency and confirm it before sending the summary to the bank.
2. Before final sign-off, have Rosa resolve the policy's day-60 hold wording. Then state the approved rule in the bank copy rather than leaving an unresolved policy question in it.
3. Add who approves a hold: the policy says the Credit Controller proposes it and the Finance Manager approves it. This would make the late-account process clearer to the bank.
