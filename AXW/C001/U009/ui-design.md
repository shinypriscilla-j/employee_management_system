# Celsius to Fahrenheit Converter – UI Design Specification

| Field | Details |
|---|---|
| **Project** | AXW |
| **Feature** | Celsius to Fahrenheit Converter (AXW-C001-U009) |
| **Epic / Ticket** | – |
| **Version** | v1.0.0 |
| **Status** | In Review |
| **UI/UX Designer** | – |
| **Product Owner** | – |
| **Technical Lead** | – |
| **Last Updated** | 2026-11-30 |

---

## 1. Overview

A single screen where a user enters a Celsius temperature, converts it to Fahrenheit, and clears the input and result.

**Requirements and goals:** [requirements.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U009/requirements.md)
**In scope:** the Temperature Converter screen. It covers converting, the refusal messages, clearing, and the unavailable message.
**Out of scope:** Fahrenheit to Celsius or any other unit (OUT-01), and conversion history (OUT-02).

## 2. Design Reference

| Item | Details |
|---|---|
| **Figma File** | – |
| **Prototype** | – |
| **Wireframe** | [contracts/screen.xml](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U009/contracts/screen.xml) |
| **Design System / Version** | MUI 6.1 |
| **API Documentation** | [api-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U009/api-design.md) · [contracts/openapi.yaml](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U009/contracts/openapi.yaml) |

---

## 3. User Flow

**Entry points:** the user opens the Temperature Converter screen (Setup).
**Exit points:** the result is shown (success), or the screen is empty again after Clear.

```mermaid
flowchart TD
    Start(["Open converter"]) --> Initial["Temperature Converter<br/>empty field, no result"]
    Initial -->|"Enter temperature, Convert"| Loading["Converting<br/>Convert disabled"]
    Loading -->|"200"| Result["Result shown<br/>e.g. 77.00 (AC-01)"]
    Loading -->|"TMP-4001 / TMP-4002"| Refused["Message under field<br/>no result (AC-01, AC-02)"]
    Loading -->|"TMP-5000 / 5xx / network / 5 s"| Unavailable["Unable to convert the temperature.<br/>Please try again. (AC-04)"]
    Result -->|"Convert again"| Loading
    Refused -->|"Convert again"| Loading
    Unavailable -->|"Convert again"| Loading
    Result -->|"Clear"| Initial
    Refused -->|"Clear"| Initial
    Unavailable -->|"Clear"| Initial
    Loading -->|"Clear (late response ignored)"| Initial
```

---

## 4. Screen Specifications

### Screen 1 – Temperature Converter

| Attribute | Details |
|---|---|
| **Purpose** | Convert a Celsius temperature to Fahrenheit (FR-01–FR-04) |
| **Entry Points** | Opening the converter |
| **Primary Action** | Convert |
| **Figma Frame** | – (wireframe: [contracts/screen.xml](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U009/contracts/screen.xml)) |
| **Linked Requirements** | FR-01, FR-02, FR-03, FR-04; AC-01, AC-02, AC-03, AC-04 |

Layout: a single centred column, max width 480 px. It holds the heading, the Temperature (°C) field, the Convert and Clear buttons side by side, and a result area below them.

#### Content and Components

| Element | Component | Data Source / Field | Behavior / Notes |
|---|---|---|---|
| Heading | Typography (h1) | – | "Celsius to Fahrenheit Converter" |
| Temperature (°C) | TextField (text, not number) | – | Sends what the user typed unchanged, so BR-04 can be applied |
| Convert | Button (primary) | – | Disabled while a conversion is in progress |
| Clear | Button (secondary) | – | Always enabled |
| Result | Typography in the result area | `POST /temperature-conversions → fahrenheit` | Shown exactly as returned (e.g. 77.00), number only (Q-03) |
| Message | Field helper text (error) | `error.message` | Shown under the field. The unavailable message (AC-04) is set by the screen. |

#### User Actions

| Action | Trigger | Result | API Call |
|---|---|---|---|
| Convert | Select Convert, or press Enter in the field | The earlier result and message are removed (AC-02). Then either the result is shown (AC-01) or the message is shown (AC-01, AC-02, AC-04). The field keeps its value. | `POST /temperature-conversions` |
| Clear | Select Clear | The field is emptied, the result and message are removed, and focus goes to the field (AC-03) | – |

#### Fields and Validation

| Field | Type | Required | Validation Rule | Error Message |
|---|---|---|---|---|
| Temperature (°C) | text | Yes | The same rule as the `celsius` field in api-design.md, applied by the API only (D-007): a plain number (BR-04, Q-06), -273.15 to 1,000,000 (BR-05, BR-07) | Empty: "Please enter a temperature". Otherwise: "Please enter a valid temperature" |

---

## 5. UI States and Behavior

| State | Trigger | What the User Sees | Applies to Screen(s) |
|---|---|---|---|
| **Initial** | Screen opens, or Clear | Empty field, no result, no message; focus in the field | 1 |
| **Loading** | Conversion in progress | Convert disabled; no result or message shown | 1 |
| **Success** | `200` | The `fahrenheit` value in the result area | 1 |
| **Error** | `TMP-4001` / `TMP-4002` | The API's message under the field, no result, value kept, focus in the field | 1 |
| **Partial Data** | N/A, because the response is a single value | – | – |
| **No Permission** | N/A, because no sign-in is needed (D-001) | – | – |
| **Offline / Timeout** | No answer within 5 s, a network failure, or `TMP-5000` / any `5xx` | "Unable to convert the temperature. Please try again." under the field, no result, value kept (AC-04, D-004). No automatic retry. | 1 |

### Edge Cases

| Case | Expected Behavior |
|---|---|
| Convert selected twice quickly | Convert is disabled while loading, so only one request is sent |
| Clear selected while loading | The screen is cleared, and the response that arrives afterwards is ignored |
| Largest result (1000000 → 1800032.00) | Shown in full on one line, with no thousands separator |
| Value edited after a result is shown | The result stays until the next Convert or Clear |

---

## 6. Responsive Behavior

| Breakpoint | Width | Layout Changes |
|---|---|---|
| Mobile | < 600px | The column fills the width with 16 px side margins; the buttons stay side by side |
| Tablet | 600–1023px | Centred column, max width 480 px |
| Desktop | ≥ 1024px | Centred column, max width 480 px |

---

## 7. Accessibility

Target standard: WCAG 2.2 AA

- [x] Color contrast meets the target ratio for text and controls (MUI default theme)
- [x] All actions are reachable and usable by keyboard alone (Tab: field → Convert → Clear; Enter converts)
- [x] Focus order is logical and the focus indicator is visible
- [x] Interactive elements and status changes have screen-reader labels (the field is labelled; the message is linked to the field and announced; the result area is a polite live region)
- [x] Images and icons have alt text or are marked decorative (none used)
- [x] Status is never conveyed by color alone (messages are text)
- [x] Touch targets meet the minimum size
- [x] Animations respect reduced-motion settings (none used)

## 8. API Dependencies

| Method | Endpoint | Used by Screen | Purpose | UI Handling on Failure |
|---|---|---|---|---|
| `POST` | `/api/v1/temperature-conversions` | 1 | Convert the temperature (FR-01, FR-02) | `TMP-4001` → "Please enter a temperature", focus in the field. `TMP-4002` → "Please enter a valid temperature", focus in the field. `TMP-5000`, any other `5xx`, network failure, or no answer in 5 s → "Unable to convert the temperature. Please try again.", focus in the field. |

---

## 9. Assumptions, Decisions and Open Questions

### Assumptions

None.

### Decisions

| ID | Decision | Rationale | Decided By | Date |
|---|---|---|---|---|
| D-001 | No sign-in; the API has no authentication | No AC restricts the actor | Architect | 2026-11-30 |
| D-002 | No mockup; follow the Even/Odd layout, with the wireframe in `contracts/screen.xml` | No design file exists | Architect | 2026-11-30 |
| D-003 | Only this screen calls the API; exposure is Internal | No other consumer named | Architect | 2026-11-30 |
| D-004 | No answer in 5 s, a network failure or a server error shows the AC-04 message; no automatic retry | Answers the requirements handoff on detecting "unavailable" | Architect | 2026-11-30 |
| D-005 | Ties round away from zero (0.0125 → 32.03); no -0.00, shown as 0.00 | Rounding edge cases not covered by BR-02 | Architect | 2026-11-30 |
| D-006 | REST `POST /api/v1/temperature-conversions`; `celsius` is sent as text exactly as typed | A JSON number would lose BR-04's differences (e.g. `5.`) | Architect | 2026-11-30 |
| D-007 | The screen sends every input, including empty, to the API and shows the API's message | One place for the validation rules (AC-05) | Architect | 2026-11-30 |
| D-008 | Error codes `TMP-4001`, `TMP-4002`, `TMP-5000`; MUI 6.1; WCAG 2.2 AA | Matches the project's earlier units | Architect | 2026-11-30 |

### Open Questions

None.

---

## Change Log

| Version | Date | Author | Change Summary |
|---|---|---|---|
| 1.0.0 | 2026-11-30 | Architect | Initial version |
