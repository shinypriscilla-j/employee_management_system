# Celsius to Fahrenheit Conversion API – API Documentation

| Field | Details |
| --- | --- |
| **API Name** | Celsius to Fahrenheit Conversion API |
| **Version** | v1.0.0 |
| **Status** | In Review |
| **Owner Team** | – |
| **Technical Contact** | @shinypriscilla-j |
| **Last Updated** | 2026-12-09 |

## Overview

Converts one Celsius temperature to Fahrenheit, rounded to 2 decimal places, and refuses an empty or invalid temperature with the same message the screen shows. Used by the Temperature Converter screen and by anyone calling it directly; it stores nothing. Requirements: [requirements.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U015/requirements.md) · Intent: [intent.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U015/intent.md)

No existing codebase configured.

---

## 1. API Type

| Attribute | Value |
| --- | --- |
| **API Style** | REST |
| **Communication** | Synchronous |
| **Protocol** | HTTPS |
| **Data Format** | application/json |
| **Exposure** | Public |
| **Authentication** | None – anyone can use the converter without signing in (DEC-04) |
| **Rate Limit** | None |
| **Idempotent** | No key needed – the operation changes no data, so a repeat returns the same result |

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
| `POST` | `/conversions/celsius-to-fahrenheit` | New. Convert a Celsius temperature to Fahrenheit, or refuse an empty or invalid one (FR-01, FR-02) |

---

## 3. Request Body / Expected Parameters

### Endpoint: `POST /conversions/celsius-to-fahrenheit`

#### Headers

| Header | Required | Example | Description |
| --- | --- | --- | --- |
| `Content-Type` | Yes | `application/json` | Request payload format |
| `X-Correlation-ID` | No | `3f2b6c1e-9a4d-4e2b-8c71-1d2e3f4a5b6c` | Traces the request in the logs; the service creates one when it is missing and returns it |

No `Authorization` header – open to anyone (DEC-04).

#### Path Parameters

None.

#### Query Parameters

None.

#### Request Body Schema – `ConvertCelsiusToFahrenheitRequest`

| Field | Type | Required | Constraints | Description |
| --- | --- | --- | --- | --- |
| `celsiusTemperature` | string | Yes – missing, null or empty is refused with `TMP-4001` (BR-05) | Spaces before and after are ignored; then a plain number: optional `+` or `-`, digits, optional `.` and digits, at least one digit (`25`, `-40`, `+25`, `.5`, `25.`, `007`). No letters, comma or exponent (BR-06, Q-01). Not below -273.15 (BR-04); no upper limit | The Celsius temperature exactly as the user typed it. Sent as text so the plain-number rules and any size or precision are applied exactly |

Conversion rules (FR-01):
- Fahrenheit = (Celsius × 9/5) + 32 (BR-01), calculated in exact decimal arithmetic, never binary floating point, so 0.025 gives 32.05 and not 32.04.
- Rounded to 2 decimal places, half away from zero (BR-02, Q-02).
- Always 2 decimals (`212.00`); a result that rounds to zero is `0.00`, never `-0.00`.

#### Example Request

```
POST /conversions/celsius-to-fahrenheit HTTP/1.1
Content-Type: application/json
```

```json
{ "celsiusTemperature": "37.77" }
```

#### cURL Example

```bash
curl -X POST "<base URL>/conversions/celsius-to-fahrenheit" \
  -H "Content-Type: application/json" \
  -d '{ "celsiusTemperature": "37.77" }'
```

---

## 4. Expected Response

| Attribute | Value |
| --- | --- |
| **Success Status Code** | 200 OK |
| **Content-Type** | application/json |
| **Response Headers** | `X-Correlation-ID` |

#### Response Body Schema – `ConvertCelsiusToFahrenheitResponse`

| Field | Type | Description |
| --- | --- | --- |
| `fahrenheitTemperature` | string | The Fahrenheit result with exactly 2 decimal places, without the unit, e.g. `"99.99"`, `"-459.67"`, `"1800032.00"` (AC-01, AC-03 Valid) |

#### Example Success Response – `200 OK`

```json
{ "fahrenheitTemperature": "99.99" }
```

---

## 5. Error Codes

#### Standard Error Response Format – `ErrorResponse`

```json
{
  "error": {
    "code": "TMP-4002",
    "message": "Please enter a valid temperature",
    "correlationId": "3f2b6c1e-9a4d-4e2b-8c71-1d2e3f4a5b6c",
    "timestamp": "2026-12-09T10:15:30Z"
  }
}
```

#### Error Code Reference

| HTTP Status | Error Code | Message | Cause | Consumer Action |
| --- | --- | --- | --- | --- |
| `400` | `TMP-4001` | Please enter a temperature | `celsiusTemperature` missing, null, empty or spaces only (AC-02 Empty / Spaces only, AC-03 Empty, BR-05, Q-07) | Show the message; keep the entered value and any earlier result (Q-04) |
| `400` | `TMP-4002` | Please enter a valid temperature | Not a plain number – text, comma, exponent – or below -273.15 (AC-02 Text / Comma / Scientific / Below absolute zero, AC-03 Text / Below absolute zero, BR-04, BR-06). A body that is not JSON, or a `celsiusTemperature` that is not text, gets the same code | Show the message; keep the entered value and any earlier result (Q-04) |
| `500` | `TMP-5000` | Unable to convert right now. Please try again. | Unexpected failure inside the service (AC-04, flow failure) | Show the message; keep the entered value and any earlier result; the user may try again |

---

## 6. OpenAPI Documentation

| Resource | Link |
| --- | --- |
| **OpenAPI Spec (YAML/JSON)** | `contracts/openapi.yaml` |
| **Source Repository** | – |
| **Postman Collection** | – |
| **Developer Portal** | – |

**OpenAPI Version:** 3.0.3

> A single OpenAPI specification applies to all environments. Use the base URLs in Section 2 to target a specific environment.

---

## 7. Consumers and Provider

### Provider

| Attribute | Details |
| --- | --- |
| **Providing System / Service** | Temperature conversion service |
| **Owning Team** | – |
| **Hosting / Platform** | – |
| **API Gateway** | None |
| **Downstream Dependencies** | None |
| **Support Contact / On-call** | – |

### Consumers

| Consumer System | Owning Team | Use Case | Endpoints Used | Expected Volume | Auth / Client ID |
| --- | --- | --- | --- | --- | --- |
| Temperature Converter screen (ui-design.md) | – | User converts a Celsius temperature (FR-01, FR-02) | `POST /conversions/celsius-to-fahrenheit` | – | None |
| Direct callers | – | Convert without the screen (AC-03) | `POST /conversions/celsius-to-fahrenheit` | – | None |

### Integration Flow

```mermaid
flowchart LR
    Screen["Temperature Converter screen"] -->|"POST /conversions/celsius-to-fahrenheit"| Service["Temperature conversion service"]
    Service -->|"200 fahrenheitTemperature"| Screen
    Service -.->|"400 TMP-4001 or TMP-4002"| Screen
    Service -.->|"500 TMP-5000"| Screen
```

#### Failure table

| Step | Fails how | Caller observes |
| --- | --- | --- |
| Read the request | Not JSON, or `celsiusTemperature` not text | 400 `TMP-4002` |
| Check the temperature | Missing, empty or spaces only | 400 `TMP-4001` |
| Check the temperature | Not a plain number, or below -273.15 | 400 `TMP-4002` |
| Convert and round | Unexpected failure | 500 `TMP-5000` |
| Reach the service | No answer (network failure or 10 s timeout) | No response – the screen shows the AC-04 message (ui-design.md § 8) |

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
| 1 | **Request In** | Correlation ID, method, path, timestamp | INFO | – |
| 2 | **Request Validation** | `TMP-4001` (empty), `TMP-4002` (invalid) with the reason class (not a number / below absolute zero) | WARN | – |
| 3 | **Business Logic – Key Steps** | Conversion done (no state change) | INFO | – |
| 4 | **Exception Handling** | `TMP-5000`, exception type, stack trace (internal only) | ERROR | – |
| 5 | **Response Out** | Correlation ID, status code, duration | INFO | – |

No authentication, downstream, database, event or audit log points: the unit has none of these, and it changes no data.

### Mandatory Fields in Every Log Entry

| Field | Description |
| --- | --- |
| `timestamp` | ISO 8601, UTC |
| `level` | INFO / WARN / ERROR |
| `correlationId` | Same ID as the `X-Correlation-ID` response header |
| `service` | Temperature conversion service |
| `environment` | dev / qa / uat / prod |
| `endpoint` | Method + path |
| `statusCode` | HTTP status returned |
| `durationMs` | Processing time |
| `message` | Human-readable description |

### Must NOT Be Logged

- Secrets of any kind
- Full request or response bodies in production. The request holds no personal data, so the temperature itself may be logged at DEBUG.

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
| 1.0.0 | 2026-12-09 | @shinypriscilla-j | Initial version |

## Approvals

| Role | Name | Date | Status |
| --- | --- | --- | --- |
| API Architect | @shinypriscilla-j | 2026-12-09 | Approved |
| Security | – | – | Pending |
| Product Owner | – | – | Pending |

## Decisions

| ID | Decision | Decided By | Date |
| --- | --- | --- | --- |
| D-001 | REST, JSON over HTTPS, public, no authentication, no rate limit; error prefix `TMP`; base URLs "–" until hosting is decided | @shinypriscilla-j | 2026-12-09 |
| D-002 | One operation; temperatures sent and returned as text; exact decimal arithmetic, half away from zero, never `-0.00` | @shinypriscilla-j | 2026-12-09 |
| D-003 | `TMP-4001` empty, `TMP-4002` every other invalid input including below absolute zero, `TMP-5000` unexpected failure | @shinypriscilla-j | 2026-12-09 |
