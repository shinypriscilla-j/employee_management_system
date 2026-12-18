# Readiness – AXW-C001-U019 book-meeting-room

**Ready with gaps**: 0 blocker · 0 major · 1 minor
Everything traces from start to finish. The only gap is that ui-design.md § 4 contradicts itself on how an empty name is sent.

| | |
|---|---|
| **Type** | API + UI |
| **API target repo** | ArunVijay-VS/room_booker_api @ AXW-C001-U019-api |
| **UI target repo** | ArunVijay-VS/room_booker_ui @ AXW-C001-U019-ui |
| **Date** | 2026-12-18 |
| **Checked by** | `@ArunVijay-VS` |
| **Status** | designed → ready · signal `warning` |
| **Model** | spec review: opus |
| **Documents** | [intent.md](https://github.com/shinypriscilla-j/employee_management_system/blob/0c32b1bf468f891247d55aadb5e717b57b2af578/AXW/C001/U019/intent.md) · [requirements.md](https://github.com/shinypriscilla-j/employee_management_system/blob/d8e5a69dc66384dd75960668e7d48a8dc47c7fed/AXW/C001/U019/requirements.md) · [api-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/d2008efe10a79bff7f3fd16716912b65b7294dcf/AXW/C001/U019/api/api-design.md) · [openapi.yaml](https://github.com/shinypriscilla-j/employee_management_system/blob/1984f1c7992ea5b465bab039f0745b4201b4d1bb/AXW/C001/U019/contracts/openapi.yaml) · [ui-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/4d4fdd479476dc866bbf9c034f378bbf378e46a9/AXW/C001/U019/ui/ui-design.md) · [screens.html](https://github.com/shinypriscilla-j/employee_management_system/blob/beb3c3b07dd3188bdda803fa09474c63fd54f3b7/AXW/C001/U019/contracts/screens.html) |

## Findings

| ID | Severity | Problem | Where | Fix by |
|---|---|---|---|---|
| F-01 | minor | ui-design.md § 4 says "an empty field is sent as `null`, never left out". But the "Your name" row in the same section sends an empty string when the name is empty, and the openapi.yaml `noRoomNoName` example also uses `''`. The API treats both as empty (`RBK-4221`), so the outcome is the same. | ui-design.md § 4 Content and Components | architect-unit-design |

## Completeness

All required documents are present and filled in. Both target repos are set on the unit and match the design headers. There are no open questions, and no API § 11 item is `Open`. API § 6 and § 9 are N/A, each with a reason.

## Traceability

**Scope → FR** — from each FR's From cell

| IN | Scope item | FR | Result |
|---|---|---|---|
| IN-01 | Choose one of three rooms | FR-01 | ✓ |
| IN-02 | Date, start, end time | FR-02 | ✓ |
| IN-03 | Name and people, no sign-in | FR-02 | ✓ |
| IN-04 | Book, see confirmation | FR-05 | ✓ |
| IN-05 | Plain-English refusal reason | FR-03, FR-04 | ✓ |
| IN-06 | Fault try-again, values kept | FR-06 | ✓ |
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
| FR-03 | POST /bookings (§2) · check steps 1–3 (§5) | Screen 1 Problem list (§4) | ✓ |
| FR-04 | POST /bookings (§2) · check step 4 (§5) | Screen 1 Problem list (§4) | ✓ |
| FR-05 | POST /bookings (§2) · BookingResponse (§4) | Screen 1 Confirmation (§4) | ✓ |
| FR-06 | POST /bookings (§2) · RBK-5001 (§5) | Screen 1 Problem list (§4) | ✓ |
| FR-07 | – | Screen 1 Clear (§4) | ✓ |

**Acceptance criteria** — one row per AC, or per decision-table case

| AC | Case | API | UI | Mock-up | Result |
|---|---|---|---|---|---|
| AC-01 | – | RoomListResponse (§4) | Room select (§4) | Form | ✓ |
| AC-02 | – | BookingResponse (§4) | Success (§5) | Booked (AC-02) | ✓ |
| AC-03 | Last half hour of the day | 201 BookingResponse (§4) | Success (§5) | Booked (AC-02) | ✓ |
| AC-03 | Ends after office hours | RBK-4228 · endTime (§3) | Error 400/422/409 (§5) | Refused (AC-06) | ✓ |
| AC-03 | Starts before office hours | RBK-4228 · startTime (§3) | Error 400/422/409 (§5) | Refused (AC-06) | ✓ |
| AC-03 | Not on the hour or half hour | RBK-4227 · startTime (§3) | Error 400/422/409 (§5) | Refused (AC-06) | ✓ |
| AC-03 | Shortest meeting | 201 BookingResponse (§4) | Success (§5) | Booked (AC-02) | ✓ |
| AC-03 | End equals start | RBK-4229 · endTime (§3) | Error 400/422/409 (§5) | Refused (AC-06) | ✓ |
| AC-03 | End before start | RBK-4229 · endTime (§3) | Error 400/422/409 (§5) | Refused (AC-06) | ✓ |
| AC-03 | Exactly 3 hours | 201 BookingResponse (§4) | Success (§5) | Booked (AC-02) | ✓ |
| AC-03 | Longer than 3 hours | RBK-42210 · endTime (§3) | Error 400/422/409 (§5) | Refused (AC-06) | ✓ |
| AC-03 | People equal to the seats | 201 BookingResponse (§4) | Success (§5) | Booked (AC-02) | ✓ |
| AC-03 | People over the seats | RBK-4224 · attendeeCount (§3) | Error 400/422/409 (§5) | Refused (AC-06) | ✓ |
| AC-03 | No people | RBK-4223 · attendeeCount (§3) | Error 400/422/409 (§5) | Refused (AC-06) | ✓ |
| AC-03 | Date has passed | RBK-4225 · meetingDate (§3) | Error 400/422/409 (§5) | Refused (AC-06) | ✓ |
| AC-03 | Last day of the window | 201 BookingResponse (§4) | Success (§5) | Booked (AC-02) | ✓ |
| AC-03 | Beyond the window | RBK-4226 · meetingDate (§3) | Error 400/422/409 (§5) | Refused (AC-06) | ✓ |
| AC-03 | Today, starting now | 201 BookingResponse (§4) | Success (§5) | Booked (AC-02) | ✓ |
| AC-03 | Today, already started | RBK-42211 · startTime (§3) | Error 400/422/409 (§5) | Refused (AC-06) | ✓ |
| AC-03 | Weekend day | 201 BookingResponse (§4) | Success (§5) | Booked (AC-02) | ✓ |
| AC-03 | Name empty | RBK-4221 · bookerName (§3) | Error 400/422/409 (§5) | Name missing (AC-03) | ✓ |
| AC-03 | Name only spaces | RBK-4221 · bookerName (§3) | Error 400/422/409 (§5) | Name missing (AC-03) | ✓ |
| AC-03 | Name of 50 characters | 201 BookingResponse (§4) | Success (§5) | Booked (AC-02) | ✓ |
| AC-03 | Name of 51 characters | RBK-4222 · bookerName (§3) | Error 400/422/409 (§5) | Refused (AC-06) | ✓ |
| AC-03 | Name with spaces around it | bookerName trimmed (§4) | Success (§5) | Booked (AC-02) | ✓ |
| AC-04 | Starts as the existing booking ends | Overlap check step 4 (§5) · 201 (§4) | Success (§5) | Booked (AC-02) | ✓ |
| AC-04 | Ends as the existing booking starts | Overlap check step 4 (§5) · 201 (§4) | Success (§5) | Booked (AC-02) | ✓ |
| AC-04 | Overlaps part of the existing booking | RBK-4091 (§5) | Error 400/422/409 (§5) | Already booked (409) | ✓ |
| AC-04 | Same slot as the existing booking | RBK-4091 (§5) | Error 400/422/409 (§5) | Already booked (409) | ✓ |
| AC-04 | Same slot, different room | Overlap check step 4 (§5) · 201 (§4) | Success (§5) | Booked (AC-02) | ✓ |
| AC-05 | – | RBK-4091 · lock step 4 (§5) | Error 400/422/409 (§5) | Already booked (409) | ✓ |
| AC-06 | – | RBK-4227 · RBK-42210 · RBK-4224 (§5) | Error 400/422/409 (§5) | Refused (AC-06) | ✓ |
| AC-07 | – | RBK-42211 · Asia/Kolkata (§3, §11) | Edge case device clock (§5) | Refused (AC-06) | ✓ |
| AC-08 | – | RBK-5001 (§5) | Error 500 / no response (§5) | Fault (500) | ✓ |
| AC-09 | After a refusal | – | Clear (§4) | Clear control | ✓ |
| AC-09 | After a confirmation | – | Clear (§4) | Clear control | ✓ |
| AC-10 | Smallest phone 320 px | – | Mobile (§6) | Base layout | ✓ |
| AC-10 | Laptop 1366 px | – | Desktop (§6) | min-width 600px layout | ✓ |
| AC-11 | – | – | Accessibility (§7) | Labels · role alert/status | ✓ |
| AC-12 | No room | RBK-4001 · roomId (§3) | Error 400/422/409 (§5) | Refused (AC-06) | ✓ |
| AC-12 | No date | RBK-4001 · meetingDate (§3) | Error 400/422/409 (§5) | Refused (AC-06) | ✓ |
| AC-12 | No start time | RBK-4001 · startTime (§3) | Error 400/422/409 (§5) | Refused (AC-06) | ✓ |
| AC-12 | No end time | RBK-4001 · endTime (§3) | Error 400/422/409 (§5) | Refused (AC-06) | ✓ |
| AC-12 | No number of people | RBK-4001 · attendeeCount (§3) | Error 400/422/409 (§5) | Refused (AC-06) | ✓ |
| AC-12 | No room and no name | RBK-4001 · RBK-4221 (§5) | Error 400/422/409 (§5) | Refused (AC-06) | ✓ |
| AC-13 | – | RBK-5002 (§5) | Error GET /rooms (§5) | Rooms failed | ✓ |

**Business rules**

| BR | Rule | Enforced by | Result |
|---|---|---|---|
| BR-01 | No double-booking | API: RBK-4091 · overlap step 4 (§5) | ✓ |
| BR-02 | Office hours 9–18 | API: startTime/endTime rule (§3) · RBK-4228 (§5) | ✓ |
| BR-03 | Half-hour slots | API: startTime/endTime rule (§3) · RBK-4227 (§5) | ✓ |
| BR-04 | End after start | API: endTime rule (§3) · RBK-4229 (§5) | ✓ |
| BR-05 | Three hours at most | API: endTime rule (§3) · RBK-42210 (§5) | ✓ |
| BR-06 | Room size | API: attendeeCount rule (§3) · RBK-4223, RBK-4224 (§5) | ✓ |
| BR-07 | 30-day window | API: meetingDate rule (§3) · RBK-4225, RBK-4226 (§5) | ✓ |
| BR-08 | Not already started | API: startTime rule (§3) · RBK-42211 (§5) | ✓ |
| BR-09 | Office local time (Asia/Kolkata) | API: Technology constraint (§11) · meetingDate/startTime rules (§3) · UI: device clock edge case (§5) | ✓ |
| BR-10 | Name required, 1–50 trimmed | API: bookerName rule (§3) · RBK-4221, RBK-4222 (§5) | ✓ |
| BR-11 | First come, first served | API: lock step 4 (§5) · Data constraint (§11) · RBK-4091 (§5) | ✓ |

**Error codes**

| Code | HTTP | Required by | In openapi.yaml | Log point (API §8) | UI state (UI §8) | Result |
|---|---|---|---|---|---|---|
| RBK-4001 | 400 | AC-12 | ✓ | Request Validation | POST /bookings problem list | ✓ |
| RBK-4221 | 422 | BR-10, AC-03, AC-12 | ✓ | Request Validation | POST /bookings problem list | ✓ |
| RBK-4222 | 422 | BR-10, AC-03 | ✓ | Request Validation | POST /bookings problem list | ✓ |
| RBK-4223 | 422 | BR-06, AC-03 | ✓ | Request Validation | POST /bookings problem list | ✓ |
| RBK-4224 | 422 | BR-06, AC-03, AC-06 | ✓ | Request Validation | POST /bookings problem list | ✓ |
| RBK-4225 | 422 | BR-07, AC-03 | ✓ | Request Validation | POST /bookings problem list | ✓ |
| RBK-4226 | 422 | BR-07, AC-03 | ✓ | Request Validation | POST /bookings problem list | ✓ |
| RBK-4227 | 422 | BR-03, AC-03, AC-06 | ✓ | Request Validation | POST /bookings problem list | ✓ |
| RBK-4228 | 422 | BR-02, AC-03 | ✓ | Request Validation | POST /bookings problem list | ✓ |
| RBK-4229 | 422 | BR-04, AC-03 | ✓ | Request Validation | POST /bookings problem list | ✓ |
| RBK-42210 | 422 | BR-05, AC-03, AC-06 | ✓ | Request Validation | POST /bookings problem list | ✓ |
| RBK-42211 | 422 | BR-08, AC-03, AC-07 | ✓ | Request Validation | POST /bookings problem list | ✓ |
| RBK-4091 | 409 | BR-01, BR-11, AC-04, AC-05 | ✓ | Business Logic – Key Steps | POST /bookings already booked | ✓ |
| RBK-5001 | 500 | FR-06, AC-08 | ✓ | Exception Handling | POST /bookings try-again | ✓ |
| RBK-5002 | 500 | FR-01, AC-13 | ✓ | Exception Handling | GET /rooms rooms fault | ✓ |

## Next step

Ready with gaps: run architect-unit-tasks.
- **architect-unit-design:** F-01 (minor). It does not block tasks; fix it in the next design revision.
