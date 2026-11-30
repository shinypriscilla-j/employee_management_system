# Celsius to Fahrenheit Converter – Requirements

| Field | Details |
|---|---|
| Unit ID | AXW-C001-U009 |
| Capability | AXW-C001 |
| Source Intent | AXW-C001-U009/intent.md (SoR artifact) |
| Status | success |

## 1. Story

**As a** user, **I want** to enter a temperature in Celsius and convert it to Fahrenheit, **so that** I can easily understand the temperature in a different unit.

## 2. Scope

**In:** Convert a Celsius temperature to Fahrenheit and show the result. Refuse an empty, invalid or out-of-range temperature with a message, both on the screen and from the conversion service. Clear the input and the result. Tell the user when the conversion can't be done.

**Out:** Fahrenheit to Celsius or any other unit. Storing temperatures or conversion history.

## 3. Functional Requirements

| ID | Requirement |
|---|---|
| FR-01 | The system shall convert an entered Celsius temperature to Fahrenheit, rounded to 2 decimal places, and show the result when the user selects Convert. |
| FR-02 | The system shall refuse an empty, invalid or out-of-range temperature with a message that names the problem, and show no result. |
| FR-03 | The system shall clear the entered temperature and the result when the user selects Clear. |
| FR-04 | The system shall tell the user when the conversion can't be completed. |

## 4. Acceptance Criteria

**Setup**
- The user is on the converter screen.

**AC-01 – Convert a temperature (FR-01, FR-02)**
- Given no result is shown
- When the user enters the temperature below and selects Convert
- Then the outcome for each case below

| Case | Temperature entered | Outcome |
|---|---|---|
| Positive whole number | 25 | 77.00 |
| Zero | 0 | 32.00 |
| Negative zero | -0 | 32.00 |
| Where the scales meet | -40 | -40.00 |
| Negative decimal | -10.5 | 13.10 |
| Rounded up | 37.77 | 99.99 |
| More than 2 decimal places | 25.123456 | 77.22 |
| Single zero before the point | 0.5 | 32.90 |
| No digit before the point | .5 | 32.90 |
| Nothing after the point | 5. | 41.00 |
| Absolute zero (lower limit) | -273.15 | -459.67 |
| Upper limit | 1000000 | 1800032.00 |
| Empty | (nothing) | "Please enter a temperature" |
| Leading zero | 025 | "Please enter a valid temperature" |
| Below absolute zero | -273.16 | "Please enter a valid temperature" |
| Above upper limit | 1000000.01 | "Please enter a valid temperature" |
| Leading plus | +25 | "Please enter a valid temperature" |
| Surrounding spaces | " 25 " | "Please enter a valid temperature" |
| Thousands separator | 1,000 | "Please enter a valid temperature" |
| Scientific notation | 1e3 | "Please enter a valid temperature" |
| Not a number | abc | "Please enter a valid temperature" |

A result is shown as the number only, always with 2 decimal places. When a message is shown, no result is shown and the entered temperature is left unchanged.

**AC-02 – A failed attempt removes the earlier result (FR-02)**
- Given 25 was converted and 77.00 is shown
- When the user changes the temperature to abc and selects Convert
- Then "Please enter a valid temperature" is shown and 77.00 is no longer shown

**AC-03 – Clear (FR-03)**
- Given 25 is entered and 77.00 is shown
- When the user selects Clear
- Then the temperature field is empty and no result or message is shown

**AC-04 – Conversion unavailable (FR-04)**
- Given the conversion service is unavailable
- When the user enters 25 and selects Convert
- Then "Unable to convert the temperature. Please try again." is shown, no result is shown, and 25 stays in the temperature field

**AC-05 – The conversion service refuses invalid input (FR-02)**
- Given a temperature reaches the conversion service
- When the conversion is requested
- Then the outcome for each case below

| Case | Temperature | Outcome |
|---|---|---|
| Empty | (nothing) | "Please enter a temperature", no result |
| Not a number | abc | "Please enter a valid temperature", no result |
| Below absolute zero | -273.16 | "Please enter a valid temperature", no result |
| Above upper limit | 1000000.01 | "Please enter a valid temperature", no result |
| Valid | 25 | 77.00 |

## Business Rules

| ID | Rule | Used In |
|---|---|---|
| BR-04 | Only plain numbers are valid. A missing digit before the point and nothing after the point are still plain numbers. A leading zero before other digits (e.g. 025) is invalid; a single 0 before the point (0, 0.5, -0) is valid. | AC-01, AC-05 |
| BR-05 | Temperatures below absolute zero (-273.15 °C) are invalid | AC-01, AC-05 |
| BR-06 | An empty input shows "Please enter a temperature" | AC-01, AC-05 |
| BR-07 | Temperatures above 1,000,000 °C are invalid | AC-01, AC-05 |

## Clarifications

| ID | Question | Decision and Reason | Affects | Status |
|---|---|---|---|---|
| Q-01 | What is the largest temperature that can be converted? | 1,000,000 °C. Anything above it is invalid. The BA asked for a fixed limit so that out-of-range input has a defined outcome. | FR-02, AC-01, AC-05 | Answered |
| Q-02 | Are 025, .5, 5., -0 and 25.123456 valid? | .5, 5., -0 and 25.123456 are valid. -0 gives 32.00, and input with more than 2 decimal places is rounded under BR-02. (025 was first answered valid; changed by Q-06.) | AC-01 | Answered |
| Q-03 | How is the result shown? | As the number only, with 2 decimal places (e.g. 77.00) | FR-01, AC-01 | Answered |
| Q-04 | What happens to an earlier result when the next attempt fails? | It is removed and only the message is shown, so a stale result is never shown beside an error | FR-02, AC-02 | Answered |
| Q-05 | What is the user told when the conversion can't be done, and does the conversion service use the same messages as the screen? | "Unable to convert the temperature. Please try again." The service uses the same two messages as the screen, so the user always sees the same wording. | FR-04, AC-04, AC-05 | Answered |
| Q-06 | Is a temperature with a leading zero (025) valid? | No. A leading zero before other digits is invalid and shows "Please enter a valid temperature". A single 0 before the point (0, 0.5, -0) stays valid. Raised during design; replaces the 025 part of Q-02. | BR-04, AC-01 | Answered |
