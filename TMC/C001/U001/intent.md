# Intent: Temperature Converter (Celsius to Fahrenheit)

**Labels:** beginner · frontend · backend · no-database
**Components:** Frontend, Backend
**Dependencies:** None

## Problem

Users who think in Celsius have no quick way to see a temperature in Fahrenheit.

## Intent

Give users a simple web tool: they type a temperature in Celsius, click **Convert**, and see it in Fahrenheit. The backend does the conversion, and a **Clear** button resets the form.

## User story

As a user, I want to enter a temperature in Celsius and convert it to Fahrenheit, so that I can easily understand the temperature in a different unit.

## Scope

**In scope**
- A frontend with a Celsius input, a **Convert** button, a **Clear** button and a result area.
- A backend endpoint that takes a Celsius value and returns the Fahrenheit value.
- Input checks on the frontend and on the backend.

**Out of scope**
- A database or saving data of any kind (no conversion history).
- Other directions or units, such as Fahrenheit to Celsius or Kelvin.
- User accounts and sign-in.

## Desired outcomes

1. The user can enter a temperature in Celsius.
2. The user can click **Convert**.
3. The frontend sends the Celsius value to the backend.
4. The backend converts it using `F = (C × 9/5) + 32`.
5. The backend returns the result, and the frontend shows it in Fahrenheit.
6. An empty input shows "Please enter a temperature".
7. An invalid input shows "Please enter a valid temperature".
8. **Clear** empties both the input and the result.
9. Negative and decimal temperatures are accepted.
10. The backend returns clear error messages for invalid inputs.
11. No database is used.

## Surfaces

| Surface | Applies | Notes |
|---|---|---|
| UI | Yes | Input, Convert, Clear, result and error messages |
| API | Yes | Conversion endpoint with input checks and error responses |

## Examples for checking the conversion

| Celsius | Fahrenheit |
|---|---|
| 0 | 32 |
| 100 | 212 |
| -40 | -40 |
| 36.6 | 97.88 |
| (empty) | "Please enter a temperature" |
| `abc` | "Please enter a valid temperature" |

## Open questions

- How many decimal places should the result show?
- What wording and status code should the backend use for each kind of invalid input?
- Is there a lower limit, such as absolute zero (-273.15 °C)?
