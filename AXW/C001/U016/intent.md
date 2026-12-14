# Intent – Age Eligibility Checker

| Field | Details |
| --- | --- |
| **Unit** | `AXW-C001-U016 – age-eligibility-checker` |
| **Capability** | `AXW-C001` |
| **Lane** | `new-feature` |
| **Type** | `API + UI` |

## User Story

**As a** member of the public, **I want** to enter my age and check whether I am eligible to vote, **so that** I can easily understand my voting eligibility based on age.

## Scope

| ID | In Scope |
| --- | --- |
| IN-01 | The member of the public can enter their age on a screen. |
| IN-02 | The member of the public can ask for their age to be checked with a Check action. |
| IN-03 | The entered age is sent to a backend service, which decides eligibility and validates the age. |
| IN-04 | An age from 18 to 120 inclusive shows the result "Eligible to vote". |
| IN-05 | An age from 1 to 17 inclusive shows the result "Not eligible to vote". |
| IN-06 | Checking with no age entered shows "Please enter your age". |
| IN-07 | Checking with an age that is not a positive whole number from 1 to 120 shows "Please enter a valid age". |
| IN-08 | The backend service returns an error message for an empty or invalid age, as well as for a valid one. |
| IN-09 | The member of the public can clear the entered age and any shown result with a Clear action. |

| ID | Out of Scope |
| --- | --- |
| OUT-01 | Any eligibility factor other than age, including citizenship, residency and voter registration. |
| OUT-02 | Different voting ages by country, state or election type. |
| OUT-03 | Storing entered ages or results; no database is used. |

## Business Rules

| ID | Rule | Example |
| --- | --- | --- |
| BR-01 | A person is eligible to vote when their age is 18 or above. | Age 18 → "Eligible to vote"; age 17 → "Not eligible to vote". |
| BR-02 | Only positive whole numbers are accepted as an age. | 25 is accepted; 0, -5, 17.5 and "abc" → "Please enter a valid age". |
| BR-03 | The highest accepted age is 120. | 120 → "Eligible to vote"; 121 → "Please enter a valid age". |
| BR-04 | An age must be entered before it can be checked. | Check with nothing entered → "Please enter your age". |

## Dependencies

None.

## Decisions

| ID | Question | Decision | By | Date |
| --- | --- | --- | --- | --- |
| DEC-01 | Who is the user of the checker? | A member of the public. | @shinypriscilla-j | 2026-12-14 |
| DEC-02 | Is there an upper age limit for a valid age? | Yes. 120 is the highest valid age; anything above is invalid. | @shinypriscilla-j | 2026-12-14 |
| DEC-03 | Is age the only eligibility factor? | Yes. Citizenship and voter registration are out of scope; 18 is the single threshold. | @shinypriscilla-j | 2026-12-14 |
| DEC-04 | What are the lane and type? | New feature, API + UI. | @shinypriscilla-j | 2026-12-14 |
