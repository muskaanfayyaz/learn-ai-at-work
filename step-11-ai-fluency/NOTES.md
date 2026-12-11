## How I sorted the three jobs

1. Turning a payment list into a table sorted by amount is **automation**: the AI does a specific task I described.
2. Working out together why Harbourline's balance differs from its statement is **augmentation**: we think it through together.
3. Making the reminder list every Monday without anyone watching is **agency**: the AI works alone on a recurring task.

## What the Description test showed

Without the Description line, the answer summarized reminder stages in prose and bullets. With it, the run returned invoice-level rows with status, source reference, and recommended action, and marked the disputed invoice as excluded. It also stated that no due dates were missing and that reminders would not be sent automatically.

The Description line made the requested format and exception handling clearer, but it did not remove the need to check the output. The earlier answer said INV-4245 reached the 7-day stage on 5 November; checking its 31 October due date against the 7-day rule showed that date should be 7 November. The run also surfaced payments that needed reconciliation and the fact that reminder history was unavailable, so Ben must check before action. The table used “Customer” rather than the plan's “vendor” label.

## Optional ChatGPT comparison

I did not do the optional ChatGPT part, so I have no comparison between the apps to record.
