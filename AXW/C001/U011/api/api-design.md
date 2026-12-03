# Odd or Even Number Check API – API Documentation

| Field | Details |
| --- | --- |
| **API Name** | `Odd or Even Number Check API` |
| **Version** | `v1.0.0` |
| **Status** | `In Review` |
| **Owner Team** | – |
| **Technical Contact** | – |
| **Last Updated** | `2026-12-03` |

## Overview

Checks the number a visitor typed and says whether it is Odd or Even. If the entry is refused, it says why (FR-01, FR-02). It holds no data, so nothing is stored between checks (OUT-02). Its only caller is this unit's Odd or Even Checker screen ([ui-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U011/ui/ui-design.md)). Requirements: [requirements.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U011/requirements.md).

---

## 1. API Type

| Attribute | Value |
| --- | --- |
| **API Style** | `REST` |
| **Communication** | `Synchronous` |
| **Protocol** | `HTTPS` |
| **Data Format** | `application/json` |
| **Exposure** | `Public` |
| **Authentication** | `None` – any visitor may check, no sign-in (DEC-01, OUT-01) |
| **Rate Limit** | – |
| **Idempotent** | `No key needed` – a check changes nothing (OUT-02). Sending the same number again returns the same answer |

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
| `POST` | `/api/odd-even-checks` | Check one typed number. Returns the number and whether it is Odd or Even (FR-01), or the reason it is refused (FR-02) |

---

## 3. Request Body / Expected Parameters

### Endpoint: `POST /api/odd-even-checks`

#### Headers

| Header | Required | Example | Description |
| --- | --- | --- | --- |
| `Authorization` | No | – | Not used. Any visitor may call it (DEC-01) |
| `Content-Type` | Yes | `application/json` | Request payload format |
| `X-Correlation-ID` | No | `3f2b6c1e-9a4d-4e2b-8c71-1d2e3f4a5b6c` | Traces the request. The service generates one if it is missing and returns it on every response |

#### Path Parameters

N/A – because the operation has no path parameters.

#### Query Parameters

N/A – because this is not a list operation.

#### Request Body Schema – `OddEvenCheckRequest`

| Field | Type | Required | Constraints | Description |
| --- | --- | --- | --- | --- |
| `numberToCheck` | string | Yes | Any text. A missing value, `""` or only spaces → `OEN-4001` (BR-06) | The number exactly as the visitor typed it. It is text rather than a number, so that a refused entry reaches the check rules unchanged |

#### Check rules

The service applies these rules to `numberToCheck` in this order. The first rule that matches decides the outcome.

| Step | Rule | Outcome | IDs |
| --- | --- | --- | --- |
| 1 | Nothing typed, or only spaces | Refused `OEN-4001` | BR-06, AC-03/Empty, D-005 |
| 2 | Contains any letter | Refused `OEN-4002` | BR-07, BR-08, AC-03/Letters only, AC-03/Digits mixed with letters |
| 3 | Clean up: remove every character except digits, `-` and `.`, then remove every `-` that isn't the first character | Cleaned number | BR-08, AC-02 |
| 4 | Cleaned number has no digits | Refused `OEN-4002` | BR-07, BR-08, AC-03/Symbols only |
| 5 | Cleaned number contains `.` | Refused `OEN-4003` | BR-04, DEC-02, AC-03/Decimal, AC-03/Decimal with zero fraction |
| 6 | Read as a whole number. Leading zeros are dropped and `-0` becomes `0` | `checkedNumber` | BR-02, BR-03 |
| 7 | `checkedNumber` is below -999,999,999 or above 999,999,999 | Refused `OEN-4004` | BR-05, DEC-03, AC-03/Above upper limit, AC-03/Below lower limit |
| 8 | Divides by 2 with no remainder → `EVEN`, otherwise `ODD` | `oddOrEven` | BR-01, BR-02, BR-03, AC-01, AC-02 |

#### Example Request

```
POST /api/odd-even-checks HTTP/1.1
Content-Type: application/json
X-Correlation-ID: 3f2b6c1e-9a4d-4e2b-8c71-1d2e3f4a5b6c
```

```json
{
  "numberToCheck": "1,000"
}
```

#### cURL Example

```bash
curl -X POST "<base URL>/api/odd-even-checks" \
  -H "Content-Type: application/json" \
  -d '{ "numberToCheck": "1,000" }'
```

---

## 4. Expected Response

| Attribute | Value |
| --- | --- |
| **Success Status Code** | `200 OK` |
| **Content-Type** | `application/json` |
| **Response Headers** | `X-Correlation-ID` |

#### Response Body Schema – `OddEvenCheckResponse`

| Field | Type | Description |
| --- | --- | --- |
| `checkedNumber` | integer | The whole number that was checked, after clean-up, from -999,999,999 to 999,999,999 (BR-05, BR-08) |
| `oddOrEven` | string (enum) | `EVEN` or `ODD` (BR-01, BR-02, BR-03) |

No id or status is returned, because nothing is stored (OUT-02).

#### Example Success Response – `200 OK`

```json
{
  "checkedNumber": 1000,
  "oddOrEven": "EVEN"
}
```

---

## 5. Error Codes

#### Standard Error Response Format – `ErrorResponse`

```json
{
  "error": {
    "errorCode": "OEN-4003",
    "message": "Please enter a whole number",
    "fieldName": "numberToCheck",
    "correlationId": "3f2b6c1e-9a4d-4e2b-8c71-1d2e3f4a5b6c",
    "timestamp": "2026-12-03T10:15:30Z"
  }
}
```

`error` is an `ErrorDetail`. `fieldName` is `numberToCheck` for `OEN-4001` to `OEN-4004` and is left out otherwise.

#### Error Code Reference

| HTTP Status | Error Code | Message | Cause | Consumer Action |
| --- | --- | --- | --- | --- |
| `400` | `OEN-4000` | The request is not valid | The body is not JSON, or `numberToCheck` is not text. This is checked before the check rules | Send `{ "numberToCheck": "<text>" }`. The screen shows the AC-04 message |
| `400` | `OEN-4001` | Please enter a number | Nothing typed, or only spaces – AC-03/Empty, BR-06, D-005 | Show the message. The entry stays as typed and the earlier result is replaced (AC-03) |
| `400` | `OEN-4002` | Please enter a valid number | A letter, or no digits after clean-up – AC-03/Letters only, Digits mixed with letters, Symbols only; BR-07, BR-08 | Show the message. The entry stays as typed and the earlier result is replaced (AC-03) |
| `400` | `OEN-4003` | Please enter a whole number | A decimal point – AC-03/Decimal, Decimal with zero fraction; BR-04 | Show the message. The entry stays as typed and the earlier result is replaced (AC-03) |
| `400` | `OEN-4004` | Please enter a number between -999999999 and 999999999 | Outside the allowed range – AC-03/Above upper limit, Below lower limit; BR-05 | Show the message. The entry stays as typed and the earlier result is replaced (AC-03) |
| `500` | `OEN-5000` | Internal server error | Unexpected failure | The screen shows the AC-04 message. Try again |

---

## 6. OpenAPI Documentation

| Resource | Link |
| --- | --- |
| **Swagger UI / OpenAPI Docs** | – |
| **OpenAPI Spec (YAML/JSON)** | [contracts/openapi.yaml](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U011/contracts/openapi.yaml) |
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
| **Providing System / Service** | Odd or Even Number Check service, built in Python (D-006) |
| **Owning Team** | – |
| **Hosting / Platform** | – |
| **API Gateway** | None |
| **Downstream Dependencies** | None. The intent lists no dependencies |
| **Support Contact / On-call** | – |

### Consumers

| Consumer System | Owning Team | Use Case | Endpoints Used | Expected Volume | Auth / Client ID |
| --- | --- | --- | --- | --- | --- |
| Odd or Even Checker screen ([ui-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U011/ui/ui-design.md)) | – | A visitor checks a number (FR-01, FR-02) | `POST /api/odd-even-checks` | – | None (D-001) |

### Integration Flow

```mermaid
flowchart LR
    Consumer["Odd or Even Checker screen"] -->|"POST /api/odd-even-checks"| Service["Odd or Even Number Check service"]
    Service -->|"200 checkedNumber and oddOrEven"| Consumer
    Service -.->|"400 OEN-4000 to OEN-4004"| Consumer
    Service -.->|"500 OEN-5000"| Consumer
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
| 2 | **Request Validation** | `OEN-4000`, `OEN-4001`, `OEN-4002`, `OEN-4003` or `OEN-4004`, with the correlation ID | WARN | – |
| 3 | **Business Logic – Key Steps** | The check completed, with `oddOrEven`. No state changes, because nothing is stored | INFO | – |
| 4 | **Exception Handling** | `OEN-5000`, exception type, stack trace (internal only) | ERROR | – |
| 5 | **Service – Response Out** | Correlation ID, status code, total latency | INFO | – |

Authentication, downstream calls, database, events and audit trail aren't used. There is no sign-in (DEC-01), no dependency, and nothing is stored (OUT-02).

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

- The raw `numberToCheck` text, which is free text typed by the visitor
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
| `1.0.0` | `2026-12-03` | Architect | Initial version |

## Approvals

| Role | Name | Date | Status |
| --- | --- | --- | --- |
| API Architect | Architect | 2026-12-03 | Approved |
| Security | – | – | Pending |
| Product Owner | – | – | Pending |
