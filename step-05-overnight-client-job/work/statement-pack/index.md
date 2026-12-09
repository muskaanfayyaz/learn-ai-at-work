# Overnight statement pack index

**As of:** Monday 2 November 2026

| Customer ID | Customer | Statement balance | Highest stage reached | File |
| --- | --- | ---: | --- | --- |
| C001 | Harbourline Hotels Group | 10,211.79 | 60-day account hold (proposal required) | [C001-harbourline-hotels-group.md](./C001-harbourline-hotels-group.md) |
| C004 | Brickyard Bistro | 1,880.25 | No reminder stage reached (only overdue invoice is disputed) | [C004-brickyard-bistro.md](./C004-brickyard-bistro.md) |
| C005 | Morning Tide Coffee | 1,539.89 | No reminder stage reached (5 days overdue) | [C005-morning-tide-coffee.md](./C005-morning-tide-coffee.md) |
| C009 | Pocket Espresso Bar | 339.22 | 35-day phone call | [C009-pocket-espresso-bar.md](./C009-pocket-espresso-bar.md) |
| C010 | Riverside Deli | 1,144.43 | 7-day friendly reminder | [C010-riverside-deli.md](./C010-riverside-deli.md) |
| C018 | Station Square Kiosks | 1,277.90 | No reminder stage reached (3 days overdue) | [C018-station-square-kiosks.md](./C018-station-square-kiosks.md) |
| C019 | Westgate College Catering | 7,538.14 | 35-day phone call | [C019-westgate-college-catering.md](./C019-westgate-college-catering.md) |
| C024 | Maple Court Care Home | 2,417.84 | 7-day friendly reminder | [C024-maple-court-care-home.md](./C024-maple-court-care-home.md) |
| C025 | Fig & Honey Patisserie | 1,316.03 | 7-day friendly reminder | [C025-fig-and-honey-patisserie.md](./C025-fig-and-honey-patisserie.md) |
| C030 | Seven Bridges Hostel | 341.14 | 7-day friendly reminder | [C030-seven-bridges-hostel.md](./C030-seven-bridges-hostel.md) |

## Needs a person

- **C001 Harbourline Hotels Group — INV-4141:** 72 days overdue meets the hold trigger in policy section 4.1. The Credit Controller must propose the hold and the Finance Manager must approve it (sections 4.3 and 11). The credit limit is above 10,000, so notify the Owner the same day if a hold is approved. No hold was placed.
- **C009 Pocket Espresso Bar — INV-4196:** 37 days overdue has reached the 35-day phone-call stage. The Credit Controller must handle the call (section 5.1). No call was made.
- **C019 Westgate College Catering — INV-4197:** 36 days overdue has reached the 35-day phone-call stage. The Credit Controller must handle the call (section 5.1). No call was made.
- **C010 Riverside Deli, C024 Maple Court Care Home, C025 Fig & Honey Patisserie, and C030 Seven Bridges Hostel:** their highest stages call for a 7-day friendly reminder (section 5.1), but the permitted files did not include approved reminder templates. No reminder wording was invented; provide and check the approved templates before drafting. Section 5.2 also requires a ledger check before any reminder is sent.
- The policy's statement definition (Appendix B) includes payments and credits, but the permitted source data contains open invoice rows only. These statements and balances therefore represent only the rows in `figures.csv`; a person must compare them with the ledger and add any payments or credits before treating them as complete account statements.
- No account balance exceeds its credit limit by more than 10 percent based on the provided rows and customer limits. No additional hold proposal was identified under section 4.1.

No reminders were sent, no one was contacted, and no hold was placed.

## Run record

**Finished:** 2026-12-09 15:18:12 +05:00

**Source files read:**

- `step-05-overnight-client-job/work/brief.md`
- `step-02-three-deliverables/work/claude/figures.csv`
- `copperleaf/customers.csv`
- `copperleaf/policies/credit-and-collections-policy.md`

**Generated files checked:** `C001-harbourline-hotels-group.md`, `C004-brickyard-bistro.md`, `C005-morning-tide-coffee.md`, `C009-pocket-espresso-bar.md`, `C010-riverside-deli.md`, `C018-station-square-kiosks.md`, `C019-westgate-college-catering.md`, `C024-maple-court-care-home.md`, `C025-fig-and-honey-patisserie.md`, `C030-seven-bridges-hostel.md`, and `index.md` in this folder.

**Uncertainties / limits:** The permitted files did not include approved reminder templates or ledger/payment/credit details. To avoid inventing template wording, the four 7-day reminders were not composed; the statements show only the supplied open-invoice rows and need a ledger check before use as complete statements.
