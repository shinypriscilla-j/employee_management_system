# My Profile API – API Documentation

| Field | Details |
| --- | --- |
| **API Name** | `My Profile API` |
| **Version** | `v1.0.0` |
| **Status** | `In Review` |
| **Owner Team** | – |
| **Technical Contact** | – |
| **Last Updated** | `2026-12-07` |

## Overview

Returns the signed-in user's own name, email and phone number (FR-01). It refuses anyone who isn't signed in (FR-02). The user is identified only by their sign-in token, so no caller can ask for another user's profile (BR-01, OUT-04). Nothing is changed (OUT-01). Its only caller is this unit's My Profile page ([ui-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U012/ui/ui-design.md)). Requirements: [requirements.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U012/requirements.md).

---

## 1. API Type

| Attribute | Value |
| --- | --- |
| **API Style** | `REST` |
| **Communication** | `Synchronous` |
| **Protocol** | `HTTPS` |
| **Data Format** | `application/json` |
| **Exposure** | `Internal` – called only by the My Profile page |
| **Authentication** | `JWT` bearer token issued by the existing login feature (D-001). Any signed-in user may call it (DEC-01) |
| **Rate Limit** | – |
| **Idempotent** | `No key needed` – a read-only call (OUT-01). Repeating it returns the same profile |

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
| `GET` | `/api/profile` | Get the signed-in user's own name, email and phone number (FR-01). Refused if the caller isn't signed in (FR-02) |

---

## 3. Request Body / Expected Parameters

### Endpoint: `GET /api/profile`

#### Headers

| Header | Required | Example | Description |
| --- | --- | --- | --- |
| `Authorization` | Yes | `Bearer <token>` | Sign-in token from the existing login feature. Any signed-in user (DEC-01). Missing, invalid or expired → `PRF-4010` (FR-02, AC-02) |
| `X-Correlation-ID` | No | `3f2b6c1e-9a4d-4e2b-8c71-1d2e3f4a5b6c` | Traces the request. The service generates one if it is missing and returns it on every response |

#### Path Parameters

N/A – because the user comes from the sign-in token, never from the path (BR-01, OUT-04).

#### Query Parameters

N/A – because this is not a list operation.

#### Request Body Schema

N/A – because a `GET` has no body.

#### Example Request

```
GET /api/profile HTTP/1.1
Authorization: Bearer <token>
X-Correlation-ID: 3f2b6c1e-9a4d-4e2b-8c71-1d2e3f4a5b6c
```

#### cURL Example

```bash
curl -X GET "<base URL>/api/profile" \
  -H "Authorization: Bearer <token>"
```

---

## 4. Expected Response

| Attribute | Value |
| --- | --- |
| **Success Status Code** | `200 OK` |
| **Content-Type** | `application/json` |
| **Response Headers** | `X-Correlation-ID` |

#### Response Body Schema – `ProfileResponse`

| Field | Type | Description |
| --- | --- | --- |
| `fullName` | string, nullable | The signed-in user's name. `null` when not held (BR-03) |
| `emailAddress` | string (email), nullable | The signed-in user's email. `null` when not held (BR-03) |
| `phoneNumber` | string, nullable | The signed-in user's phone number as held. `null` when not held (BR-03) |

All three fields are always present. No id or status is returned, because the caller can see only their own profile (BR-01) and nothing is changed (OUT-01).

#### Example Success Response – `200 OK` (AC-01)

```json
{
  "fullName": "User 1",
  "emailAddress": "user1@example.com",
  "phoneNumber": "555-0101"
}
```

#### Example Success Response – `200 OK`, phone number not held (AC-03, One detail not held)

```json
{
  "fullName": "User 1",
  "emailAddress": "user1@example.com",
  "phoneNumber": null
}
```

---

## 5. Error Codes

#### Standard Error Response Format – `ErrorResponse`

```json
{
  "error": {
    "errorCode": "PRF-4040",
    "message": "Unable to load profile. Please try again.",
    "correlationId": "3f2b6c1e-9a4d-4e2b-8c71-1d2e3f4a5b6c",
    "timestamp": "2026-12-07T10:15:30Z"
  }
}
```

`error` is an `ErrorDetail`.

#### Error Code Reference

| HTTP Status | Error Code | Message | Cause | Consumer Action |
| --- | --- | --- | --- | --- |
| `401` | `PRF-4010` | Not signed in | No token, or the token is invalid or expired – AC-02/Never signed in, AC-02/Session ended; BR-05 | Send the user to `/login?returnTo=/my-profile` (AC-07, AC-08, D-002). No profile details are returned |
| `404` | `PRF-4040` | Unable to load profile. Please try again. | No profile record held for the signed-in user – AC-05/No profile record; Q-02 | Show the message with "Try again" (AC-05, AC-06) |
| `500` | `PRF-5000` | Unable to load profile. Please try again. | Unexpected failure – AC-05/Profile unavailable; BR-04 | Show the message with "Try again" (AC-05, AC-06) |
| `503` | `PRF-5030` | Unable to load profile. Please try again. | The user records store can't be reached or fails – AC-05/Profile unavailable; BR-04 | Show the message with "Try again" (AC-05, AC-06) |

---

## 6. OpenAPI Documentation

| Resource | Link |
| --- | --- |
| **OpenAPI Spec (YAML/JSON)** | [contracts/openapi.yaml](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U012/contracts/openapi.yaml) |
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
| **Providing System / Service** | My Profile service, built in Python (D-004) |
| **Owning Team** | – |
| **Hosting / Platform** | – |
| **API Gateway** | None |
| **Downstream Dependencies** | Existing login / authentication feature: issues and validates the sign-in token (D-001). Existing user records store: read directly for name, email and phone number (D-003) |
| **Support Contact / On-call** | – |

### Consumers

| Consumer System | Owning Team | Use Case | Endpoints Used | Expected Volume | Auth / Client ID |
| --- | --- | --- | --- | --- | --- |
| My Profile page ([ui-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U012/ui/ui-design.md)) | – | A signed-in user views their own profile (FR-03, FR-04) | `GET /api/profile` | – | The user's bearer token (D-001) |

### Integration Flow

```mermaid
flowchart LR
    Consumer["My Profile page"] -->|"GET /api/profile"| Service["My Profile service"]
    Service -->|"validate token"| Auth["Login and authentication feature"]
    Service -->|"read user record"| Db["User records store"]
    Service -->|"200 ProfileResponse"| Consumer
    Service -.->|"401 PRF-4010"| Consumer
    Service -.->|"404 PRF-4040"| Consumer
    Service -.->|"500 PRF-5000 or 503 PRF-5030"| Consumer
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
| 2 | **Authentication** | `PRF-4010` with the reason (missing, invalid or expired token) and the correlation ID | WARN | – |
| 3 | **Business Logic – Key Steps** | Profile returned, with the user id from the token. `PRF-4040` when no profile record is held. No state changes, because nothing is written | INFO / WARN | – |
| 4 | **Database Operations** | `PRF-5030` when the user records store can't be reached or fails, with the duration | ERROR | – |
| 5 | **Exception Handling** | `PRF-5000`, exception type, stack trace (internal only) | ERROR | – |
| 6 | **Service – Response Out** | Correlation ID, status code, total latency | INFO | – |

Request validation, downstream API calls, events and the audit trail aren't used. There's no request body, no downstream API, and nothing is changed (OUT-01).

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
- `fullName`, `emailAddress` and `phoneNumber`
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
| `1.0.0` | `2026-12-07` | `@shinypriscilla-j` | Initial version |

## Approvals

| Role | Name | Date | Status |
| --- | --- | --- | --- |
| API Architect | `@shinypriscilla-j` | 2026-12-07 | Approved |
| Security | – | – | Pending |
| Product Owner | – | – | Pending |
