# Temperature Conversion API – API Documentation

| Field | Details |
| --- | --- |
| **API Name** | Temperature Conversion API |
| **Version** | v1.0.0 |
| **Status** | In Review |
| **Owner Team** | – |
| **Technical Contact** | – |
| **Last Updated** | 2026-11-30 |

## Overview

Converts a temperature in Celsius to Fahrenheit, rounded to 2 decimal places. It refuses an empty, invalid or out-of-range temperature with the message the user sees. It is called only by the converter screen of unit AXW-C001-U009, and it stores nothing.
Requirements: [requirements.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U009/requirements.md)

---

## 1. API Type

| Attribute | Value |
| --- | --- |
| **API Style** | REST |
| **Communication** | Synchronous |
| **Protocol** | HTTPS |
| **Data Format** | application/json |
| **Exposure** | Internal: called only by the converter screen (D-003) |
| **Authentication** | None. No sign-in is needed (D-001). |
| **Rate Limit** | – |
| **Idempotent** | No key needed. A conversion has no side effect, so repeating it returns the same result. |

---

## 2. Endpoint

### Base URLs

| Environment | Base URL |
| --- | --- |
| Development | – `/api/v1` |
| QA / Test | – `/api/v1` |
| UAT / Staging | – `/api/v1` |
| Production | – `/api/v1` |

### Endpoint Summary

| Method | Path | Description |
| --- | --- | --- |
| `POST` | `/temperature-conversions` | Convert a Celsius temperature to Fahrenheit (FR-01), or refuse it (FR-02) |

---

## 3. Request Body / Expected Parameters

### Endpoint: `POST /temperature-conversions`

#### Headers

| Header | Required | Example | Description |
| --- | --- | --- | --- |
| `Authorization` | No | – | Not used. No sign-in (D-001). |
| `Content-Type` | Yes | `application/json` | Request payload format |
| `X-Correlation-ID` | Yes | `3f2b6c1e-9a4d-4e2b-8c71-1d2e3f4a5b6c` | Traces the request in the logs |

#### Path Parameters

N/A, because the operation has no path parameters.

#### Query Parameters

N/A, because this is not a list operation.

#### Request Body Schema

| Field | Type | Required | Constraints | Description |
| --- | --- | --- | --- | --- |
| `celsius` | string | Yes. Missing, null or `""` → `TMP-4001` (BR-06) | The text exactly as the user typed it. It must be a plain number (BR-04): an optional `-`, a whole part, an optional `.` and decimal places, with at least one digit. The whole part is `0` or does not start with `0` (Q-06), and may be left out when decimals follow (`.5`). Not allowed: a leading `+`, spaces, thousands separators or exponents. Range -273.15 to 1,000,000 inclusive (BR-05, BR-07). Anything else → `TMP-4002`. | The Celsius temperature to convert |

The temperature is sent as text, not as a JSON number. A number would turn `5.` into `5` and lose the difference BR-04 depends on (D-006).

#### Example Request

```
POST /api/v1/temperature-conversions HTTP/1.1
Content-Type: application/json
X-Correlation-ID: 3f2b6c1e-9a4d-4e2b-8c71-1d2e3f4a5b6c
```

```json
{ "celsius": "25" }
```

#### cURL Example

```bash
curl -X POST "<host>/api/v1/temperature-conversions" \
  -H "Content-Type: application/json" \
  -H "X-Correlation-ID: <uuid>" \
  -d '{ "celsius": "25" }'
```

---

## 4. Expected Response

| Attribute | Value |
| --- | --- |
| **Success Status Code** | `200 OK` |
| **Content-Type** | `application/json` |
| **Response Headers** | `X-Correlation-ID` |

#### Response Body Schema

| Field | Type | Description |
| --- | --- | --- |
| `fahrenheit` | string | (C × 9/5) + 32 (BR-01), worked out in exact decimal arithmetic. Rounded to 2 decimal places, with ties rounded away from zero (BR-02, D-005). Always has exactly 2 decimal places and no thousands separator. Never `-0.00`; a result that rounds to zero is `0.00` (D-005). (FR-01, AC-01, AC-05) |

No id or status field: nothing is created or stored (OUT-02).

#### Example Success Response – `200 OK`

```json
{ "fahrenheit": "77.00" }
```

---

## 5. Error Codes

#### Standard Error Response Format

```json
{
  "error": {
    "code": "TMP-4002",
    "message": "Please enter a valid temperature",
    "field": "celsius",
    "correlationId": "3f2b6c1e-9a4d-4e2b-8c71-1d2e3f4a5b6c",
    "timestamp": "2026-11-30T10:15:30Z"
  }
}
```

#### Error Code Reference

| HTTP Status | Error Code | Message | Cause | Consumer Action |
| --- | --- | --- | --- | --- |
| `400` | `TMP-4001` | Please enter a temperature | `celsius` is missing, null or empty (BR-06; AC-01/Empty, AC-05/Empty) | Show the message; show no result |
| `400` | `TMP-4002` | Please enter a valid temperature | `celsius` is not a plain number, or is out of range. This includes a body that isn't JSON and a `celsius` that isn't text. (BR-04, BR-05, BR-07, Q-06; AC-01 refusal rows, AC-02, AC-05) | Show the message; show no result |
| `500` | `TMP-5000` | Unable to convert the temperature. Please try again. | Unexpected failure (AC-04) | Show the message; the user may select Convert again |

No `401`/`403` (no sign-in), no `404`/`409`/`422` (no resource or state), no `429` (no rate limit), and no `502`/`504` (no downstream calls).

---

## 6. OpenAPI Documentation

| Resource | Link |
| --- | --- |
| **Swagger UI / OpenAPI Docs** | – |
| **OpenAPI Spec (YAML/JSON)** | [contracts/openapi.yaml](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U009/contracts/openapi.yaml) |
| **Source Repository** | – |
| **Postman Collection** | – |
| **Developer Portal** | – |

**OpenAPI Version:** 3.1.0

> A single OpenAPI specification applies to all environments (Dev, QA, UAT, Prod). Use the base URLs in Section 2 to target a specific environment.

---

## 7. Consumers and Provider

### Provider

| Attribute | Details |
| --- | --- |
| **Providing System / Service** | Temperature conversion service |
| **Owning Team** | – |
| **Hosting / Platform** | – |
| **API Gateway** | – |
| **Downstream Dependencies** | None |
| **Support Contact / On-call** | – |

### Consumers

| Consumer System | Owning Team | Use Case | Endpoints Used | Expected Volume | Auth / Client ID |
| --- | --- | --- | --- | --- | --- |
| Converter screen ([ui-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U009/ui-design.md)) | – | User converts a Celsius temperature | `POST /temperature-conversions` | – | None |

### Integration Flow

```mermaid
flowchart LR
    UI["Converter screen<br/>(browser)"] -->|"POST /api/v1/temperature-conversions"| SVC["Temperature conversion service"]
    SVC -.->|"no database · no downstream API · no events"| X(( ))
```

### Request Sequence

```mermaid
sequenceDiagram
    actor User
    participant UI as Converter screen
    participant API as Temperature conversion service
    User->>UI: Enter temperature, select Convert
    UI->>UI: Remove earlier result and message#59; disable Convert
    UI->>API: POST /temperature-conversions { celsius }
    alt Valid (BR-01, BR-02, BR-04, BR-05, BR-07)
        API-->>UI: 200 { fahrenheit: "77.00" }
        UI-->>User: Show result (AC-01)
    else Empty (BR-06)
        API-->>UI: 400 TMP-4001
        UI-->>User: "Please enter a temperature" (AC-01, AC-05)
    else Not valid or out of range (BR-04, BR-05, BR-07, Q-06)
        API-->>UI: 400 TMP-4002
        UI-->>User: "Please enter a valid temperature" (AC-01, AC-02, AC-05)
    else Unexpected failure
        API-->>UI: 500 TMP-5000
        UI-->>User: "Unable to convert the temperature. Please try again." (AC-04)
    else No answer in 5 s, or network failure (D-004)
        UI-->>User: "Unable to convert the temperature. Please try again." (AC-04)
    end
    UI->>UI: Enable Convert#59; focus field on any message
```

### Service Levels

| Metric | Target |
| --- | --- |
| **Availability** | – |
| **Response Time (p95)** | – (the screen gives up after 5 s, D-004) |
| **Support Hours** | – |

---

## 8. Logging

### Log Points

| # | Log Point | What to Log | Log Level | Destination |
| --- | --- | --- | --- | --- |
| 1 | **Request In** | Correlation ID, method, path, timestamp | INFO | – |
| 2 | **Request Validation** | `TMP-4001` (empty), `TMP-4002` (not valid), field `celsius` | WARN | – |
| 3 | **Exception Handling** | `TMP-5000`, exception type, stack trace (internal only) | ERROR | – |
| 4 | **Response Out** | Correlation ID, status code, latency | INFO | – |

No business state change, audit trail, database, downstream or event log points: the API changes and stores nothing.

### Mandatory Fields in Every Log Entry

| Field | Description |
| --- | --- |
| `timestamp` | ISO 8601, UTC |
| `level` | DEBUG / INFO / WARN / ERROR |
| `correlationId` | Same ID for one request |
| `service` | Name of the service writing the log |
| `environment` | dev / qa / uat / prod |
| `endpoint` | Method + path |
| `statusCode` | HTTP status returned |
| `durationMs` | Processing time |
| `message` | Human-readable description |

### Must NOT Be Logged

- Secrets of any kind
- Full request/response bodies in production. The request and response hold no personal data.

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
| 1.0.0 | 2026-11-30 | Architect | Initial version |

## Approvals

| Role | Name | Date | Status |
| --- | --- | --- | --- |
| API Architect | Architect | 2026-11-30 | Approved |
| Security | – | – | Pending |
| Product Owner | – | – | Pending |
