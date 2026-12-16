# Odd or Even Checker – UI Design Specification

| Field | Details |
|---|---|
| **Project** | `AXW` |
| **Feature** | `Odd or Even Checker (AXW-C001-U010)` |
| **Epic / Ticket** | – |
| **Version** | `v1.0.0` |
| **Status** | `In Review` |
| **UI/UX Designer** | – |
| **Product Owner** | – |
| **Technical Lead** | – |
| **Last Updated** | `2026-12-02` |

---

## 1. Overview

Lets a user type one number and see straight away whether it is Odd or Even, or why the entry can't be checked. For anyone who wants the answer without working it out.

**Requirements and goals:** [requirements.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U010/requirements.md)
**In scope:** Odd or Even Checker screen – check a number (FR-01), refusal messages (FR-02), clear (FR-03).
**Out of scope:** History of earlier checks (OUT-01); checking several numbers at once (OUT-02).

## 2. Design Reference

| Item | Details |
|---|---|
| **Figma File** | `<Figma file link>` |
| **Screens** | `<screens link>` |
| **Prototype** | `<prototype link>` |
| **Design System / Version** | – |
| **API Documentation** | [api-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U010/api/api-design.md) |

---

## 3. User Flow

**Entry points:** The user opens the Odd or Even Checker screen.
**Exit points:** The user leaves the screen; nothing is kept (OUT-01).

```mermaid
flowchart TD
    Entry(["Open Odd or Even Checker"]) --> Checker["Checker with empty entry"]
    Checker -->|"Check a whole number (AC-01)"| Result["Checker with result"]
    Checker -.->|"Check an invalid entry (AC-02)"| Refused["Checker with message"]
    Result -->|"Check another whole number (AC-01)"| Result
    Result -.->|"Check an invalid entry (AC-02)"| Refused
    Refused -->|"Check a whole number (AC-01)"| Result
    Result -->|"Clear (AC-03)"| Checker
    Refused -->|"Clear (AC-03)"| Checker
    Result --> Exit(["Leave the screen"])
```

---

## 4. Screen Specifications

### Screen 1 – Odd or Even Checker

| Attribute | Details |
|---|---|
| **Purpose** | Check whether one entry is an Odd or Even whole number (FR-01, FR-02) and clear it (FR-03) |
| **Entry Points** | Opening the screen |
| **Primary Action** | Check |
| **Figma Frame** | `<Figma frame link>` |
| **Linked Requirements** | FR-01, FR-02, FR-03, AC-01, AC-02, AC-03 |

#### Content and Components

| Element | Component | Data Source / Field | Behavior / Notes |
|---|---|---|---|
| Heading | Page title | – | "Odd or Even Checker" |
| Number | Text field (plain text, not a numeric field, so the entry stays exactly as typed – AC-02) | Request `entry` | Empty on open |
| Check | Primary button | – | Sends the entry to `POST /odd-even-checks` |
| Clear | Secondary button | – | Empties the field and removes the result or message (AC-03) |
| Result | Result message | Response `number`, `classification` | "`<number>` is an Even number" for `EVEN`, "`<number>` is an Odd number" for `ODD` (AC-01). Replaces any earlier result or message. The full number is always shown; long numbers wrap (BR-07) |
| Message | Inline error message under the Number field | Error `code` | Text per code in § 8 (AC-02). Replaces any earlier result |

#### User Actions

| Action | Trigger | Result | API Call |
|---|---|---|---|
| Check a whole number | Click Check with a whole number entered | Result shows "`<number>` is an Even/Odd number"; any earlier result or message is replaced (AC-01) | `POST /odd-even-checks` |
| Check an invalid entry | Click Check with an empty, non-numeric or decimal entry | Message shown for its code; entry stays exactly as typed; earlier result removed; no classification shown (AC-02) | `POST /odd-even-checks` |
| Clear | Click Clear | Field empty; no result or message shown (AC-03) | None |

#### Fields and Validation

The screen does no checking of its own: every rule is applied by the service (IN-04), so the screen and the service always agree.

| Field | Type | Required | Validation Rule | Error Message |
|---|---|---|---|---|
| Number | text | Yes | Same as API `entry` (api-design.md § 3 Entry rules): empty or only spaces → `OEC-4001`; not a number → `OEC-4002`; decimal → `OEC-4003`. Any length (BR-07) | `OEC-4001` "Please enter a number" · `OEC-4002` "Please enter a valid number" · `OEC-4003` "Please enter a whole number" |

---

## 5. UI States and Behavior

| State | Trigger | What the User Sees | Applies to Screen(s) |
|---|---|---|---|
| **Loading** | Check request in progress | Check button disabled; field and Clear stay usable; earlier result or message stays until the response arrives | Screen 1 |
| **Empty** | Screen opened, or Clear clicked (AC-03) | Empty field; no result or message | Screen 1 |
| **Error** | `OEC-4001`, `OEC-4002` or `OEC-4003` returned (AC-02) | Inline message for the code (§ 8); entry unchanged; earlier result removed | Screen 1 |
| **Error** | `OEC-4000`, `OEC-5000`, timeout or no network | Inline message "Something went wrong. Please try again." (D-004); entry unchanged; earlier result removed | Screen 1 |
| **Success** | `200` returned (AC-01) | Result "`<number>` is an Even/Odd number", replacing anything shown before | Screen 1 |
| **Partial Data** | N/A – the response is a single number and classification | – | – |
| **No Permission** | N/A – the screen and service are public (D-001) | – | – |

### Edge Cases

| Case | Expected Behavior |
|---|---|
| Very long whole number (BR-07) | Full number shown in the result, wrapping across lines; never truncated |
| Entry typed with spaces, `+` or leading zeros (BR-08, BR-09) | Field keeps the entry as typed; the result shows the plain number from the response (e.g. `+007` → "7 is an Odd number") |
| Check clicked again before the previous answer arrives | Only the answer to the latest check is shown; earlier answers are ignored |
| Clear clicked while a check is in progress | The in-progress answer is ignored; screen stays empty (AC-03) |

---

## 6. Responsive Behavior

| Breakpoint | Width | Layout Changes |
|---|---|---|
| Mobile | < 600px | Single column, full width with side margins; Check and Clear side by side |
| Tablet | 600–1023px | As desktop |
| Desktop | ≥ 1024px | Single column, centred, max width 480px |

---

## 7. Accessibility

N/A – because accessibility is set at project level, not per unit.

## 8. API Dependencies

| Method | Endpoint | Used by Screen | Purpose | UI Handling on Failure |
|---|---|---|---|---|
| `POST` | `/odd-even-checks` | Screen 1 | Check the entry (FR-01, FR-02) | `OEC-4001` → "Please enter a number"; `OEC-4002` → "Please enter a valid number"; `OEC-4003` → "Please enter a whole number"; `OEC-4000`, `OEC-5000`, timeout or no network → "Something went wrong. Please try again." In every case the message shows under the Number field, the entry stays as typed, the earlier result is removed, and focus returns to the Number field |

---

## 9. UI Test Automation

| Resource | Link |
|---|---|
| **Playwright Tests** | [qa/ui-tests/](https://github.com/shinypriscilla-j/employee_management_system/tree/main/AXW/C001/U010/qa/ui-tests) |
| **Latest UI Test Run** | [ui-test-run-20261216-110023.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U010/qa/ui-test-runs/ui-test-run-20261216-110023.md) |

---

## 10. Assumptions, Decisions and Open Questions

### Assumptions

None.

### Decisions

| ID | Decision | Rationale | Decided By | Date |
|---|---|---|---|---|
| D-001 | The check service is public, with no authentication | Stateless check, nothing stored (OUT-01) | Architect | 2026-12-02 |
| D-002 | The Odd or Even Checker screen is the service's only consumer | No other caller named in intent.md or requirements.md | Architect | 2026-12-02 |
| D-003 | Error codes use the prefix `OEC` | Odd/Even Check; codes are permanent once stored | Architect | 2026-12-02 |
| D-004 | Service failure or no network shows "Something went wrong. Please try again." with the entry kept | No AC covers the service not answering; the user must not see a false result | Architect | 2026-12-02 |

### Open Questions

None.
