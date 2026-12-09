# Temperature Converter – UI Design Specification

| Field | Details |
|---|---|
| **Project** | AXW |
| **Feature** | Celsius to Fahrenheit Converter (AXW-C001-U015) |
| **Epic / Ticket** | – |
| **Version** | v1.0.1 |
| **Status** | In Review |
| **UI/UX Designer** | – |
| **Product Owner** | – |
| **Technical Lead** | @shinypriscilla-j |
| **Last Updated** | 2026-12-09 |

---

## 1. Overview

One screen where anyone, without signing in, enters a Celsius temperature, converts it to Fahrenheit, and clears it.

**Requirements and goals:** [requirements.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U015/requirements.md)
**In scope:** the Temperature Converter screen – convert, refuse empty or invalid input, unavailable service, clear.
**Out of scope:** conversion history (OUT-01), Fahrenheit to Celsius or other units (OUT-02), sign-in (OUT-03).

No existing codebase configured.

## 2. Design Reference

| Item | Details |
|---|---|
| **Screens** | [contracts/screens.html](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U015/contracts/screens.html) |
| **Design System / Version** | – |
| **API Documentation** | [api/api-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U015/api/api-design.md) |

---

## 3. User Flow

**Entry points:** the user opens the converter page.
**Exit points:** the user leaves the page; nothing is kept.

```mermaid
flowchart TD
    Entry(["User opens the converter"]) --> Empty["Converter, empty"]
    Empty -->|"Convert valid value (AC-01)"| WithResult["Converter showing result"]
    Empty -.->|"Convert empty or invalid (AC-02)"| WithMessage["Converter showing message"]
    WithResult -->|"Convert another valid value (AC-01)"| WithResult
    WithResult -.->|"Convert empty or invalid (AC-02)"| WithMessage
    WithResult -.->|"Convert, service unreachable (AC-04)"| WithUnavailable["Converter showing unavailable message"]
    WithMessage -->|"Convert valid value (AC-01)"| WithResult
    WithUnavailable -->|"Convert again (AC-01)"| WithResult
    WithResult -->|"Clear (AC-05)"| Empty
    WithMessage -->|"Clear (AC-05)"| Empty
    WithUnavailable -->|"Clear (AC-05)"| Empty
    WithResult --> Exit(["User leaves the page"])
```

---

## 4. Screen Specifications

### Screen 1 – Temperature Converter

| Attribute | Details |
|---|---|
| **Purpose** | New. Enter a Celsius temperature, convert it to Fahrenheit, or clear it (FR-01–FR-04) |
| **Entry Points** | Opening the converter page |
| **Primary Action** | Convert |
| **Mock-up** | [contracts/screens.html](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U015/contracts/screens.html) — Temperature Converter, frames 1–6 (Empty, Loading, Success, Error – empty, Error – invalid, Service unavailable) |
| **Linked Requirements** | FR-01, FR-02, FR-03, FR-04; AC-01, AC-02, AC-04, AC-05 |

#### Content and Components

| Element | Component | Data Source / Field | Behavior / Notes |
|---|---|---|---|
| Celsius temperature | Text input, labelled "Temperature in Celsius" | Sent as `celsiusTemperature` | A plain text field, not a number field, so `+25`, `25.`, `007` and invalid text reach the check as typed (BR-06, Q-01). Kept as typed after any failure (AC-02, AC-04) |
| Convert | Primary button | – | Starts the conversion (AC-01) |
| Clear | Secondary button | – | Empties the field and removes any result or message (AC-05) |
| Result | Text | `fahrenheitTemperature` + " °F" | e.g. "99.99 °F". Replaced by each new result (AC-01); stays on screen after a failed conversion (AC-02, AC-04, Q-04) |
| Message | Inline message under the field | Error code → message (§ 8) | One message at a time; removed by a successful conversion or Clear |

#### User Actions

| Action | Trigger | Result | API Call |
|---|---|---|---|
| Convert valid temperature | Select Convert with a valid value | Result shows the Fahrenheit value; any message is removed (AC-01) | `POST /conversions/celsius-to-fahrenheit` |
| Convert empty or invalid temperature | Select Convert with an empty or invalid value | Message shown; value kept; earlier result stays; no call is made (AC-02) | None |
| Convert while the service is unreachable | Select Convert with a valid value; no answer, 5xx, or 10 s timeout | "Unable to convert right now. Please try again." shown; value and earlier result kept (AC-04) | `POST /conversions/celsius-to-fahrenheit` |
| Clear | Select Clear | Field empty, no result, no message (AC-05) | None |

#### Fields and Validation

| Field | Type | Required | Validation Rule | Error Message |
|---|---|---|---|---|
| Temperature in Celsius | text | Yes | Same rule as `celsiusTemperature` in api-design.md: spaces ignored; empty or spaces only refused (BR-05, Q-07); otherwise a plain number (optional sign, digits, optional point and digits), not below -273.15 (BR-04, BR-06) | Empty: "Please enter a temperature" · Invalid: "Please enter a valid temperature" |

---

## 5. UI States and Behavior

| State | Trigger | What the User Sees | Applies to Screen(s) |
|---|---|---|---|
| **Loading** | Conversion request in progress | Convert and Clear disabled; field and earlier result stay visible | Temperature Converter |
| **Empty** | Page opened, or Clear selected | Empty field, no result, no message | Temperature Converter |
| **Error** | Refused on screen, or `TMP-4001` / `TMP-4002` / `TMP-5000` / no answer | The message for that case (§ 8); value and earlier result kept | Temperature Converter |
| **Success** | Conversion returned | Result "<value> °F"; any message removed | Temperature Converter |
| **Partial Data** | N/A – one value returned or none | – | – |
| **No Permission** | N/A – open to anyone (DEC-04) | – | – |
| **Offline / Timeout** | No network, or no answer within 10 s | "Unable to convert right now. Please try again." (AC-04) | Temperature Converter |

### Edge Cases

| Case | Expected Behavior |
|---|---|
| Absolute zero exactly (-273.15) | Converted: "-459.67 °F" (BR-04) |
| Just below absolute zero (-273.16) | "Please enter a valid temperature" (BR-04) |
| Very large value (1000000) | Converted in full: "1800032.00 °F"; the result wraps rather than being cut off (BR-04, no upper limit) |
| Result rounds to zero | Shown as "0.00 °F", never "-0.00 °F" |
| Convert selected twice quickly | Second select ignored while Loading (buttons disabled) |

---

## 6. Responsive Behavior

| Breakpoint | Width | Layout Changes |
|---|---|---|
| Mobile | < 600px | Single column; field and buttons full width, buttons stacked |
| Tablet | 600–1023px | Single column, centred, buttons side by side |
| Desktop | ≥ 1024px | Same as tablet |

---

## 7. Accessibility

Target standard: WCAG 2.2 AA

- [x] Color contrast meets the target ratio for text and controls
- [x] All actions are reachable and usable by keyboard alone
- [x] Focus order is logical (field, Convert, Clear) and the focus indicator is visible
- [x] Interactive elements and status changes have screen-reader labels – result and message announced; after an error focus returns to the field; after Clear focus goes to the field
- [x] Images and icons have alt text or are marked decorative – the screen has none
- [x] Status is never conveyed by color alone – messages are text
- [x] Touch targets meet the minimum size
- [x] Animations respect reduced-motion settings – the screen has none

## 8. API Dependencies

| Method | Endpoint | Used by Screen | Purpose | UI Handling on Failure |
|---|---|---|---|---|
| `POST` | `/conversions/celsius-to-fahrenheit` | Temperature Converter | Convert the entered temperature (FR-01) | `TMP-4001` → "Please enter a temperature" · `TMP-4002` → "Please enter a valid temperature" · `TMP-5000`, any other 5xx, network failure or 10 s timeout → "Unable to convert right now. Please try again." (FR-03). In every case the value and earlier result are kept and focus moves to the field |

---

## 9. Assumptions, Decisions and Open Questions

### Assumptions

None.

### Decisions

| ID | Decision | Rationale | Decided By | Date |
|---|---|---|---|---|
| D-001 | The screen checks the value with the API's rules before calling; empty or invalid input makes no call | Same message either way (IN-02, AC-02); no needless call | @shinypriscilla-j | 2026-12-09 |
| D-002 | Unreachable means a network failure, any 5xx, or no answer within 10 seconds | AC-04 needs a point at which the user is told | @shinypriscilla-j | 2026-12-09 |
| D-003 | The HTML mock-up is stored by the human at contracts/screens.html and linked from §2 and §4 (v1.0.1) | Mock-up provided after v1.0.0 | @shinypriscilla-j | 2026-12-09 |

### Open Questions

None.
