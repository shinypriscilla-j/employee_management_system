# Age Eligibility Check API – API Documentation

| Field | Details |
| --- | --- |
| **API Name** | Age Eligibility Check API |
| **Version** | v1.0.0 |
| **Status** | In Review |
| **Target Repo** | `arunvijay-vs/voting_check_api` |
| **Target Branch** | `main` |
| **Owner Team** | – |
| **Technical Contact** | @shinypriscilla-j |
| **Last Updated** | 2026-12-14 |

## Overview

This API takes the age a member of the public has entered and tells them whether they are eligible to vote. It applies the single age rule (18 or above, BR-01), refuses a blank or not-valid age (BR-02, BR-03, BR-04) and stores nothing (OUT-03). Its only consumer is the Age Eligibility Checker screen described in [ui-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U017/ui/ui-design.md).

---

## 1. API Type

| Attribute | Value |
| --- | --- |
| **API Style** | REST |
| **Communication** | Synchronous |
| **Protocol** | HTTP (local run only, DD-03) |
| **Data Format** | application/json |
| **Exposure** | Public |
| **Authentication** | None – members of the public, no sign-in (OUT-04, DD-02) |
| **Rate Limit** | – (none given by any AC) |
| **Idempotent** | No – the check stores nothing and changes nothing, so a repeated call simply returns the same answer; no idempotency key is needed |

---

## 2. Endpoint

### Base URLs

| Environment | Base URL |
| --- | --- |
| Development (local) | `http://localhost:8080/age-eligibility/v1` |
| QA / Test | – (not deployed, DD-03) |
| UAT / Staging | – (not deployed, DD-03) |
| Production | – (not deployed, DD-03) |

### Endpoint Summary

| Method | Path | Description |
| --- | --- | --- |
| `POST` | `/age-eligibility-checks` | New. Check whether an entered age is eligible to vote, or refuse a blank or not-valid age (FR-02, FR-03, FR-04) |

---

## 3. Request Body / Expected Parameters

### Endpoint: `POST /age-eligibility-checks`

#### Headers

| Header | Required | Example | Description |
| --- | --- | --- | --- |
| `Authorization` | No | – | Not used: any member of the public may call this operation (OUT-04, DD-02) |
| `Content-Type` | Yes | `application/json` | Request payload format |
| `X-Correlation-ID` | No | `3f2b6c1e-9a4d-4e2b-8c71-1d2e3f4a5b6c` | Traces one check through the logs; the service creates one when it is missing and returns it in the response |

#### Path Parameters

N/A – because the operation acts on no stored resource.

#### Query Parameters

N/A – because this is not a list operation.

#### Request Body Schema – `AgeEligibilityCheckRequest`

| Field | Type | Required | Constraints | Description |
| --- | --- | --- | --- | --- |
| `enteredAge` | string | Yes | Spaces before and after are ignored (BR-04). After that it must not be empty (BR-03 → `AEC-4001`), and must be digits only with a whole-number value from 1 to 120 inclusive; leading zeros allowed, no sign, no decimal point (BR-02, BR-04 → `AEC-4002`) | The age exactly as the person typed it. Sent as text, not a number, so the service itself can apply BR-04 to values such as " 18 ", "018", "+18", "18.0" and "abc" (DD-01) |

A missing `enteredAge`, a `null` value, or a body that is missing or not valid JSON is treated as a blank age (`AEC-4001`), since no age reached the service (FR-03, AC-03).

#### Example Request

```
POST /age-eligibility/v1/age-eligibility-checks HTTP/1.1
Host: localhost:8080
Content-Type: application/json
X-Correlation-ID: 3f2b6c1e-9a4d-4e2b-8c71-1d2e3f4a5b6c
```

```json
{
  "enteredAge": "18"
}
```

#### cURL Example

```bash
curl -X POST "http://localhost:8080/age-eligibility/v1/age-eligibility-checks" \
  -H "Content-Type: application/json" \
  -H "X-Correlation-ID: 3f2b6c1e-9a4d-4e2b-8c71-1d2e3f4a5b6c" \
  -d '{ "enteredAge": "18" }'
```

---

## 4. Expected Response

| Attribute | Value |
| --- | --- |
| **Success Status Code** | `200 OK` |
| **Content-Type** | `application/json` |
| **Response Headers** | `X-Correlation-ID` |

#### Response Body Schema – `AgeEligibilityCheckResponse`

| Field | Type | Description |
| --- | --- | --- |
| `checkedAge` | integer (1–120) | The age that was checked, after spaces and leading zeros are removed (BR-04); e.g. "018" → 18 |
| `eligibilityStatus` | string (enum) | `ELIGIBLE` when `checkedAge` is 18 or above, `NOT_ELIGIBLE` when below 18 (BR-01, FR-02) |
| `eligibilityMessage` | string | The sentence the screen shows: "You are eligible to vote." or "You are not eligible to vote." (AC-01) |

No check id is returned because nothing is stored (OUT-03).

#### Example Success Response – `200 OK`

```json
{
  "checkedAge": 18,
  "eligibilityStatus": "ELIGIBLE",
  "eligibilityMessage": "You are eligible to vote."
}
```

```json
{
  "checkedAge": 17,
  "eligibilityStatus": "NOT_ELIGIBLE",
  "eligibilityMessage": "You are not eligible to vote."
}
```

---

## 5. Error Codes

#### Standard Error Response Format – `ErrorResponse`

```json
{
  "error": {
    "code": "AEC-4002",
    "message": "Please enter a valid age between 1 and 120.",
    "field": "enteredAge",
    "correlationId": "3f2b6c1e-9a4d-4e2b-8c71-1d2e3f4a5b6c",
    "timestamp": "2026-12-14T10:15:30Z"
  }
}
```

`error` is an `ErrorDetail` object. `field` is present for `AEC-4001` and `AEC-4002` and absent for `AEC-5000`.

#### Error Code Reference

| HTTP Status | Error Code | Message | Cause | Consumer Action |
| --- | --- | --- | --- | --- |
| `400` | `AEC-4001` | Please enter your age. | Age is blank, spaces only, missing or null, or the body is missing or not valid JSON (AC-03 Blank, Spaces only; BR-03, BR-04) | Show the message under the age field; no outcome is shown (AC-02) |
| `400` | `AEC-4002` | Please enter a valid age between 1 and 120. | Age is not a whole number from 1 to 120: e.g. 0, -5, 17.5, 18.0, +18, 121, abc (AC-03 rows Below lowest valid age to Not a number; BR-02, BR-04) | Show the message under the age field; no outcome is shown (AC-02) |
| `500` | `AEC-5000` | We couldn't check your eligibility right now. Please try again. | Unexpected failure inside the service (AC-04) | Show the message; keep the entered age; the person may press Check again (AC-04) |

No `401`, `403`, `404`, `409`, `422`, `429`, `502` or `504`: the API has no authentication, no stored resource, no rate limit and calls no dependency.

---

## 6. Data Model

N/A – because the unit stores no data (OUT-03).

---

## 7. Consumers and Provider

### Provider

| Attribute | Details |
| --- | --- |
| **Providing System / Service** | Age eligibility service |
| **Owning Team** | – |
| **Downstream Dependencies** | None |
| **Support Contact / On-call** | – |

### Resources

N/A – because the unit runs only locally and is not deployed (DD-03).

### Consumers

| Consumer System | Persona | Owning Team | Use Case | Endpoints Used | Expected Volume | Client ID (Prod) | Client ID (Non-prod) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Age Eligibility Checker screen ([ui-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U017/ui/ui-design.md)) | Member of the public | – | Check whether the entered age is eligible to vote | `POST /age-eligibility-checks` | – | – | – |

### Integration Flow

```mermaid
flowchart LR
    Screen["Age Eligibility Checker screen"] -->|"POST /age-eligibility-checks"| Service["Age eligibility service"]
    Service -->|"200 eligibility outcome"| Screen
    Service -.->|"400 AEC-4001 or AEC-4002"| Screen
    Service -.->|"500 AEC-5000"| Screen
```

### Service Levels

| Metric | Target |
| --- | --- |
| **Availability** | – |
| **Response Time (p95)** | – (the screen gives up after 10 seconds, DD-04) |
| **Support Hours** | – |

---

## 8. Logging and Monitoring

### Log Points

| # | Log Point | What to Log | Log Level | Destination |
| --- | --- | --- | --- | --- |
| 1 | **Request In** | Correlation ID, method, path, timestamp | INFO | Console (local run) |
| 2 | **Request Validation** | `AEC-4001` (blank age) and `AEC-4002` (not-valid age), field name `enteredAge`; never the entered value | WARN | Console (local run) |
| 3 | **Business Logic – Key Steps** | Eligibility decided: `eligibilityStatus` (`ELIGIBLE` / `NOT_ELIGIBLE`). No state changes, nothing stored | INFO | Console (local run) |
| 4 | **Exception Handling** | `AEC-5000`, exception type, stack trace | ERROR | Console (local run) |
| 5 | **Response Out** | Correlation ID, status code, duration | INFO | Console (local run) |

Audit Trail: N/A – because no operation changes data.

### Mandatory Fields in Every Log Entry

| Field | Description |
| --- | --- |
| `timestamp` | ISO 8601, UTC |
| `level` | DEBUG / INFO / WARN / ERROR |
| `correlationId` | Same ID across all log lines for one request |
| `service` | `age-eligibility-service` |
| `environment` | `local` |
| `endpoint` | Method + path |
| `statusCode` | HTTP status returned |
| `durationMs` | Processing time |
| `message` | Human-readable description |

`clientId` is left out because the API has no client identity (DD-02).

### Must NOT Be Logged

- Passwords, access tokens, API keys, or secrets
- The entered age (`enteredAge`) and the checked age (`checkedAge`): they are personal data about the person checking
- Full request or response bodies

### Tooling and Retention

| Item | Details |
| --- | --- |
| **Log Aggregation** | N/A – console output only, local run (DD-03) |
| **Tracing / APM** | N/A – local run (DD-03) |
| **Retention Period** | N/A – local run (DD-03) |

### Metrics and Alarms

N/A – because the unit is not deployed (DD-03).

---

## 9. Third-Party APIs

N/A – because the unit calls no third-party API.

---

## 10. Security

| Area | Details |
| --- | --- |
| **Authorization** | `POST /age-eligibility-checks`: anyone, no authentication (OUT-04, DD-02) |
| **Sensitive Data** | `enteredAge` (request) and `checkedAge` (response): personal data, never stored (OUT-03) and never logged (§ 8) |
| **Secrets** | None |

---

## 11. Constraints and Assumptions

| Type | Area | Statement | Confirmed By |
| --- | --- | --- | --- |
| Constraint | Data format | The age is received as text so that BR-04 (spaces, leading zeros, plus sign, decimal point) is decided by the service, not by JSON number parsing | @shinypriscilla-j, 2026-12-14 |
| Assumption | Integration | The service runs only on a developer's machine; no gateway, cloud resource or monitoring tool is involved | @shinypriscilla-j, 2026-12-14 |

---

## 12. Test Access

| Option | Base URL | How to Get Access | Test Data |
| --- | --- | --- | --- |
| Local | `http://localhost:8080/age-eligibility/v1` | No authentication; run the service locally | The ages in [requirements.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U017/requirements.md) AC-01 and AC-03 |

---

## 13. Design Decisions

| ID | Decision | Reason | Decided By | Date |
| --- | --- | --- | --- | --- |
| DD-01 | One REST operation, `POST /age-eligibility-checks`, JSON in and out; the age is sent as text in `enteredAge`; error codes use the prefix `AEC` | The simplest shape for one check; text lets the service apply BR-04 itself | @shinypriscilla-j | 2026-12-14 |
| DD-02 | No authentication or API key | Users are members of the public with no sign-in (OUT-04) | @shinypriscilla-j | 2026-12-14 |
| DD-03 | Runs locally only on port 8080; no cloud resources, logging tools or dashboards | Not deployed for now | @shinypriscilla-j | 2026-12-14 |
| DD-04 | The screen waits up to 10 seconds; no answer, a network failure or `AEC-5000` all show the "couldn't check" message | One clear rule for "cannot be reached" (AC-04) | @shinypriscilla-j | 2026-12-14 |
| DD-05 | The screen refuses a blank or not-valid age itself and calls the API only for a valid one; the API repeats the same checks | Both must refuse (IN-04, IN-05, DEC-04); checking on screen first avoids a needless call | @shinypriscilla-j | 2026-12-14 |

---

## 14. OpenAPI Documentation

| Resource | Link |
| --- | --- |
| **OpenAPI Documentation** | [contracts/openapi.yaml](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U017/contracts/openapi.yaml) |
| **Source Repository** | – |
| **Postman Collection** | – |
| **Developer Portal** | – |

**OpenAPI Version:** 3.0.3

A single OpenAPI specification applies to every environment. Use the base URLs in Section 2 to target one.

---

## 15. References

| Resource | Link |
| --- | --- |
| **OpenAPI Documentation** | [contracts/openapi.yaml](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U017/contracts/openapi.yaml) |
| **Source Repository** | – |
| **Postman Collection** | – |
| **Developer Portal** | – |
| **Intent / Requirements** | [intent.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U017/intent.md), [requirements.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U017/requirements.md) |
| **Codebase Analysis** | – (no target repo set) |
| **Vendor Documentation** | – |
| **Dashboards** | – |
| **Runbook** | – |
| **Test Data Tool** | – |
| **REST Security Standard** | [OWASP REST Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html) |

---

## Change Log

| Version | Date | Author | Change Summary |
| --- | --- | --- | --- |
| 1.0.0 | 2026-12-14 | @shinypriscilla-j | Initial version |

## Approvals

| Role | Name | Date | Status |
| --- | --- | --- | --- |
| API Architect | @shinypriscilla-j | 2026-12-14 | Approved |
| Security | – | – | Pending |
| Product Owner | – | – | Pending |
