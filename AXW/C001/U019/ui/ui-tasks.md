# UI Tasks — Book a Meeting Room

| | |
|---|---|
| **Project** | AXW — axworks3 |
| **Capability** | AXW-C001 — Features |
| **Unit** | AXW-C001-U019 — book-meeting-room |
| **Story** | As an office employee, I want to book one of the office's three meeting rooms myself for a date and time, so that I can be sure the room is mine without double-bookings or asking the office team (requirements § 1) |
| **Type** | API + UI — the API side is in api-tasks.md |
| **Repo** | ArunVijay-VS/room_booker_ui @ AXW-C001-U019-ui · React 18, Vite, TypeScript, Vitest with Testing Library, plain CSS (D-001); end-to-end with Playwright (UI § 9) · layout not recorded — Files name the component only |
| **Depends on units** | None |
| **Built from** | requirements.md (d8e5a69) · ui-design.md (v1.3.0) · api-design.md (v1.3.0, this unit) · contracts/screens.html (beb3c3b) |
| **Status** | Approved — F03 blocked by readiness finding F-01 |
| **Approved by** | `@ArunVijay-VS`, 2026-12-18 |

## Summary

Builds Screen 1 – Book a Meeting Room: the room list, the form, the confirmation, refusal and fault messages, and Clear.
7 development and 2 end-to-end tasks in 7 stages. F03 is blocked by readiness finding F-01 (minor; it can still be fully built).
Size: warning — 15 error codes and 38 decision-table rows across the unit. The count of 16 development tasks passes. The user chose to go ahead as one unit.

> **How to read this.** Work the phases in order. Development tasks are one commit each, with Build and Unit test
> to tick; end-to-end tasks have Write and Run. Tasks in the same stage can run in parallel. Code review and
> Shoulder check are done once, for the whole unit.

## Build order

| Stage | Tasks |
|---|---|
| 1 | F01 · E01 |
| 2 | F02 |
| 3 | F03 |
| 4 | F04 · F05 |
| 5 | F06 |
| 6 | F07 |
| 7 | E02 |

## Error codes

As in api-tasks.md § Error codes.

## Not needed for this unit

- Empty state — N/A, there are always three rooms (UI § 5).
- Partial data state — N/A, every response field is always present (UI § 5).
- No permission state — N/A, there is no sign-in (UI § 5, OUT-04).

## 1 · Development

#### F01 Add the API client for GET /rooms and POST /bookings
**Depends on:** api-tasks B01
**Covers:** FR-01, FR-02, FR-06
**Source:** UI § 8 · API § 2 · D-004
**Files:** the API client module

- [ ] **Build**
  - The base URL comes from `VITE_API_BASE_URL` (default `http://localhost:8000/api/v1`).
  - Get rooms: `GET /rooms` → `rooms[]`. A 500 or no response → a rooms-fault result.
  - Create a booking: `POST /bookings` with `Content-Type: application/json`.
    - 201 → `BookingResponse`.
    - 400, 409, 422 or 500 → the `ErrorResponse` `errors[]`, in order.
  - A network failure → a "no response" result.
- [ ] **Unit test** — unit tests for the API client, with fetch mocked
  - 200 and 201 are parsed.
  - 400, 409, 422 and 500 `errors[]` come back in order.
  - A network error → "no response".
  - The base URL comes from the setting.

#### F02 Show the booking form and load the rooms
**Depends on:** F01, api-tasks B04
**Covers:** FR-01, FR-02, AC-01, AC-13, `RBK-5002`
**Source:** UI § 4 Content and Components · § 5 Loading and Error (`GET /rooms`) · D-003, D-006 · contracts/screens.html
**Files:** the booking page component

- [ ] **Build**
  - The page shows:
    - the brand label "Room Booker" with a decorative mark (`aria-hidden`)
    - an h1 "Book a meeting room"
    - the intro "Choose a room and a time. No sign-in needed."
  - The form has `novalidate` and these visibly labelled fields:
    - Room (select)
    - Date (date)
    - Start time (time)
    - End time (time)
    - Your name (text, `autocomplete="name"`)
    - Number of people (number), with no min, max or step (D-002)
  - Buttons: Book (primary) and Clear (secondary).
  - On open, `GET /rooms` is called. While it loads, the Room select is disabled and shows "Loading rooms…", and Book is disabled.
  - Once loaded, the Room select shows these options in returned order:
    - "Choose a room" (empty value), selected
    - "Room A (4 seats)"
    - "Room B (8 seats)"
    - "Room C (12 seats)"
  - On `RBK-5002` or no response:
    - A `role="alert"` panel shows that code's message.
    - The Room select is disabled and shows only "Choose a room".
    - Book is disabled, and focus stays at the top of the page.
- [ ] **Unit test** — unit tests for the booking page
  - The loading state and the loaded options, as in Build.
  - The fault state: the panel, the select and Book, as in Build.

#### F03 Send the booking when Book is pressed
**Depends on:** F02, api-tasks B08
**Covers:** FR-02, FR-03, AC-12
**Source:** UI § 4 Content and Components, User Actions · § 5 Loading (`POST /bookings`), Edge Cases · D-002, D-006
**Files:** the booking page component
**Blocked by:** readiness finding F-01 — UI § 4 says an empty field is sent as `null`, but the Your name row sends `''`. Build it as the Your name row says (`''` for an empty name). The API answers both with `RBK-4221`, so the whole task can still be done.

- [ ] **Build**
  - Pressing Book, or Enter in a field, sends `POST /bookings` with all six fields. None is left out.
  - The values sent:
    - `roomId`: the selected value, or `null` while "Choose a room" is selected
    - `meetingDate`: `YYYY-MM-DD`, or `null`
    - `startTime` and `endTime`: `HH:MM`, or `null`
    - `bookerName`: as typed (`''` when empty)
    - `attendeeCount`: a whole number, or `null` when empty or not whole
  - The page checks no rule itself (D-002).
  - While a booking is in progress:
    - Book is disabled and reads "Booking…".
    - Clear and the Room select are disabled.
    - The other five fields are read-only and keep their values.
  - Pressing Book twice quickly sends only one request.
  - A new request removes the previous confirmation or problem list.
- [ ] **Unit test** — unit tests for submitting
  - An empty form sends four `null` values plus `bookerName` `''` and `attendeeCount` `null`.
  - The in-progress state, as in Build.
  - A double press → one call.

#### F04 Show the confirmation
**Depends on:** F03
**Covers:** FR-05, AC-02, AC-03/Name with spaces around it
**Source:** UI § 4 Confirmation · § 5 Success · Edge Cases
**Files:** the confirmation component

- [ ] **Build**
  - On 201, a `role="status"` panel appears with the heading "Room booked" (`tabindex="-1"`).
  - It shows Booking number, Room (`roomName`), Date (e.g. "18 December 2026"), Start, End, Name (`bookerName` from the response) and Number of people.
  - Every field is emptied.
  - Focus moves to the "Room booked" heading.
  - A 50-character name wraps, with no sideways scrolling at 320 px.
- [ ] **Unit test** — unit tests for the confirmation
  - `2026-12-18` → "18 December 2026". `2027-01-16` → "16 January 2027".

#### F05 Show every refusal and fault message
**Depends on:** F03
**Covers:** FR-03, FR-04, FR-06, AC-03, AC-04, AC-05, AC-06, AC-07, AC-08, AC-12, every `RBK-4…` code, `RBK-4091`, `RBK-5001`
**Source:** UI § 4 Problem list · § 5 Error · § 8
**Files:** the problem list component

- [ ] **Build**
  - On 400, 409 or 422, a `role="alert"` panel appears with the heading "We couldn't book the room" (`tabindex="-1"`). It lists each `errors[].message` as one bullet, in the order returned.
  - Each field named in `errors[].field` gets `aria-invalid="true"` and an `aria-describedby` link to its message.
  - On `RBK-5001` or no response, the one bullet is `RBK-5001`'s message.
  - Every value stays in the form.
  - Focus moves to the problem list heading.
  - Codes are never shown (IN-10).
- [ ] **Unit test** — unit tests for the problem list
  - Two messages for the same field → that field is described by both.
  - Field null → no field is marked.

#### F06 Clear the form
**Depends on:** F04, F05
**Covers:** FR-07, AC-09
**Source:** UI § 4 Clear, User Actions
**Files:** the booking page component

- [ ] **Build**
  - Clear empties every field, removes the problem list and the confirmation, and removes every `aria-invalid`.
  - Focus moves to the Room select.
  - No request is sent, and no booking is added or changed.
- [ ] **Unit test** — unit tests for Clear
  - After Clear, no API call was made.

#### F07 Lay out the page for phone and laptop and meet WCAG 2.1 AA
**Depends on:** F06
**Covers:** FR-02, AC-10, AC-11
**Source:** UI § 6 · § 7 · contracts/screens.html styles
**Files:** the page stylesheet

- [ ] **Build**
  - 320–599 px:
    - One column, with every field, Book and Clear at full width.
    - The start and end times are stacked, and Book sits above Clear.
    - Nothing scrolls sideways at 320 px.
  - 600 px and up:
    - The form is centred, up to 560 px wide.
    - The start and end times sit side by side, and so do Book and Clear.
  - Focus order: Room, Date, Start time, End time, Your name, Number of people, Book, Clear. The focus indicator is visible.
  - Contrast is at least 4.5:1 for text and 3:1 for controls and the focus ring.
  - Touch targets are at least 44 × 44 px.
  - There are no animations, and status is never shown by colour alone.
- [ ] **Unit test** — unit tests for the page
  - Tab order is as in Build.
  - Every field has an accessible name.

## 2 · Unit test

- [ ] The full unit-test suite passes in one run.

## 3 · Code review

| # | Check | Source | ✓ |
|---|---|---|---|
| 1 | The page shows the brand label, heading, intro, six labelled fields, Book, Clear, the problem list and the confirmation | UI § 4 · contracts/screens.html | [ ] |
| 2 | Every message shown is the API's `errors[].message`, word for word; codes are never shown | UI § 4 · Error codes | [ ] |
| 3 | The page checks no rule: `novalidate`, with no min, max or step | UI § 4 Fields · D-002 | [ ] |
| 4 | Every state in UI § 5 is built: rooms loading, rooms fault, booking in progress, error, success | UI § 5 | [ ] |
| 5 | Calls use `GET /rooms` and `POST /bookings` from `VITE_API_BASE_URL` | UI § 8 · API § 2 | [ ] |
| 6 | Every ticked accessibility item is met | UI § 7 | [ ] |
| 7 | Nothing out of scope is built: seeing, cancelling or repeating bookings; sign-in; emails; room admin | requirements § 2 Out | [ ] |
| 8 | Every Development task has its unit tests in the same commit | § 1 | [ ] |

**Reviewed by:** — · **Date:** —

## 4 · UI end-to-end

#### E01 End-to-end fixtures
**Depends on:** api-tasks B02, api-tasks B08
**Covers:** AC-01–AC-13
**Source:** requirements § 4 Setup · API § 12
**Files:** the Playwright fixtures file

- [ ] **Write**

  | Fixture | State | Used by |
  |---|---|---|
  | Office clock | The API runs with `OFFICE_CLOCK_OVERRIDE=2026-12-17T10:00` (Thursday 17 Dec 2026, 10:00 IST) | AC-02–AC-12 |
  | Rooms | Room A 4, Room B 8, Room C 12 from `GET /rooms` | All |
  | Existing booking | Room B on 18 Dec 2026, 10:00–11:00, created with `POST /bookings`, with no other bookings. The API is restarted before each Booked row. | AC-02–AC-12 |
  | Employee 1 | Not signed in | All |
  | Booking fault | `POST /bookings` is held to return 500 `RBK-5001` | AC-08 |
  | Rooms fault | `GET /rooms` is held to return 500 `RBK-5002` | AC-13 |
  | Device time zone | The browser time zone is UTC (04:30 on 17 Dec 2026) | AC-07 |

- [ ] **Run** — every end-to-end test starts from exactly these facts.

#### E02 End-to-end — Book a Meeting Room
**Depends on:** F07, E01
**Covers:** FR-01–FR-07, AC-01–AC-13
**Source:** UI § 4 Screen 1 · requirements § 4 AC-01–AC-13
**Files:** the Playwright test file for the booking page

- [ ] **Write**
  - **Given** the Setup, **when** Employee 1 fills in Room C, 18 Dec 2026, 10:00–11:00, "Employee 1", 6, changes the row's values and presses Book.
  - A Booked row then shows the confirmation with the row's values, and the form is empty.

  | Input | Result | Covers |
  |---|---|---|
  | No change | Confirmation: booking number, Room C, 18 December 2026, 10:00, 11:00, Employee 1, 6 | AC-02 |
  | 17:30–18:00 | Booked | AC-03/Last half hour of the day |
  | 10:00–10:30 | Booked | AC-03/Shortest meeting |
  | 09:00–12:00 | Booked | AC-03/Exactly 3 hours |
  | Room A, 4 people | Booked | AC-03/People equal to the seats |
  | 16 Jan 2027 | Booked | AC-03/Last day of the window |
  | 17 Dec 2026, 10:00–10:30 | Booked | AC-03/Today, starting now |
  | 19 Dec 2026 | Booked | AC-03/Weekend day |
  | A 50-character name | Booked | AC-03/Name of 50 characters |
  | Name "  Employee 1  " | Booked; the confirmation shows "Employee 1" | AC-03/Name with spaces around it |
  | Room B, 11:00–12:00, 4 people | Booked | AC-04/Starts as the existing booking ends |
  | Room B, 09:30–10:00, 4 people | Booked | AC-04/Ends as the existing booking starts |
  | Room A, 4 people | Booked | AC-04/Same slot, different room |

  **Refused** — for every row:
  - The problem list shows only the messages of the codes listed, and no code.
  - Every value stays in the form, and focus is on the problem list heading.
  - Nothing is booked.

  | Input | Code | Covers |
  |---|---|---|
  | 17:30–18:30 | `RBK-4228` | AC-03/Ends after office hours |
  | 08:30–09:30 | `RBK-4228` | AC-03/Starts before office hours |
  | 10:15–11:00 | `RBK-4227` | AC-03/Not on the hour or half hour |
  | 10:00–10:00 | `RBK-4229` | AC-03/End equals start |
  | 11:00–10:00 | `RBK-4229` | AC-03/End before start |
  | 09:00–12:30 | `RBK-42210` | AC-03/Longer than 3 hours |
  | Room A, 5 people | `RBK-4224` | AC-03/People over the seats |
  | 0 people | `RBK-4223` | AC-03/No people |
  | 16 Dec 2026 | `RBK-4225` | AC-03/Date has passed |
  | 17 Jan 2027 | `RBK-4226` | AC-03/Beyond the window |
  | 17 Dec 2026, 09:30–10:30 | `RBK-42211` | AC-03/Today, already started |
  | Name empty | `RBK-4221` | AC-03/Name empty |
  | Name "   " | `RBK-4221` | AC-03/Name only spaces |
  | A 51-character name | `RBK-4222` | AC-03/Name of 51 characters |
  | Room B, 10:30–11:30, 4 people | `RBK-4091` | AC-04/Overlaps part of the existing booking |
  | Room B, 4 people | `RBK-4091` | AC-04/Same slot as the existing booking |
  | Room A, 10:15–14:00 | `RBK-4227`, `RBK-42210`, `RBK-4224` together | AC-06 |
  | Room left at "Choose a room" | `RBK-4001` | AC-12/No room |
  | Date empty | `RBK-4001` | AC-12/No date |
  | Start time empty | `RBK-4001` | AC-12/No start time |
  | End time empty | `RBK-4001` | AC-12/No end time |
  | Number of people empty | `RBK-4001` | AC-12/No number of people |
  | Room left at "Choose a room", name empty | `RBK-4001`, `RBK-4221` | AC-12/No room and no name |

  | Case | Given | When | Then | Covers |
  |---|---|---|---|---|
  | Rooms offered | Setup | Open the page and open the Room select | "Choose a room", then exactly "Room A (4 seats)", "Room B (8 seats)", "Room C (12 seats)" | AC-01 |
  | Simultaneous booking | Two browser contexts; Room C free on 18 Dec 2026, 14:00–15:00 | Employee 1 and Employee 2 both press Book for Room C, 18 Dec 2026, 14:00–15:00 at once | One sees a confirmation; the other sees `RBK-4091` | AC-05 |
  | Device time zone | Device time zone fixture | Book Room C, 17 Dec 2026, 09:30–10:30 | `RBK-42211` | AC-07 |
  | Booking fault | Booking fault fixture | Book as in AC-02 | `RBK-5001`'s message; values kept | AC-08 |
  | API unreachable | The API is unreachable after the rooms load | Book as in AC-02 | `RBK-5001`'s message; values kept | AC-08 |
  | Clear after refusal | Refused with `RBK-4224` (Room A, 5 people) | Press Clear | Every field empty; problem list gone; focus on Room | AC-09/After a refusal |
  | Clear after confirmation | Confirmation of a Room C booking | Press Clear | Every field empty; confirmation gone; the booking stays booked | AC-09/After a confirmation |
  | Smallest phone | Viewport 320 px wide | Make the AC-02 booking | Every control visible and usable; no sideways scroll; booked | AC-10/Smallest phone |
  | Laptop | Viewport 1366 px wide | Make the AC-02 booking | Every control visible and usable; no sideways scroll; booked | AC-10/Laptop |
  | Keyboard only | Setup | Make the AC-02 booking with the keyboard only | Focus order as F07; booked; the confirmation has `role="status"` and an error has `role="alert"` | AC-11 |
  | Accessibility scan | Setup | Scan the page in its form, refused and confirmed states | No WCAG 2.1 AA violations | AC-11 |
  | Rooms can't be loaded | Rooms fault fixture | Open the page | `RBK-5002`'s message; the Room select disabled with only "Choose a room"; Book disabled | AC-13 |
  | Rooms unreachable | The API is unreachable | Open the page | As above | AC-13 |
  | Double press | Setup | Press Book twice quickly with the AC-02 values | One request sent; one booking | FR-02 |

- [ ] **Run** — all pass.

## 5 · Shoulder check (manual)

| AC / screen | Show | Expect | ✓ |
|---|---|---|---|
| AC-01 Rooms offered | Open the page | Room A (4 seats), Room B (8 seats), Room C (12 seats) | [ ] |
| AC-02 Booking confirmed | Book Room C, 18 Dec 2026, 10:00–11:00, "Employee 1", 6 | The confirmation with the booking number and details; the form empty | [ ] |
| AC-03 Booking rules | Room C, 18 Dec 2026, 17:30–18:30 | `RBK-4228`'s message; values kept | [ ] |
| AC-04 No double-booking | Room B, 18 Dec 2026, 10:30–11:30 | `RBK-4091`'s message | [ ] |
| AC-05 Simultaneous booking | Two browsers book Room C, 18 Dec 2026, 14:00–15:00 at once | One confirmation; one `RBK-4091` message | [ ] |
| AC-06 Several problems | Room A, 18 Dec 2026, 10:15–14:00, 6 | The `RBK-4227`, `RBK-42210` and `RBK-4224` messages together | [ ] |
| AC-07 Office time | Device in UTC; Room C, 17 Dec 2026, 09:30–10:30 | `RBK-42211`'s message | [ ] |
| AC-08 Fault | Book with the API failing | `RBK-5001`'s message; values kept | [ ] |
| AC-09 Clear the form | Clear after a refusal and after a confirmation | Form empty; message removed | [ ] |
| AC-10 Phone and laptop | The AC-02 booking at 320 px and at 1366 px | No sideways scroll; booked | [ ] |
| AC-11 Keyboard and screen reader | The AC-02 booking with a keyboard and a screen reader | Each label announced, and the confirmation or refusal announced | [ ] |
| AC-12 Incomplete form | No room and name empty | The `RBK-4001` and `RBK-4221` messages together | [ ] |
| AC-13 Rooms can't be loaded | Open with `GET /rooms` failing | `RBK-5002`'s message; Book can't be pressed | [ ] |
| Screen 1 — states | Rooms loading · rooms fault · booking in progress · error · success | As UI § 5 | [ ] |

**Checked by:** — · **With developer:** — · **Date:** —

## Coverage

| Requirement | Built by | Unit tested by | End-to-end | Shoulder check |
|---|---|---|---|---|
| FR-01 Rooms offered | F01, F02 | F01, F02 | E02 | — |
| FR-02 Request a booking | F01, F02, F03, F07 | F01, F03, F07 | E02 | — |
| FR-03 Every reason shown | F03, F05 | F03, F05 | E02 | — |
| FR-04 Already booked shown | F05 | F05 | E02 | — |
| FR-05 Confirmation | F04 | F04 | E02 | — |
| FR-06 Try-again message | F01, F05 | F01, F05 | E02 | — |
| FR-07 Clear | F06 | F06 | E02 | — |
| AC-01 Rooms offered | F02 | F02 | E02 | ✓ |
| AC-02 Booking confirmed | F04 | F04 | E02 | ✓ |
| AC-03 Booking rules (23 rows) | F04, F05 | F05 | E02 | ✓ |
| AC-04 No double-booking (5 rows) | F05 | F05 | E02 | ✓ |
| AC-05 Simultaneous booking | F05 | F05 | E02 | ✓ |
| AC-06 Several problems | F05 | F05 | E02 | ✓ |
| AC-07 Office time | F05 | F05 | E02 | ✓ |
| AC-08 Fault | F05 | F05 | E02 | ✓ |
| AC-09 Clear the form (2 rows) | F06 | F06 | E02 | ✓ |
| AC-10 Phone and laptop (2 rows) | F07 | F07 | E02 | ✓ |
| AC-11 Keyboard and screen reader | F02, F04, F05, F07 | F07 | E02 | ✓ |
| AC-12 Incomplete form (6 rows) | F03, F05 | F03, F05 | E02 | ✓ |
| AC-13 Rooms can't be loaded | F02 | F02 | E02 | ✓ |
| `RBK-4001` · `RBK-4221`–`RBK-42211` · `RBK-4091` · `RBK-5001` | F05 | F05 | E02 | — |
| `RBK-5002` | F02 | F02 | E02 | — |

All requirements built and proved ✓

## Change log

| Date | Change | By |
|---|---|---|
| 2026-12-18 | v1 — initial tasks; approved (size warning accepted: one unit; F03 blocked by readiness F-01) | `@ArunVijay-VS` |
