# Celsius to Fahrenheit Converter – Requirements

| Field | Details |
|---|---|
| Unit ID | AXW-C001-U015 |
| Capability | AXW-C001 |
| Source Intent | AXW-C001-U015/intent.md (SoR artifact) |
| Status | success |

## 1. Story

**As a** user, **I want** to enter a temperature in Celsius and convert it to Fahrenheit, **so that** I can easily understand the temperature in a different unit.

## 2. Scope

**In:** converting one Celsius temperature to Fahrenheit through the conversion service and showing the result. Refusing an empty, invalid or below-absolute-zero temperature, on screen and from the conversion service, with a message. Telling the user when the conversion can't be done right now. Clearing the entered temperature and the result.

**Out:** storing temperatures or a conversion history (no database). Converting Fahrenheit to Celsius, or to or from any other unit. Sign-in or user accounts.

## 3. Functional Requirements

| ID | Requirement | From |
|---|---|---|
| FR-01 | The system shall convert an entered Celsius temperature to Fahrenheit and show the result. | IN-01, BR-01, BR-02, BR-03, BR-06, DEC-01, DEC-03, Q-01, Q-02 |
| FR-02 | The system shall refuse an empty or invalid temperature, on screen and from the conversion service, and tell the user what to correct. | IN-02, BR-04, BR-05, BR-06, DEC-02, DEC-03, Q-04, Q-05, Q-07 |
| FR-03 | The system shall tell the user when the conversion cannot be done right now. | IN-01, Q-03 |
| FR-04 | The system shall clear the entered temperature, the result and any message shown. | IN-03, Q-06 |

## 4. Acceptance Criteria

**Setup**
- Anyone can use the converter without signing in.
- A Fahrenheit result is always shown with 2 decimal places, rounded half up, followed by "°F".

**AC-01 – Convert a valid temperature (FR-01)**
- Given the user has entered the Celsius temperature below
- When the user selects Convert
- Then the outcome for each case below

| Case | Entered | Outcome |
|---|---|---|
| Positive whole number | 100 | 212.00 °F |
| Zero | 0 | 32.00 °F |
| Negative | -40 | -40.00 °F |
| Decimal, rounded to 2 places | 37.77 | 99.99 °F |
| Exact half, rounded up | 0.025 | 32.05 °F |
| Absolute zero (lowest valid) | -273.15 | -459.67 °F |
| Very large (no upper limit) | 1000000 | 1800032.00 °F |
| Spaces before and after | " 25 " | 77.00 °F |
| Leading plus | +25 | 77.00 °F |
| No digit before the point | .5 | 32.90 °F |
| Point with nothing after | 25. | 77.00 °F |
| Leading zeros | 007 | 44.60 °F |

A result already on screen is replaced by the new one.

**AC-02 – Refuse an empty or invalid temperature on screen (FR-02)**
- Given 25 has been converted and 77.00 °F is showing
- When the user enters the value below and selects Convert
- Then the outcome for each case below

| Case | Entered | Outcome |
|---|---|---|
| Empty | "" | "Please enter a temperature" |
| Spaces only | "   " | "Please enter a temperature" |
| Text | 25abc | "Please enter a valid temperature" |
| Comma as decimal mark | 36,6 | "Please enter a valid temperature" |
| Scientific notation | 1e3 | "Please enter a valid temperature" |
| Just below absolute zero | -273.16 | "Please enter a valid temperature" |

In every row the entered value stays as typed, 77.00 °F stays on screen, and no new result is shown.

**AC-03 – The conversion service refuses an empty or invalid temperature (FR-02)**
- Given the conversion service is asked to convert the value below directly, without the screen
- When the request is made
- Then the outcome for each case below

| Case | Sent | Outcome |
|---|---|---|
| Empty | "" | Refused: "Please enter a temperature" |
| Text | 25abc | Refused: "Please enter a valid temperature" |
| Below absolute zero | -300 | Refused: "Please enter a valid temperature" |
| Valid | 100 | 212.00 °F |

**AC-04 – Conversion service unavailable (FR-03)**
- Given 25 has been converted and 77.00 °F is showing, the user has entered 30, and the conversion service cannot be reached
- When the user selects Convert
- Then "Unable to convert right now. Please try again." is shown, 30 stays as typed, and 77.00 °F stays on screen

**AC-05 – Clear (FR-04)**
- Given the screen is in the state below
- When the user selects Clear
- Then the outcome for each case below

| Case | Before | Outcome |
|---|---|---|
| After a conversion | 25 entered, 77.00 °F showing | Entry empty, no result shown |
| After a refusal | 25abc entered, "Please enter a valid temperature" showing | Entry empty, no message shown |

## Business Rules

| ID | Rule | Used In |
|---|---|---|
| BR-01 | Fahrenheit is calculated as F = (C × 9/5) + 32 | AC-01, AC-03 |
| BR-02 | The Fahrenheit result is rounded to 2 decimal places | AC-01, AC-03 |
| BR-04 | A temperature below absolute zero (−273.15 °C) is invalid; there is no upper limit | AC-01, AC-02, AC-03 |
| BR-05 | An empty temperature is rejected | AC-02, AC-03 |
| BR-06 | Only a plain number is valid; spaces before or after it are ignored. Text, a comma as the decimal mark and scientific notation are invalid | AC-01, AC-02, AC-03 |

## Clarifications

| ID | Question | Decision and Reason | Affects | Status |
|---|---|---|---|---|
| Q-01 | Are `+25`, `.5`, `25.` and `007` valid? | All valid; they are plain numbers | FR-01, AC-01 | Answered |
| Q-02 | How is the result shown? | Always 2 decimal places, rounded half up (100 → 212.00 °F) | FR-01, AC-01 | Answered |
| Q-03 | What is the user told when the conversion service can't be reached? | "Unable to convert right now. Please try again."; the entered temperature stays | FR-03, AC-04 | Answered |
| Q-04 | When a conversion fails, does the previous result stay? | The previous result stays on screen | FR-02, AC-02, AC-04 | Answered |
| Q-05 | Does the conversion service return the same wording as the screen? | Yes, the same wording | FR-02, AC-03 | Answered |
| Q-06 | Does Clear also remove a message that is showing? | Yes; Clear empties the entry and removes any result or message | FR-04, AC-05 | Answered |
| Q-07 | Is spaces-only input treated as empty? | Yes; spaces are ignored, so it gets "Please enter a temperature" | FR-02, AC-02 | Answered |
