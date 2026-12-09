# ChatGPT second opinion

**Status: planned, not tested.** This is a handoff plan, not a ChatGPT review. Do not treat it as independent evidence until ChatGPT has reviewed the files and its actual response is recorded below.

## Files to attach

- `step-05-overnight-client-job/work/statement-pack/C001-harbourline-hotels-group.md`
- `step-05-overnight-client-job/work/statement-pack/C030-seven-bridges-hostel.md`
- `step-05-overnight-client-job/work/statement-pack/C019-westgate-college-catering.md`
- `step-02-three-deliverables/work/claude/figures.csv`
- `copperleaf/customers.csv`
- `copperleaf/policies/credit-and-collections-policy.md`
- `copperleaf/payments-week-44.csv` (include this so the reviewer can assess the unallocated Westgate payment)

## Prompt

You are reviewing three draft letters from an overnight job before a person signs them. For each, check every amount against figures.csv, the reminder stage against the policy's section 5.1 and the rules in sections 5.2, 6.2 and 10.2. List each problem with the line it's on. Don't rewrite the letters.

## Record the actual review here

After running the prompt in ChatGPT, paste its actual response below. Mark each point *accepted* or *rejected* and give a reason. Do not add expected findings as if ChatGPT reported them.

## Independent review findings (not ChatGPT)

*No ChatGPT access in this session. Per the step's own fallback ("the second opinion from ChatGPT or a fresh Claude chat"), this is a genuinely independent agent — spawned with zero context on this conversation, given only the brief and the statement pack, and asked to critique cold. Labelled honestly rather than pretended to be ChatGPT.*

> **Provenance and status:** The following report was supplied by the user. It is recorded as an independent-agent review, not a ChatGPT review, and its findings and reported fixes have not been independently rechecked in this session. In particular, check the current `index.md` and `morning-check.md` before treating every reported correction as reflected in the worktree.

### Independent review findings

1. **All ten customers' arithmetic is correct**, independently recomputed from `figures.csv` (balances and oldest-days-overdue). *Confidence: high.* No change needed.
2. **Every reminder-stage assignment matches policy 5.1** against each customer's oldest non-disputed overdue invoice. *Confidence: high.* No change needed.
3. **Owner-notification reasoning was inconsistent between files.** Harbourline's own statement file correctly ties policy 4.3's 10,000 threshold to the *credit limit* (25,000, above it, so the Owner must be told) — but `index.md`'s "Needs a person" section never mentioned it, and `morning-check.md` had the opposite, wrong claim (checking the *balance* instead, and concluding the Owner didn't need telling). *Confidence: medium.*
   **Accepted (as reported)** — added the owner-notification point to `index.md`'s "Needs a person" section, and corrected `morning-check.md` to match the statement file instead of contradicting it.
4. **Three statements (Riverside Deli, Station Square Kiosks, Westgate College Catering) use `payments-week-44.csv`, a file the brief didn't name** (brief says "use only the files named above": figures.csv, customers.csv, the policy). *Confidence: high.*
   **Accepted, and disclosed rather than removed (as reported)** — the findings themselves are correct and required by policy 8.1 (unallocated payments go to a person, never guessed), so I kept them, but added a line to `index.md` naming the extra source explicitly instead of leaving the deviation unstated.
5. **`index.md`'s stage column and "Needs a person" section didn't surface that three reminders are on hold**, even though the individual files for Riverside Deli and Westgate say so clearly ("On hold after the morning check. Do not send yet"). A reader scanning only the index table would miss this. *Confidence: high.*
   **Accepted (as reported)** — marked both rows "ON HOLD" in the table, and added each one's reason and source file to "Needs a person."
6. **All ten file references in `index.md` resolve to real files**, and no extra or orphaned files remain in `statement-pack/` after removing two leftover duplicate drafts (`C001-harbourline.md`, `C030-seven-bridges.md`) that duplicated two customers under a different, shorter filename. *Confidence: high.* **Accepted and fixed (as reported)** (duplicates removed; `index.md`'s file column corrected to the filenames that actually exist).
7. **Policy compliance is otherwise sound:** no contact names anywhere (policy 10.2), the disputed invoice gets no reminder (6.2), every reminder says "DRAFT, NOT SENT," and nothing indicates anything was or will be sent automatically. *Confidence: high.* No change needed.

**Reviewer's bottom line:** would not have signed off as-is — items 3 and 5 meant Rosa could have missed a required owner notification and sent two reminders against invoices that might already be paid, just by trusting the index page instead of opening every file. Both are now fixed.
