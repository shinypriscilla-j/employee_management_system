# Intent – Temperature Converter (Celsius to Fahrenheit)

| Field | Details |
| --- | --- |
| **Unit** | `TMC-C001-U001 – Temperature Converter (Celsius to Fahrenheit)` |
| **Capability** | `TMC-C001 – Celsius to Fahrenheit Conversion` |
| **Lane** | `new-feature` |
| **Type** | `API + UI` |
| **Labels** | `beginner`, `frontend`, `backend`, `no-database` |

## User Story

**As a** user, **I want** to enter a temperature in Celsius and convert it to Fahrenheit, **so that** I can easily understand the temperature in a different unit.

## Scope

| ID | In Scope |
| --- | --- |
| IN-01 | Enter a temperature in Celsius |
| IN-02 | Select Convert; the frontend sends the Celsius value to the backend |
| IN-03 | The backend converts the value and returns the Fahrenheit result, which the frontend displays |
| IN-04 | See "Please enter a temperature" when the input is empty |
| IN-05 | See "Please enter a valid temperature" when the input is not valid |
| IN-06 | The backend returns an appropriate error message for invalid input |
| IN-07 | Select Clear to empty the input and the result |

| ID | Out of Scope |
| --- | --- |
| OUT-01 | Fahrenheit to Celsius, or any other unit |
| OUT-02 | Storing temperatures or conversion history (no database integration) |

## Business Rules

| ID | Rule | Example |
| --- | --- | --- |
| BR-01 | Fahrenheit = (Celsius × 9/5) + 32, calculated by the backend | 25 → 77; 0 → 32; -40 → -40 |
| BR-02 | Negative and decimal temperatures are accepted | -10.5 → 13.1 |
| BR-03 | An empty input shows "Please enter a temperature" | "" → "Please enter a temperature" |
| BR-04 | An input that is not a valid temperature shows "Please enter a valid temperature" | "abc" → "Please enter a valid temperature" |
| BR-05 | The backend rejects invalid input with an error message rather than a result | non-numeric value → error message |

## Dependencies

None.

## Open Questions

| ID | Question | Suggested answer |
| --- | --- | --- |
| OQ-01 | How should the Fahrenheit result be rounded? | 2 decimal places |
| OQ-02 | Are temperatures below absolute zero (-273.15 °C) valid? | No, show "Please enter a valid temperature" |
| OQ-03 | Which input forms count as valid (leading +, surrounding spaces, thousands separators, scientific notation)? | Plain numbers only (optional leading minus and decimal point) |

## Decisions

| ID | Question | Decision | By | Date |
| --- | --- | --- | --- | --- |
