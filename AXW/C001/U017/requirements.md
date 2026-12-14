# Age Eligibility Checker – Requirements

| Field | Details |
|---|---|
| Unit ID | AXW-C001-U017 |
| Capability | AXW-C001 |
| Source Intent | [AXW-C001-U017/intent.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U017/intent.md) |
| Status | success |

## 1. Story

**As a** member of the public, **I want** to enter my age and check whether I am eligible to vote, **so that** I can easily understand my voting eligibility based on my age.

## 2. Scope

**In:** Entering an age and asking for a check; the backend deciding eligible, not eligible or refused; showing the outcome; refusing a blank or not-valid age on both the screen and the backend; telling the person when the check cannot be done; clearing the age and outcome to start again.

**Out:**
- Any eligibility criterion other than age, such as citizenship, residency or voter registration (OUT-01, DEC-03).
- Different voting ages by country or region (OUT-02).
- Storing the entered age or the outcome (OUT-03).
- Identifying the person, sign-in or accounts (OUT-04).

## 3. Functional Requirements

| ID | Requirement | From |
|---|---|---|
| FR-01 | The system shall let a member of the public enter an age and ask for an eligibility check. | IN-01, DEC-01 |
| FR-02 | The system shall decide whether a valid age is eligible or not eligible to vote and show that outcome to the person. | IN-02, IN-03, BR-01, Q-05 |
| FR-03 | The system shall refuse a blank age, on the screen and in the backend, and ask the person to enter their age. | IN-04, BR-03, DEC-04, Q-01, Q-05 |
| FR-04 | The system shall refuse an age that is not valid, on the screen and in the backend, and ask the person to enter a valid age. | IN-05, BR-02, BR-04, DEC-02, Q-01, Q-02, Q-05 |
| FR-05 | The system shall tell the person when the eligibility check cannot be done, keeping the entered age. | IN-02, IN-03, Q-03 |
| FR-06 | The system shall let the person start again by clearing the entered age and any shown outcome or message, and shall remove a shown outcome as soon as the age is changed. | IN-06, Q-04 |

## 4. Acceptance Criteria

**Setup**
- The person is a member of the public on the age eligibility checker screen; no sign-in is needed.
- Nothing the person enters, and no outcome, is stored.

**AC-01 – Eligibility outcome for a valid age (FR-01, FR-02)**
- Given the age box holds the value in the table
- When the person presses Check
- Then the outcome for each case below is shown

| Case | Age entered | Outcome |
|---|---|---|
| Lowest eligible age | 18 | "You are eligible to vote." |
| Just below eligible age | 17 | "You are not eligible to vote." |
| Lowest valid age | 1 | "You are not eligible to vote." |
| Highest valid age | 120 | "You are eligible to vote." |
| Spaces around the age | " 18 " | "You are eligible to vote." |
| Leading zero | 018 | "You are eligible to vote." |

The entered age stays in the box and no error message is shown.

**AC-02 – Blank or not-valid age refused on the screen (FR-03, FR-04)**
- Given the age box holds the value in the table
- When the person presses Check
- Then the outcome for each case below is shown

| Case | Age entered | Outcome |
|---|---|---|
| Blank | (nothing) | "Please enter your age." |
| Spaces only | "   " | "Please enter your age." |
| Zero | 0 | "Please enter a valid age between 1 and 120." |
| Negative | -5 | "Please enter a valid age between 1 and 120." |
| Decimal | 17.5 | "Please enter a valid age between 1 and 120." |
| Whole number written as decimal | 18.0 | "Please enter a valid age between 1 and 120." |
| Leading plus sign | +18 | "Please enter a valid age between 1 and 120." |
| Above highest valid age | 121 | "Please enter a valid age between 1 and 120." |
| Not a number | abc | "Please enter a valid age between 1 and 120." |

No eligibility outcome is shown, and the entered value stays in the box.

**AC-03 – Blank or not-valid age refused by the backend (FR-03, FR-04)**
- Given a check request reaches the backend without going through the screen
- When the request carries the age in the table
- Then the backend refuses it with the message in the table and gives no eligibility outcome

| Case | Age sent | Outcome |
|---|---|---|
| Blank | (nothing) | Refused: "Please enter your age." |
| Spaces only | "   " | Refused: "Please enter your age." |
| Below lowest valid age | 0 | Refused: "Please enter a valid age between 1 and 120." |
| Decimal | 17.5 | Refused: "Please enter a valid age between 1 and 120." |
| Leading plus sign | +18 | Refused: "Please enter a valid age between 1 and 120." |
| Above highest valid age | 121 | Refused: "Please enter a valid age between 1 and 120." |
| Not a number | abc | Refused: "Please enter a valid age between 1 and 120." |
| Valid age, for contrast | 18 | Answered: eligible to vote |

**AC-04 – Check cannot be done (FR-05)**
- Given the person has entered 25 and the backend cannot be reached
- When the person presses Check
- Then "We couldn't check your eligibility right now. Please try again." is shown, 25 stays in the box, and no eligibility outcome is shown

**AC-05 – Clear and start again (FR-06)**
- Given the screen shows what is in the table
- When the person presses Clear
- Then the age box is empty and no outcome or message is shown

| Case | Age in box | Shown before Clear |
|---|---|---|
| After an outcome | 25 | "You are eligible to vote." |
| After a refusal | abc | "Please enter a valid age between 1 and 120." |
| After the check could not be done | 25 | "We couldn't check your eligibility right now. Please try again." |

**AC-06 – Changing the age removes the old outcome (FR-06)**
- Given the person entered 25 and "You are eligible to vote." is shown
- When the person changes the age to 16
- Then "You are eligible to vote." is no longer shown, and no new outcome is shown until the person presses Check

## Business Rules

| ID | Rule | Used In |
|---|---|---|
| BR-01 | A person aged 18 or above is eligible to vote; below 18 is not eligible. | AC-01, AC-03 |
| BR-02 | A valid age is a whole number from 1 to 120 inclusive; anything else is not a valid age. | AC-01, AC-02, AC-03 |
| BR-03 | A blank age is not checked; both the screen and the backend refuse it. | AC-02, AC-03 |
| BR-04 | Spaces around the age are ignored (so spaces only counts as blank). Leading zeros are allowed. A plus sign or a decimal point makes the age not valid. | AC-01, AC-02, AC-03 |

## Clarifications

| ID | Question | Decision and Reason | Affects | Status |
|---|---|---|---|---|
| Q-01 | Should spaces around the age be ignored, or the age rejected? | Ignore them and check the age; a person typing a stray space should still get an answer. Spaces only therefore counts as blank. (@shinypriscilla-j, 2026-12-14) | FR-03, FR-04, AC-01, AC-02, AC-03 | Answered |
| Q-02 | Are "018", "+18" and "18.0" valid? | "018" is valid (read as 18); "+18" and "18.0" are not valid. (@shinypriscilla-j, 2026-12-14) | FR-04, AC-01, AC-02, AC-03 | Answered |
| Q-03 | What is the person told when the check cannot be done? | "We couldn't check your eligibility right now. Please try again."; the entered age stays. (@shinypriscilla-j, 2026-12-14) | FR-05, AC-04 | Answered |
| Q-04 | Does a shown outcome stay when the age is edited? | No: it disappears as soon as the age is changed, so an old outcome never sits beside a new age. (@shinypriscilla-j, 2026-12-14) | FR-06, AC-06 | Answered |
| Q-05 | What is the wording of the messages? | "You are eligible to vote." / "You are not eligible to vote." / "Please enter your age." / "Please enter a valid age between 1 and 120." (@shinypriscilla-j, 2026-12-14) | FR-02, FR-03, FR-04, AC-01, AC-02, AC-03 | Answered |
