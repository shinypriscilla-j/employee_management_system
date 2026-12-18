# Room Booker API – API Documentation

| Field | Details |
| --- | --- |
| **API Name** | Room Booker API |
| **Version** | v1.3.0 |
| **Status** | In Review |
| **Target Repo** | `ArunVijay-VS/room_booker_api` |
| **Target Branch** | `AXW-C001-U019-api` |
| **Owner Team** | – |
| **Technical Contact** | `@ArunVijay-VS` |
| **Last Updated** | 2026-12-18 |

## Overview

The Room Booker API lets an office employee book one of the office's three meeting rooms (Room A, Room B, Room C) for a date and time without signing in. It lists the rooms (FR-01), checks every booking rule and returns every reason a request is refused in plain English (FR-03), never lets two bookings of the same room overlap, even when two requests arrive at the same moment (FR-04), and confirms an accepted booking with a booking number (FR-05). Its only consumer is the Room Booker booking page ([ui-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U019/ui/ui-design.md)). Requirements: [requirements.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U019/requirements.md).

No existing code in ArunVijay-VS/room_booker_api (empty repo)

---

## 1. API Type

| Attribute | Value |
| --- | --- |
| **API Style** | REST |
| **Communication** | Synchronous |
| **Protocol** | HTTP (local run only; not deployed) |
| **Data Format** | application/json |
| **Exposure** | Internal (office network) |
| **Authentication** | None – no sign-in, accounts or identity checks (OUT-04). Cross-origin calls are allowed only from the booking page's origin (CORS, DD-06). |
| **Rate Limit** | None |
| **Idempotent** | `GET /rooms`: Yes (read only). `POST /bookings`: No – no idempotency key. A repeated identical request cannot create a second booking, because the repeat overlaps the first and is refused with `RBK-4091` (BR-01). |

---

## 2. Endpoint

### Base URLs

| Environment | Base URL |
| --- | --- |
| Local | `http://localhost:8000/api/v1` |
| Development | N/A – because the unit is not deployed |
| QA / Test | N/A – because the unit is not deployed |
| UAT / Staging | N/A – because the unit is not deployed |
| Production | N/A – because the unit is not deployed |

### Endpoint Summary

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/rooms` | New. List the office's meeting rooms with their seat counts, for the employee to choose from (FR-01; AC-01, AC-13). |
| `POST` | `/bookings` | New. Request a booking of a room for a date, start time and end time, with the booker's name and number of people (FR-02). Checks every rule and refuses with every reason (FR-03), refuses an overlap with an existing booking of the same room, atomically (FR-04), records the booking and returns the confirmation with a booking number (FR-05), or returns the friendly try-again message on a fault (FR-06). |

---

## 3. Request Body / Expected Parameters

### Endpoint: `GET /rooms`

#### Headers

| Header | Required | Example | Description |
| --- | --- | --- | --- |
| `X-Correlation-ID` | No | `3f2b6c1e-9a4d-4e2b-8c71-1d2e3f4a5b6c` | Traces one request in the logs. The API creates one when it is missing and returns it in the response header. |

No `Authorization` header: anyone on the office network may call this operation (OUT-04).

#### Path Parameters

None.

#### Query Parameters

None.

#### Request Body Schema

None.

#### Example Request

```
GET /api/v1/rooms HTTP/1.1
Host: localhost:8000
```

#### cURL Example

```bash
curl "http://localhost:8000/api/v1/rooms"
```

### Endpoint: `POST /bookings`

#### Headers

| Header | Required | Example | Description |
| --- | --- | --- | --- |
| `Content-Type` | Yes | `application/json` | Request body format |
| `X-Correlation-ID` | No | `3f2b6c1e-9a4d-4e2b-8c71-1d2e3f4a5b6c` | Traces one request in the logs. The API creates one when it is missing and returns it in the response header. |

No `Authorization` header: any employee may book, without signing in (FR-02, OUT-04).

#### Path Parameters

None.

#### Query Parameters

None.

#### Request Body Schema – `CreateBookingRequest`

The body is a JSON object. Every field is needed for a booking, but the API accepts the request with any field missing, `null` or of another type, and checks the values itself (§ 5), so that an incomplete form is answered with every reason rather than refused by a schema check (AC-12). The request is not validated against the `openapi.yaml` schema before § 5 runs; there every field is optional and nullable, and the Type below is what a correct booking sends. The booking page sends all six fields, an empty one as `null`.

| Field | Type | Required | Constraints | Description |
| --- | --- | --- | --- | --- |
| `roomId` | string | Yes (checked by the API, § 5) | `room-a`, `room-b` or `room-c` (FR-01). Missing, `null` or any other value → `RBK-4001` (AC-12). | The room to book |
| `meetingDate` | string (date, `YYYY-MM-DD`) | Yes (checked by the API, § 5) | From today up to today + 30 days inclusive, in Asia/Kolkata (BR-07, BR-09). Missing, `null` or not a date → `RBK-4001` (AC-12). | The date of the meeting |
| `startTime` | string (`HH:MM`, 24-hour) | Yes (checked by the API, § 5) | Minutes `00` or `30` (BR-03); from 09:00 to 18:00 inclusive (BR-02); for today, not earlier than the current Asia/Kolkata time to the minute (BR-08, DEC-02). Missing, `null` or not a time → `RBK-4001` (AC-12). | When the meeting starts, office local time |
| `endTime` | string (`HH:MM`, 24-hour) | Yes (checked by the API, § 5) | Minutes `00` or `30` (BR-03); from 09:00 to 18:00 inclusive (BR-02); after `startTime` (BR-04); at most 3 hours after `startTime` (BR-05). Missing, `null` or not a time → `RBK-4001` (AC-12). | When the meeting ends, office local time |
| `bookerName` | string | Yes (checked by the API, § 5) | Spaces at the start and end are removed first; then 1–50 characters (BR-10, Q-03). Missing or `null` counts as empty → `RBK-4221` (AC-12). | Name of the person booking |
| `attendeeCount` | integer | Yes (checked by the API, § 5) | 1 up to the room's `seatCount` inclusive (BR-06). Missing, `null` or not a whole number (e.g. `"six"`, `2.5`) → `RBK-4001` (AC-12). | Number of people attending |

The server sets `bookingNumber`. No time zone is sent: dates and times are office local time (Asia/Kolkata, BR-09).

#### Example Request

```
POST /api/v1/bookings HTTP/1.1
Host: localhost:8000
Content-Type: application/json
X-Correlation-ID: 3f2b6c1e-9a4d-4e2b-8c71-1d2e3f4a5b6c
```

```json
{
  "roomId": "room-c",
  "meetingDate": "2026-12-18",
  "startTime": "10:00",
  "endTime": "11:00",
  "bookerName": "Employee 1",
  "attendeeCount": 6
}
```

#### cURL Example

```bash
curl -X POST "http://localhost:8000/api/v1/bookings" \
  -H "Content-Type: application/json" \
  -d '{ "roomId": "room-c", "meetingDate": "2026-12-18", "startTime": "10:00", "endTime": "11:00", "bookerName": "Employee 1", "attendeeCount": 6 }'
```

---

## 4. Expected Response

### Endpoint: `GET /rooms`

| Attribute | Value |
| --- | --- |
| **Success Status Code** | `200 OK` |
| **Content-Type** | `application/json` |
| **Response Headers** | `X-Correlation-ID` |

#### Response Body Schema – `RoomListResponse`

| Field | Type | Description |
| --- | --- | --- |
| `rooms` | array of `Room` | Every meeting room, in the order Room A, Room B, Room C (AC-01) |
| `rooms[].roomId` | string (enum) | `room-a`, `room-b`, `room-c` |
| `rooms[].roomName` | string | Name shown to the employee, e.g. `Room A` |
| `rooms[].seatCount` | integer | Seats in the room: Room A 4, Room B 8, Room C 12 (IN-11) |

#### Example Success Response – `200 OK`

```json
{
  "rooms": [
    { "roomId": "room-a", "roomName": "Room A", "seatCount": 4 },
    { "roomId": "room-b", "roomName": "Room B", "seatCount": 8 },
    { "roomId": "room-c", "roomName": "Room C", "seatCount": 12 }
  ]
}
```

### Endpoint: `POST /bookings`

| Attribute | Value |
| --- | --- |
| **Success Status Code** | `201 Created` |
| **Content-Type** | `application/json` |
| **Response Headers** | `X-Correlation-ID` |

#### Response Body Schema – `BookingResponse`

| Field | Type | Description |
| --- | --- | --- |
| `bookingNumber` | string | `BK-` followed by a 6-digit running number, e.g. `BK-000001`; unique and never reused (DD-03) (FR-05, AC-02) |
| `roomId` | string (enum) | The booked room |
| `roomName` | string | Name of the booked room, e.g. `Room C` |
| `meetingDate` | string (date) | Date of the meeting |
| `startTime` | string (`HH:MM`) | Start time, office local time |
| `endTime` | string (`HH:MM`) | End time, office local time |
| `bookerName` | string | Booker's name with spaces at the start and end removed (Q-03, AC-03) |
| `attendeeCount` | integer | Number of people attending |

#### Example Success Response – `201 Created`

```json
{
  "bookingNumber": "BK-000001",
  "roomId": "room-c",
  "roomName": "Room C",
  "meetingDate": "2026-12-18",
  "startTime": "10:00",
  "endTime": "11:00",
  "bookerName": "Employee 1",
  "attendeeCount": 6
}
```

---

## 5. Error Codes

#### Standard Error Response Format – `ErrorResponse`

Every refusal is returned at once in `errors` (Q-02, Q-07). The booking page shows only each `message`, never the `code` (IN-10).

```json
{
  "errors": [
    { "code": "RBK-4227", "message": "The meeting must start and end on the hour or half hour.", "field": "startTime" },
    { "code": "RBK-42210", "message": "A booking can be at most 3 hours.", "field": "endTime" },
    { "code": "RBK-4224", "message": "Room A holds up to 4 people.", "field": "attendeeCount" }
  ],
  "correlationId": "3f2b6c1e-9a4d-4e2b-8c71-1d2e3f4a5b6c",
  "timestamp": "2026-12-17T04:30:00Z"
}
```

| Field | Type | Description |
| --- | --- | --- |
| `errors` | array of `ErrorDetail` | One entry per problem found; at least one |
| `errors[].code` | string | Error code from the table below |
| `errors[].message` | string | Plain-English message shown to the employee |
| `errors[].field` | string or null | Request field the problem is about, or null when it is not about one field |
| `correlationId` | string | Same value as the `X-Correlation-ID` response header |
| `timestamp` | string (ISO 8601, UTC) | When the error was returned |

#### How a `POST /bookings` request is checked (FR-03, FR-04)

No schema check runs before these steps (§ 3).

0. **Body.** If the body is not a JSON object (empty, not JSON, or a JSON array, string or number), `400` is returned at once with one `RBK-4001` entry, `field` null; nothing else is checked.
1. **Readable fields.** If `roomId`, `meetingDate`, `startTime`, `endTime` or `attendeeCount` is missing, `null` or unreadable (unknown room, not a date, not `HH:MM`, not a whole number), one `RBK-4001` entry is added for the whole request, with `field` null (Q-07, AC-12).
2. **Booking rules.** Every rule whose fields are present and readable is checked, and every one broken is added; each code is added at most once per request (Q-02, Q-07, AC-06, AC-12):
   - `RBK-4221`, `RBK-4222` – always; a missing or `null` `bookerName` counts as empty.
   - `RBK-4223` – when `attendeeCount` is readable; `RBK-4224` – when `attendeeCount` and `roomId` are readable.
   - `RBK-4225`, `RBK-4226` – when `meetingDate` is readable.
   - `RBK-4227` – when a readable `startTime` or `endTime` has minutes other than `00` or `30`.
   - `RBK-4228` – when a readable `startTime` or `endTime` is before 09:00 or after 18:00 (BR-02).
   - `RBK-4229`, `RBK-42210` – when both times are readable; when `RBK-4229` applies, `RBK-42210` is not checked.
   - `RBK-42211` – when `meetingDate` and `startTime` are readable; when `RBK-4225` applies, `RBK-42211` is not checked.
3. **Refusal.** If any entry was added: `400` when `RBK-4001` is among them, otherwise `422`. All entries are returned together.
4. **Overlap.** Only if nothing was added: under one lock, check for an existing booking of the same room on the same date where existing start < new end and new start < existing end.
   - Found → `409 RBK-4091`.
   - Otherwise the booking number is assigned and the booking is recorded inside the same lock → `201` (BR-01, BR-11, AC-04, AC-05).
5. **Fault.** Any unexpected failure → `500 RBK-5001` (AC-08).

#### Error Code Reference

| HTTP Status | Error Code | Message | Cause | Consumer Action |
| --- | --- | --- | --- | --- |
| `400` | `RBK-4001` | Please choose a room, a date, a start time and an end time, and enter the number of people. | Room, date, start time, end time or number of people missing, `null` or unreadable, or the room is unknown (Q-07, AC-12); or the body is not a JSON object (§ 5 step 0) | Show the message with any other reasons; keep the values; employee completes the form |
| `422` | `RBK-4221` | Please enter your name. | Name missing, `null`, empty or only spaces (BR-10, AC-03, AC-12) | Show the message; keep the values; employee enters a name |
| `422` | `RBK-4222` | The name can be up to 50 characters. | Name longer than 50 characters after trimming (BR-10, AC-03) | Show the message; keep the values; employee shortens the name |
| `422` | `RBK-4223` | At least 1 person must attend. | `attendeeCount` less than 1 (BR-06, AC-03) | Show the message; keep the values; employee corrects the number |
| `422` | `RBK-4224` | `<Room name>` holds up to `<seats>` people. – e.g. "Room A holds up to 4 people." | `attendeeCount` more than the room's seats (BR-06, AC-03, AC-06) | Show the message; keep the values; employee picks a bigger room or fewer people |
| `422` | `RBK-4225` | That date has passed. | `meetingDate` before today, Asia/Kolkata (BR-07, BR-09, AC-03) | Show the message; keep the values; employee picks another date |
| `422` | `RBK-4226` | You can book up to 30 days ahead. | `meetingDate` more than 30 days after today (BR-07, AC-03) | Show the message; keep the values; employee picks another date |
| `422` | `RBK-4227` | The meeting must start and end on the hour or half hour. | `startTime` or `endTime` minutes not `00` or `30` (BR-03, AC-03, AC-06) | Show the message; keep the values; employee corrects the time |
| `422` | `RBK-4228` | The meeting must be between 9:00 am and 6:00 pm. | `startTime` or `endTime` before 09:00 or after 18:00 (BR-02, AC-03) | Show the message; keep the values; employee corrects the time |
| `422` | `RBK-4229` | The end time must be after the start time. | `endTime` equal to or before `startTime` (BR-04, DEC-04, AC-03) | Show the message; keep the values; employee corrects the time |
| `422` | `RBK-42210` | A booking can be at most 3 hours. | More than 3 hours between `startTime` and `endTime` (BR-05, AC-03, AC-06) | Show the message; keep the values; employee shortens the meeting |
| `422` | `RBK-42211` | That time has already started. | `meetingDate` is today and `startTime` is earlier than the current Asia/Kolkata time to the minute (BR-08, BR-09, DEC-02, AC-03, AC-07) | Show the message; keep the values; employee picks a later time |
| `409` | `RBK-4091` | The room is already booked for part of that time. | Overlaps an existing booking of the same room, including one recorded a moment earlier by a simultaneous request (BR-01, BR-11, AC-04, AC-05) | Show the message; keep the values; employee picks another time or room |
| `500` | `RBK-5001` | We couldn't book the room right now, please try again. | Unexpected failure while booking (FR-06, AC-08) | Show the message; keep the values; employee tries again |
| `500` | `RBK-5002` | We couldn't load the rooms right now, please try again. | Unexpected failure while listing rooms (FR-01, Q-08, AC-13) | Show the message; Book cannot be pressed; employee reloads the page |

No `401`, `403` or `429`: there is no sign-in and no rate limit. No `502`/`504`: the API calls no other system.

---

## 6. Data Model

N/A – because the unit stores no data in a database. This is a demo: bookings are kept in the API's memory for as long as it runs and are lost on restart (DD-02). The rooms come from a config file in the API repo (DD-04).

---

## 7. Consumers and Provider

### Provider

| Attribute | Details |
| --- | --- |
| **Providing System / Service** | room_booker_api (Python 3.12, FastAPI) |
| **Owning Team** | – |
| **Downstream Dependencies** | None |
| **Support Contact / On-call** | `@ArunVijay-VS` |

### Resources

N/A – because the unit is not deployed. It runs only locally.

### Consumers

| Consumer System | Persona | Owning Team | Use Case | Endpoints Used | Expected Volume | Client ID (Prod) | Client ID (Non-prod) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Room Booker booking page (room_booker_ui) | Office employee | – | List the rooms and book a room | `GET /rooms`, `POST /bookings` | – | – | – |

### Integration Flow

```mermaid
flowchart LR
    Consumer["Room Booker booking page"] -->|"GET /rooms"| Service["room_booker_api"]
    Consumer -->|"POST /bookings"| Service
    Service --> Store["In-memory booking store"]
    Service -->|"200 or 201"| Consumer
    Service -.->|"400 or 409 or 422 or 500"| Consumer
```

### Service Levels

| Metric | Target |
| --- | --- |
| **Availability** | – |
| **Response Time (p95)** | – |
| **Support Hours** | – |

---

## 8. Logging and Monitoring

### Log Points

| # | Log Point | What to Log | Log Level | Destination |
| --- | --- | --- | --- | --- |
| 1 | **Request In** | Correlation ID, method, path, timestamp | INFO | Console (stdout) |
| 2 | **Request Validation** | Each code returned, with its field and no field values: `RBK-4001`, `RBK-4221`, `RBK-4222`, `RBK-4223`, `RBK-4224`, `RBK-4225`, `RBK-4226`, `RBK-4227`, `RBK-4228`, `RBK-4229`, `RBK-42210`, `RBK-42211` | WARN | Console (stdout) |
| 3 | **Business Logic – Key Steps** | Booking recorded: booking number, room, date, start and end time. Overlap refused: `RBK-4091`, room, date, start and end time | INFO (recorded) / WARN (`RBK-4091`) | Console (stdout) |
| 4 | **Exception Handling** | `RBK-5001` or `RBK-5002`, exception type, stack trace | ERROR | Console (stdout) |
| 5 | **Response Out** | Correlation ID, status code, duration | INFO | Console (stdout) |
| 6 | **Audit Trail** | Booking created: booking number, room, date, times, timestamp. There is no signed-in actor (OUT-04), and the booker's name is not logged. | INFO | Console (stdout) |

### Mandatory Fields in Every Log Entry

| Field | Description |
| --- | --- |
| `timestamp` | ISO 8601, UTC |
| `level` | DEBUG / INFO / WARN / ERROR |
| `correlationId` | Same ID for one request |
| `service` | `room_booker_api` |
| `environment` | `local` |
| `endpoint` | Method + path |
| `statusCode` | HTTP status returned |
| `durationMs` | Processing time |
| `message` | Human-readable description |

### Must NOT Be Logged

- Passwords, access tokens, API keys, or secrets
- `bookerName` (personal data), in requests, responses or errors
- Full request/response bodies

### Tooling and Retention

| Item | Details |
| --- | --- |
| **Log Aggregation** | None – console output only (local run) |
| **Tracing / APM** | None |
| **Retention Period** | None – not kept after the process stops |

### Metrics and Alarms

N/A – because the unit is not deployed.

---

## 9. Third-Party APIs

N/A – because the unit calls no third-party API.

---

## 10. Security

| Area | Details |
| --- | --- |
| **Authorization** | `GET /rooms` and `POST /bookings`: anyone, without sign-in (OUT-04). CORS allows only the booking page's origin (setting `ALLOWED_ORIGINS`, default `http://localhost:5173`), methods `GET`, `POST`, `OPTIONS`, and headers `Content-Type`, `X-Correlation-ID` (DD-06). |
| **Sensitive Data** | `bookerName` (request, response): personal data. It is kept only in memory and never logged. |
| **Secrets** | None |

---

## 11. Constraints and Assumptions

| Type | Area | Statement | Confirmed By |
| --- | --- | --- | --- |
| Constraint | Data | Bookings are held in memory, so a restart empties them, and the API must run as a single process (one worker) so that every request sees the same bookings and the lock in § 5 step 4 holds. | `@ArunVijay-VS`, 2026-12-18 |
| Constraint | Technology | "Today", "now" and office hours are worked out on the server in Asia/Kolkata; the client's clock is never used (BR-09). | `@ArunVijay-VS`, 2026-12-18 |
| Assumption | Integration | The booking page runs on a different origin from the API (separate repo), so the API must allow it through CORS. | `@ArunVijay-VS`, 2026-12-18 |

---

## 12. Test Access

| Option | Base URL | How to Get Access | Test Data |
| --- | --- | --- | --- |
| Local | `http://localhost:8000/api/v1` | No auth. Start the API as the repo's README says. To run the AC examples, set `OFFICE_CLOCK_OVERRIDE=2026-12-17T10:00` (Asia/Kolkata) so the server's "now" is fixed (DD-07). | Rooms from the repo's room config. No bookings at start; create the Room B 18 Dec 10:00–11:00 booking from the Setup with `POST /bookings`. Restart to clear. |

---

## 13. Design Decisions

| ID | Decision | Reason | Decided By | Date |
| --- | --- | --- | --- | --- |
| DD-01 | API: Python 3.12, FastAPI, pytest. UI: React 18, Vite, TypeScript, Vitest with Testing Library, plain CSS. | Stack chosen for the project | `@ArunVijay-VS` | 2026-12-18 |
| DD-02 | No database: bookings are kept in memory, with the overlap check and the save done under one lock. | Demo project; a stored booking only has to be simulated | `@ArunVijay-VS` | 2026-12-18 |
| DD-03 | The booking number is `BK-` followed by a 6-digit running number (`BK-000001`), unique and never reused while the API runs. | Short and readable to quote | `@ArunVijay-VS` | 2026-12-18 |
| DD-04 | The three rooms and their seats are in a config file in the API repo that IT edits; the booking page loads them with `GET /rooms`. | One source for the room list (IN-11) | `@ArunVijay-VS` | 2026-12-18 |
| DD-05 | `RBK-4001` is one entry per request, returned together with every rule that can still be checked; `RBK-5002` is the room-list fault. | Messages and behaviour agreed in requirements Q-07 (AC-12) and Q-08 (AC-13) | `@ArunVijay-VS` | 2026-12-18 |
| DD-06 | The API allows CORS only from the booking page's origin, set in `ALLOWED_ORIGINS` (default `http://localhost:5173`). | The booking page is in a separate repo on another origin | `@ArunVijay-VS` | 2026-12-18 |
| DD-07 | Every booking rule is checked by the API only, from the raw request: no schema check rejects a request before § 5, so a missing, `null` or wrong-type field gives `RBK-4001`. The booking page sends what was typed (an empty field as `null`) and shows the API's messages. `OFFICE_CLOCK_OVERRIDE` fixes the server's "now" for local testing. | One place for the rules; every AC-03 and AC-12 row can be tested on screen and through the API | `@ArunVijay-VS` | 2026-12-18 |
| DD-08 | Not deployed; runs only locally. | Demo project | `@ArunVijay-VS` | 2026-12-18 |

---

## 14. OpenAPI Documentation

| Resource | Link |
| --- | --- |
| **OpenAPI Documentation** | [contracts/openapi.yaml](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U019/contracts/openapi.yaml) |
| **Source Repository** | [ArunVijay-VS/room_booker_api](https://github.com/ArunVijay-VS/room_booker_api) |
| **Postman Collection** | – |
| **Developer Portal** | – |

**OpenAPI Version:** 3.0.3

---

## 15. References

| Resource | Link |
| --- | --- |
| **OpenAPI Documentation** | [contracts/openapi.yaml](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U019/contracts/openapi.yaml) |
| **Source Repository** | [ArunVijay-VS/room_booker_api](https://github.com/ArunVijay-VS/room_booker_api) |
| **Postman Collection** | – |
| **Developer Portal** | – |
| **Intent / Requirements** | [intent.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U019/intent.md), [requirements.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U019/requirements.md) |
| **Codebase Analysis** | – (empty repo: feature-dev @ 3d8271c holds only a README) |
| **Vendor Documentation** | – |
| **Dashboards** | – |
| **Runbook** | – |
| **Test Data Tool** | – |
| **REST Security Standard** | [OWASP REST Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html) |

---

## Change Log

| Version | Date | Author | Change Summary |
| --- | --- | --- | --- |
| 1.0.0 | 2026-12-18 | `@ArunVijay-VS` | Initial version |
| 1.1.0 | 2026-12-18 | `@ArunVijay-VS` | Readiness fixes: `RBK-4001` returned with every other checkable reason (F-01, AC-12); `RBK-4001` and `RBK-5002` traced to AC-12 / AC-13 (F-03); every validation code named in § 8 (F-07) |
| 1.2.0 | 2026-12-18 | `@ArunVijay-VS` | Readiness fix: `startTime` and `endTime` each checked against 09:00–18:00, so `RBK-4228` is also returned when the end is not after the start (BR-02); each code added at most once per request |
| 1.3.0 | 2026-12-18 | `@ArunVijay-VS` | Readiness fix, matching `openapi.yaml` v1.3.0: no schema check before § 5; every request field may be missing, `null` or of another type and is checked by the API (`RBK-4001`, AC-12); a body that is not a JSON object returns `400 RBK-4001` alone (§ 5 step 0) |

## Approvals

| Role | Name | Date | Status |
| --- | --- | --- | --- |
| API Architect | `@ArunVijay-VS` | 2026-12-18 | Approved |
| Security | – | – | Pending |
| Product Owner | – | – | Pending |
