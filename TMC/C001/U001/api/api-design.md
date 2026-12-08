# Celsius to Fahrenheit Conversion API – API Documentation

| Field | Details |
| --- | --- |
| **API Name** | `Celsius to Fahrenheit Conversion API` |
| **Version** | `v1.0.0` |
| **Status** | `In Review` |
| **Owner Team** | – |
| **Technical Contact** | – |
| **Last Updated** | `2026-12-08` |

## Overview

Converts one Celsius temperature, as the user typed it, to Fahrenheit using (C × 9/5) + 32, rounded to 2 decimal places (FR-01, BR-01, BR-06). If the entry is refused, it says why, with the same messages the screen shows (FR-03, FR-04). It holds no data, so nothing is stored (FR-07, OUT-02). Its only caller is this unit's Temperature Converter screen ([ui-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/TMC/C001/U001/ui/ui-design.md)). Requirements: [requirements.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/TMC/C001/U001/requirements.md).

---

## 1. API Type

| Attribute | Value |
| --- | --- |
| **API Style** | `REST` |
| **Communication** | `Synchronous` |
| **Protocol** | `HTTPS` |
| **Data Format** | `application/json` |
| **Exposure** | `Public` |
| **Authentication** | `None` – any user may convert, no sign-in (D-001) |
| **Rate Limit** | – |
| **Idempotent** | `No key needed` – a conversion changes nothing (FR-07). The same temperature always returns the same result |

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
| `POST` | `/api/temperature-conversions` | Convert one Celsius temperature. Returns the Fahrenheit result (FR-01), or the reason it is refused (FR-04) |

---

## 3. Request Body / Expected Parameters

### Endpoint: `POST /api/temperature-conversions`

#### Headers

| Header | Required | Example | Description |
| --- | --- | --- | --- |
| `Authorization` | No | – | Not used. Any user may call it (D-001) |
| `Content-Type` | Yes | `application/json` | Request payload format |
| `X-Correlation-ID` | No | `3f2b6c1e-9a4d-4e2b-8c71-1d2e3f4a5b6c` | Traces the request. The service generates one if it is missing and returns it on every response |

#### Path Parameters

N/A – because the operation has no path parameters.

#### Query Parameters

N/A – because this is not a list operation.

#### Request Body Schema – `TemperatureConversionRequest`

| Field | Type | Required | Constraints | Description |
| --- | --- | --- | --- | --- |
| `celsius` | string | Yes | Any text. `""` or only spaces → `TMC-4001` (BR-03, D-005) | The temperature exactly as the user typed it. It is text rather than a number, so that forms such as `025`, `1e3` or `.5` reach the rules unchanged and are judged the same way as on the screen (D-004) |

#### Conversion rules

The service applies these rules to `celsius` in this order. The first rule that matches decides the outcome.

| Step | Rule | Outcome | IDs |
| --- | --- | --- | --- |
| 1 | Empty, or only spaces | Refused `TMC-4001` | BR-03, D-005, AC-01/Empty, AC-05/Empty |
| 2 | Does not match `^[+-]?((0\|[1-9][0-9]*)(\.[0-9]*)?\|\.[0-9]+)$`. This allows an optional leading + or -, a single 0 or digits not starting with 0 before the point, `.5` and `5.`; and refuses `025`, `1e3`, `1,000`, surrounding spaces and any letter | Refused `TMC-4002` | BR-04, BR-08, AC-01, AC-05 |
| 3 | Read as an exact decimal (not a float) | Celsius value | D-003 |
| 4 | Below -273.15 | Refused `TMC-4002` | BR-07, AC-01/Below absolute zero, AC-05 |
| 5 | Above 1000 | Refused `TMC-4002` | BR-09, AC-01/Above upper limit, AC-05 |
| 6 | Fahrenheit = (C × 9/5) + 32, rounded half up to 2 decimal places, written with exactly 2 decimal places. `-0` gives `32.00` | `fahrenheit` | BR-01, BR-02, BR-06, AC-01, AC-05 |

#### Example Request

```
POST /api/temperature-conversions HTTP/1.1
Content-Type: application/json
X-Correlation-ID: 3f2b6c1e-9a4d-4e2b-8c71-1d2e3f4a5b6c
```

```json
{
  "celsius": "-10.5"
}
```

#### cURL Example

```bash
curl -X POST "<base URL>/api/temperature-conversions" \
  -H "Content-Type: application/json" \
  -d '{ "celsius": "-10.5" }'
```

---

## 4. Expected Response

| Attribute | Value |
| --- | --- |
| **Success Status Code** | `200 OK` |
| **Content-Type** | `application/json` |
| **Response Headers** | `X-Correlation-ID` |

#### Response Body Schema – `TemperatureConversionResponse`

| Field | Type | Description |
| --- | --- | --- |
| `fahrenheit` | string | The result with exactly 2 decimal places, e.g. `"77.00"`, from `"-459.67"` to `"1832.00"` (BR-06, BR-07, BR-09). A string so the trailing zeros the screen must show are kept (D-002) |

No id is returned, because nothing is stored (FR-07).

#### Example Success Response – `200 OK`

```json
{
  "fahrenheit": "13.10"
}
```

---

## 5. Error Codes

#### Standard Error Response Format – `ErrorResponse`

```json
{
  "error": {
    "errorCode": "TMC-4002",
    "message": "Please enter a valid temperature",
    "fieldName": "celsius",
    "correlationId": "3f2b6c1e-9a4d-4e2b-8c71-1d2e3f4a5b6c",
    "timestamp": "2026-12-08T10:15:30Z"
  }
}
```

`error` is an `ErrorDetail`. `fieldName` is `celsius` for `TMC-4001` and `TMC-4002` and is left out otherwise.

#### Error Code Reference

| HTTP Status | Error Code | Message | Cause | Consumer Action |
| --- | --- | --- | --- | --- |
| `400` | `TMC-4000` | The request is not valid | The body is not JSON, `celsius` is missing, or `celsius` is not text. Checked before the conversion rules | The screen shows the AC-04 message |
| `400` | `TMC-4001` | Please enter a temperature | Empty or only spaces – BR-03, AC-01/Empty, AC-05/Empty | Show the message. The entry stays as typed and the earlier result is removed (AC-02) |
| `400` | `TMC-4002` | Please enter a valid temperature | Not a plain number, below -273.15 or above 1000 – BR-04, BR-07, BR-08, BR-09 | Show the message. The entry stays as typed and the earlier result is removed (AC-02) |
| `500` | `TMC-5000` | Internal server error | Unexpected failure | The screen shows the AC-04 message |

---

## 6. OpenAPI Documentation

| Resource | Link |
| --- | --- |
| **Swagger UI / OpenAPI Docs** | – |
| **OpenAPI Spec (YAML/JSON)** | [contracts/openapi.yaml](https://github.com/shinypriscilla-j/employee_management_system/blob/main/TMC/C001/U001/contracts/openapi.yaml) |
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
| **Providing System / Service** | Temperature conversion service |
| **Owning Team** | – |
| **Hosting / Platform** | – |
| **API Gateway** | None |
| **Downstream Dependencies** | None. No database (OUT-02) and no other service |
| **Support Contact / On-call** | – |

### Consumers

| Consumer System | Owning Team | Use Case | Endpoints Used | Expected Volume | Auth / Client ID |
| --- | --- | --- | --- | --- | --- |
| Temperature Converter screen ([ui-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/TMC/C001/U001/ui/ui-design.md)) | – | A user converts a temperature (FR-01, FR-03) | `POST /api/temperature-conversions` | – | None (D-001) |

### Integration Flow

```mermaid
flowchart LR
    Consumer["Temperature Converter screen"] -->|"POST /api/temperature-conversions"| Service["Temperature conversion service"]
    Service -->|"200 fahrenheit"| Consumer
    Service -.->|"400 TMC-4000 to TMC-4002"| Consumer
    Service -.->|"500 TMC-5000"| Consumer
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
| 2 | **Request Validation** | `TMC-4000`, `TMC-4001` or `TMC-4002`, with the correlation ID | WARN | – |
| 3 | **Business Logic – Key Steps** | The conversion completed. No state changes, because nothing is stored | INFO | – |
| 4 | **Exception Handling** | `TMC-5000`, exception type, stack trace (internal only) | ERROR | – |
| 5 | **Service – Response Out** | Correlation ID, status code, total latency | INFO | – |

Authentication, downstream calls, database, events and audit trail aren't used: there is no sign-in (D-001), no dependency, and nothing is stored (FR-07).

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

- The raw `celsius` text, which is free text typed by the user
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
| `1.0.0` | `2026-12-08` | Architect | Initial version |

## Approvals

| Role | Name | Date | Status |
| --- | --- | --- | --- |
| API Architect | Architect | 2026-12-08 | Approved |
| Security | – | – | Pending |
| Product Owner | – | – | Pending |
