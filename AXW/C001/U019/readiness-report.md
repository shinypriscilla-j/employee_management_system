# Readiness – AXW-C001-U019 book-meeting-room

**Not ready**: 2 blocker · 1 major · 4 minor
There are two blockers. First, when any field is missing, `POST /bookings` sends back only `RBK-4001`, which hides the other reasons for the refusal, but Q-02 says every problem is shown at once. Second, the mock-up's "Booking…" state locks the form fields, and ui-design.md §5 does not.

| | |
|---|---|
| **Type** | API + UI |
| **API target repo** | ArunVijay-VS/room_booker_api @ AXW-C001-U019-api |
| **UI target repo** | ArunVijay-VS/room_booker_ui @ AXW-C001-U019-ui |
| **Date** | 2026-12-18 |
| **Checked by** | `@ArunVijay-VS` |
| **Status** | designed, unchanged · signal `blocking` |
| **Model** | spec review: opus |
| **Documents** | [intent.md](https://github.com/shinypriscilla-j/employee_management_system/blob/3bdba733b17711e9e46e59a6f3a95c0935945342/AXW/C001/U019/intent.md) · [requirements.md](https://github.com/shinypriscilla-j/employee_management_system/blob/96d0513f725683f322519b4322710c3403db43a8/AXW/C001/U019/requirements.md) · [api-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/d21c5d49b29a269d21eed45a824c3f03a0ee5472/AXW/C001/U019/api/api-design.md) · [openapi.yaml](https://github.com/shinypriscilla-j/employee_management_system/blob/23ae2c9098495c551bc86b0cd55734edc1340149/AXW/C001/U019/contracts/openapi.yaml) · [ui-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/6f581add0bb1d18cb757e54bd6e8d3cba5c9d4d9/AXW/C001/U019/ui/ui-design.md) · [screens.html](https://github.com/shinypriscilla-j/employee_management_system/blob/56943b9d01438303e9aa3d6b5be7198c80837de6/AXW/C001/U019/contracts/screens.html) |

## Findings

| ID | Severity | Problem | Where | Fix by |
|---|---|---|---|---|
| F-01 | blocker | If any field is missing, the API sends back only `RBK-4001` with HTTP 400 and skips the rule checks, so a request with no room and an empty name never shows "Please enter your name." (BR-10); FR-03 and Q-02 say every problem is shown at once, and no answered clarification allows this. | api-design.md §5 "How a POST /bookings request is checked" step 1; openapi.yaml `createBooking` description | ba-unit-requirements |
| F-02 | blocker | In the mock-up's "Booking…" state the Room select is disabled and the other five fields are read-only, while UI §5 Loading (`POST /bookings` in progress) disables only Book and Clear and says the fields keep their values. | contracts/screens.html `render()` (booking state); ui-design.md §5 Loading | mockup owner |
| F-03 | major | No AC or BR asks for `RBK-4001` (incomplete form), `RBK-5002` (rooms could not load) or the Room list fault panel; they trace only to the design decisions DD-05 and D-003. | api-design.md §5 Error Code Reference; ui-design.md §4 Room list fault | ba-unit-requirements |
| F-04 | minor | AC-05 says the refused employee is told the room "is already booked for that time", while AC-04 and `RBK-4091` say "already booked for part of that time". | requirements.md §4 AC-05 | ba-unit-requirements |
| F-05 | minor | Intent BR-11 says the other person is told the room is "already taken", while requirements.md BR-11, AC-05 and the design say "already booked". | intent.md Business Rules BR-11 | ba-unit-intent |
| F-06 | minor | The mock-up shows text that is not in UI §4 Content and Components: a "Room Booker" brand label, the lede "Choose a room and a time. No sign-in needed.", and a "Choose a room" placeholder option. | contracts/screens.html `<main>`, `fillRooms()`; ui-design.md §4 | mockup owner |
| F-07 | minor | The Request Validation log point and the UI §8 `POST /bookings` failure row name the rule codes only as the range "`RBK-4221` to `RBK-42211`", and the codes do not run in order (`RBK-4229` is followed by `RBK-42210`), so the codes in between are linked by reading, not by ID. | api-design.md §8 Log Points (Request Validation); ui-design.md §8 | architect-unit-design |

## Completeness

All required documents are present and filled in.

## Traceability

**Scope → FR** — from each FR's From cell

| IN | Scope item | FR | Result |
|---|---|---|---|
| IN-01 | Choose one of three rooms | FR-01 | ✓ |
| IN-02 | Date, start, end time | FR-02 | ✓ |
| IN-03 | Name and people, no sign-in | FR-02 | ✓ |
| IN-04 | Book and see confirmation | FR-05 | ✓ |
| IN-05 | Plain-English refusal reason | FR-03, FR-04 | ✓ |
| IN-06 | Friendly fault message, values kept | FR-06 | ✓ |
| IN-07 | Clear the form | FR-07 | ✓ |
| IN-08 | Phone and laptop | FR-02 | ✓ |
| IN-09 | Keyboard and screen reader | FR-02 | ✓ |
| IN-10 | Plain English, no codes | FR-03, FR-06 | ✓ |
| IN-11 | Fixed room list with seats | FR-01 | ✓ |

**Functional requirements**

| FR | API | UI | Result |
|---|---|---|---|
| FR-01 | GET /rooms (§2) · RoomListResponse (§4) | Screen 1 Room select (§4) | ✓ |
| FR-02 | POST /bookings (§2) · CreateBookingRequest (§3) | Screen 1 (§4) · Responsive (§6) · Accessibility (§7) | ✓ |
| FR-03 | Check step 2 (§5) · RBK-4221…RBK-42211 (§5) | Problem list (§4) · Error (§5) | ✗ F-01 |
| FR-04 | Check step 3 lock (§5) · RBK-4091 (§5) | Problem list (§4) · Error (§5) | ✓ |
| FR-05 | BookingResponse 201 (§4) | Confirmation (§4) · Success (§5) | ✓ |
| FR-06 | RBK-5001 (§5) | Error 500 (§5) | ✓ |
| FR-07 | – | Clear (§4) | ✓ |

**Acceptance criteria** — one row per AC, or per decision-table case

| AC | Case | API | UI | Mock-up | Result |
|---|---|---|---|---|---|
| AC-01 | – | RoomListResponse (§4) | Room select (§4) | Form | ✓ |
| AC-02 | – | BookingResponse 201 (§4) | Confirmation (§4) · Success (§5) | Booked (AC-02) | ✓ |
| AC-03 | Last half hour of the day | endTime (§3) · 201 (§4) | Success (§5) | Booked (AC-02) | ✓ |
| AC-03 | Ends after office hours | RBK-4228 · endTime (§3) | Error (§5) | Refused (AC-06) | ✓ |
| AC-03 | Starts before office hours | RBK-4228 · startTime (§3) | Error (§5) | Refused (AC-06) | ✓ |
| AC-03 | Not on the hour or half hour | RBK-4227 · startTime (§3) | Error (§5) | Refused (AC-06) | ✓ |
| AC-03 | Shortest meeting | endTime (§3) · 201 (§4) | Success (§5) | Booked (AC-02) | ✓ |
| AC-03 | End equals start | RBK-4229 · endTime (§3) | Error (§5) | Refused (AC-06) | ✓ |
| AC-03 | End before start | RBK-4229 · endTime (§3) | Error (§5) | Refused (AC-06) | ✓ |
| AC-03 | Exactly 3 hours | endTime (§3) · 201 (§4) | Success (§5) | Booked (AC-02) | ✓ |
| AC-03 | Longer than 3 hours | RBK-42210 · endTime (§3) | Error (§5) | Refused (AC-06) | ✓ |
| AC-03 | People equal to the seats | attendeeCount (§3) · 201 (§4) | Success (§5) | Booked (AC-02) | ✓ |
| AC-03 | People over the seats | RBK-4224 · attendeeCount (§3) | Error (§5) | Refused (AC-06) | ✓ |
| AC-03 | No people | RBK-4223 · attendeeCount (§3) | Error (§5) | Refused (AC-06) | ✓ |
| AC-03 | Date has passed | RBK-4225 · meetingDate (§3) | Error (§5) | Refused (AC-06) | ✓ |
| AC-03 | Last day of the window | meetingDate (§3) · 201 (§4) | Success (§5) | Booked (AC-02) | ✓ |
| AC-03 | Beyond the window | RBK-4226 · meetingDate (§3) | Error (§5) | Refused (AC-06) | ✓ |
| AC-03 | Today, starting now | startTime (§3) · 201 (§4) | Success (§5) | Booked (AC-02) | ✓ |
| AC-03 | Today, already started | RBK-42211 · startTime (§3) | Error (§5) | Refused (AC-06) | ✓ |
| AC-03 | Weekend day | meetingDate (§3) · 201 (§4) | Success (§5) | Booked (AC-02) | ✓ |
| AC-03 | Name empty | RBK-4221 · bookerName (§3) | Error (§5) | Name missing (AC-03) | ✓ |
| AC-03 | Name only spaces | RBK-4221 · bookerName (§3) | Error (§5) | Name missing (AC-03) | ✓ |
| AC-03 | Name of 50 characters | bookerName (§3) · 201 (§4) | Success (§5) | Booked (AC-02) | ✓ |
| AC-03 | Name of 51 characters | RBK-4222 · bookerName (§3) | Error (§5) | Refused (AC-06) | ✓ |
| AC-03 | Name with spaces around it | bookerName trimmed (§4) | Confirmation (§4) · Edge Cases (§5) | Booked (AC-02) | ✓ |
| AC-04 | Starts as the existing booking ends | Check step 3 (§5) · 201 (§4) | Success (§5) | Booked (AC-02) | ✓ |
| AC-04 | Ends as the existing booking starts | Check step 3 (§5) · 201 (§4) | Success (§5) | Booked (AC-02) | ✓ |
| AC-04 | Overlaps part of the existing booking | RBK-4091 (§5) | Error (§5) | Already booked (409) | ✓ |
| AC-04 | Same slot as the existing booking | RBK-4091 (§5) | Error (§5) | Already booked (409) | ✓ |
| AC-04 | Same slot, different room | Check step 3 (§5) · 201 (§4) | Success (§5) | Booked (AC-02) | ✓ |
| AC-05 | – | RBK-4091 · lock (§5) · single process (§11) | Edge Cases (§5) | Already booked (409) | ◐ F-04 |
| AC-06 | – | RBK-4227 · RBK-42210 · RBK-4224 (§5) | Problem list (§4) · Edge Cases (§5) | Refused (AC-06) | ✓ |
| AC-07 | – | RBK-42211 (§5) · Asia/Kolkata constraint (§11) | Edge Cases (§5) | Refused (AC-06) | ✓ |
| AC-08 | – | RBK-5001 (§5) | Error 500 (§5) | Fault (500) | ✓ |
| AC-09 | After a refusal | – | Clear (§4) | Clear handler | ✓ |
| AC-09 | After a confirmation | – | Clear (§4) | Clear handler | ✓ |
| AC-10 | Smallest phone | – | Mobile (§6) | One-column layout | ✓ |
| AC-10 | Laptop | – | Desktop (§6) | ≥600px layout | ✓ |
| AC-11 | – | – | Accessibility (§7) · Problem list / Confirmation roles (§4) | role=alert / role=status, labels | ✓ |

**Business rules**

| BR | Rule | Enforced by | Result |
|---|---|---|---|
| BR-01 | No double-booking | API: check step 3 lock (§5) · RBK-4091 · UI: Error (§5) | ✓ |
| BR-02 | Office hours only | API: startTime / endTime (§3) · RBK-4228 | ✓ |
| BR-03 | Half-hour slots | API: startTime / endTime (§3) · RBK-4227 | ✓ |
| BR-04 | End after start | API: endTime (§3) · RBK-4229 | ✓ |
| BR-05 | Three hours at most | API: endTime (§3) · RBK-42210 | ✓ |
| BR-06 | Room size | API: attendeeCount (§3) · RBK-4223 · RBK-4224 | ✓ |
| BR-07 | Booking window | API: meetingDate (§3) · RBK-4225 · RBK-4226 | ✓ |
| BR-08 | Not already started | API: startTime (§3) · RBK-42211 | ✓ |
| BR-09 | Office local time (Asia/Kolkata) | API: Constraint Technology (§11) · UI: Edge Cases device clock (§5) | ✓ |
| BR-10 | Name required, 1–50 trimmed | API: bookerName (§3) · RBK-4221 · RBK-4222 | ✓ |
| BR-11 | First come, first served | API: check step 3 lock (§5) · Constraint Data (§11) · RBK-4091 | ◐ F-05 |

**Error codes**

All 15 codes are spelled identically in api-design.md §5 and in openapi.yaml (`ErrorDetail.code` enum and responses).

| Code | HTTP | Required by | In openapi.yaml | Log point (API §8) | UI state (UI §8) | Result |
|---|---|---|---|---|---|---|
| RBK-4001 | 400 | – | ✓ | Request Validation | POST /bookings failure | ✗ F-01 |
| RBK-4221 | 422 | BR-10, AC-03 | ✓ | Request Validation | POST /bookings failure | ◐ F-07 |
| RBK-4222 | 422 | BR-10, AC-03 | ✓ | Request Validation | POST /bookings failure | ◐ F-07 |
| RBK-4223 | 422 | BR-06, AC-03 | ✓ | Request Validation | POST /bookings failure | ◐ F-07 |
| RBK-4224 | 422 | BR-06, AC-03, AC-06 | ✓ | Request Validation | POST /bookings failure | ◐ F-07 |
| RBK-4225 | 422 | BR-07, BR-09, AC-03 | ✓ | Request Validation | POST /bookings failure | ◐ F-07 |
| RBK-4226 | 422 | BR-07, AC-03 | ✓ | Request Validation | POST /bookings failure | ◐ F-07 |
| RBK-4227 | 422 | BR-03, AC-03, AC-06 | ✓ | Request Validation | POST /bookings failure | ◐ F-07 |
| RBK-4228 | 422 | BR-02, AC-03 | ✓ | Request Validation | POST /bookings failure | ◐ F-07 |
| RBK-4229 | 422 | BR-04, AC-03 | ✓ | Request Validation | POST /bookings failure | ◐ F-07 |
| RBK-42210 | 422 | BR-05, AC-03, AC-06 | ✓ | Request Validation | POST /bookings failure | ◐ F-07 |
| RBK-42211 | 422 | BR-08, BR-09, AC-03, AC-07 | ✓ | Request Validation | POST /bookings failure | ◐ F-07 |
| RBK-4091 | 409 | BR-01, BR-11, AC-04, AC-05 | ✓ | Business Logic – Key Steps | POST /bookings failure | ✓ |
| RBK-5001 | 500 | AC-08 | ✓ | Exception Handling | POST /bookings failure | ✓ |
| RBK-5002 | 500 | – | ✓ | Exception Handling | GET /rooms failure | ⚠ F-03 |

## Next step

- **ba-unit-requirements:** F-01, F-03, F-04
- **ba-unit-intent:** F-05
- **architect-unit-design:** F-07, and update api-design.md §5, openapi.yaml and ui-design.md once F-01 and F-03 are settled
- **mockup owner:** F-02, F-06

Then re-run ba-unit-readiness.
