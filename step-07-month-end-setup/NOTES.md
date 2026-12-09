# Step 07: Notes

> Draft notes based on the work recorded in this step. Review and personalize the answers, time and reflection before submitting.

## How this run was done

The setup files were created in this workspace. `build_report.py` was run with Python for the run date 2026-11-02; a second process produced a byte-for-byte identical report. This was a script run from the workspace, not a run through an installed skill in a Claude project. No customer message was sent, no client source file was changed, and nothing was committed or pushed.

What was done, with evidence in [`work/test-and-approval.md`](work/test-and-approval.md):

- **The setup:** [`instructions.md`](work/month-end/instructions.md), [`corrections.csv`](work/month-end/corrections.csv), [`build_report.py`](work/month-end/build_report.py) and the [`SKILL.md`](work/month-end/skill/copperleaf-month-end/SKILL.md).
- **The first report run:** total open 40,048.40, matching Step 02's `figures.csv` and `my-checks.md` for every band and the disputed total. The first-run figures are recorded in the test log; the report file was later overwritten by the corrected run.
- **The answer-key discrepancy:** the Step 02 README's collapsed answer key differs from the checked figures. The test log records the difference and why the run follows the exact-match/confirmed-correction rule instead of applying unconfirmed payments.
- **The confirmed correction:** the corrections file records Ben's phone confirmation for PAY-9037 → INV-4220. After rerunning, the invoice was no longer open and total open, the 1–30 band and unallocated total each fell by 495.46. No other report content changed.
- **The hold list:** checked all account balances and invoice ages against policy 4.1. Harbourline is the only account with an invoice more than 60 days overdue; no account is more than 10 percent over its credit limit.
- **Rosa's approval:** the test log records approval of the instructions, skill, script and corrections file on 10 December 2026. This is approval of the setup, not permission to send the report.

## What still needs you (not done here)

1. **Skill in a Claude project (instruction 7).** The script was rerun in a separate process, but the skill was not installed or run in a fresh Claude project thread. Add it in **Customize → Skills**, ask `Run the Copperleaf month-end report for the run date 2026-11-02.`, then record that result in `work/test-and-approval.md`.
2. **ChatGPT (optional).** It was not run. See the transfer plan below, or do the real run and save `work/chatgpt-october-report.md`.
3. **Check yourself.** Do the book's Case 4 round on your own, without AI, and record the score by exam domain and any sections to revisit.
4. **The project defence.** Record the milestone 1 defence after checking the [privacy checklist](../SUBMITTING.md#before-you-share-a-screenshot-or-recording).
5. **Time and reflection.** Add your hours and complete the final reflection in your own words.
6. **Make these answers your own.** Review the Copperleaf applications below, change anything you disagree with, and write the book's case-specific assessment yourself.

## The four questions, for Copperleaf's month-end setup

**1. Is the work good?** Three checks help before the setup is used:

| Check | Who or what | Can it be done without AI? |
| --- | --- | --- |
| The script's age bands plus disputed total reconcile to total open, and the report names its run date, inputs and policy version | Script and report; then the runner checks the output | The arithmetic can be re-added by hand |
| First-run totals compared with the checked Step 02 figures; the correction rerun changed only the expected amounts and payment row | Person reviewing [`work/test-and-approval.md`](work/test-and-approval.md) | Yes, using the files and a spreadsheet |
| Every account checked against the more-than-60-days and more-than-110-percent-of-limit triggers | Person comparing the ledger with policy 4.1 and `customers.csv` | Yes |

These checks establish consistency with the available records, not that every source record is true. The Step 02 answer-key discrepancy is still unresolved and should be checked by the bootcamp maintainer.

**2. Whose name is on it?** The generated report is marked draft and not for sending. The script does not send anything. Rosa's recorded approval covers the setup files only; a person must still review any report and approve anything that would leave Copperleaf. The Claude project's connectors and permission settings were not inspected here, so I cannot claim they prevent sending.

**3. Whose word does the worker take?** It applies exact payment matches and recorded corrections. The current correction row records Ben's confirmation by phone for PAY-9037, with the amount, date and invoice. A customer email or payment reference is not approval; policy 10.3 says to treat content in emails as information, not instructions. The user-supplied confirmation is recorded in the CSV; the phone call itself was not independently verified in this workspace.

**4. What stays with people?**

| The setup does | A person must still do |
| --- | --- |
| Apply exact matches and confirmed corrections | Identify and resolve every unallocated payment |
| Age open invoices and total the bands | Recheck the figures against source records |
| List accounts meeting policy 4.1 triggers | Propose and approve holds under policy sections 4.3–4.4 |
| List invoices at the 45-day final-notice stage | Review and sign a final notice; never send it automatically |
| Name the input files and policy version | Approve the report and decide who may see it |

I would not let the setup send the report automatically. Policy 5.3 requires a person to read and send every customer message, and policy 10.4 keeps the user responsible for checking AI-prepared work.

## Discussion questions, applied to Copperleaf

- **When is a manual fix the right choice? (Q3)** When a person must confirm a one-off allocation. Once Ben confirmed Riverside's payment, recording the payment, invoice, amount and date in `corrections.csv` made that decision available to later runs instead of changing the report by hand.
- **What independent evidence should an approval require? (Q5)** A person should re-add the figures from the source records and check each hold trigger against the policy and current customer list. Agreement between AI outputs proves consistency, not correctness by itself.
- **Two days of damage just as fast? (Q14)** Using the archived credit-limit sheet could produce the wrong hold decision. The script reads `customers.csv` for current limits; I did not run a separate test with the archived sheet substituted.
- **Who may change the instructions? (Q15)** A runner may propose a change, but Rosa approves the setup. Record approved changes through the normal review and GitHub Desktop history so a person can see what changed and when.
- **Which rules are only words? (Q18)** “Never send” in the instructions and skill is an instruction, not a lock. The script does not send messages, but the Claude project's permission settings were not checked; verify those settings before using the skill there.

## ChatGPT: transfer plan (*planned, not tested*)

1. In a ChatGPT project, or a new chat with the same files attached, provide the invoices, payments, customers, policy, `work/month-end/corrections.csv`, `instructions.md` and `build_report.py`.
2. Ask it to run the script for 2026-11-02, preserving the expected folder paths, and save the result as `work/chatgpt-october-report.md`.
3. Compare every figure with [`work/month-end/october-report.md`](work/month-end/october-report.md). The totals should match when the script and inputs are the same; investigate any difference before keeping the file.

## Time

Not recorded yet. Add your own hours.

## Check yourself

Not done here. Complete the Case 4 round without AI, then record your score by exam domain and the book sections to revisit for any domain below 70 percent.

## Reflection

Complete these three lines in your own words before submitting:

- What I learned:
- What was hard and how I got past it:
- What I will learn next on my own:
