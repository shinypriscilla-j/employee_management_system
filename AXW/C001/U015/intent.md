# Intent – Celsius to Fahrenheit Converter

| Field | Details |
| --- | --- |
| **Unit** | `AXW-C001-U015 – celsius-to-fahrenheit-converter` |
| **Capability** | `AXW-C001` |
| **Lane** | `new-feature` |
| **Type** | `API + UI` |

## User Story

**As a** user, **I want** to enter a temperature in Celsius and convert it to Fahrenheit, **so that** I can easily understand the temperature in a different unit.

## Scope

| ID | In Scope |
| --- | --- |
| IN-01 | Enter a Celsius temperature and convert it, with the backend doing the conversion and the Fahrenheit result shown on screen |
| IN-02 | Reject an empty or invalid temperature with a message telling the user what to correct, from both the screen and the backend |
| IN-03 | Clear the entered temperature and the result |

| ID | Out of Scope |
| --- | --- |
| OUT-01 | Storing temperatures or conversion history (no database) |
| OUT-02 | Converting Fahrenheit to Celsius or to or from any other unit |
| OUT-03 | Sign-in or user accounts |

## Business Rules

| ID | Rule | Example |
| --- | --- | --- |
| BR-01 | Fahrenheit is calculated as F = (C × 9/5) + 32 | 100 °C → 212 °F |
| BR-02 | The Fahrenheit result is rounded to 2 decimal places | 37.77 °C → 99.99 °F |
| BR-03 | Negative and decimal Celsius temperatures are accepted | −40 °C → −40 °F; 36.6 °C → 97.88 °F |
| BR-04 | A temperature below absolute zero (−273.15 °C) is invalid; there is no upper limit | −300 °C → "Please enter a valid temperature" |
| BR-05 | An empty temperature is rejected | "" → "Please enter a temperature" |
| BR-06 | Only a plain number is valid; spaces before or after it are ignored. Text, a comma as the decimal mark and scientific notation are invalid | " 25 " → 77 °F; "25abc", "36,6", "1e3" → "Please enter a valid temperature" |

## Dependencies

None.

## Decisions

| ID | Question | Decision | By | Date |
| --- | --- | --- | --- | --- |
| DEC-01 | How is the Fahrenheit result rounded? | Rounded to 2 decimal places | @shinypriscilla-j | 2026-12-09 |
| DEC-02 | Are there lower or upper limits on the Celsius temperature? | Below absolute zero (−273.15 °C) is invalid; no upper limit | @shinypriscilla-j | 2026-12-09 |
| DEC-03 | What counts as an invalid temperature? | Anything that is not a plain number (text, a comma as the decimal mark, scientific notation); spaces before or after the number are ignored | @shinypriscilla-j | 2026-12-09 |
| DEC-04 | Who can use the converter? | Anyone, with no sign-in | @shinypriscilla-j | 2026-12-09 |
