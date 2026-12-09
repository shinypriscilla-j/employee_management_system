# Tasks API – API Documentation

| Field | Details |
| --- | --- |
| **API Name** | `Tasks API` |
| **Version** | `v1.0.0` |
| **Status** | `In Review` |
| **Owner Team** | – |
| **Technical Contact** | – |
| **Last Updated** | `2026-12-09` |

## Overview

Lets a signed-in user add a task to their own to-do list (FR-01, FR-04) and get all their saved tasks, newest first (FR-03). The owner is always the signed-in user from the token, so no caller can read or add tasks in another user's list (FR-05, BR-05). Anyone who isn't signed in is refused (FR-05, AC-11). Its only caller is this unit's My Tasks page ([ui-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U013/ui/ui-design.md)). Requirements: [requirements.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U013/requirements.md).

---

## 1. API Type

| Attribute | Value |
| --- | --- |
| **API Style** | `REST` (D-001) |
| **Communication** | `Synchronous` |
| **Protocol** | `HTTPS` |
| **Data Format** | `application/json` |
| **Exposure** | `Internal` – called only by the My Tasks page |
| **Authentication** | `JWT` bearer token issued by the existing login feature (D-001). Any signed-in user may call it, and only for their own list (FR-05, BR-05) |
| **Rate Limit** | – |
| **Idempotent** | `GET /api/tasks`: yes, it is read-only. `POST /api/tasks`: `No` – no AC asks for a repeat with no second effect, and duplicate titles are allowed (BR-04, AC-03). Double clicks are prevented on the page instead (D-006) |

---

## 2. Endpoint

### Base URLs

| Environment | Base URL |
| --- | --- |
| Development | – |
| QA / Test | – |
| UAT / Staging | – |
| Production | – |

### Endpoint Summary

| Method | Path | Description |
| --- | --- | --- |
| `POST` | `/api/tasks` | Add a task with the given title to the signed-in user's list and return it with its ID (FR-01, FR-02). Refuses an empty, all-spaces or over-100-character title (FR-04) and a caller who isn't signed in (FR-05) |
| `GET` | `/api/tasks` | Get all of the signed-in user's saved tasks, newest first (FR-03, BR-06). Only the caller's own tasks (FR-05, BR-05). Refused if the caller isn't signed in (FR-05) |

---

## 3. Request Body / Expected Parameters

### Endpoint: `POST /api/tasks`

#### Headers

| Header | Required | Example | Description |
| --- | --- | --- | --- |
| `Authorization` | Yes | `Bearer <token>` | Sign-in token from the existing login feature. Any signed-in user, adding to their own list (FR-05, BR-05). Missing, invalid or expired → `TSK-4010` (AC-11) |
| `Content-Type` | Yes | `application/json` | Request payload format |
| `X-Correlation-ID` | No | `3f2b6c1e-9a4d-4e2b-8c71-1d2e3f4a5b6c` | Traces the request. The service creates one if it is missing and returns it on every response |

#### Path Parameters

N/A – because the list owner comes from the sign-in token, never from the path (BR-05).

#### Query Parameters

N/A – because this is not a list operation.

#### Request Body Schema – `CreateTaskRequest`

| Field | Type | Required | Constraints | Description |
| --- | --- | --- | --- | --- |
| `taskTitle` | string | Yes | Spaces at the start and end are removed first (BR-02). Then 1–100 characters (BR-01, BR-03). Missing, `null`, not a string, empty or all spaces → `TSK-4001`. Over 100 characters → `TSK-4002` | The title of the task to add. Duplicates are allowed (BR-04) |

The owner and `taskId` are set by the server and are never in the request.

#### Example Request (AC-01)

```
POST /api/tasks HTTP/1.1
Authorization: Bearer <token>
Content-Type: application/json
X-Correlation-ID: 3f2b6c1e-9a4d-4e2b-8c71-1d2e3f4a5b6c
```

```json
{
  "taskTitle": "Buy milk"
}
```

#### cURL Example

```bash
curl -X POST "<base URL>/api/tasks" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{ "taskTitle": "Buy milk" }'
```

### Endpoint: `GET /api/tasks`

#### Headers

| Header | Required | Example | Description |
| --- | --- | --- | --- |
| `Authorization` | Yes | `Bearer <token>` | Sign-in token from the existing login feature. Returns only the caller's own tasks (FR-05, BR-05). Missing, invalid or expired → `TSK-4010` (AC-11) |
| `X-Correlation-ID` | No | `3f2b6c1e-9a4d-4e2b-8c71-1d2e3f4a5b6c` | Traces the request. The service creates one if it is missing and returns it on every response |

#### Path Parameters

N/A – because the list owner comes from the sign-in token (BR-05).

#### Query Parameters

N/A – because every saved task is returned in one response, newest first (FR-03, D-012). No AC asks for filters, sorting choices or pages.

#### Request Body Schema

N/A – because a `GET` has no body.

#### Example Request (AC-06)

```
GET /api/tasks HTTP/1.1
Authorization: Bearer <token>
X-Correlation-ID: 3f2b6c1e-9a4d-4e2b-8c71-1d2e3f4a5b6c
```

#### cURL Example

```bash
curl -X GET "<base URL>/api/tasks" \
  -H "Authorization: Bearer <token>"
```

---

## 4. Expected Response

### Endpoint: `POST /api/tasks`

| Attribute | Value |
| --- | --- |
| **Success Status Code** | `201 Created` |
| **Content-Type** | `application/json` |
| **Response Headers** | `X-Correlation-ID`, `Location` (`/api/tasks/{taskId}`) |

#### Response Body Schema – `TaskResponse`

| Field | Type | Description |
| --- | --- | --- |
| `taskId` | integer (int64) | The new task's own ID, assigned by the store in increasing order (FR-01, AC-03, D-005) |
| `taskTitle` | string | The title as saved, without spaces at the start and end (BR-02, AC-02/Spaces at the ends) |

Tasks have no status, so none is returned.

#### Example Success Response – `201 Created` (AC-01, AC-04/At the limit)

```json
{
  "taskId": 42,
  "taskTitle": "Buy milk"
}
```

### Endpoint: `GET /api/tasks`

| Attribute | Value |
| --- | --- |
| **Success Status Code** | `200 OK` |
| **Content-Type** | `application/json` |
| **Response Headers** | `X-Correlation-ID` |

#### Response Body Schema – `TaskListResponse`

| Field | Type | Description |
| --- | --- | --- |
| `tasks` | array of `TaskResponse` | Every task the signed-in user has saved, newest first, by `taskId` from highest to lowest (FR-03, BR-06, D-005). Never another user's tasks (BR-05). An empty array when the user has none (AC-07) |

#### Example Success Response – `200 OK` (AC-06)

```json
{
  "tasks": [
    { "taskId": 42, "taskTitle": "Buy milk" },
    { "taskId": 17, "taskTitle": "Pay rent" }
  ]
}
```

#### Example Success Response – `200 OK`, no tasks (AC-07)

```json
{
  "tasks": []
}
```

---

## 5. Error Codes

#### Standard Error Response Format – `ErrorResponse`

```json
{
  "error": {
    "errorCode": "TSK-4001",
    "message": "Task title is required",
    "correlationId": "3f2b6c1e-9a4d-4e2b-8c71-1d2e3f4a5b6c",
    "timestamp": "2026-12-09T10:15:30Z"
  }
}
```

`error` is an `ErrorDetail`.

#### Error Code Reference

| HTTP Status | Error Code | Message | Cause | Consumer Action |
| --- | --- | --- | --- | --- |
| `400` | `TSK-4001` | Task title is required | `POST`: `taskTitle` missing, `null`, not a string, empty or all spaces – AC-02/Empty, AC-02/Only spaces, AC-04/Empty, AC-04/Only spaces; BR-01 | Show the message. Nothing is saved, and the list is unchanged |
| `400` | `TSK-4002` | Task title must be 100 characters or fewer | `POST`: `taskTitle` over 100 characters after trimming – AC-02/Over the limit, AC-04/Over the limit; BR-02, BR-03 | Show the message. Nothing is saved, and the list is unchanged |
| `401` | `TSK-4010` | Not signed in | `POST` or `GET`: no token, or the token is invalid or expired – AC-11; FR-05 | Send the user to `/login?returnTo=/my-tasks` (D-009). Nothing is saved or shown |
| `500` | `TSK-5000` | Your task could not be saved. Please try again. | `POST`: unexpected failure – AC-05 | Show the message. Keep the typed title. The list is unchanged |
| `503` | `TSK-5030` | Your task could not be saved. Please try again. | `POST`: the tasks store can't be reached or the write fails – AC-05 | Show the message. Keep the typed title. The list is unchanged |
| `500` | `TSK-5001` | Your tasks could not be loaded. Please try again. | `GET`: unexpected failure – AC-08 | Show the message. List no tasks |
| `503` | `TSK-5031` | Your tasks could not be loaded. Please try again. | `GET`: the tasks store can't be reached or the read fails – AC-08 | Show the message. List no tasks |

---

## 6. OpenAPI Documentation

| Resource | Link |
| --- | --- |
| **OpenAPI Spec (YAML/JSON)** | [contracts/openapi.yaml](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U013/contracts/openapi.yaml) |
| **Source Repository** | – |
| **Postman Collection** | – |
| **Developer Portal** | – |

**OpenAPI Version:** `3.0.3`

> One OpenAPI specification covers every environment (Dev, QA, UAT, Prod). To target an environment, use its base URL from Section 2.

---

## 7. Consumers and Provider

### Provider

| Attribute | Details |
| --- | --- |
| **Providing System / Service** | Tasks service, built in Python (D-001) |
| **Owning Team** | – |
| **Hosting / Platform** | – |
| **API Gateway** | None |
| **Downstream Dependencies** | The existing login and authentication feature issues and validates the sign-in token (intent Dependencies, D-001). The existing user records store holds a new tasks table, with one row per task: `taskId` (increasing whole number), owner user id from the token, and `taskTitle` (D-010). Every read and write is filtered by the owner user id (BR-05) |
| **Support Contact / On-call** | – |

### Consumers

| Consumer System | Owning Team | Use Case | Endpoints Used | Expected Volume | Auth / Client ID |
| --- | --- | --- | --- | --- | --- |
| My Tasks page ([ui-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U013/ui/ui-design.md)) | – | A signed-in user adds a task and sees their saved tasks (FR-01 to FR-05) | `POST /api/tasks`, `GET /api/tasks` | – | The user's bearer token (D-001) |

### Integration Flow

```mermaid
flowchart LR
    Consumer["My Tasks page"] -->|"POST or GET /api/tasks"| Service["Tasks service"]
    Service -->|"validate token"| Auth["Login and authentication feature"]
    Service -->|"insert or read own tasks"| Db["User records store, tasks table"]
    Service -->|"201 TaskResponse or 200 TaskListResponse"| Consumer
    Service -.->|"400 TSK-4001 or TSK-4002"| Consumer
    Service -.->|"401 TSK-4010"| Consumer
    Service -.->|"500 or 503 save or load failed"| Consumer
```

### Service Levels

| Metric | Target |
| --- | --- |
| **Availability** | – |
| **Response Time (p95)** | – |
| **Support Hours** | – |

---

## 8. Logging

### Log Points

| # | Log Point | What to Log | Log Level | Destination |
| --- | --- | --- | --- | --- |
| 1 | **Service – Request In** | Correlation ID, method, path, timestamp | INFO | – |
| 2 | **Authentication** | `TSK-4010` with the reason (missing, invalid or expired token) and the correlation ID | WARN | – |
| 3 | **Request Validation** | `TSK-4001` (title required) and `TSK-4002` (title over 100 characters), with the title length only, never the title | WARN | – |
| 4 | **Business Logic – Key Steps** | Task created, with `taskId` and the owner user id. Tasks listed, with the owner user id and the count | INFO | – |
| 5 | **Database Operations** | `TSK-5030` (write failed) and `TSK-5031` (read failed) when the tasks store can't be reached or fails, with the duration | ERROR | – |
| 6 | **Exception Handling** | `TSK-5000` and `TSK-5001`, with the exception type and stack trace (internal only) | ERROR | – |
| 7 | **Service – Response Out** | Correlation ID, status code, total latency | INFO | – |
| 8 | **Audit Trail** | Task created: owner user id, `taskId`, timestamp | INFO | – |

Downstream API calls and events aren't used, because the service calls no other API and publishes nothing.

### Mandatory Fields in Every Log Entry

| Field | Description |
| --- | --- |
| `timestamp` | ISO 8601, UTC |
| `level` | DEBUG / INFO / WARN / ERROR |
| `correlationId` | Same ID across all systems for one request |
| `service` | Name of the service writing the log |
| `environment` | dev / qa / uat / prod |
| `endpoint` | Method + path |
| `statusCode` | HTTP status returned |
| `durationMs` | Processing time |
| `message` | Human-readable description |

### Must NOT Be Logged

- The sign-in token
- `taskTitle`, because a title may hold personal information
- Full request/response bodies in production

### Tooling and Retention

| Item | Details |
| --- | --- |
| **Log Aggregation** | – |
| **Tracing / APM** | – |
| **Dashboards** | – |
| **Alerts** | – |
| **Retention Period** | – |

---

## Change Log

| Version | Date | Author | Change Summary |
| --- | --- | --- | --- |
| `1.0.0` | `2026-12-09` | `@shinypriscilla-j` | Initial version |

## Approvals

| Role | Name | Date | Status |
| --- | --- | --- | --- |
| API Architect | `@shinypriscilla-j` | 2026-12-09 | Approved |
| Security | – | – | Pending |
| Product Owner | – | – | Pending |
