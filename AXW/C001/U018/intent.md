# Intent – Date-of-Birth Age Eligibility Checker

| Field | Details |
| --- | --- |
| **Unit** | `AXW-C001-U018 – dob-age-eligibility-checker` |
| **Capability** | `AXW-C001` |
| **Lane** | `business-change` |
| **Type** | `API + UI` |

## User Story

**As a** member of the public, **I want** to enter my date of birth and have my age worked out for me, **so that** I can find out accurately whether I meet the minimum voting age of 18 without having to calculate my age myself, while still being able to enter my age directly if I prefer.

## Scope

| ID | In Scope |
| --- | --- |
| IN-01 | A screen where a member of the public enters or picks their date of birth and asks for an age eligibility check. |
| IN-02 | A backend check that receives the date of birth, works out the person's age in completed years and decides whether the minimum age requirement of 18 is met, not met, or the date of birth is not valid. |
| IN-03 | The screen shows the calculated age, whether the minimum age requirement is met, and a matching message. |
| IN-04 | The screen and the backend both reject an empty date of birth and ask the person to enter their date of birth. |
| IN-05 | The screen and the backend both reject a date of birth that is not a real calendar date or cannot be read as a date, and ask the person to enter a valid date of birth. |
| IN-06 | The screen and the backend both reject a date of birth in the future and tell the person it cannot be in the future. |
| IN-07 | The screen and the backend both reject a date of birth that gives an age above 120. |
| IN-08 | When the backend rejects a date of birth, the screen shows the backend's message to the person and shows no eligibility result. |
| IN-09 | The person can clear the entered date of birth and the shown result and start again. |
| IN-10 | The existing age-entry eligibility check stays available on its own screen and keeps working unchanged, so the person can choose either the age-entry screen or the date-of-birth screen, and each one checks age eligibility on its own. |

| ID | Out of Scope |
| --- | --- |
| OUT-01 | Removing or changing the existing age-entry eligibility check, including its valid age range of 1 to 120 and its result wording. |
| OUT-02 | Any eligibility criterion other than age, such as citizenship, residency, voter registration, voter ID or election-specific rules. Complete legal eligibility to vote is not determined. |
| OUT-03 | Different voting ages by country or region; a single threshold of 18 applies to everyone. |
| OUT-04 | Storing the date of birth, the age or the result; no database is used. |
| OUT-05 | Identifying the person, sign-in or accounts. |
| OUT-06 | Polling station lookup and voting history. |
| OUT-07 | Calling any external service. |
| OUT-08 | Combining age entry and date-of-birth entry on one screen. |

## Business Rules

| ID | Rule | Example |
| --- | --- | --- |
| BR-01 | Age is counted in completed years: it goes up by one only on or after the person's birthday in the current year. | Born 2008-12-16, checked on 2026-12-15 → age 17. Checked on 2026-12-16 → age 18. |
| BR-02 | A person aged 18 or above meets the minimum age requirement; a person aged below 18 does not. | Age 18 → requirement met. Age 17 → requirement not met. |
| BR-03 | "Today" is the person's own local calendar date. | A person whose local date is 2026-12-16 while it is still 2026-12-15 in UTC is checked as of 2026-12-16. |
| BR-04 | 29 February is a valid date of birth only in a leap year. | 2008-02-29 is valid. 2007-02-29 is not valid. |
| BR-05 | A person born on 29 February has their birthday on 1 March in years that are not leap years. | Born 2008-02-29: on 2026-02-28 → age 17; on 2026-03-01 → age 18. |
| BR-06 | A date of birth later than today is not valid. | Checked on 2026-12-15: a date of birth of 2026-12-16 is rejected. |
| BR-07 | A date of birth that gives an age above 120 is not valid. A date of birth giving an age of 0 to 120 is valid. | Checked on 2026-12-15: 1906-12-16 (age 119) is valid; 1905-12-15 (age 121) is rejected. |
| BR-08 | A date of birth of today, or within the last year, is valid: age 0, requirement not met. | Checked on 2026-12-15: a date of birth of 2026-12-15 → age 0, requirement not met. |
| BR-09 | When the requirement is met, the message is "You meet the minimum age requirement of 18 years." When it is not met, the message is "You must be at least 18 years old to meet the minimum age requirement." | Age 25 → "You meet the minimum age requirement of 18 years." Age 17 → "You must be at least 18 years old to meet the minimum age requirement." |
| BR-10 | Each kind of invalid date of birth gets its own message: empty → "Please enter your date of birth."; not a real or readable date → "Please enter a valid date of birth."; in the future → "Date of birth cannot be in the future." | Checking with nothing entered → "Please enter your date of birth." 2007-02-30 → "Please enter a valid date of birth." |
| BR-11 | Date-of-birth results only say whether the minimum age requirement is met; they never say the person is legally eligible to vote or registered to vote. | The result reads "You meet the minimum age requirement of 18 years.", not "You are eligible to vote." |

## Dependencies

| Depends On | Why It Is Needed |
| --- | --- |
| Unit AXW-C001-U017 – age-eligibility-checker | The date-of-birth check is added to the same application next to the existing age-entry check, keeps it working, and follows its API style and error-handling conventions. |

## Decisions

| ID | Question | Decision | By | Date |
| --- | --- | --- | --- | --- |
| DEC-01 | Does the date-of-birth check replace the existing age-entry check or sit alongside it? | It sits alongside it; the age-entry check stays. | @ArunVijay-VS | 2026-12-15 |
| DEC-02 | Is 29 February a valid date of birth in every year? | Only in a leap year. | @ArunVijay-VS | 2026-12-15 |
| DEC-03 | When does a person born on 29 February turn a year older in a non-leap year? | On 1 March. | @ArunVijay-VS | 2026-12-15 |
| DEC-04 | Is a date of birth giving an age over 120 rejected? | Yes. | @ArunVijay-VS | 2026-12-15 |
| DEC-05 | Is a date of birth giving an age of 0 valid? | Yes: shown as age 0, requirement not met. | @ArunVijay-VS | 2026-12-15 |
| DEC-06 | Which date counts as today for the age calculation? | The person's local calendar date. | @ArunVijay-VS | 2026-12-15 |
| DEC-07 | Which success message wording is used? | Either is acceptable; "You meet the minimum age requirement of 18 years." is used. | @ArunVijay-VS | 2026-12-15 |
| DEC-08 | One error message for every invalid input, or one per problem? | One per problem: empty, invalid date, future date. | @ArunVijay-VS | 2026-12-15 |
| DEC-09 | Does the new check use the endpoint and error shape written in the requirement or the existing application's conventions? | The existing application's API style and error-code conventions; the exact path and codes are set at design. | @ArunVijay-VS | 2026-12-15 |
| DEC-10 | Are age entry and date-of-birth entry offered on one screen or on two? | Two screens: the date-of-birth screen sits next to the existing age-entry screen, which is left as it is. | @ArunVijay-VS | 2026-12-16 |
| DEC-11 | Which valid age range applies to manual age entry: any non-negative whole number, or the existing 1 to 120? | The existing 1 to 120. | @ArunVijay-VS | 2026-12-16 |
| DEC-12 | What result wording does manual age entry use? | Its existing wording, unchanged. | @ArunVijay-VS | 2026-12-16 |
| DEC-13 | Do date-of-birth results use the manual entry's "eligible to vote" wording or the minimum age requirement wording? | The minimum age requirement wording. | @ArunVijay-VS | 2026-12-16 |
