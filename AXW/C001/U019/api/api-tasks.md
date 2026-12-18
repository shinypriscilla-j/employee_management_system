# API Tasks — Book a Meeting Room

| | |
|---|---|
| **Project** | AXW — axworks3 |
| **Capability** | AXW-C001 — Features |
| **Unit** | AXW-C001-U019 — book-meeting-room |
| **Story** | As an office employee, I want to book one of the office's three meeting rooms myself for a date and time, so that I can be sure the room is mine without double-bookings or asking the office team (requirements § 1) |
| **Type** | API + UI — the UI side is in ui-tasks.md |
| **Repo** | ArunVijay-VS/room_booker_api @ AXW-C001-U019-api · Python 3.12, FastAPI, pytest (DD-01) · layout not recorded — Files name the component only |
| **Depends on units** | None |
| **Built from** | requirements.md (d8e5a69) · api-design.md (v1.3.0) · contracts/openapi.yaml (1984f1c) |
| **Status** | Approved |
| **Approved by** | `@ArunVijay-VS`, 2026-12-18 |

## Summary

Builds `GET /rooms` and `POST /bookings`, with every booking check, the overlap lock, logging and audit.
9 development tasks in 5 stages. Nothing blocked.
Size: warning — 15 error codes and 38 decision-table rows across the unit (more than about 8 and 15). The count of 16 development tasks passes. The user chose to go ahead as one unit.

> **How to read this.** Work the phases in order. In Development, each task is one commit with two subtasks to
> tick: Build and Unit test. Tasks in the same stage can run in parallel. Code review and Shoulder check are done
> once, for the whole unit.

## Build order

| Stage | Tasks |
|---|---|
| 1 | B01 |
| 2 | B02 · B03 · B07 |
| 3 | B04 · B05 · B06 |
| 4 | B08 |
| 5 | B09 |

## Error codes

| Code | Status | When | Message |
|---|---|---|---|
| `RBK-4001` | 400 | Room, date, start time, end time or number of people missing, `null` or unreadable, or the room is unknown; or the body is not a JSON object (AC-12) | "Please choose a room, a date, a start time and an end time, and enter the number of people." |
| `RBK-4221` | 422 | Name missing, `null`, empty or only spaces (BR-10, AC-03, AC-12) | "Please enter your name." |
| `RBK-4222` | 422 | Name longer than 50 characters after trimming (BR-10, AC-03) | "The name can be up to 50 characters." |
| `RBK-4223` | 422 | `attendeeCount` less than 1 (BR-06, AC-03) | "At least 1 person must attend." |
| `RBK-4224` | 422 | `attendeeCount` more than the room's seats (BR-06, AC-03, AC-06) | "`<Room name>` holds up to `<seats>` people." – e.g. "Room A holds up to 4 people." |
| `RBK-4225` | 422 | `meetingDate` before today, Asia/Kolkata (BR-07, BR-09, AC-03) | "That date has passed." |
| `RBK-4226` | 422 | `meetingDate` more than 30 days after today (BR-07, AC-03) | "You can book up to 30 days ahead." |
| `RBK-4227` | 422 | `startTime` or `endTime` minutes not `00` or `30` (BR-03, AC-03, AC-06) | "The meeting must start and end on the hour or half hour." |
| `RBK-4228` | 422 | `startTime` or `endTime` before 09:00 or after 18:00 (BR-02, AC-03) | "The meeting must be between 9:00 am and 6:00 pm." |
| `RBK-4229` | 422 | `endTime` equal to or before `startTime` (BR-04, AC-03) | "The end time must be after the start time." |
| `RBK-42210` | 422 | More than 3 hours between `startTime` and `endTime` (BR-05, AC-03, AC-06) | "A booking can be at most 3 hours." |
| `RBK-42211` | 422 | `meetingDate` is today and `startTime` is earlier than the current Asia/Kolkata time to the minute (BR-08, BR-09, AC-03, AC-07) | "That time has already started." |
| `RBK-4091` | 409 | Overlaps an existing booking of the same room, including one recorded a moment earlier by a simultaneous request (BR-01, BR-11, AC-04, AC-05) | "The room is already booked for part of that time." |
| `RBK-5001` | 500 | Unexpected failure while booking (FR-06, AC-08) | "We couldn't book the room right now, please try again." |
| `RBK-5002` | 500 | Unexpected failure while listing rooms (FR-01, AC-13) | "We couldn't load the rooms right now, please try again." |

## Not needed for this unit

- Authentication — None, no sign-in (API § 1, OUT-04).
- Rate limit — None (API § 1).
- Idempotency key — `POST /bookings` is not idempotent; a repeat is refused with `RBK-4091` (API § 1).
- Database tables — N/A, bookings are kept in memory (API § 6).
- Downstream and third-party calls — None (API § 7, § 9).
- Metrics and alarms — N/A, not deployed (API § 8).

## 1 · Development

#### B01 Add the contract models matching openapi.yaml
**Depends on:** none
**Covers:** FR-01, FR-02, FR-05
**Source:** API § 3–5 · contracts/openapi.yaml components.schemas
**Files:** the API's models module

- [ ] **Build**
  - Hand-write `Room`, `RoomListResponse`, `BookingResponse`, `ErrorDetail` and `ErrorResponse` with exactly the fields, types and required lists in openapi.yaml.
  - `ErrorResponse`: `errors` (at least one `ErrorDetail` of `code`, `message`, `field` or null), `correlationId`, `timestamp` (ISO 8601, UTC).
  - `CreateBookingRequest`: the six fields `roomId`, `meetingDate`, `startTime`, `endTime`, `bookerName`, `attendeeCount`, each optional and nullable, with no enum, format, pattern or type enforced.
  - Hold the 15 codes and their messages from Error codes in one place.
  - Never let the framework's automatic request validation refuse `POST /bookings` (DD-07).
- [ ] **Unit test** — unit tests for the models
  - The response models serialise to the openapi.yaml examples `rooms`, `booked`, `noRoomNoName` (400) and `severalProblems` (422).
  - A body with every field missing, every field `null`, or `attendeeCount` `"six"` is accepted by `CreateBookingRequest`.

#### B02 Add the room config and the office clock
**Depends on:** B01
**Covers:** FR-01, BR-09, AC-01, AC-07
**Source:** API § 6, § 11, § 12 · DD-04, DD-07
**Files:** the room config file and the office clock component

- [ ] **Build**
  - Rooms come from a config file in the repo: `room-a` "Room A" 4 seats, `room-b` "Room B" 8 seats, `room-c` "Room C" 12 seats, in that order.
  - Office "today" and "now" are worked out from the server clock in Asia/Kolkata, never from the client.
  - When `OFFICE_CLOCK_OVERRIDE` is set (e.g. `2026-12-17T10:00`, Asia/Kolkata), it fixes "now".
  - When the config can't be read, the error reaches B04 (which returns `RBK-5002`).
- [ ] **Unit test** — unit tests for the room config and the clock
  - The rooms are returned in order, with their seats.
  - With `OFFICE_CLOCK_OVERRIDE=2026-12-17T10:00`, today is 17 Dec 2026 and now is 10:00.
  - With the process time zone set to UTC (04:30), now is still 10:00 Asia/Kolkata (AC-07).

#### B03 Add correlation IDs, request logging, CORS and the fault response
**Depends on:** B01
**Covers:** FR-02, FR-06, AC-08, `RBK-5001`
**Source:** API § 3 Headers · § 8 Log points 1, 4, 5 and mandatory fields · § 10 · DD-06
**Files:** the API's app setup and middleware

- [ ] **Build**
  - Read `X-Correlation-ID`, or create one when it is missing. Return it in the response header and in every `ErrorResponse.correlationId`.
  - Request In is logged at INFO (correlation ID, method, path, timestamp). Response Out is logged at INFO (correlation ID, status code, duration).
  - Every log entry goes to stdout with `timestamp`, `level`, `correlationId`, `service` = `room_booker_api`, `environment` = `local`, `endpoint`, `statusCode`, `durationMs` and `message`.
  - CORS allows only the origins in `ALLOWED_ORIGINS` (default `http://localhost:5173`), the methods `GET`, `POST` and `OPTIONS`, and the headers `Content-Type` and `X-Correlation-ID`.
  - Any unexpected failure in `POST /bookings` → 500 `RBK-5001`, field null. It is logged at ERROR with the exception type and stack trace, and nothing is booked.
  - Never log full request or response bodies.
- [ ] **Unit test** — unit tests for the middleware
  - A missing header → a generated ID appears in both the header and the body. A given header is echoed back.
  - A preflight from `http://localhost:5173` is allowed. One from another origin is refused.

#### B04 Return the rooms from GET /rooms
**Depends on:** B02, B03
**Covers:** FR-01, AC-01, AC-13, `RBK-5002`
**Source:** API § 2–5 · contracts/openapi.yaml `/rooms`
**Files:** the rooms route

- [ ] **Build**
  - `GET /api/v1/rooms` → 200 `RoomListResponse`, with the rooms in config order.
  - Anyone may call it, without sign-in (OUT-04).
  - When the rooms can't be loaded → 500 `RBK-5002`, field null, logged at ERROR with the exception type and stack trace.
- [ ] **Unit test** — unit tests for `GET /rooms`

  | Case | Given | When | Then | Covers |
  |---|---|---|---|---|
  | Rooms offered | Setup | `GET /rooms` | 200, exactly Room A 4, Room B 8, Room C 12 | AC-01 |
  | Rooms can't be loaded | Room config unreadable | `GET /rooms` | 500, `errors` = [`RBK-5002`] | AC-13 |

#### B05 Check the body, the required fields, the name and the number of people
**Depends on:** B01, B02
**Covers:** FR-03, BR-06, BR-10, AC-12, `RBK-4001`, `RBK-4221`, `RBK-4222`, `RBK-4223`, `RBK-4224`
**Source:** API § 3 `CreateBookingRequest` · § 5 steps 0–2
**Files:** the booking checks component

- [ ] **Build**
  - A body that isn't a JSON object (empty, not JSON, or a JSON array, string or number) → only `RBK-4001`, field null. Nothing else is checked.
  - When `roomId`, `meetingDate`, `startTime`, `endTime` or `attendeeCount` is missing, `null` or unreadable → one `RBK-4001` entry for the whole request, field null.
    - Unreadable means an unknown room, a date not in `YYYY-MM-DD`, a time not in 24-hour `HH:MM`, or a number of people that isn't whole.
  - `bookerName` has the spaces at its start and end removed. A missing or `null` name counts as empty.
  - An empty trimmed name → `RBK-4221`. Over 50 characters → `RBK-4222`. Field `bookerName` in both cases.
  - A readable `attendeeCount` below 1 → `RBK-4223`, field `attendeeCount`.
  - When `attendeeCount` and `roomId` are readable and the count is above the room's `seatCount` → `RBK-4224`, field `attendeeCount`. The message carries that room's name and seats.
  - Every problem is collected, and each code is added at most once. Checking goes on after a problem.
- [ ] **Unit test** — unit tests for the booking checks
  - Each refusal in Build → its code and field.
  - Name length: 50 characters accepted, 51 → `RBK-4222`.
  - Room A: 4 people accepted. 5 → `RBK-4224` "Room A holds up to 4 people.".
  - `attendeeCount` `"six"` or `2.5` → `RBK-4001`.
  - Two fields missing → only one `RBK-4001`.

#### B06 Check the date and time rules
**Depends on:** B01, B02
**Covers:** FR-03, BR-02, BR-03, BR-04, BR-05, BR-07, BR-08, BR-09, `RBK-4225`, `RBK-4226`, `RBK-4227`, `RBK-4228`, `RBK-4229`, `RBK-42210`, `RBK-42211`
**Source:** API § 3 `meetingDate`, `startTime`, `endTime` · § 5 step 2
**Files:** the booking checks component

- [ ] **Build**
  - Each rule below is checked only when its fields are readable. Weekend dates are allowed.
  - Dates, against office today:
    - Before today → `RBK-4225`.
    - More than 30 days after today → `RBK-4226`.
    - Field `meetingDate` in both cases.
  - When `startTime` or `endTime` has minutes other than `00` or `30` → `RBK-4227`, added once.
  - When `startTime` or `endTime` is before 09:00 or after 18:00 → `RBK-4228`, added once.
  - `endTime` equal to or before `startTime` → `RBK-4229`, field `endTime`. In that case `RBK-42210` is not checked.
  - `endTime` more than 3 hours after `startTime` → `RBK-42210`, field `endTime`.
  - `meetingDate` is today and `startTime` is earlier than office now, to the minute → `RBK-42211`, field `startTime`. It is not checked when `RBK-4225` applies.
- [ ] **Unit test** — unit tests for the booking checks
  - Each refusal in Build → its code.
  - Accepted at the boundary: start 09:00, end 18:00, exactly 3 hours, today + 30 days, and today starting exactly now.
  - 18:30–17:00 → `RBK-4228` and `RBK-4229` only, without `RBK-42210`.

#### B07 Add the in-memory booking store with one lock
**Depends on:** B01
**Covers:** FR-04, FR-05, BR-01, BR-11, `RBK-4091`
**Source:** API § 5 step 4 · § 6 · § 11 · DD-02, DD-03
**Files:** the booking store component

- [ ] **Build**
  - Bookings are kept in memory while the API runs. A restart empties them.
  - Under one lock, look for a booking of the same room on the same date where existing start < new end and new start < existing end.
  - If one is found → a conflict (`RBK-4091`), and nothing is stored.
  - Otherwise assign the next booking number (`BK-` + a 6-digit running number from `BK-000001`, never reused) and store the booking, both inside the same lock.
  - The API runs as one process with one worker.
- [ ] **Unit test** — unit tests for the store
  - Numbers are given out in order: `BK-000001`, then `BK-000002`.
  - Two threads store Room C, 18 Dec 2026, 14:00–15:00 at the same moment → exactly one is stored, and the other gets the conflict.

#### B08 Book a room with POST /bookings
**Depends on:** B03, B05, B06, B07
**Covers:** FR-02, FR-03, FR-04, FR-05, FR-06, AC-02, AC-03, AC-04, AC-05, AC-06, AC-07, AC-08, AC-12, BR-01–BR-11, every `RBK-4…` code, `RBK-4091`, `RBK-5001`
**Source:** API § 2–5 · contracts/openapi.yaml `/bookings`
**Files:** the bookings route

- [ ] **Build**
  - `POST /api/v1/bookings`. Anyone may call it, without sign-in (OUT-04).
  - The B05 and B06 checks run on the raw body. No schema check runs first.
  - If any problem is found → every entry is returned together: 400 when `RBK-4001` is among them, otherwise 422. Nothing is booked.
  - If no problem is found, store the booking (B07). A conflict → 409 `RBK-4091`, field null, and nothing is booked.
  - Stored → 201 `BookingResponse` with `bookingNumber`, `roomId`, `roomName`, `meetingDate`, `startTime`, `endTime`, the trimmed `bookerName`, and `attendeeCount`.
  - Any unexpected failure → 500 `RBK-5001` (B03).
- [ ] **Unit test** — unit tests for `POST /bookings`
  - **Given** the Setup: `OFFICE_CLOCK_OVERRIDE=2026-12-17T10:00`, and Room B booked on 18 Dec 2026 from 10:00 to 11:00. Each Booked row starts from the Setup.
  - **When** a `POST /bookings` is sent with the row's values. Name "Employee 1" and 6 people unless the row says otherwise.

  | Input | Result | Covers |
  |---|---|---|
  | Room C, 18 Dec 2026, 10:00–11:00 | 201, all eight fields; `bookingNumber` matches `BK-` + 6 digits | AC-02 |
  | Room C, 18 Dec 2026, 17:30–18:00 | 201 | AC-03/Last half hour of the day, BR-02 |
  | Room C, 18 Dec 2026, 10:00–10:30 | 201 | AC-03/Shortest meeting, BR-04 |
  | Room C, 18 Dec 2026, 09:00–12:00 | 201 | AC-03/Exactly 3 hours, BR-05 |
  | Room A, 18 Dec 2026, 10:00–11:00, 4 people | 201 | AC-03/People equal to the seats, BR-06 |
  | Room C, 16 Jan 2027, 10:00–11:00 | 201 | AC-03/Last day of the window, BR-07 |
  | Room C, 17 Dec 2026, 10:00–10:30 | 201 | AC-03/Today, starting now, BR-08 |
  | Room C, 19 Dec 2026, 10:00–11:00 | 201 | AC-03/Weekend day, BR-02 |
  | Room C, 18 Dec 2026, 10:00–11:00, a 50-character name | 201 | AC-03/Name of 50 characters, BR-10 |
  | Room C, 18 Dec 2026, 10:00–11:00, name "  Employee 1  " | 201, `bookerName` "Employee 1" | AC-03/Name with spaces around it, BR-10 |
  | Room B, 18 Dec 2026, 11:00–12:00, 4 people | 201 | AC-04/Starts as the existing booking ends, BR-01 |
  | Room B, 18 Dec 2026, 09:30–10:00, 4 people | 201 | AC-04/Ends as the existing booking starts, BR-01 |
  | Room A, 18 Dec 2026, 10:00–11:00, 4 people | 201 | AC-04/Same slot, different room, BR-01 |

  **Refused** — each response has `errors` holding exactly the codes listed, in any order. Nothing is booked, and the Setup booking is unchanged.

  | Input | Status · Code | Covers |
  |---|---|---|
  | Room C, 18 Dec 2026, 17:30–18:30 | 422 · `RBK-4228` | AC-03/Ends after office hours, BR-02 |
  | Room C, 18 Dec 2026, 08:30–09:30 | 422 · `RBK-4228` | AC-03/Starts before office hours, BR-02 |
  | Room C, 18 Dec 2026, 10:15–11:00 | 422 · `RBK-4227` | AC-03/Not on the hour or half hour, BR-03 |
  | Room C, 18 Dec 2026, 10:00–10:00 | 422 · `RBK-4229` | AC-03/End equals start, BR-04 |
  | Room C, 18 Dec 2026, 11:00–10:00 | 422 · `RBK-4229` | AC-03/End before start, BR-04 |
  | Room C, 18 Dec 2026, 09:00–12:30 | 422 · `RBK-42210` | AC-03/Longer than 3 hours, BR-05 |
  | Room A, 18 Dec 2026, 10:00–11:00, 5 people | 422 · `RBK-4224` | AC-03/People over the seats, BR-06 |
  | Room C, 18 Dec 2026, 10:00–11:00, 0 people | 422 · `RBK-4223` | AC-03/No people, BR-06 |
  | Room C, 16 Dec 2026, 10:00–11:00 | 422 · `RBK-4225` | AC-03/Date has passed, BR-07 |
  | Room C, 17 Jan 2027, 10:00–11:00 | 422 · `RBK-4226` | AC-03/Beyond the window, BR-07 |
  | Room C, 17 Dec 2026, 09:30–10:30 | 422 · `RBK-42211` | AC-03/Today, already started, BR-08 |
  | Room C, 18 Dec 2026, 10:00–11:00, name "" | 422 · `RBK-4221` | AC-03/Name empty, BR-10 |
  | Room C, 18 Dec 2026, 10:00–11:00, name "   " | 422 · `RBK-4221` | AC-03/Name only spaces, BR-10 |
  | Room C, 18 Dec 2026, 10:00–11:00, a 51-character name | 422 · `RBK-4222` | AC-03/Name of 51 characters, BR-10 |
  | Room B, 18 Dec 2026, 10:30–11:30, 4 people | 409 · `RBK-4091` | AC-04/Overlaps part of the existing booking, BR-01 |
  | Room B, 18 Dec 2026, 10:00–11:00, 4 people | 409 · `RBK-4091` | AC-04/Same slot as the existing booking, BR-01 |
  | Room A, 18 Dec 2026, 10:15–14:00 | 422 · `RBK-4227`, `RBK-42210`, `RBK-4224` | AC-06, BR-03, BR-05, BR-06 |
  | Room C, 17 Dec 2026, 09:30–10:30, API process time zone UTC | 422 · `RBK-42211` | AC-07, BR-09 |
  | `roomId` null | 400 · `RBK-4001` | AC-12/No room |
  | `meetingDate` null | 400 · `RBK-4001` | AC-12/No date |
  | `startTime` null | 400 · `RBK-4001` | AC-12/No start time |
  | `endTime` null | 400 · `RBK-4001` | AC-12/No end time |
  | `attendeeCount` null | 400 · `RBK-4001` | AC-12/No number of people |
  | `roomId` null, `bookerName` "" | 400 · `RBK-4001`, `RBK-4221` | AC-12/No room and no name |

  | Case | Given | When | Then | Covers |
  |---|---|---|---|---|
  | Simultaneous booking | Room C free on 18 Dec 2026, 14:00–15:00 | Employee 1 and Employee 2 send Room C, 18 Dec 2026, 14:00–15:00 at the same moment | Exactly one gets 201; the other gets 409 `RBK-4091`; one booking is stored | AC-05, BR-11 |
  | Fault | The store raises an error | Room C, 18 Dec 2026, 10:00–11:00, "Employee 1", 6 | 500 `RBK-5001`; nothing booked | AC-08, FR-06 |

#### B09 Log validation, bookings, overlap refusals and the audit trail
**Depends on:** B04, B08
**Covers:** FR-03, FR-04, FR-05, every `RBK-4…` code, `RBK-4091`
**Source:** API § 8 Log points 2, 3, 6 · Must NOT Be Logged · § 10 Sensitive Data
**Files:** the bookings route and logging setup

- [ ] **Build**
  - Request Validation: each code returned is logged at WARN with its field, and no field values.
  - Booking recorded: logged at INFO with the booking number, room, date, start time and end time.
  - Overlap refused: logged at WARN with `RBK-4091`, room, date, start time and end time.
  - Audit Trail: logged at INFO when a booking is created, with the booking number, room, date, times and timestamp. There is no actor (OUT-04).
  - Never log `bookerName`, whether in a request, a response or an error.
- [ ] **Unit test** — unit tests for logging
  - AC-06 request → exactly three WARN entries: `RBK-4227`, `RBK-42210` and `RBK-4224`.
  - AC-02 request → one recorded entry and one audit entry. No log line contains "Employee 1".
  - Overlap → one WARN `RBK-4091` entry.

## 2 · Unit test

- [ ] The full unit-test suite passes in one run.
- [ ] Every AC and decision-table row in Coverage has a passing unit test.

## 3 · Code review

| # | Check | Source | ✓ |
|---|---|---|---|
| 1 | `GET /rooms` and `POST /bookings` match their method, path, request and response | API § 2–4 · contracts/openapi.yaml | [ ] |
| 2 | Every error code is produced with the exact code and status, and nothing is booked on a refusal | API § 5 | [ ] |
| 3 | No schema check refuses `POST /bookings` first: a missing, `null` or wrong-type field gives `RBK-4001` | API § 3 · DD-07 | [ ] |
| 4 | Anyone may call both operations without sign-in; CORS allows only `ALLOWED_ORIGINS` | API § 3 Headers · § 10 | [ ] |
| 5 | Every log point is written at its level, with the mandatory fields | API § 8 | [ ] |
| 6 | `bookerName` is never logged, and no full request or response body is logged | API § 8 Must NOT Be Logged · § 10 | [ ] |
| 7 | Every booking created is audited (no actor) | API § 8 Audit Trail | [ ] |
| 8 | The overlap check and the save run under one lock, in a single process | API § 5 step 4 · § 11 | [ ] |
| 9 | Nothing out of scope is built: seeing, cancelling or repeating bookings; sign-in; emails; room admin | requirements § 2 Out | [ ] |
| 10 | Every Development task has its unit tests in the same commit | § 1 | [ ] |

**Reviewed by:** — · **Date:** —

## 4 · Shoulder check (manual)

| AC | Show | Expect | ✓ |
|---|---|---|---|
| AC-01 Rooms offered | `GET /rooms` | Room A 4, Room B 8, Room C 12 | [ ] |
| AC-02 Booking confirmed | Book Room C, 18 Dec 2026, 10:00–11:00, "Employee 1", 6 | 201 with a booking number and the details | [ ] |
| AC-03 Booking rules | 17:30–18:30 and 10:15–11:00 for Room C, 18 Dec 2026 | 422 `RBK-4228`; 422 `RBK-4227` | [ ] |
| AC-04 No double-booking | Room B, 18 Dec 2026, 10:30–11:30 | 409 `RBK-4091`; the existing booking unchanged | [ ] |
| AC-05 Simultaneous booking | Two requests for Room C, 18 Dec 2026, 14:00–15:00 at once | One 201, one 409 `RBK-4091` | [ ] |
| AC-06 Several problems | Room A, 18 Dec 2026, 10:15–14:00, 6 | 422 `RBK-4227`, `RBK-42210`, `RBK-4224` together | [ ] |
| AC-07 Office time | Room C, 17 Dec 2026, 09:30–10:30, with the server process in UTC | 422 `RBK-42211` | [ ] |
| AC-08 Fault | Booking with the store failing | 500 `RBK-5001`; nothing booked | [ ] |
| AC-12 Incomplete form | No room and name "" | 400 `RBK-4001` and `RBK-4221` | [ ] |
| AC-13 Rooms can't be loaded | `GET /rooms` with the room config unreadable | 500 `RBK-5002` | [ ] |

**Checked by:** — · **With developer:** — · **Date:** —

## Coverage

| Requirement | Built by | Unit tested by | Shoulder check |
|---|---|---|---|
| FR-01 Rooms offered | B01, B02, B04 | B02, B04 | — |
| FR-02 Request a booking | B01, B03, B08 | B08 | — |
| FR-03 Refuse with every reason | B05, B06, B08, B09 | B05, B06, B08 | — |
| FR-04 No overlap | B07, B08, B09 | B07, B08 | — |
| FR-05 Record and confirm | B01, B07, B08, B09 | B07, B08 | — |
| FR-06 Try-again on a fault | B03, B08 | B08 | — |
| AC-01 Rooms offered | B04 | B04 | ✓ |
| AC-02 Booking confirmed | B08 | B08 | ✓ |
| AC-03 Booking rules (23 rows) | B05, B06, B08 | B08 | ✓ |
| AC-04 No double-booking (5 rows) | B07, B08 | B08 | ✓ |
| AC-05 Simultaneous booking | B07, B08 | B07, B08 | ✓ |
| AC-06 Several problems | B05, B06, B08 | B08 | ✓ |
| AC-07 Office time | B02, B06 | B02, B08 | ✓ |
| AC-08 Fault | B03, B08 | B08 | ✓ |
| AC-12 Incomplete form (6 rows) | B05, B08 | B05, B08 | ✓ |
| AC-13 Rooms can't be loaded | B04 | B04 | ✓ |
| BR-01 No double-booking | B07 | B08 | — |
| BR-02 Office hours | B06 | B06, B08 | — |
| BR-03 Half-hour slots | B06 | B08 | — |
| BR-04 End after start | B06 | B06, B08 | — |
| BR-05 Three hours at most | B06 | B06, B08 | — |
| BR-06 Room size | B05 | B05, B08 | — |
| BR-07 Booking window | B06 | B06, B08 | — |
| BR-08 Not already started | B06 | B06, B08 | — |
| BR-09 Office local time | B02, B06 | B02, B08 | — |
| BR-10 Name required | B05 | B05, B08 | — |
| BR-11 First come, first served | B07 | B07, B08 | — |
| `RBK-4001` | B05, B08, B09 | B05, B08 | — |
| `RBK-4221` · `RBK-4222` · `RBK-4223` · `RBK-4224` | B05, B08, B09 | B05, B08, B09 | — |
| `RBK-4225` · `RBK-4226` · `RBK-4227` · `RBK-4228` · `RBK-4229` · `RBK-42210` · `RBK-42211` | B06, B08, B09 | B06, B08, B09 | — |
| `RBK-4091` | B07, B08, B09 | B08, B09 | — |
| `RBK-5001` | B03, B08 | B08 | — |
| `RBK-5002` | B04 | B04 | — |

Awaiting QA validation: contract tests of `GET /rooms` and `POST /bookings` against contracts/openapi.yaml.

All requirements built and unit tested ✓

## Change log

| Date | Change | By |
|---|---|---|
| 2026-12-18 | v1 — initial tasks; approved (size warning accepted: one unit) | `@ArunVijay-VS` |
