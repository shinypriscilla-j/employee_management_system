# Odd or Even Number Checker – Requirements

| Field | Details |
|---|---|
| Unit ID | AXW-C001-U011 |
| Capability | AXW-C001 |
| Source Intent | AXW-C001-U011/intent.md (SoR artifact) |
| Status | success |

## 1. Story

**As a** visitor, **I want** to enter a whole number and check whether it is odd or even, **so that** I can find out the type of number quickly without working it out myself.

## 2. Scope

**In:** Checking an entered whole number and showing whether it is Even or Odd. Cleaning up the entry before it is checked. Refusing an entry that can't be checked and telling the visitor why. Telling the visitor when the check can't be done right now. Clearing the entry and the result.

**Out:** Sign-in, since the checker is open to any visitor. Saving checked numbers or keeping a history of checks.

## 3. Functional Requirements

| ID | Requirement |
|---|---|
| FR-01 | The system shall classify an entered whole number as Even or Odd when the visitor checks it, and show the result. |
| FR-02 | The system shall refuse an entry that can't be checked and tell the visitor why. |
| FR-03 | The system shall clear the entry and the result when the visitor asks. |

## 4. Acceptance Criteria

**Setup**
- Any visitor can use the checker without signing in.

**AC-01 – Classify a whole number (FR-01)**
- Given the visitor has typed the entry below
- When the visitor clicks Check
- Then the outcome for each case below

| Case | Entry | Outcome |
|---|---|---|
| Positive even (BR-01) | 8 | "8 is an Even number" |
| Positive odd (BR-01) | 7 | "7 is an Odd number" |
| Zero (BR-03) | 0 | "0 is an Even number" |
| Negative even (BR-02) | -4 | "-4 is an Even number" |
| Negative odd (BR-02) | -3 | "-3 is an Odd number" |
| Upper limit (BR-05) | 999999999 | "999999999 is an Odd number" |
| Lower limit (BR-05) | -999999999 | "-999999999 is an Odd number" |

Each result replaces any earlier result. The entry stays as typed.

**AC-02 – Clean up the entry before checking (FR-01)**
- Given the visitor has typed the entry below
- When the visitor clicks Check
- Then the entry is cleaned up as BR-08 describes and checked, with the outcome for each case below

| Case | Entry | Outcome |
|---|---|---|
| Surrounding spaces | " 7 " | "7 is an Odd number" |
| Leading plus sign | +8 | "8 is an Even number" |
| Thousands separator | 1,000 | "1000 is an Even number" |

**AC-03 – Refuse an entry that can't be checked (FR-02)**
- Given an earlier result "7 is an Odd number" is shown and the visitor has typed the entry below
- When the visitor clicks Check
- Then the outcome for each case below

| Case | Entry | Outcome |
|---|---|---|
| Empty (BR-06) | (blank) | "Please enter a number" |
| Letters only (BR-07) | abc | "Please enter a valid number" |
| Digits mixed with letters (BR-07) | 12abc | "Please enter a valid number" |
| Symbols only (BR-07, BR-08) | #$ | "Please enter a valid number" |
| Decimal (BR-04) | 4.5 | "Please enter a whole number" |
| Decimal with zero fraction (BR-04) | 4.0 | "Please enter a whole number" |
| Above upper limit (BR-05) | 1000000000 | "Please enter a number between -999999999 and 999999999" |
| Below lower limit (BR-05) | -1000000000 | "Please enter a number between -999999999 and 999999999" |

In every case the message replaces the earlier result and the entry stays as typed.

**AC-04 – Checker can't be reached (FR-01)**
- Given the visitor has typed 7 and the checker can't be reached
- When the visitor clicks Check
- Then "Unable to check the number right now. Please try again." replaces any earlier result, and the entry stays "7"

**AC-05 – Clear the entry and result (FR-03)**
- Given the visitor has typed 7 and "7 is an Odd number" is shown
- When the visitor clicks Clear
- Then the entry is empty and no result or message is shown

**AC-06 – Clear on an empty screen (FR-03)**
- Given nothing has been typed and no result is shown
- When the visitor clicks Clear
- Then the entry stays empty and no result or message is shown

## Business Rules

| ID | Rule | Used In |
|---|---|---|
| BR-08 | Before checking, every character that isn't a digit, a letter, a leading minus sign or a decimal point is removed. An entry with any letter is refused. An entry left with no digits is refused as not a number. | AC-02, AC-03 |

## Clarifications

| ID | Question | Decision and Reason | Affects | Status |
|---|---|---|---|---|
| Q-01 | Which entry formats are accepted (spaces, plus sign, leading zeros, thousands separators)? | Remove every character that isn't a digit or a letter, then check. This lets visitors type numbers the way they usually write them. | AC-02, BR-08 | Answered |
| Q-02 | Is the minus sign removed during clean-up? | A leading minus sign is kept, so negative numbers still work as BR-02 requires. | AC-01, BR-08 | Answered |
| Q-03 | Is the decimal point removed during clean-up? | No. It is kept, so a decimal is still refused as BR-04 and DEC-02 require. | AC-03, BR-08 | Answered |
| Q-04 | Which message does an entry of only symbols, such as '#$', get? | "Please enter a valid number", as BR-07 says. Only a blank entry gets "Please enter a number". | AC-03 | Answered |
| Q-05 | Is an entry that mixes digits and letters, such as '12abc', checked? | No. Any letter means the entry is refused as not a valid number. | AC-03, BR-08 | Answered |
| Q-06 | When a new check is refused, what happens to the earlier result and to the entry? | The message replaces the earlier result and the entry stays as typed, so the visitor can correct it. | AC-03 | Answered |
| Q-07 | What is the visitor told when the checker can't be reached? | "Unable to check the number right now. Please try again." The entry stays as typed. | AC-04 | Answered |
| Q-08 | Can the visitor press Clear on an empty screen? | Yes. Nothing changes. | AC-06 | Answered |
