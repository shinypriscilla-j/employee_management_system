# Odd or Even Number Checker – Requirements

| Field | Details |
|---|---|
| Unit ID | AXW-C001-U010 |
| Capability | AXW-C001 |
| Source Intent | AXW-C001-U010/intent.md (SoR artifact) |
| Status | success |

## 1. Story

**As a** user, **I want** to enter a whole number and check whether it is odd or even, **so that** I can quickly identify the type of number without calculating it myself.

## 2. Scope

**In:** Checking one entered whole number and showing whether it is Odd or Even; refusing empty, non-numeric and decimal entries with a message; clearing the entry and the result; providing the same check as a service that returns either the classification or the reason the entry was refused.

**Out:** Storing entries or results (no history); checking more than one number at a time.

## 3. Functional Requirements

| ID | Requirement |
|---|---|
| FR-01 | The system shall classify an entered whole number as Even or Odd when the user checks it, and show the number with its classification. |
| FR-02 | The system shall refuse an entry that is not a whole number and tell the user why. |
| FR-03 | The system shall let the user clear the entry and anything shown for it. |
| FR-04 | The system shall provide the check as a service that returns the classification for a whole number and the refusal reason for any other entry. |

## 4. Acceptance Criteria

**Setup**
- No entries or results are kept between checks.

**AC-01 – Classify a whole number (FR-01)**
- Given the user has typed an entry
- When the user checks it
- Then the result shown for each case below

| Case | Entry | Outcome |
|---|---|---|
| Positive even | 8 | "8 is an Even number" |
| Positive odd | 7 | "7 is an Odd number" |
| Zero | 0 | "0 is an Even number" |
| Negative odd | -3 | "-3 is an Odd number" |
| Negative even | -4 | "-4 is an Even number" |
| Negative zero | -0 | "0 is an Even number" |
| Spaces before and after | " 5 " | "5 is an Odd number" |
| Leading plus | +5 | "5 is an Odd number" |
| Leading zeros | 007 | "7 is an Odd number" |
| Beyond standard integer range | 123456789012345678901234567890 | "123456789012345678901234567890 is an Even number" |

Any earlier result is replaced by the new one.

**AC-02 – Refuse an entry that is not a whole number (FR-02)**
- Given the result of an earlier check, "7 is an Odd number", is shown
- When the user checks the entry
- Then the message shown for each case below

| Case | Entry | Outcome |
|---|---|---|
| Empty | "" | "Please enter a number" |
| Only spaces | "   " | "Please enter a number" |
| Letters | abc | "Please enter a valid number" |
| Symbols | # | "Please enter a valid number" |
| Scientific notation | 1e3 | "Please enter a valid number" |
| Thousands separator | 1,000 | "Please enter a valid number" |
| Space inside the number | 1 000 | "Please enter a valid number" |
| Decimal | 4.5 | "Please enter a whole number" |
| Decimal with zero fraction | 4.0 | "Please enter a whole number" |

In every case the entry stays exactly as typed, the earlier result is removed, and no classification is shown.

**AC-03 – Clear the entry and the result (FR-03)**
- Given the entry is 7 and "7 is an Odd number" is shown
- When the user clears
- Then the entry is empty and no result or message is shown

**AC-04 – Check through the service (FR-04)**
- Given a caller of the service
- When the caller sends an entry to be checked
- Then the response for each case below

| Case | Entry | Outcome |
|---|---|---|
| Whole number | 7 | Number 7, classification Odd |
| Whole number, after spaces and signs are removed | +007 | Number 7, classification Odd |
| Empty | "" | Refused: "Please enter a number"; no classification |
| Not a number | abc | Refused: "Please enter a valid number"; no classification |
| Decimal | 4.5 | Refused: "Please enter a whole number"; no classification |

The service applies the same classification and refusal rules as AC-01 and AC-02.

## Business Rules

| ID | Rule | Used In |
|---|---|---|
| BR-01 | A whole number is Even if it divides by 2 with no remainder; otherwise it is Odd. | AC-01, AC-04 |
| BR-02 | Zero is Even. | AC-01, AC-04 |
| BR-03 | Negative whole numbers are accepted. | AC-01, AC-04 |
| BR-04 | An empty entry is refused with "Please enter a number". | AC-02, AC-04 |
| BR-05 | An entry that is not a number is refused with "Please enter a valid number". | AC-02, AC-04 |
| BR-06 | An entry with a decimal point is refused with "Please enter a whole number", even when the decimal part is zero. | AC-02, AC-04 |
| BR-07 | There is no limit on the size of a whole number. | AC-01, AC-04 |
| BR-08 | Spaces before and after the number are ignored, and a leading plus sign is accepted. | AC-01, AC-02, AC-04 |
| BR-09 | A whole number is shown in its plain form: no leading zeros, no plus sign, and -0 as 0. | AC-01, AC-04 |
| BR-10 | Scientific notation, thousands separators and spaces inside a number are not numbers. | AC-02, AC-04 |

## Clarifications

| ID | Question | Decision and Reason | Affects | Status |
|---|---|---|---|---|
| Q-01 | How is an entry with leading zeros, such as 007, handled? | Accepted and shown without the zeros ("7 is an Odd number"), so the result is in a consistent form. | AC-01, AC-04, BR-09 | Answered |
| Q-02 | How is -0 handled? | Accepted and shown as "0 is an Even number", in line with BR-02. | AC-01, BR-09 | Answered |
| Q-03 | Are 1e3, 1,000 and 1 000 numbers? | No: all are refused with "Please enter a valid number". | AC-02, AC-04, BR-10 | Answered |
| Q-04 | What does the user see after an entry is refused? | The entry stays as typed so it can be corrected, and any earlier result is removed. | AC-02 | Answered |
| Q-05 | Is an entry of only spaces treated as empty? | Yes: refused with "Please enter a number", because spaces are ignored (BR-08) and an empty entry is refused (BR-04). | AC-02 | Answered |
