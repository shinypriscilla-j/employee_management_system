# Intent – Odd or Even Number Checker

| Field | Details |
| --- | --- |
| **Unit** | `AXW-C001-U011 – odd-or-even-checker` |
| **Capability** | `AXW-C001` |
| **Lane** | `new-feature` |
| **Type** | `API + UI` |

## User Story

**As a** visitor, **I want** to enter a whole number and check whether it is odd or even, **so that** I can find out the type of number quickly without working it out myself.

## Scope

| ID | In Scope |
| --- | --- |
| IN-01 | A visitor enters a whole number, checks it, and sees whether it is odd or even. |
| IN-02 | A visitor is told why an entry can't be checked when it is empty, not a number, a decimal, or outside the allowed range. |
| IN-03 | A visitor clears the entered number and the result. |

| ID | Out of Scope |
| --- | --- |
| OUT-01 | Sign-in. The checker is open to any visitor. |
| OUT-02 | Saving checked numbers or keeping a history of checks. |
| OUT-03 | Checking decimals or numbers outside the allowed range. |

## Business Rules

| ID | Rule | Example |
| --- | --- | --- |
| BR-01 | A whole number that divides by 2 with no remainder is Even. Any other whole number is Odd. | 8 → "8 is an Even number"; 7 → "7 is an Odd number" |
| BR-02 | Negative whole numbers follow the same rule. | -4 → Even; -3 → Odd |
| BR-03 | Zero is Even. | 0 → "0 is an Even number" |
| BR-04 | Only whole numbers are checked. A decimal is refused, even when its fraction is zero. | 4.5 or 4.0 → "Please enter a whole number" |
| BR-05 | Only numbers from -999,999,999 to 999,999,999 are checked. | 1,000,000,000 → "Please enter a number between -999999999 and 999999999" |
| BR-06 | An empty entry is not checked. | (blank) → "Please enter a number" |
| BR-07 | An entry that is not a number is not checked. | "abc" or "#$" → "Please enter a valid number" |

## Dependencies

None.

## Decisions

| ID | Question | Decision | By | Date |
| --- | --- | --- | --- | --- |
| DEC-01 | Who uses the checker? | Any visitor. No sign-in is needed. | Business Analyst | 2026-12-03 |
| DEC-02 | How is a decimal with a zero fraction, such as 4.0, treated? | It is refused as a decimal. | Business Analyst | 2026-12-03 |
| DEC-03 | Is there a limit on the size of the number? | Yes. Only -999,999,999 to 999,999,999 is checked. Anything outside that range gets "Please enter a number between -999999999 and 999999999". | Business Analyst | 2026-12-03 |
