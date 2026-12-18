# Book a Meeting Room – UI Design Specification

| Field | Details |
|---|---|
| **Project** | Room Booker (AXW) |
| **Feature** | Book a Meeting Room |
| **Epic / Ticket** | AXW-C001-U019 – book-meeting-room |
| **Target Repo** | `ArunVijay-VS/room_booker_ui` |
| **Target Branch** | `AXW-C001-U019-ui` |
| **Version** | v1.3.0 |
| **Status** | In Review |
| **UI/UX Designer** | – |
| **Product Owner** | – |
| **Technical Lead** | `@ArunVijay-VS` |
| **Last Updated** | 2026-12-18 |

---

## 1. Overview

A single booking page where any office employee, without signing in, chooses one of the three meeting rooms, a date, a start time and an end time, enters their name and the number of people, and books. The page shows either a confirmation with a booking number or every reason the booking was refused, in plain English. It works on a phone and a laptop, and with a keyboard only or a screen reader. Built with React 18, Vite and TypeScript, with plain CSS (D-001).

**Requirements and goals:** [requirements.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U019/requirements.md)
**In scope:** Screen 1 – Book a Meeting Room: the room list, the booking form, the confirmation, refusal and fault messages, and clearing the form.
**Out of scope:** seeing existing bookings and cancelling a booking (OUT-01, OUT-02), repeating bookings (OUT-03), sign-in (OUT-04), emails or calendar invites (OUT-05), and managing rooms (OUT-06).

No existing code in ArunVijay-VS/room_booker_ui (empty repo)

## 2. Design Reference

| Item | Details |
|---|---|
| **Screens** | [contracts/screens.html](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U019/contracts/screens.html) |
| **Design System / Version** | None – plain CSS (D-001) |
| **API Documentation** | [api-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U019/api/api-design.md), [contracts/openapi.yaml](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U019/contracts/openapi.yaml) |

---

## 3. User Flow

**Entry points:** The employee opens the booking page (no sign-in).
**Exit points:** A confirmation with a booking number is shown; or the employee clears the form and leaves.

```mermaid
flowchart TD
    Entry(["Employee opens the booking page"]) --> Form["Booking form with rooms loaded (AC-01)"]
    Entry -.->|"Rooms fail to load (AC-13)"| RoomsFault["Rooms could not load, Book disabled"]
    Form -->|"Book a valid request (AC-02)"| Confirmed["Confirmation with booking number, form cleared"]
    Form -.->|"Book with rules broken (AC-03, AC-06, AC-07)"| Refused["Every reason listed, values kept"]
    Form -.->|"Book an incomplete form (AC-12)"| Refused
    Form -.->|"Book an overlapping slot (AC-04, AC-05)"| Taken["Room already booked message, values kept"]
    Form -.->|"Book during a fault (AC-08)"| Fault["Try-again message, values kept"]
    Refused -->|"Correct and book again (AC-03)"| Form
    Taken -->|"Correct and book again (AC-04)"| Form
    Fault -->|"Book again (AC-08)"| Form
    Refused -->|"Clear the form (AC-09)"| Form
    Confirmed -->|"Clear the form (AC-09)"| Form
    Confirmed --> Exit(["Booking confirmed"])
```

---

## 4. Screen Specifications

### Screen 1 – Book a Meeting Room

| Attribute | Details |
|---|---|
| **Purpose** | New. Choose a room, date and times, enter a name and the number of people, and book; see the confirmation or every reason for a refusal (FR-01 to FR-07). |
| **Entry Points** | Opening the page; the rooms load with `GET /rooms`. |
| **Primary Action** | Book |
| **Mock-up** | [contracts/screens.html](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U019/contracts/screens.html) – Book a meeting room (all states in the mock-up state bar) |
| **Linked Requirements** | FR-01, FR-02, FR-03, FR-04, FR-05, FR-06, FR-07; AC-01 to AC-13 |

#### Content and Components

Every Book sends all six fields of `CreateBookingRequest`; an empty field is sent as `null`, never left out (AC-12).

| Element | Component | Data Source / Field | Behavior / Notes |
|---|---|---|---|
| Brand label "Room Booker" | Small text above the heading, with a decorative mark (`aria-hidden`) | – | Static (D-006) |
| Page heading "Book a meeting room" | Heading (h1) | – | First heading on the page |
| Intro line "Choose a room and a time. No sign-in needed." | Paragraph under the heading | – | Static (D-006) |
| Room | Select with label "Room" | `GET /rooms` → `rooms[]`: option text `roomName (seatCount seats)`, value `roomId` | First option "Choose a room" (empty value) is selected at start (D-006); then, in the order returned, "Room A (4 seats)", "Room B (8 seats)", "Room C (12 seats)" (AC-01). Sends `roomId`, or `null` while "Choose a room" is selected. When the rooms can't be loaded, only "Choose a room" is shown and the select is disabled (AC-13). |
| Date | Date input with label "Date" | – | Sends `meetingDate` as `YYYY-MM-DD`, or `null` when empty. Does not block any date; the API decides (D-002). |
| Start time | Time input with label "Start time" | – | Sends `startTime` as `HH:MM`, or `null` when empty. Does not block any time. |
| End time | Time input with label "End time" | – | Sends `endTime` as `HH:MM`, or `null` when empty. Does not block any time. |
| Your name | Text input with label "Your name" | – | Sends `bookerName` as typed (an empty string when empty). |
| Number of people | Number input with label "Number of people" | – | Sends `attendeeCount` as a whole number, or `null` when empty or not a whole number. |
| Book | Primary button | – | Disabled and labelled "Booking…" while the request is in progress, so a second press sends nothing. |
| Clear | Secondary button | – | Always enabled, except while a booking is in progress. |
| Problem list | Message panel with `role="alert"`, heading "We couldn't book the room" and a bullet list | `ErrorResponse` → `errors[].message` | One bullet per message, in the order returned (AC-03, AC-06, AC-12). Each field named by `errors[].field` gets `aria-invalid="true"` and is linked to its message with `aria-describedby`. Codes are never shown (IN-10). |
| Confirmation | Message panel with `role="status"`, heading "Room booked" | `BookingResponse` → `bookingNumber`, `roomName`, `meetingDate`, `startTime`, `endTime`, `bookerName`, `attendeeCount` | Shows: Booking number, Room, Date (e.g. "18 December 2026"), Start, End, Name, Number of people (AC-02) |
| Room list fault | Message panel with `role="alert"` | `ErrorResponse` → `errors[0].message` (`RBK-5002`), or the same text when the API cannot be reached | "We couldn't load the rooms right now, please try again." The Book button and the Room select are disabled (AC-13). |

#### User Actions

| Action | Trigger | Result | API Call |
|---|---|---|---|
| Open the page | Page load | Rooms load into the Room select (AC-01); if they can't, the room list fault is shown and Book and the Room select are disabled (AC-13) | `GET /rooms` |
| Book a valid request | Press Book (or Enter in a field) | Confirmation shown, every field emptied, focus moves to the confirmation heading (AC-02, AC-10, AC-11) | `POST /bookings` |
| Book with rules broken or fields missing | Press Book | Problem list shows every message; values kept; focus moves to the problem list heading (AC-03, AC-06, AC-07, AC-12) | `POST /bookings` |
| Book an overlapping slot | Press Book | Problem list shows "The room is already booked for part of that time."; values kept; focus to the problem list heading (AC-04, AC-05) | `POST /bookings` |
| Book during a fault | Press Book | Problem list shows "We couldn't book the room right now, please try again."; values kept; focus to the problem list heading (AC-08) | `POST /bookings` |
| Clear the form | Press Clear | Every field emptied, problem list and confirmation removed, focus moves to the Room select. No booking is added or changed (AC-09). | None |

#### Fields and Validation

The page checks nothing itself: it sends what was typed and shows the API's messages (D-002). The rules and messages below are the API's (`POST /bookings`).

| Field | Type | Required | Validation Rule | Error Message |
|---|---|---|---|---|
| Room (`roomId`) | select | Yes | One of the listed rooms | Please choose a room, a date, a start time and an end time, and enter the number of people. (`RBK-4001`, AC-12) |
| Date (`meetingDate`) | date | Yes | Today up to 30 days ahead, office time Asia/Kolkata (BR-07, BR-09) | Missing: `RBK-4001` message · That date has passed. (`RBK-4225`) · You can book up to 30 days ahead. (`RBK-4226`) |
| Start time (`startTime`) | time | Yes | On the hour or half hour (BR-03); from 09:00 to 18:00 (BR-02); for today, not earlier than now (BR-08) | Missing: `RBK-4001` message · The meeting must start and end on the hour or half hour. (`RBK-4227`) · The meeting must be between 9:00 am and 6:00 pm. (`RBK-4228`) · That time has already started. (`RBK-42211`) |
| End time (`endTime`) | time | Yes | On the hour or half hour (BR-03); from 09:00 to 18:00 (BR-02); after start (BR-04); at most 3 hours after start (BR-05) | Missing: `RBK-4001` message · `RBK-4227` and `RBK-4228` messages · The end time must be after the start time. (`RBK-4229`) · A booking can be at most 3 hours. (`RBK-42210`) |
| Your name (`bookerName`) | text | Yes | Trimmed, then 1–50 characters (BR-10) | Please enter your name. (`RBK-4221`) · The name can be up to 50 characters. (`RBK-4222`) |
| Number of people (`attendeeCount`) | number | Yes | Whole number from 1 up to the room's seats (BR-06) | Missing: `RBK-4001` message · At least 1 person must attend. (`RBK-4223`) · Room A holds up to 4 people. (`RBK-4224`, room name and seats from the chosen room) |

---

## 5. UI States and Behavior

| State | Trigger | What the User Sees | Applies to Screen(s) |
|---|---|---|---|
| **Loading** | `GET /rooms` in progress | Room select disabled, showing "Loading rooms…"; Book disabled | Screen 1 |
| **Loading** | `POST /bookings` in progress | Book disabled and labelled "Booking…"; Clear disabled; Room select disabled and the other five fields read-only, each keeping its value (D-006) | Screen 1 |
| **Empty** | N/A – because there are always three rooms (IN-11) | – | – |
| **Error** | `POST /bookings` returns `400` / `422` / `409` | Problem list with every `errors[].message`; fields named in `errors[].field` marked invalid; values kept (AC-03, AC-04, AC-06, AC-12) | Screen 1 |
| **Error** | `POST /bookings` returns `500`, or no response (network failure) | Problem list with "We couldn't book the room right now, please try again."; values kept (AC-08) | Screen 1 |
| **Error** | `GET /rooms` returns `500`, or no response | "We couldn't load the rooms right now, please try again."; Room select disabled, showing only "Choose a room"; Book disabled (AC-13) | Screen 1 |
| **Success** | `POST /bookings` returns `201` | Confirmation panel with the booking number and details; form emptied (AC-02) | Screen 1 |
| **Partial Data** | N/A – because every response field is always present | – | – |
| **No Permission** | N/A – because there is no sign-in and no actor is refused (OUT-04) | – | – |

### Edge Cases

| Case | Expected Behavior |
|---|---|
| Several rules broken at once (AC-06) | Every message is listed together, one bullet each |
| A field missing and a rule broken (AC-12) | Both messages are listed together, e.g. the incomplete-form message and "Please enter your name." |
| Name with spaces around it (AC-03) | Sent as typed; the confirmation shows the trimmed name the API returns |
| A 50-character name on a 320 px screen | The confirmation wraps the name; nothing scrolls sideways |
| Device clock in another time zone (AC-07) | No effect: the page never uses the device clock for any rule; the API decides |
| Two people book the same slot at the same moment (AC-05) | One sees the confirmation; the other sees "The room is already booked for part of that time." |
| Book pressed twice quickly | Only one request is sent, because Book is disabled while one is in progress |
| A new Book after a confirmation or refusal | The previous confirmation or problem list is removed when the new request starts |

---

## 6. Responsive Behavior

| Breakpoint | Width | Layout Changes |
|---|---|---|
| Mobile | 320–599px | One column. Every field, Book and Clear at full width. Start and end time stacked. Book and Clear stacked, Book first. No sideways scrolling at 320px (AC-10). |
| Tablet | 600–1023px | One column, form up to 560px wide and centred. Start and end time side by side. Book and Clear side by side. |
| Desktop | ≥ 1024px | Same as tablet. Form up to 560px wide, centred (checked at 1366px, AC-10). |

---

## 7. Accessibility

Target standard: WCAG 2.1 AA (AC-11)

- [x] Color contrast meets the target ratio for text and controls (4.5:1 text, 3:1 controls and focus ring)
- [x] All actions are reachable and usable by keyboard alone (native select, inputs and buttons; Enter submits)
- [x] Focus order is logical and the focus indicator is visible (Room, Date, Start time, End time, Your name, Number of people, Book, Clear; focus moves to the confirmation or problem heading after Book, and to Room after Clear)
- [x] Interactive elements and status changes have screen-reader labels (visible `<label>` on every field; problem list `role="alert"`, confirmation `role="status"`)
- [x] Images and icons have alt text or are marked decorative (no images; the brand mark and panel icons are `aria-hidden`)
- [x] Status is never conveyed by color alone (problems and confirmation have a heading and text)
- [x] Touch targets meet the minimum size (at least 44 × 44 px)
- [x] Animations respect reduced-motion settings (no animations)

## 8. API Dependencies

API base URL from the setting `VITE_API_BASE_URL` (default `http://localhost:8000/api/v1`). The API allows this page's origin through CORS (api-design DD-06, D-004).

| Method | Endpoint | Used by Screen | Purpose | UI Handling on Failure |
|---|---|---|---|---|
| `GET` | `/rooms` | Screen 1 | Load the rooms for the Room select (FR-01, AC-01) | `RBK-5002` or no response: show "We couldn't load the rooms right now, please try again."; Room select disabled showing only "Choose a room"; disable Book; focus stays at the top of the page (AC-13) |
| `POST` | `/bookings` | Screen 1 | Book a room (FR-02 to FR-06) | `RBK-4001`, `RBK-4221`, `RBK-4222`, `RBK-4223`, `RBK-4224`, `RBK-4225`, `RBK-4226`, `RBK-4227`, `RBK-4228`, `RBK-4229`, `RBK-42210`, `RBK-42211` (400 / 422): show every `errors[].message` in the problem list, mark each `errors[].field` invalid, keep values; focus to the problem list heading. `RBK-4091` (409): show "The room is already booked for part of that time.", keep values; focus to the problem list heading. `RBK-5001` (500) or no response: show "We couldn't book the room right now, please try again.", keep values; focus to the problem list heading. |

---

## 9. UI Test Automation

| Resource | Link |
|---|---|
| **Playwright Tests** | – |
| **Latest UI Test Run** | – |

---

## 10. Assumptions, Decisions and Open Questions

### Assumptions

None.

### Decisions

| ID | Decision | Rationale | Decided By | Date |
|---|---|---|---|---|
| D-001 | React 18, Vite, TypeScript, Vitest with Testing Library, plain CSS | Stack chosen for the project | `@ArunVijay-VS` | 2026-12-18 |
| D-002 | The page checks no rule itself: standard date, time and number fields that block no value; the API checks everything and the page shows its messages | One place for the rules; every AC-03 row can be tested on screen | `@ArunVijay-VS` | 2026-12-18 |
| D-003 | When the rooms can't be loaded, show "We couldn't load the rooms right now, please try again.", show only "Choose a room" in a disabled Room select, and disable Book | Agreed in requirements Q-08 (AC-13) | `@ArunVijay-VS` | 2026-12-18 |
| D-004 | The API base URL comes from `VITE_API_BASE_URL`; the API allows this page's origin through CORS | The UI and API are separate repos on different origins | `@ArunVijay-VS` | 2026-12-18 |
| D-005 | Not deployed; runs only locally at `http://localhost:5173` | Demo project | `@ArunVijay-VS` | 2026-12-18 |
| D-006 | The design follows the stored mock-up: fields locked while a booking is in progress, the "Room Booker" brand label, the intro line, and the "Choose a room" first option | Readiness findings F-02 and F-06; the mock-up is the agreed screen | `@ArunVijay-VS` | 2026-12-18 |

### Open Questions

None.

---

## Change Log

| Version | Date | Author | Change Summary |
|---|---|---|---|
| 1.0.0 | 2026-12-18 | `@ArunVijay-VS` | Initial version |
| 1.1.0 | 2026-12-18 | `@ArunVijay-VS` | Readiness fixes: fields locked while booking, brand label, intro line and "Choose a room" option from the mock-up (F-02, F-06); AC-12 and AC-13 traced (F-03); every error code named in § 8 (F-07) |
| 1.2.0 | 2026-12-18 | `@ArunVijay-VS` | Readiness fix: Room select disabled and showing only "Choose a room" when the rooms can't be loaded (AC-13); start and end time each from 09:00 to 18:00 (BR-02) |
| 1.3.0 | 2026-12-18 | `@ArunVijay-VS` | Readiness fix: every Book sends all six fields, an empty one as `null` (AC-12), matching openapi.yaml v1.3.0 |
