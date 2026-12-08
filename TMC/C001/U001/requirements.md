# Temperature Converter (Celsius to Fahrenheit) – Requirements

| Field | Details |
|---|---|
| Unit ID | TMC-C001-U001 |
| Capability | TMC-C001 – Celsius to Fahrenheit Conversion |
| Source Intent | TMC-C001-U001/intent.md (SoR artifact) |
| Status | success |

## 1. Story

**As a** user, **I want** to enter a temperature in Celsius and convert it to Fahrenheit, **so that** I can easily understand the temperature in a different unit.

## 2. Scope

**In:** Enter a Celsius temperature and select Convert. The screen sends it to a backend conversion service, which converts it and returns the Fahrenheit result for display. Refuse an empty, invalid or out-of-range temperature with a message, both on the screen and from the conversion service. Clear the input and the result. Tell the user when the conversion can't be done.

**Out:** Fahrenheit to Celsius or any other unit. Storing temperatures or conversion history (no database).

## 3. Functional Requirements

| ID | Requirement |
|---|---|
| FR-01 | The system shall send the entered Celsius temperature to the conversion service when the user selects Convert, and show the Fahrenheit result it returns, calculated as (C × 9/5) + 32 and rounded to 2 decimal places. |
| FR-02 | The system shall accept negative and decimal temperatures. |
| FR-03 | The system shall refuse an empty temperature with "Please enter a temperature" and an invalid temperature with "Please enter a valid temperature", and show no result. |
| FR-04 | The conversion service shall refuse empty or invalid input with the same messages as the screen, and return no result. |
| FR-05 | The system shall clear the entered temperature, the result and any message when the user selects Clear. |
| FR-06 | The system shall tell the user when the conversion can't be completed. |
| FR-07 | The system shall not store temperatures or results. |

## 4. Acceptance Criteria

**Setup**
- The user is on the converter screen.

**AC-01 – Convert a temperature (FR-01, FR-02, FR-03)**
- Given no result is shown
- When the user enters the temperature below and selects Convert
- Then the outcome for each case below

| Case | Temperature entered | Outcome |
|---|---|---|
| Positive whole number | 25 | 77.00 |
| Zero | 0 | 32.00 |
| Where the scales meet | -40 | -40.00 |
| Negative decimal | -10.5 | 13.10 |
| Rounded | 37.77 | 99.99 |
| More than 2 decimal places | 25.123456 | 77.22 |
| Leading plus | +25 | 77.00 |
| Single zero before the point | 0.5 | 32.90 |
| No digit before the point | .5 | 32.90 |
| Nothing after the point | 5. | 41.00 |
| Upper limit | 1000 | 1832.00 |
| Absolute zero (lower limit) | -273.15 | -459.67 |
| Empty | (nothing) | "Please enter a temperature" |
| Below absolute zero | -273.16 | "Please enter a valid temperature" |
| Above upper limit | 1000.01 | "Please enter a valid temperature" |
| Leading zero | 025 | "Please enter a valid temperature" |
| Scientific notation | 1e3 | "Please enter a valid temperature" |
| Thousands separator | 1,000 | "Please enter a valid temperature" |
| Surrounding spaces | " 25 " | "Please enter a valid temperature" |
| Not a number | abc | "Please enter a valid temperature" |

A result is shown as the number only, always with 2 decimal places. When a message is shown, no result is shown and the entered temperature is left unchanged.

**AC-02 – A failed attempt removes the earlier result (FR-03)**
- Given 25 was converted and 77.00 is shown
- When the user changes the temperature to abc and selects Convert
- Then "Please enter a valid temperature" is shown and 77.00 is no longer shown

**AC-03 – Clear (FR-05)**
- Given 25 is entered and 77.00 is shown
- When the user selects Clear
- Then the temperature field is empty and no result or message is shown

**AC-04 – Conversion unavailable (FR-06)**
- Given the conversion service is unavailable
- When the user enters 25 and selects Convert
- Then "Unable to convert the temperature. Please try again." is shown, no result is shown, and 25 stays in the temperature field

**AC-05 – The conversion service refuses invalid input (FR-04)**
- Given a temperature reaches the conversion service
- When the conversion is requested
- Then the outcome for each case below

| Case | Temperature | Outcome |
|---|---|---|
| Empty | (nothing) | "Please enter a temperature", no result |
| Not a number | abc | "Please enter a valid temperature", no result |
| Scientific notation | 1e3 | "Please enter a valid temperature", no result |
| Below absolute zero | -273.16 | "Please enter a valid temperature", no result |
| Above upper limit | 1000.01 | "Please enter a valid temperature", no result |
| Leading zero | 025 | "Please enter a valid temperature", no result |
| Valid | 25 | 77.00 |
| Valid with leading plus | +25 | 77.00 |

## Business Rules

| ID | Rule | Used In |
|---|---|---|
| BR-01 | Fahrenheit = (Celsius × 9/5) + 32, calculated by the conversion service | AC-01, AC-05 |
| BR-02 | Negative and decimal temperatures are accepted | AC-01 |
| BR-03 | An empty input shows "Please enter a temperature" | AC-01, AC-05 |
| BR-04 | An invalid input shows "Please enter a valid temperature" | AC-01, AC-02, AC-05 |
| BR-05 | The conversion service returns an error message, not a result, for invalid input | AC-05 |
| BR-06 | The result is rounded to 2 decimal places | AC-01 |
| BR-07 | Temperatures below absolute zero (-273.15 °C) are invalid | AC-01, AC-05 |
| BR-08 | Valid input is a plain number with an optional leading + or -. A missing digit before the point (.5) and nothing after the point (5.) are still valid. A leading zero before other digits (025) is invalid; a single 0 before the point (0, 0.5) is valid. Scientific notation, thousands separators and surrounding spaces are invalid | AC-01, AC-05 |
| BR-09 | Temperatures above 1,000 °C are invalid | AC-01, AC-05 |

## Clarifications

| ID | Question | Decision and Reason | Affects | Status |
|---|---|---|---|---|
| Q-01 | How is the result rounded? | 2 decimal places (intent DEC-01) | FR-01, AC-01 | Answered |
| Q-02 | Are temperatures below absolute zero valid? | No (intent DEC-02) | BR-07, AC-01, AC-05 | Answered |
| Q-03 | Which input forms are valid? | Plain numbers with optional + or -; "1e3" invalid (intent DEC-03). Commas and surrounding spaces invalid (intent DEC-04, assumed) | BR-08, AC-01 | Answered |
| Q-04 | How is the result shown, and what happens to an earlier result when the next attempt fails? | Number only with 2 decimal places; a failed attempt removes the earlier result so a stale value never sits beside an error. Assumed by the BA. | FR-01, AC-01, AC-02 | Assumed |
| Q-05 | Is there an upper limit on the temperature? | 1,000 °C. Anything above it is invalid; 1000 itself is valid. Answered by Shiny Priscilla J, 2026-12-08 | BR-09, FR-03, AC-01, AC-05 | Answered |
| Q-06 | Are 025 (leading zero), .5 (no digit before the point) and 5. (nothing after the point) valid? | .5 and 5. are valid; 025 is invalid. Answered by Shiny Priscilla J, 2026-12-08 | BR-08, AC-01, AC-05 | Answered |
| Q-07 | What message is shown when the conversion service can't be reached? | "Unable to convert the temperature. Please try again." Answered by Shiny Priscilla J, 2026-12-08 | FR-06, AC-04 | Answered |
