# Intent – Celsius to Fahrenheit Converter

| Field | Details |
| --- | --- |
| **Unit** | `AXW-C001-U009 – celsius-to-fahrenheit-converter` |
| **Capability** | `AXW-C001` |
| **Lane** | `new-feature` |
| **Type** | `API + UI` |

## User Story

**As a** user, **I want** to enter a temperature in Celsius and convert it to Fahrenheit, **so that** I can easily understand the temperature in a different unit.

## Scope

| ID | In Scope |
| --- | --- |
| IN-01 | Enter a Celsius temperature, select Convert, and see the result in Fahrenheit |
| IN-02 | See a message when the temperature is missing or not valid |
| IN-03 | Clear the entered temperature and the result |
| IN-04 | A backend service does the conversion and returns an error message for invalid input |

| ID | Out of Scope |
| --- | --- |
| OUT-01 | Fahrenheit to Celsius, or any other unit |
| OUT-02 | Storing temperatures or conversion history (no database) |

## Business Rules

| ID | Rule | Example |
| --- | --- | --- |
| BR-01 | Fahrenheit = (Celsius × 9/5) + 32 | 25 → 77.00; -40 → -40.00 |
| BR-02 | The result is rounded to 2 decimal places | 37.77 → 99.99 |
| BR-03 | Negative and decimal temperatures are accepted | -10.5 → 13.10 |
| BR-04 | Only plain numbers are valid. Anything else shows "Please enter a valid temperature" | "+25", " 25 ", "1,000", "1e3", "abc" → invalid |
| BR-05 | Temperatures below absolute zero (-273.15 °C) are invalid | -300 → "Please enter a valid temperature"; -273.15 → -459.67 |
| BR-06 | An empty input shows "Please enter a temperature" | "" → "Please enter a temperature" |

## Dependencies

None.

## Decisions

| ID | Question | Decision | By | Date |
| --- | --- | --- | --- | --- |
| DEC-01 | Are temperatures below absolute zero accepted? | No. Anything below -273.15 °C is invalid | Business Analyst | 2026-11-30 |
| DEC-02 | How is the Fahrenheit result rounded? | To 2 decimal places | Business Analyst | 2026-11-30 |
| DEC-03 | Which input forms are valid? | Plain numbers only. A leading +, surrounding spaces, thousands separators and scientific notation are invalid | Business Analyst | 2026-11-30 |
