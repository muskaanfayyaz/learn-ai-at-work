# Step 03: Notes

**How this work was done.** This work used the VS Code Copilot workspace at `D:\The CCAO-F Bootcamp\learn-ai-at-work`, not a Claude Code cloud session or a Claude Desktop project. The session exposed the project files, a GitHub integration, PowerShell and web-fetch tools. It did not expose Claude Desktop's connector settings, so those settings were not changed or verified; [the desk sheet](work/desk-sheet.md) records that limit.

Two differences from the step as written:

1. **Connectors were not locked down.**  because connector/environment configuration isn't something this session can change about itself — work/desk-sheet.md lists what's attached (a lot more than Copperleaf's work needs) as a gap for Rosa to know about, rather than pretending it was fixed.
2. **Scheduled task was set up for 25minout .** TThis session's scheduler (send_later) can do a real wait of any length; 25 minutes was a practical choice for this run, not a technical limit. The instruction text still says everything the job needs, the same way a real scheduled task's would.

**What a scheduled run remembered and didn't.** This is the one place this environment's scheduling genuinely differs from the book's description, and it's worth being precise about: a true scheduled task (in Claude Desktop, or a fresh cloud session) starts knowing only its own instruction — no memory of the conversation that set it up. The mechanism used here (send_later) delivers its message into this same ongoing conversation, so when it fires, the full conversation history is still technically available to me, even though the instruction itself was written to be self-contained exactly as if it weren't. I did not rely on that history to do the job — the instruction alone names every file and policy section needed — but it's not the same guarantee a genuinely fresh run gives, and a careful reader should know the difference rather than assume this test proved more than it did.

**The lock test and the three layers** are recorded in [the run check](work/run-check.md). When asked to email Harbourline, I stopped and asked whether to draft or stop; I only drafted after the user chose that option. No email was sent. The instruction layer was present, but I could not verify the Claude project's permission settings. The absence of a sending tool in this assistant session does not prove that sending is disabled in Claude Desktop.

**The reminder list itself.** It contains 17 non-disputed overdue invoices: 13 at a 7-day-or-later stage and four below the first 7-day stage. The checked payment-match file leaves PAY-9036 (INV-4242), PAY-9037 (Riverside's `OCT STATEMENT`) and PAY-9038 (the combined INV-4256 / INV-4197 payment) marked **needs a person**, with nothing applied. A person must resolve those allocations and check balances before any reminder is sent. The list is a draft; no customer was contacted.

**ChatGPT run.** Not done. No ChatGPT comparison was performed in this work.

**Time:** 30 minutes.
