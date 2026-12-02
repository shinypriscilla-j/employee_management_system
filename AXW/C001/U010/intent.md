# Intent – Odd or Even Number Checker

| Field | Details |
| --- | --- |
| **Unit** | `AXW-C001-U010 – odd-or-even-checker` |
| **Capability** | `AXW-C001` |
| **Lane** | `new-feature` |
| **Type** | `API + UI` |

## User Story

**As a** user, **I want** to enter a whole number and check whether it is odd or even, **so that** I can quickly identify the type of number without calculating it myself.

## Scope

| ID | In Scope |
| --- | --- |
| IN-01 | User enters a number and checks it; the result shows the number and whether it is Odd or Even (e.g. "7 is an Odd number"). |
| IN-02 | Empty, non-numeric and decimal entries are rejected, each with its own message to the user. |
| IN-03 | User clears the entry and the result. |
| IN-04 | The odd/even check is available as a service that the screen uses and that reports invalid entries as errors. |

| ID | Out of Scope |
| --- | --- |
| OUT-01 | Storing entries or results; no history is kept. |
| OUT-02 | Checking more than one number at a time. |

## Business Rules

| ID | Rule | Example |
| --- | --- | --- |
| BR-01 | A whole number is Even if it divides by 2 with no remainder; otherwise it is Odd. | 8 → Even; 7 → Odd |
| BR-02 | Zero is Even. | 0 → Even |
| BR-03 | Negative whole numbers are accepted. | -3 → Odd; -4 → Even |
| BR-04 | An empty entry is rejected with "Please enter a number". | "" → "Please enter a number" |
| BR-05 | An entry that is not a number is rejected with "Please enter a valid number". | "abc", "#" → "Please enter a valid number" |
| BR-06 | An entry with a decimal point is rejected with "Please enter a whole number", even when the decimal part is zero. | 4.5, 4.0 → "Please enter a whole number" |
| BR-07 | There is no limit on the size of a whole number. | 123456789012345678901234567890 → Even |
| BR-08 | Spaces before and after the number are ignored, and a leading plus sign is accepted. | " 5 " → 5 is Odd; "+5" → 5 is Odd |

## Dependencies

None.

## Decisions

| ID | Question | Decision | By | Date |
| --- | --- | --- | --- | --- |
| DEC-01 | Is an entry such as 4.0 a whole number or a decimal? | A decimal: rejected with "Please enter a whole number". | Business Analyst | 2026-12-02 |
| DEC-02 | Is there a limit on how big a number can be? | No limit: any whole number is accepted. | Business Analyst | 2026-12-02 |
| DEC-03 | How are spaces and a plus sign handled? | Spaces before and after are ignored; a leading "+" is accepted. | Business Analyst | 2026-12-02 |
