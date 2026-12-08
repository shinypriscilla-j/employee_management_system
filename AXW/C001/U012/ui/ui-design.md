# My Profile – UI Design Specification

| Field | Details |
|---|---|
| **Project** | `AXW` |
| **Feature** | `View My Profile (AXW-C001-U012)` |
| **Epic / Ticket** | – |
| **Version** | `v1.0.2` |
| **Status** | `In Review` |
| **UI/UX Designer** | – |
| **Product Owner** | – |
| **Technical Lead** | – |
| **Last Updated** | `2026-12-08` |

---

## 1. Overview

Lets a signed-in user see their own name, email and phone number, read-only, so they can check that the details are correct. If the profile can't be loaded, the user is told and can try again. Anyone who isn't signed in is sent to log in and brought back afterwards.

**Requirements and goals:** [requirements.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U012/requirements.md)
**In scope:** The My Profile page: showing the profile (FR-03), the load-failure message with "Try again" (FR-04), and the redirect to login and back (FR-05).
**Out of scope:** Editing any detail (OUT-01), a profile photo (OUT-02), other profile fields (OUT-03), other users' profiles (OUT-04), and a link or menu entry to My Profile (requirements Scope Out).

## 2. Design Reference

| Item | Details |
|---|---|
| **Screens** | [contracts/screens.html](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U012/contracts/screens.html) |
| **Design System / Version** | – |
| **API Documentation** | [api-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U012/api/api-design.md) |

---

## 3. User Flow

**Entry points:** The user opens `/my-profile` by its address (D-007), or returns there after signing in (AC-08).
**Exit points:** The user leaves the page, or is sent to the login page when not signed in (AC-07).

```mermaid
flowchart TD
    Entry(["Open My Profile"]) --> HasToken{"Signed in"}
    HasToken -.->|"No (AC-07)"| Login(["Login page"])
    HasToken -->|"Yes"| Loading["My Profile loading"]
    Loading -->|"Profile loaded (AC-03)"| Shown["My Profile with details"]
    Loading -.->|"Cannot be loaded (AC-05)"| Failed["My Profile with try again message"]
    Loading -.->|"Session ended (AC-02, AC-07)"| Login
    Failed -->|"Try again (AC-06)"| Loading
    Login -->|"Sign in (AC-08)"| Entry
    Shown --> Leave(["Leave the page"])
```

---

## 4. Screen Specifications

### Screen 1 – My Profile

| Attribute | Details |
|---|---|
| **Purpose** | Show the signed-in user's own name, email and phone number, read-only (FR-03). Say when the profile can't be loaded and let the user try again (FR-04). Send anyone who isn't signed in to login and back (FR-05) |
| **Entry Points** | Opening `/my-profile`, or returning from the login page (AC-08) |
| **Primary Action** | None while the details show. "Try again" when the profile can't be loaded |
| **Mock-up** | [contracts/screens.html](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U012/contracts/screens.html) – My Profile: Loading (`#state-loading`), Loaded (`#state-loaded`), Detail not provided (`#state-not-provided`), Can't be loaded (`#state-error`), Not signed in (`#state-not-signed-in`) |
| **Linked Requirements** | FR-03, FR-04, FR-05, AC-03, AC-04, AC-05, AC-06, AC-07, AC-08 |

#### Content and Components

| Element | Component | Data Source / Field | Behavior / Notes |
|---|---|---|---|
| Heading | Page title | – | "My Profile" |
| Name | Read-only label and value (text, not an input) | `GET /api/profile` → `fullName` | Label "Name". `null` → "Not provided" (BR-03, AC-03) |
| Email | Read-only label and value (text, not an input) | `GET /api/profile` → `emailAddress` | Label "Email". `null` → "Not provided" (BR-03) |
| Phone number | Read-only label and value (text, not an input) | `GET /api/profile` → `phoneNumber` | Label "Phone number". `null` → "Not provided" (BR-03, AC-03) |
| Load message | Inline error message | Error `errorCode` `PRF-4040`, `PRF-5000`, `PRF-5030`, no network or no answer within 5 seconds | "Unable to load profile. Please try again." No detail values are shown with it (AC-05, BR-04) |
| Try again | Primary button | – | Shown only with the load message. Hidden while a load is in progress (D-010). Calls `GET /api/profile` again (AC-06) |

#### User Actions

| Action | Trigger | Result | API Call |
|---|---|---|---|
| Open My Profile while signed in | Open `/my-profile` with a sign-in token | Name, Email and Phone number show the user's own details, with "Not provided" for any that isn't held (AC-03) | `GET /api/profile` |
| Open My Profile when the profile can't be loaded | Open `/my-profile`, and `PRF-4040`, `PRF-5000` or `PRF-5030` comes back, there's no network, or there's no answer within 5 seconds | "Unable to load profile. Please try again." with "Try again". No details shown (AC-05) | `GET /api/profile` |
| Try again | Click "Try again" | Profile loaded → the details show and the message is gone. Still failing → the message and "Try again" stay (AC-06) | `GET /api/profile` |
| Try to change a detail | Click or type on a detail | Nothing changes, because the details are text, not inputs (AC-04, BR-02) | None |
| Open My Profile when not signed in | Open `/my-profile` with no sign-in token | Sent to `/login?returnTo=/my-profile` straight away. No details shown (AC-07, D-002) | None |
| Session ended | `PRF-4010` comes back from any load or "Try again" | Sent to `/login?returnTo=/my-profile`. No details shown (AC-02, AC-07, BR-05) | `GET /api/profile` |
| Return after signing in | The user signs in on the login page | The login feature returns them to `/my-profile`, which loads the profile (AC-08) | `GET /api/profile` |

---

## 5. UI States and Behavior

| State | Trigger | What the User Sees | Applies to Screen(s) |
|---|---|---|---|
| **Loading** | `GET /api/profile` in progress, on open or after "Try again" | The heading and "Loading profile…". No detail values. "Try again" is hidden (D-010) | Screen 1 |
| **Empty** | N/A – a signed-in user with no profile record is treated as a load failure (Q-02) | – | – |
| **Error** | `PRF-4040`, `PRF-5000` or `PRF-5030` comes back, no network, or no answer within 5 seconds (AC-05, D-008) | "Unable to load profile. Please try again." with "Try again". No detail values. Focus moves to "Try again" | Screen 1 |
| **Success** | `200` comes back (AC-03, AC-06) | Name, Email and Phone number with the user's values. The load message is gone | Screen 1 |
| **Partial Data** | `200` with one or more details `null` (AC-03, BR-03) | "Not provided" for each detail that isn't held | Screen 1 |
| **No Permission** | No sign-in token, or `PRF-4010` comes back (AC-02, AC-07) | Sent to `/login?returnTo=/my-profile`. No details shown | Screen 1 |

### Edge Cases

| Case | Expected Behavior |
|---|---|
| Every detail is `null` in a `200` | Name, Email and Phone number all show "Not provided" (BR-03) |
| "Try again" clicked several times quickly | Only one request at a time, because "Try again" is hidden while a load is in progress (D-010) |
| Session ends between opening the page and clicking "Try again" | `PRF-4010` → sent to `/login?returnTo=/my-profile` (AC-07) |
| A very long name or email | Wraps onto the next line. Never cut off |

---

## 6. Responsive Behavior

| Breakpoint | Width | Layout Changes |
|---|---|---|
| Mobile | < 600px | Single column, full width with side margins. Each label sits above its value |
| Tablet | 600–1023px | As desktop |
| Desktop | ≥ 1024px | Single column, centred, max width 480px. Each label sits beside its value |

---

## 7. Accessibility

N/A – because accessibility is set at project level, not per unit.

## 8. API Dependencies

| Method | Endpoint | Used by Screen | Purpose | UI Handling on Failure |
|---|---|---|---|---|
| `GET` | `/api/profile` | Screen 1 | Load the signed-in user's profile (FR-03, FR-04) | `PRF-4010` → send to `/login?returnTo=/my-profile`, no message (AC-02, AC-07). `PRF-4040`, `PRF-5000`, `PRF-5030`, no network, or no answer within 5 seconds → "Unable to load profile. Please try again." with "Try again", no detail values, focus on "Try again" (AC-05, AC-06) |

---

## 9. Assumptions, Decisions and Open Questions

### Assumptions

None.

### Decisions

| ID | Decision | Rationale | Decided By | Date |
|---|---|---|---|---|
| D-001 | The API is called with a JWT bearer token from the existing login feature in `Authorization` | The way the login feature identifies the signed-in user | @shinypriscilla-j | 2026-12-07 |
| D-002 | A user who isn't signed in is sent to `/login?returnTo=/my-profile`, and the login feature returns them there after signing in | Meets FR-05 through the existing login page | @shinypriscilla-j | 2026-12-07 |
| D-003 | The service reads the user records store directly | No separate user API exists for this. Unavailable → `PRF-5030` | @shinypriscilla-j | 2026-12-07 |
| D-004 | The service and the page are built in Python | Same stack as earlier units | @shinypriscilla-j | 2026-12-07 |
| D-005 | The operation is `GET /api/profile`, returning `fullName`, `emailAddress` and `phoneNumber`, with `null` for a detail that isn't held | The path from the original specification. Fields named for what they hold | @shinypriscilla-j | 2026-12-07 |
| D-006 | Error codes use the prefix `PRF`: `PRF-4010`, `PRF-4040`, `PRF-5000`, `PRF-5030` | Profile. Kept separate from other units' codes, and permanent once stored | @shinypriscilla-j | 2026-12-07 |
| D-007 | The page address is `/my-profile` | Reached by its own address (requirements Scope Out: no navigation link) | @shinypriscilla-j | 2026-12-07 |
| D-008 | The page waits up to 5 seconds for an answer, then shows the AC-05 message | The user must not wait indefinitely. Same as U011 | @shinypriscilla-j | 2026-12-07 |
| D-009 | Superseded 2026-12-08: `contracts/screens.html` now shows the Loading state (`#state-loading`). Was: the Loading state stays in the design although the mock-up doesn't show it | The mock-up was updated, so the gap is closed | @shinypriscilla-j | 2026-12-08 |
| D-010 | "Try again" is hidden while a load is in progress, and shown only in the Error state | Matches `contracts/screens.html` and §4. One rule instead of three | @shinypriscilla-j | 2026-12-08 |

### Open Questions

None.
