# Odd or Even Checker – UI Design Specification

| Field | Details |
|---|---|
| **Project** | `AXW` |
| **Feature** | `Odd or Even Checker (AXW-C001-U011)` |
| **Epic / Ticket** | – |
| **Version** | `v1.0.1` |
| **Status** | `In Review` |
| **UI/UX Designer** | – |
| **Product Owner** | – |
| **Technical Lead** | – |
| **Last Updated** | `2026-12-03` |

---

## 1. Overview

Lets any visitor type a whole number and see straight away whether it is Odd or Even. If the entry can't be checked, the visitor sees why. It is for anyone who wants the answer without working it out.

**Requirements and goals:** [requirements.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U011/requirements.md)
**In scope:** The Odd or Even Checker screen: check a number (FR-01), refusal messages (FR-02), and clear (FR-03).
**Out of scope:** Sign-in (OUT-01), and saving checks or keeping a history (OUT-02).

## 2. Design Reference

| Item | Details |
|---|---|
| **Figma File** | `<Figma file link>` |
| **Screens** | `<screens link>` |
| **Prototype** | [contracts/screens.html](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U011/contracts/screens.html) |
| **Design System / Version** | – |
| **API Documentation** | [api-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U011/api/api-design.md) |

---

## 3. User Flow

**Entry points:** The visitor opens the Odd or Even Checker screen. No sign-in is needed.
**Exit points:** The visitor leaves the screen. Nothing is kept (OUT-02).

```mermaid
flowchart TD
    Entry(["Open Odd or Even Checker"]) --> Checker["Checker with empty entry"]
    Checker -->|"Check a whole number (AC-01, AC-02)"| Result["Checker with result"]
    Checker -.->|"Check a refused entry (AC-03)"| Refused["Checker with message"]
    Checker -.->|"Checker cannot be reached (AC-04)"| Unavailable["Checker with try again message"]
    Checker -->|"Clear on empty screen (AC-06)"| Checker
    Result -->|"Check another whole number (AC-01)"| Result
    Result -.->|"Check a refused entry (AC-03)"| Refused
    Result -.->|"Checker cannot be reached (AC-04)"| Unavailable
    Refused -->|"Check a whole number (AC-01)"| Result
    Unavailable -->|"Check again (AC-01)"| Result
    Result -->|"Clear (AC-05)"| Checker
    Refused -->|"Clear (AC-05)"| Checker
    Unavailable -->|"Clear (AC-05)"| Checker
    Result --> Exit(["Leave the screen"])
```

---

## 4. Screen Specifications

### Screen 1 – Odd or Even Checker

| Attribute | Details |
|---|---|
| **Purpose** | Check whether a typed whole number is Odd or Even (FR-01), say why an entry is refused (FR-02), and clear the screen (FR-03) |
| **Entry Points** | Opening the screen |
| **Primary Action** | Check |
| **Figma Frame** | `<Figma frame link>` |
| **Linked Requirements** | FR-01, FR-02, FR-03, AC-01, AC-02, AC-03, AC-04, AC-05, AC-06 |

#### Content and Components

| Element | Component | Data Source / Field | Behavior / Notes |
|---|---|---|---|
| Heading | Page title | – | "Odd or Even Checker" |
| Number | Text field. Plain text rather than a numeric field, so the entry stays exactly as typed (AC-03, AC-04) | Request `numberToCheck` | Empty when the screen opens |
| Check | Primary button | – | Sends the entry to `POST /api/odd-even-checks` |
| Clear | Secondary button | – | Always available. Empties the field and removes any result or message (AC-05, AC-06) |
| Result | Result message | Response `checkedNumber`, `oddOrEven` | "`<checkedNumber>` is an Even number" for `EVEN`, or "`<checkedNumber>` is an Odd number" for `ODD` (AC-01, AC-02). It replaces any earlier result or message |
| Message | Inline message under the Number field | Error `errorCode`, or no answer | The text for each code is in § 8 (AC-03, AC-04). It replaces any earlier result |

#### User Actions

| Action | Trigger | Result | API Call |
|---|---|---|---|
| Check a whole number | Click Check with a whole number entered, including one with spaces, `+` or thousands separators | Result "`<checkedNumber>` is an Even/Odd number" replaces anything shown before. The entry stays as typed (AC-01, AC-02) | `POST /api/odd-even-checks` |
| Check a refused entry | Click Check with an empty, non-numeric, decimal or out-of-range entry | The message for its code replaces the earlier result. The entry stays as typed (AC-03) | `POST /api/odd-even-checks` |
| Checker can't be reached | Click Check when there is no network, a `5xx` comes back, or there is no answer within 5 seconds | "Unable to check the number right now. Please try again." replaces the earlier result. The entry stays as typed (AC-04, D-004) | `POST /api/odd-even-checks` |
| Clear | Click Clear | The field is empty and no result or message is shown. On an empty screen nothing changes (AC-05, AC-06) | None |

#### Fields and Validation

The screen does no checking of its own. The service applies every rule, so the screen and the service always agree.

| Field | Type | Required | Validation Rule | Error Message |
|---|---|---|---|---|
| Number | text | Yes | Same as the API's `numberToCheck` (api-design.md § 3, Check rules): nothing typed or only spaces → `OEN-4001`; a letter, or no digits after clean-up → `OEN-4002`; a decimal → `OEN-4003`; outside -999,999,999 to 999,999,999 → `OEN-4004` | `OEN-4001` "Please enter a number" · `OEN-4002` "Please enter a valid number" · `OEN-4003` "Please enter a whole number" · `OEN-4004` "Please enter a number between -999999999 and 999999999" |

---

## 5. UI States and Behavior

| State | Trigger | What the User Sees | Applies to Screen(s) |
|---|---|---|---|
| **Loading** | A check request is in progress | The Check button is disabled. The field and Clear stay usable. Any earlier result or message stays until the answer arrives | Screen 1 |
| **Empty** | The screen is opened, or Clear is clicked (AC-05, AC-06) | An empty field, with no result or message | Screen 1 |
| **Error** | `OEN-4001`, `OEN-4002`, `OEN-4003` or `OEN-4004` comes back (AC-03) | The inline message for the code (§ 8). The entry is unchanged and the earlier result is replaced | Screen 1 |
| **Error** | `OEN-4000` or `OEN-5000` comes back, there is no network, or there is no answer within 5 seconds (AC-04) | The inline message "Unable to check the number right now. Please try again." The entry is unchanged and the earlier result is replaced | Screen 1 |
| **Success** | `200` comes back (AC-01, AC-02) | The result "`<checkedNumber>` is an Even/Odd number", replacing anything shown before | Screen 1 |
| **Partial Data** | N/A – the response is a single number and its type | – | – |
| **No Permission** | N/A – the screen and the service are open to any visitor (DEC-01) | – | – |

### Edge Cases

| Case | Expected Behavior |
|---|---|
| Entry typed with spaces, `+` or thousands separators (AC-02, BR-08) | The field keeps the entry as typed. The result shows the cleaned number from the response, e.g. `1,000` → "1000 is an Even number" |
| Limits typed exactly: 999999999 or -999999999 (BR-05) | Checked normally: "999999999 is an Odd number" |
| Check clicked again before the previous answer arrives | Only the answer to the latest check is shown. Earlier answers are ignored |
| Clear clicked while a check is in progress | The answer in progress is ignored and the screen stays empty (AC-05) |

---

## 6. Responsive Behavior

| Breakpoint | Width | Layout Changes |
|---|---|---|
| Mobile | < 600px | Single column, full width with side margins. Check and Clear sit side by side |
| Tablet | 600–1023px | As desktop |
| Desktop | ≥ 1024px | Single column, centred, max width 480px |

---

## 7. Accessibility

N/A – because accessibility is set at project level, not per unit.

## 8. API Dependencies

| Method | Endpoint | Used by Screen | Purpose | UI Handling on Failure |
|---|---|---|---|---|
| `POST` | `/api/odd-even-checks` | Screen 1 | Check the entry (FR-01, FR-02) | `OEN-4001` → "Please enter a number". `OEN-4002` → "Please enter a valid number". `OEN-4003` → "Please enter a whole number". `OEN-4004` → "Please enter a number between -999999999 and 999999999". `OEN-4000`, `OEN-5000`, no network, or no answer within 5 seconds → "Unable to check the number right now. Please try again." In every case the message shows under the Number field, the entry stays as typed, the earlier result is replaced, and focus returns to the Number field |

---

## 9. Assumptions, Decisions and Open Questions

### Assumptions

None.

### Decisions

| ID | Decision | Rationale | Decided By | Date |
|---|---|---|---|---|
| D-001 | The check service is public, with no authentication | Any visitor may use the checker (DEC-01), and nothing is stored (OUT-02) | Architect | 2026-12-03 |
| D-002 | The check operation is `POST /api/odd-even-checks` | Names the resource, under the `/api` prefix from the original requirement | Architect | 2026-12-03 |
| D-003 | Error codes use the prefix `OEN` | Odd/Even Number. Kept separate from U010's `OEC` codes, and permanent once stored | Architect | 2026-12-03 |
| D-004 | The screen waits up to 5 seconds for an answer. After that, or straight away on no network or a server error, it shows the AC-04 message | The visitor must not wait indefinitely or see a false result (AC-04) | Architect | 2026-12-03 |
| D-005 | An entry of only spaces is treated as blank and gets "Please enter a number" | Spaces look empty to the visitor (BR-06) | Architect | 2026-12-03 |
| D-006 | The screen and the service are built in Python | The tech stack named in the original requirement | Architect | 2026-12-03 |

### Open Questions

None.
