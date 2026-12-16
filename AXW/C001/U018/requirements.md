# Date-of-Birth Age Eligibility Checker – Requirements

| Field | Details |
|---|---|
| Unit ID | AXW-C001-U018 |
| Capability | AXW-C001 |
| Source Intent | [AXW-C001-U018/intent.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U018/intent.md) |
| Status | success |

## 1. Story

**As a** member of the public, **I want** to enter my date of birth and have my age worked out for me, **so that** I can find out accurately whether I meet the minimum voting age of 18 without having to calculate my age myself, while still being able to enter my age directly if I prefer.

The date-of-birth check is a separate screen next to the existing age-entry screen. Each screen links to the other, and the age-entry check keeps working unchanged.

## 2. Scope

**In:** Entering a date of birth and asking for a check; the backend working out the age in completed years from the person's local date and deciding whether the minimum age requirement of 18 is met; showing the age, the result and its message; refusing an empty, unreadable, not-real, future or over-120 date of birth on both the screen and the backend, with one message per problem; showing a backend refusal on the screen; telling the person when the check cannot be done; clearing the date, result and messages to start again; keeping the existing age-entry check working; a link from each of the two screens to the other.

**Out:**
- Changing the existing age-entry check itself, including its valid age range of 1 to 120 and its result wording (OUT-01, DEC-01, DEC-11, DEC-12). The only addition to its screen is the link to the date-of-birth screen (Q-05).
- Any eligibility criterion other than age, such as citizenship, residency, voter registration, voter ID or election-specific rules; complete legal eligibility to vote is not determined (OUT-02).
- Different voting ages by country or region (OUT-03).
- Storing the date of birth, the age or the result (OUT-04).
- Identifying the person, sign-in or accounts (OUT-05).
- Polling station lookup and voting history (OUT-06).
- Calling any external service (OUT-07).
- Combining age entry and date-of-birth entry on one screen (OUT-08, DEC-10).

## 3. Functional Requirements

| ID | Requirement | From |
|---|---|---|
| FR-01 | The system shall let a member of the public enter or pick a date of birth and ask for an age eligibility check. | IN-01 |
| FR-02 | The system shall work out the person's age in completed years from their date of birth and their own local date, decide whether the minimum age requirement of 18 is met, and show the age, the result and its message. | IN-02, IN-03, BR-01, BR-02, BR-03, BR-05, BR-08, BR-09, BR-11, DEC-03, DEC-05, DEC-06, DEC-07, DEC-13 |
| FR-03 | The system shall refuse, on the screen and in the backend, a date of birth that is empty, cannot be read as a date, is not a real calendar date, is in the future, or gives an age above 120, telling the person what is wrong. | IN-04, IN-05, IN-06, IN-07, BR-04, BR-06, BR-07, BR-10, DEC-02, DEC-04, DEC-08, Q-01 |
| FR-04 | The system shall show the person the backend's refusal message, or tell them when the check cannot be done, keeping the entered date of birth and showing no result. | IN-08, Q-02 |
| FR-05 | The system shall let the person start again by clearing the date of birth and any shown result or message, and shall remove a shown result as soon as the date of birth is changed. | IN-09, Q-03, Q-04 |
| FR-06 | The system shall keep the existing age-entry eligibility check available on its own screen and working unchanged, alongside the date-of-birth check. | IN-10, DEC-01, DEC-10, DEC-11, DEC-12 |
| FR-07 | The system shall let the person move from the age-entry screen to the date-of-birth screen, and from the date-of-birth screen to the age-entry screen. | IN-10, DEC-10, Q-05 |

## 4. Acceptance Criteria

**Setup**
- The person is a member of the public on the voter eligibility application; no sign-in is needed.
- The person's local date is 2026-12-15 unless an AC or row says otherwise.
- Nothing the person enters, and no result, is stored.

**AC-01 – Age and result for a valid date of birth (FR-01, FR-02)**
- Given the date of birth field holds the value in the table
- When the person presses Check Eligibility
- Then the age, result and message for each case below are shown

| Case | Date of birth | Age shown | Result | Message |
|---|---|---|---|---|
| Aged 25 | 2001-06-15 | 25 | Requirement met | "You meet the minimum age requirement of 18 years." |
| 18th birthday is today | 2008-12-15 | 18 | Requirement met | "You meet the minimum age requirement of 18 years." |
| 18th birthday is tomorrow | 2008-12-16 | 17 | Requirement not met | "You must be at least 18 years old to meet the minimum age requirement." |
| Born today | 2026-12-15 | 0 | Requirement not met | "You must be at least 18 years old to meet the minimum age requirement." |
| Highest valid age | 1905-12-16 | 120 | Requirement met | "You meet the minimum age requirement of 18 years." |
| Born on 29 Feb of a leap year | 2004-02-29 | 22 | Requirement met | "You meet the minimum age requirement of 18 years." |

The date of birth stays in the field and no error message is shown. No result says the person is eligible to vote or registered to vote.

**AC-02 – 29 February birthday in a year that is not a leap year (FR-02)**
- Given the person's date of birth is 2008-02-29
- When the person presses Check Eligibility on the local date in the table
- Then the age and result for each case below are shown

| Case | Person's local date | Age shown | Result |
|---|---|---|---|
| Day before 1 March, non-leap year | 2026-02-28 | 17 | Requirement not met |
| 1 March, non-leap year | 2026-03-01 | 18 | Requirement met |

**AC-03 – Age uses the person's local date (FR-02)**
- Given the person's local date is 2026-12-16 while the date in UTC is still 2026-12-15, and the date of birth is 2008-12-16
- When the person presses Check Eligibility
- Then age 18, "Requirement met" and "You meet the minimum age requirement of 18 years." are shown

**AC-04 – Not-valid date of birth refused on the screen (FR-03)**
- Given the date of birth field holds the value in the table
- When the person presses Check Eligibility
- Then the message for each case below is shown

| Case | Date of birth entered | Message |
|---|---|---|
| Empty | (nothing) | "Please enter your date of birth." |
| Incomplete date | 2005-06 (no day) | "Please enter a valid date of birth." |
| Day that does not exist | 2007-02-30 | "Please enter a valid date of birth." |
| 29 Feb in a non-leap year | 2007-02-29 | "Please enter a valid date of birth." |
| Age above 120 | 1905-12-15 | "Please enter a valid date of birth." |
| Tomorrow | 2026-12-16 | "Date of birth cannot be in the future." |

No age or result is shown, and the entered value stays in the field.

**AC-05 – Not-valid date of birth refused by the backend (FR-03)**
- Given a check request reaches the backend without going through the screen, on the local date 2026-12-15
- When the request carries the date of birth in the table
- Then the backend answers as in the table

| Case | Date of birth sent | Outcome |
|---|---|---|
| Empty | (nothing) | Refused: "Please enter your date of birth." |
| Not a date | abc | Refused: "Please enter a valid date of birth." |
| Day that does not exist | 2007-02-30 | Refused: "Please enter a valid date of birth." |
| 29 Feb in a non-leap year | 2007-02-29 | Refused: "Please enter a valid date of birth." |
| Age above 120 | 1905-12-15 | Refused: "Please enter a valid date of birth." |
| Tomorrow | 2026-12-16 | Refused: "Date of birth cannot be in the future." |
| Valid date, for contrast | 2008-12-15 | Answered: age 18, requirement met |

A refused request gets no age and no result.

**AC-06 – Backend refusal shown on the screen (FR-04)**
- Given the person entered 2008-12-15 and the backend refuses it with "Please enter a valid date of birth."
- When the person presses Check Eligibility
- Then "Please enter a valid date of birth." is shown, 2008-12-15 stays in the field, and no age or result is shown

**AC-07 – Check cannot be done (FR-04)**
- Given the person entered 2001-06-15 and the backend cannot be reached
- When the person presses Check Eligibility
- Then "We couldn't check your eligibility right now. Please try again." is shown, 2001-06-15 stays in the field, and no age or result is shown

**AC-08 – Clear and start again (FR-05)**
- Given the screen shows what is in the table
- When the person presses Clear
- Then the date of birth field is empty and no age, result or message is shown

| Case | Date of birth in field | Shown before Clear |
|---|---|---|
| After a result | 2001-06-15 | Age 25, requirement met, "You meet the minimum age requirement of 18 years." |
| After a refusal | 2026-12-16 | "Date of birth cannot be in the future." |
| After the check could not be done | 2001-06-15 | "We couldn't check your eligibility right now. Please try again." |

**AC-09 – Changing the date of birth removes the old result (FR-05)**
- Given the person entered 2001-06-15 and age 25 with "You meet the minimum age requirement of 18 years." is shown
- When the person changes the date of birth to 2010-01-01
- Then the age 25 result is no longer shown, and no new result is shown until the person presses Check Eligibility

**AC-10 – Existing age-entry check unchanged (FR-06)**
- Given the person is on the existing age-entry screen
- When the person enters the age in the table and presses Check
- Then the outcome for each case below is shown, exactly as before this change

| Case | Age entered | Outcome |
|---|---|---|
| Eligible age | 18 | "You are eligible to vote." |
| Below eligible age | 17 | "You are not eligible to vote." |
| Blank | (nothing) | "Please enter your age." |
| Below lowest valid age | 0 | "Please enter a valid age between 1 and 120." |
| Above highest valid age | 121 | "Please enter a valid age between 1 and 120." |

**AC-11 – Moving between the two screens (FR-07)**
- Given the person is on the screen in the table
- When the person follows the link to the other check
- Then the screen in the table opens, ready for a new check

| Case | Starting screen | Screen that opens |
|---|---|---|
| From age entry | Age-entry screen | Date-of-birth screen, with the date of birth field empty and no result shown |
| From date of birth | Date-of-birth screen | Age-entry screen, with the age field empty and no outcome shown |

## Business Rules

| ID | Rule | Used In |
|---|---|---|
| BR-01 | Age is counted in completed years: it goes up by one only on or after the person's birthday in the current year. | AC-01, AC-02, AC-03 |
| BR-02 | A person aged 18 or above meets the minimum age requirement; below 18 does not. | AC-01, AC-02, AC-05 |
| BR-04 | 29 February is a valid date of birth only in a leap year. | AC-01, AC-04, AC-05 |
| BR-05 | A person born on 29 February has their birthday on 1 March in years that are not leap years. | AC-02 |
| BR-07 | A date of birth giving an age of 0 to 120 is valid; above 120 is not valid. | AC-01, AC-04, AC-05 |
| BR-10 | One message per problem: empty → "Please enter your date of birth."; unreadable, not a real date, or age above 120 → "Please enter a valid date of birth."; future → "Date of birth cannot be in the future." | AC-04, AC-05, AC-06 |

## Dependencies

| Depends On | Provides | Needed For |
|---|---|---|
| AXW-C001-U017 – age-eligibility-checker | The existing age-entry check, its screen, and its API style and error-handling conventions, which this unit sits beside, links to and follows | FR-03, FR-06, FR-07 |

## Clarifications

| ID | Question | Decision and Reason | Affects | Status |
|---|---|---|---|---|
| Q-01 | What message is shown when a date of birth gives an age above 120? | "Please enter a valid date of birth.", the same as other not-valid dates. (@ArunVijay-VS, 2026-12-15) | FR-03, AC-04, AC-05 | Answered |
| Q-02 | What is the person told when the backend cannot be reached? | "We couldn't check your eligibility right now. Please try again.", the same as the age-entry check; the date of birth stays. (@ArunVijay-VS, 2026-12-15) | FR-04, AC-07 | Answered |
| Q-03 | Does a shown result stay when the date of birth is changed? | No: it disappears straight away, so an old result never sits beside a new date. (@ArunVijay-VS, 2026-12-15) | FR-05, AC-09 | Answered |
| Q-04 | Does Clear also remove error messages? | Yes: the screen goes back to its starting state. (@ArunVijay-VS, 2026-12-15) | FR-05, AC-08 | Answered |
| Q-05 | How does the person get between the age-entry screen and the date-of-birth screen? | Each screen links to the other. This adds a link to the existing age-entry screen; its check is otherwise unchanged. (@ArunVijay-VS, 2026-12-16) | FR-07, AC-11 | Answered |
