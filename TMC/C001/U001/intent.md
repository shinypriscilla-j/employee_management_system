# Intent – Temperature Converter (Celsius to Fahrenheit)

| Field | Details |
| --- | --- |
| **Unit** | `TMC-C001-U001 – Temperature Converter (Celsius to Fahrenheit)` |
| **Capability** | `TMC-C001 – Celsius to Fahrenheit Conversion` |
| **Lane** | `new-feature` |
| **Type** | `API + UI` |
| **Labels** | beginner · frontend · backend · no-database |
| **Components** | Frontend, Backend |

## User Story

**As a** user, **I want** to enter a temperature in Celsius and convert it to Fahrenheit, **so that** I can easily understand the temperature in a different unit.

## Scope

| ID | In Scope |
| --- | --- |
| IN-01 | A page with a Celsius input field, a **Convert** button, a **Clear** button and a result area. |
| IN-02 | On **Convert**, the frontend sends the Celsius value to the backend for conversion. |
| IN-03 | A backend service that converts Celsius to Fahrenheit with `F = (C × 9/5) + 32` and returns the result. |
| IN-04 | The page shows the returned value in Fahrenheit. |
| IN-05 | The page shows "Please enter a temperature" when the input is empty. |
| IN-06 | The page shows "Please enter a valid temperature" when the input is not a valid number. |
| IN-07 | The backend returns an appropriate error message for invalid input. |
| IN-08 | **Clear** empties both the input and the result. |
| IN-09 | Negative and decimal temperatures are accepted. |

| ID | Out of Scope |
| --- | --- |
| OUT-01 | Any database or stored data, including conversion history. |
| OUT-02 | Other conversions, such as Fahrenheit to Celsius or Kelvin. |
| OUT-03 | User accounts and sign-in. |

## Business Rules

| ID | Rule | Example |
| --- | --- | --- |
| BR-01 | Fahrenheit is calculated as `F = (C × 9/5) + 32`. | 0 °C → 32 °F; 100 °C → 212 °F; 36.6 °C → 97.88 °F. |
| BR-02 | The conversion is done by the backend, not the frontend. | The user enters 25 and clicks Convert. The frontend sends 25 to the backend and shows the 77 °F it returns. |
| BR-03 | Negative and decimal values are valid input. | -40 °C → -40 °F; -12.5 °C → 9.5 °F. |
| BR-04 | An empty input shows "Please enter a temperature". | The user clicks Convert with nothing typed and sees that message. |
| BR-05 | A non-numeric input shows "Please enter a valid temperature". | The user types `abc` and clicks Convert and sees that message. |
| BR-06 | The backend rejects invalid input with an appropriate error message. | A request to the backend with `abc` as the value gets an error response, not a result. |
| BR-07 | **Clear** resets the input and the result. | After converting 100, the user clicks Clear; the input and the 212 °F result are both emptied. |
| BR-08 | No data is stored. | Refreshing the page shows no earlier conversions. |

## Dependencies

| Depends On | Why It Is Needed |
| --- | --- |
| None | The feature stands alone and needs no other system or database. |

## Decisions

| ID | Question | Decision | By | Date |
| --- | --- | --- | --- | --- |
| DEC-01 | What is the lane? | new-feature: there is no converter today. | @shinypriscilla-j | 2026-12-08 |
| DEC-02 | Which surfaces apply? | Both UI (frontend) and API (backend). | @shinypriscilla-j | 2026-12-08 |
| DEC-03 | Is a database needed? | No. | @shinypriscilla-j | 2026-12-08 |
| DEC-04 | How many decimal places should the result show? | Open – to settle in requirements. | | |
| DEC-05 | What wording and status code should the backend use for each kind of invalid input? | Open – to settle in requirements. | | |
| DEC-06 | Is there a lower limit, such as absolute zero (-273.15 °C)? | Open – to settle in requirements. | | |
