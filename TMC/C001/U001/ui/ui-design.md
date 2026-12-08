# Temperature Converter – UI Design Specification

| Field | Details |
|---|---|
| **Project** | `TMC` |
| **Feature** | `Temperature Converter (Celsius to Fahrenheit) (TMC-C001-U001)` |
| **Epic / Ticket** | – |
| **Version** | `v1.0.0` |
| **Status** | `In Review` |
| **UI/UX Designer** | – |
| **Product Owner** | – |
| **Technical Lead** | – |
| **Last Updated** | `2026-12-08` |

---

## 1. Overview

Lets any user type a temperature in Celsius and see it in Fahrenheit. If the entry can't be converted, the user sees why. It is for anyone who wants to understand a temperature in the other unit.

**Requirements and goals:** [requirements.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/TMC/C001/U001/requirements.md)
**In scope:** The Temperature Converter screen: convert (FR-01, FR-02), refusal messages (FR-03), clear (FR-05) and the conversion-unavailable message (FR-06).
**Out of scope:** Fahrenheit to Celsius or other units (OUT-01), and storing temperatures or a history (OUT-02, FR-07).

## 2. Design Reference

| Item | Details |
|---|---|
| **Figma File** | `<Figma file link>` |
| **Screens** | `<screens link>` |
| **Prototype** | [contracts/screens.html](https://github.com/shinypriscilla-j/employee_management_system/blob/main/TMC/C001/U001/contracts/screens.html) |
| **Design System / Version** | – |
| **API Documentation** | [api-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/TMC/C001/U001/api/api-design.md) |

---

## 3. User Flow

**Entry points:** The user opens the Temperature Converter screen. No sign-in is needed.
**Exit points:** The user leaves the screen. Nothing is kept (FR-07).

```mermaid
flowchart TD
    Entry(["Open Temperature Converter"]) --> Converter["Converter with empty entry"]
    Converter -->|"Convert a valid temperature (AC-01)"| Result["Converter with result"]
    Converter -.->|"Convert a refused entry (AC-01)"| Refused["Converter with message"]
    Converter -.->|"Service unavailable (AC-04)"| Unavailable["Converter with try again message"]
    Result -->|"Convert another temperature (AC-01)"| Result
    Result -.->|"Convert a refused entry (AC-02)"| Refused
    Result -.->|"Service unavailable (AC-04)"| Unavailable
    Refused -->|"Convert a valid temperature (AC-01)"| Result
    Unavailable -->|"Convert again (AC-01)"| Result
    Result -->|"Clear (AC-03)"| Converter
    Refused -->|"Clear (AC-03)"| Converter
    Unavailable -->|"Clear (AC-03)"| Converter
    Result --> Exit(["Leave the screen"])
```

---

## 4. Screen Specifications

### Screen 1 – Temperature Converter

| Attribute | Details |
|---|---|
| **Purpose** | Convert a typed Celsius temperature to Fahrenheit (FR-01, FR-02), say why an entry is refused (FR-03), clear the screen (FR-05), and say when the conversion can't be done (FR-06) |
| **Entry Points** | Opening the screen |
| **Primary Action** | Convert |
| **Figma Frame** | `<Figma frame link>` |
| **Linked Requirements** | FR-01, FR-02, FR-03, FR-05, FR-06, AC-01, AC-02, AC-03, AC-04 |

#### Content and Components

| Element | Component | Data Source / Field | Behavior / Notes |
|---|---|---|---|
| Heading | Page title | – | "Temperature Converter" |
| Temperature (°C) | Text field. Plain text rather than a numeric field, so the entry stays exactly as typed and reaches the service unchanged (D-004) | Request `celsius` | Empty when the screen opens |
| Convert | Primary button | – | Sends the entry to `POST /api/temperature-conversions` |
| Clear | Secondary button | – | Always available. Empties the field and removes any result or message (AC-03) |
| Result | Result panel labelled "Fahrenheit" | Response `fahrenheit` | Shows the number only, exactly as returned, e.g. "77.00" (AC-01). It replaces any earlier result or message |
| Message | Inline message under the Temperature field | Error `errorCode`, or no answer | The text for each code is in § 8 (AC-01, AC-04). It replaces any earlier result (AC-02) |

#### User Actions

| Action | Trigger | Result | API Call |
|---|---|---|---|
| Convert a valid temperature | Click Convert with a plain number from -273.15 to 1000 | The Fahrenheit result replaces anything shown before. The entry stays as typed (AC-01) | `POST /api/temperature-conversions` |
| Convert a refused entry | Click Convert with an empty, invalid or out-of-range entry | The message for its code replaces the earlier result. The entry stays as typed (AC-01, AC-02) | `POST /api/temperature-conversions` |
| Service unavailable | Click Convert when there is no network, a `TMC-4000` or `5xx` comes back, or there is no answer within 5 seconds | "Unable to convert the temperature. Please try again." replaces the earlier result. The entry stays as typed (AC-04, D-006) | `POST /api/temperature-conversions` |
| Clear | Click Clear | The field is empty and no result or message is shown (AC-03) | None |

#### Fields and Validation

The screen does no checking of its own, including for an empty field. The service applies every rule, so the screen and the service always agree (D-004).

| Field | Type | Required | Validation Rule | Error Message |
|---|---|---|---|---|
| Temperature (°C) | text | Yes | Same as the API's `celsius` (api-design.md § 3, Conversion rules): empty or only spaces → `TMC-4001`; not a plain number, below -273.15 or above 1000 → `TMC-4002` | `TMC-4001` "Please enter a temperature" · `TMC-4002` "Please enter a valid temperature" |

---

## 5. UI States and Behavior

| State | Trigger | What the User Sees | Applies to Screen(s) |
|---|---|---|---|
| **Loading** | A conversion request is in progress | The Convert button is disabled. The field and Clear stay usable. Any earlier result or message stays until the answer arrives | Screen 1 |
| **Empty** | The screen is opened, or Clear is clicked (AC-03) | An empty field, with no result or message | Screen 1 |
| **Error** | `TMC-4001` or `TMC-4002` comes back (AC-01, AC-02) | The inline message for the code (§ 8). The entry is unchanged and the earlier result is removed | Screen 1 |
| **Error** | `TMC-4000` or `TMC-5000` comes back, there is no network, or there is no answer within 5 seconds (AC-04) | The inline message "Unable to convert the temperature. Please try again." The entry is unchanged and the earlier result is removed | Screen 1 |
| **Success** | `200` comes back (AC-01) | The Fahrenheit result, replacing anything shown before | Screen 1 |
| **Partial Data** | N/A – the response is a single value | – | – |
| **No Permission** | N/A – the screen and the service are open to any user (D-001) | – | – |

### Edge Cases

| Case | Expected Behavior |
|---|---|
| Limits typed exactly: -273.15 or 1000 (BR-07, BR-09) | Converted normally: -459.67 and 1832.00 |
| Entry typed with a leading + (BR-08) | The field keeps "+25"; the result is 77.00 |
| Convert clicked again before the previous answer arrives | Only the answer to the latest request is shown. Earlier answers are ignored |
| Clear clicked while a conversion is in progress | The answer in progress is ignored and the screen stays empty (AC-03) |

---

## 6. Responsive Behavior

| Breakpoint | Width | Layout Changes |
|---|---|---|
| Mobile | < 600px | Single column, full width with side margins. Convert and Clear sit side by side |
| Tablet | 600–1023px | As desktop |
| Desktop | ≥ 1024px | Single column, centred, max width 480px |

---

## 7. Accessibility

N/A – because accessibility is set at project level, not per unit.

## 8. API Dependencies

| Method | Endpoint | Used by Screen | Purpose | UI Handling on Failure |
|---|---|---|---|---|
| `POST` | `/api/temperature-conversions` | Screen 1 | Convert the entry (FR-01, FR-03) | `TMC-4001` → "Please enter a temperature". `TMC-4002` → "Please enter a valid temperature". `TMC-4000`, `TMC-5000`, no network, or no answer within 5 seconds → "Unable to convert the temperature. Please try again." In every case the message shows under the Temperature field, the entry stays as typed, the earlier result is removed, and focus returns to the field |

---

## 9. Assumptions, Decisions and Open Questions

### Assumptions

None.

### Decisions

| ID | Decision | Rationale | Decided By | Date |
|---|---|---|---|---|
| D-001 | The conversion service is public, with no authentication | Any user may convert, and nothing is stored (FR-07) | Architect | 2026-12-08 |
| D-002 | The operation is `POST /api/temperature-conversions` and returns `fahrenheit` as a string with exactly 2 decimal places | A JSON number would drop the trailing zeros that AC-01 requires the screen to show (e.g. 77.00) | Architect | 2026-12-08 |
| D-003 | The service calculates with exact decimals and rounds half up | Floating-point arithmetic can round values such as 37.77 the wrong way; exact decimals give the AC-01 results | Architect | 2026-12-08 |
| D-004 | The screen sends the entry as typed and does no validation itself | The backend must refuse invalid input (FR-04), and one set of rules keeps the screen and the service in agreement | Architect | 2026-12-08 |
| D-005 | An entry of only spaces is treated as empty and gets "Please enter a temperature" | Spaces look empty to the user. Surrounding spaces around a number stay invalid (BR-08) | Architect | 2026-12-08 |
| D-006 | The screen waits up to 5 seconds for an answer. After that, or straight away on no network or a server error, it shows the AC-04 message | The user must not wait indefinitely or see a false result (AC-04) | Architect | 2026-12-08 |
| D-007 | Error codes use the prefix `TMC` | Temperature Converter project code; permanent once stored | Architect | 2026-12-08 |

### Open Questions

| ID | Question | Affects |
|---|---|---|
| OQ-01 | Which tech stack should the screen and the service be built in? The requirements don't name one | Engineering (developer-unit-api, developer-unit-ui) |
