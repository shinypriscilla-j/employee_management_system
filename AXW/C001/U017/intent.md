# Intent – Age Eligibility Checker

| Field | Details |
| --- | --- |
| **Unit** | `AXW-C001-U017 – age-eligibility-checker` |
| **Capability** | `AXW-C001` |
| **Lane** | `new-feature` |
| **Type** | `API + UI` |

## User Story

**As a** member of the public, **I want** to enter my age and check whether I am eligible to vote, **so that** I can easily understand my voting eligibility based on my age.

## Scope

| ID | In Scope |
| --- | --- |
| IN-01 | A screen where a member of the public enters their age and asks for an eligibility check. |
| IN-02 | A backend check that receives the entered age and decides whether it is eligible, not eligible or invalid. |
| IN-03 | The screen shows the outcome returned by the backend: eligible to vote, or not eligible to vote. |
| IN-04 | The screen and the backend both reject a blank age and tell the person to enter their age. |
| IN-05 | The screen and the backend both reject an age that is not a valid age and tell the person to enter a valid age. |
| IN-06 | The person can clear the entered age and the shown outcome and start again. |

| ID | Out of Scope |
| --- | --- |
| OUT-01 | Any eligibility criterion other than age, such as citizenship, residency or voter registration. |
| OUT-02 | Different voting ages by country or region; a single threshold of 18 applies to everyone. |
| OUT-03 | Storing the entered age or the outcome; no database is used. |
| OUT-04 | Identifying the person, sign-in or accounts. |

## Business Rules

| ID | Rule | Example |
| --- | --- | --- |
| BR-01 | A person aged 18 or above is eligible to vote; a person aged below 18 is not eligible. | Age 18 → eligible to vote. Age 17 → not eligible to vote. |
| BR-02 | A valid age is a whole number from 1 to 120 inclusive. Anything else (0, negative numbers, decimals, numbers above 120, non-numeric text) is not a valid age. | 1 and 120 are valid. 0, -5, 17.5, 121 and "abc" are not valid. |
| BR-03 | A blank age is not checked for eligibility; it is rejected by both the screen and the backend. | Pressing Check with nothing entered → the person is asked to enter their age. |

## Dependencies

None.

## Decisions

| ID | Question | Decision | By | Date |
| --- | --- | --- | --- | --- |
| DEC-01 | Who is the user of the checker? | A member of the public checking their own eligibility. | @shinypriscilla-j | 2026-12-14 |
| DEC-02 | Is there a highest valid age? | Yes: 120. Ages above 120 are not valid. | @shinypriscilla-j | 2026-12-14 |
| DEC-03 | Is age the only eligibility criterion? | Yes. Citizenship and registration are not checked. | @shinypriscilla-j | 2026-12-14 |
| DEC-04 | Should the backend also reject a blank age, or only the screen? | The backend also rejects a blank age. | @shinypriscilla-j | 2026-12-14 |
