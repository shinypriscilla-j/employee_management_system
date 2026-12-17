# Date-of-Birth Eligibility Check API – API Documentation

| Field | Details |
| --- | --- |
| **API Name** | Date-of-Birth Eligibility Check API |
| **Version** | v1.0.0 |
| **Status** | In Review |
| **Target Repo** | `ArunVijay-VS/voting_check_api` |
| **Target Branch** | `AXW-C001-U018-api` |
| **Owner Team** | – |
| **Technical Contact** | @ArunVijay-VS |
| **Last Updated** | 2026-12-17 |

## Overview

This operation takes a member of the public's date of birth and their own local date, works out their age in completed years and tells them whether they meet the minimum age requirement of 18 (BR-01, BR-02). It refuses an empty, unreadable, not-real, future or over-120 date of birth (BR-04, BR-06, BR-07, BR-10), never claims legal eligibility to vote (BR-11) and stores nothing (OUT-04). It is added to the existing age eligibility service beside the age-entry check, which is unchanged (FR-06). Its only consumer is the date-of-birth section of the checker page described in [ui-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U018/ui/ui-design.md).

Existing codebase: docs/codebase-analysis/voting_check_api.md (commit 0829ed1)

---

## 1. API Type

| Attribute | Value |
| --- | --- |
| **API Style** | REST |
| **Communication** | Synchronous |
| **Protocol** | HTTP (local run only, DD-05) |
| **Data Format** | application/json |
| **Exposure** | Public |
| **Authentication** | None – members of the public, no sign-in (OUT-05, DD-05) |
| **Rate Limit** | – (none given by any AC) |
| **Idempotent** | No – the check stores nothing and changes nothing, so a repeated call returns the same answer; no idempotency key is needed |

---

## 2. Endpoint

### Base URLs

| Environment | Base URL |
| --- | --- |
| Development (local) | `http://localhost:8080/age-eligibility/v1` |
| QA / Test | – (not deployed, DD-05) |
| UAT / Staging | – (not deployed, DD-05) |
| Production | – (not deployed, DD-05) |

### Endpoint Summary

| Method | Path | Description |
| --- | --- | --- |
| `POST` | `/date-of-birth-eligibility-checks` | New. Work out the age from a date of birth and the person's local date and say whether the minimum age requirement of 18 is met, or refuse a not-valid date of birth (FR-02, FR-03) |
| `POST` | `/age-eligibility-checks` | Reuses EP-01 unchanged. The existing age-entry check keeps its request, response and error codes (FR-06, AC-10) |

---

## 3. Request Body / Expected Parameters

### Endpoint: `POST /date-of-birth-eligibility-checks`

#### Headers

| Header | Required | Example | Description |
| --- | --- | --- | --- |
| `Authorization` | No | – | Not used: any member of the public may call this operation (OUT-05, DD-05) |
| `Content-Type` | Yes | `application/json` | Request payload format |
| `X-Correlation-ID` | No | `3f2b6c1e-9a4d-4e2b-8c71-1d2e3f4a5b6c` | Traces one check through the logs; the service creates one when it is missing and returns it in the response (existing behaviour of the service) |

#### Path Parameters

N/A – because the operation acts on no stored resource.

#### Query Parameters

N/A – because this is not a list operation.

#### Request Body Schema – `DateOfBirthEligibilityCheckRequest`

| Field | Type | Required | Constraints | Description |
| --- | --- | --- | --- | --- |
| `dateOfBirth` | string | Yes | Missing, `null`, empty or spaces only → `AEC-4003` (BR-10). Otherwise it must be exactly `YYYY-MM-DD` and a real calendar date; 29 February only in a leap year (BR-04) → else `AEC-4004`. It must not be later than `localDate` (BR-06) → else `AEC-4005`. The age it gives on `localDate` must be 0 to 120 inclusive (BR-07, BR-08) → else `AEC-4004` | The person's date of birth. Sent as text, not a date type, so the service itself refuses unreadable and not-real dates such as "abc" or "2007-02-30" with the right message (DD-03) |
| `localDate` | string | Yes | Exactly `YYYY-MM-DD`, a real calendar date, and no more than one day before or after the server's current UTC date (DD-02) → else `AEC-4006` | Today's date where the person is, as their device shows it. The age is worked out as of this date (BR-03, AC-03) |

Checks run in this order and the first one that fails decides the answer: `dateOfBirth` empty (`AEC-4003`), `dateOfBirth` unreadable or not a real date (`AEC-4004`), `localDate` not valid (`AEC-4006`), `dateOfBirth` after `localDate` (`AEC-4005`), age above 120 (`AEC-4004`). A body that is missing or not valid JSON is treated as an empty date of birth (`AEC-4003`), the same convention as the existing age-entry check.

**Age rule** (BR-01, BR-05): age = year of `localDate` − year of `dateOfBirth`, minus 1 when the month and day of `localDate` come before the month and day of `dateOfBirth`. Because 29 February is compared as month 2, day 29, a person born on 29 February has not had their birthday on 28 February and has had it on 1 March in a year that is not a leap year (AC-02).

#### Example Request

```
POST /age-eligibility/v1/date-of-birth-eligibility-checks HTTP/1.1
Host: localhost:8080
Content-Type: application/json
X-Correlation-ID: 3f2b6c1e-9a4d-4e2b-8c71-1d2e3f4a5b6c
```

```json
{
  "dateOfBirth": "2008-12-15",
  "localDate": "2026-12-15"
}
```

#### cURL Example

```bash
curl -X POST "http://localhost:8080/age-eligibility/v1/date-of-birth-eligibility-checks" \
  -H "Content-Type: application/json" \
  -H "X-Correlation-ID: 3f2b6c1e-9a4d-4e2b-8c71-1d2e3f4a5b6c" \
  -d '{ "dateOfBirth": "2008-12-15", "localDate": "2026-12-15" }'
```

---

## 4. Expected Response

| Attribute | Value |
| --- | --- |
| **Success Status Code** | `200 OK` |
| **Content-Type** | `application/json` |
| **Response Headers** | `X-Correlation-ID` |

#### Response Body Schema – `DateOfBirthEligibilityCheckResponse`

| Field | Type | Description |
| --- | --- | --- |
| `calculatedAge` | integer (0–120) | The person's age in completed years on `localDate` (BR-01, BR-05, BR-08; AC-01) |
| `ageRequirementStatus` | string (enum) | `MET` when `calculatedAge` is 18 or above, `NOT_MET` when below 18 (BR-02). The screen shows `MET` as "Requirement met" and `NOT_MET` as "Requirement not met" (AC-01) |
| `ageRequirementMessage` | string | `MET`: "You meet the minimum age requirement of 18 years." `NOT_MET`: "You must be at least 18 years old to meet the minimum age requirement." (BR-09). Never says the person is eligible or registered to vote (BR-11) |

No check id is returned because nothing is stored (OUT-04).

#### Example Success Response – `200 OK`

```json
{
  "calculatedAge": 18,
  "ageRequirementStatus": "MET",
  "ageRequirementMessage": "You meet the minimum age requirement of 18 years."
}
```

```json
{
  "calculatedAge": 17,
  "ageRequirementStatus": "NOT_MET",
  "ageRequirementMessage": "You must be at least 18 years old to meet the minimum age requirement."
}
```

---

## 5. Error Codes

#### Standard Error Response Format – `ErrorResponse`

The existing error format of the service, unchanged.

```json
{
  "error": {
    "code": "AEC-4005",
    "message": "Date of birth cannot be in the future.",
    "field": "dateOfBirth",
    "correlationId": "3f2b6c1e-9a4d-4e2b-8c71-1d2e3f4a5b6c",
    "timestamp": "2026-12-15T05:30:00Z"
  }
}
```

`error` is an `ErrorDetail` object. `field` is `dateOfBirth` for `AEC-4003`, `AEC-4004` and `AEC-4005`, `localDate` for `AEC-4006`, and absent for `AEC-5000`.

#### Error Code Reference

| HTTP Status | Error Code | Message | Cause | Consumer Action |
| --- | --- | --- | --- | --- |
| `400` | `AEC-4003` | Please enter your date of birth. | Date of birth missing, null, empty or spaces only, or the body is missing or not valid JSON (AC-05 Empty; BR-10) | Show the message under the date of birth field; no age or result is shown (AC-04, AC-06) |
| `400` | `AEC-4004` | Please enter a valid date of birth. | Date of birth not in `YYYY-MM-DD` form, not a real calendar date, 29 February in a non-leap year, or giving an age above 120 (AC-05 Not a date, Day that does not exist, 29 Feb in a non-leap year, Age above 120; BR-04, BR-07, BR-10, Q-01) | Show the message under the date of birth field; no age or result is shown (AC-04, AC-06) |
| `400` | `AEC-4005` | Date of birth cannot be in the future. | Date of birth later than `localDate` (AC-05 Tomorrow; BR-06, BR-10) | Show the message under the date of birth field; no age or result is shown (AC-04, AC-06) |
| `400` | `AEC-4006` | We couldn't check your eligibility right now. Please try again. | `localDate` missing, not a real `YYYY-MM-DD` date, or more than one day from the server's UTC date (AC-03; DD-02). The screen always sends a valid one, so a person sees this only if their device date is wrong | Show the could-not-check message; keep the date of birth; no age or result is shown (AC-07) |
| `500` | `AEC-5000` | We couldn't check your eligibility right now. Please try again. | Unexpected failure inside the service (AC-07; existing code) | Show the message; keep the date of birth; the person may press Check Eligibility again (AC-07) |

`AEC-4001`, `AEC-4002` and `AEC-5000` of the age-entry check are unchanged (AC-10). No `401`, `403`, `404`, `409`, `422`, `429`, `502` or `504`: the API has no authentication, no stored resource, no rate limit and calls no dependency.

---

## 6. Data Model

N/A – because the unit stores no data (OUT-04).

---

## 7. Consumers and Provider

### Provider

| Attribute | Details |
| --- | --- |
| **Providing System / Service** | Age eligibility service (existing, extended) |
| **Owning Team** | – |
| **Downstream Dependencies** | None. The service is the one built for AXW-C001-U017; this unit adds an operation to it and depends on no other system |
| **Support Contact / On-call** | – |

### Resources

N/A – because the unit runs only locally and is not deployed (DD-05).

### Consumers

| Consumer System | Persona | Owning Team | Use Case | Endpoints Used | Expected Volume | Client ID (Prod) | Client ID (Non-prod) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Voter eligibility checker page, date-of-birth section ([ui-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U018/ui/ui-design.md)) | Member of the public | – | Find out their age and whether they meet the minimum age requirement of 18 | `POST /date-of-birth-eligibility-checks` | – | – | – |

### Integration Flow

```mermaid
flowchart LR
    Screen["Date of birth section of checker page"] -->|"POST /date-of-birth-eligibility-checks"| Service["Age eligibility service"]
    Service -->|"200 age and requirement result"| Screen
    Service -.->|"400 AEC-4003 to AEC-4006"| Screen
    Service -.->|"500 AEC-5000"| Screen
```

### Service Levels

| Metric | Target |
| --- | --- |
| **Availability** | – |
| **Response Time (p95)** | – (the screen gives up after 10 seconds, DD-06) |
| **Support Hours** | – |

---

## 8. Logging and Monitoring

### Log Points

| # | Log Point | What to Log | Log Level | Destination |
| --- | --- | --- | --- | --- |
| 1 | **Request In** | Correlation ID, method, path, timestamp (existing middleware) | INFO | Console (local run) |
| 2 | **Request Validation** | `AEC-4003` (empty date of birth), `AEC-4004` (not-valid date of birth), `AEC-4005` (future date of birth) with field `dateOfBirth`; `AEC-4006` (not-valid local date) with field `localDate`; never the values sent | WARN | Console (local run) |
| 3 | **Business Logic – Key Steps** | Age requirement decided: `ageRequirementStatus` (`MET` / `NOT_MET`). No state changes, nothing stored | INFO | Console (local run) |
| 4 | **Exception Handling** | `AEC-5000`, exception type, stack trace | ERROR | Console (local run) |
| 5 | **Response Out** | Correlation ID, status code, duration (existing middleware) | INFO | Console (local run) |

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

`clientId` is left out because the API has no client identity (DD-05).

### Must NOT Be Logged

- Passwords, access tokens, API keys, or secrets
- The date of birth (`dateOfBirth`), the local date (`localDate`) and the calculated age (`calculatedAge`): they are personal data about the person checking
- Full request or response bodies

### Tooling and Retention

| Item | Details |
| --- | --- |
| **Log Aggregation** | N/A – console output only, local run (DD-05) |
| **Tracing / APM** | N/A – local run (DD-05) |
| **Retention Period** | N/A – local run (DD-05) |

### Metrics and Alarms

N/A – because the unit is not deployed (DD-05).

---

## 9. Third-Party APIs

N/A – because the unit calls no third-party API.

---

## 10. Security

| Area | Details |
| --- | --- |
| **Authorization** | `POST /date-of-birth-eligibility-checks`: anyone, no authentication (OUT-05, DD-05) |
| **Sensitive Data** | `dateOfBirth` and `localDate` (request) and `calculatedAge` (response): personal data, never stored (OUT-04) and never logged (§ 8) |
| **Secrets** | None |

---

## 11. Constraints and Assumptions

| Type | Area | Statement | Confirmed By |
| --- | --- | --- | --- |
| Constraint | Data format | The date of birth and local date are received as text in `YYYY-MM-DD` form, so the service itself decides what is unreadable or not a real date | @ArunVijay-VS, 2026-12-15 |
| Constraint | Integration | The server cannot know the person's local date, so the caller sends it; it is trusted only within one day of the server's UTC date, which covers every time zone from UTC−12 to UTC+14 | @ArunVijay-VS, 2026-12-15 |
| Assumption | Integration | The service runs only on a developer's machine; no gateway, cloud resource or monitoring tool is involved | @ArunVijay-VS, 2026-12-15 |

---

## 12. Test Access

| Option | Base URL | How to Get Access | Test Data |
| --- | --- | --- | --- |
| Local | `http://localhost:8080/age-eligibility/v1` | No authentication; run the service locally | The dates in [requirements.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U018/requirements.md) AC-01 to AC-05, sent with `localDate` set to the AC's local date |

---

## 13. Design Decisions

| ID | Decision | Reason | Decided By | Date |
| --- | --- | --- | --- | --- |
| DD-01 | One new REST operation, `POST /date-of-birth-eligibility-checks`, in the existing service under `/age-eligibility/v1`, using its error format; new codes continue the `AEC` family as `AEC-4003` to `AEC-4006`. The requirement's sample path `/api/v1/voter-eligibility` and code `INVALID_DATE_OF_BIRTH` are not used | Follows the existing API's conventions (DEC-09) and sits beside the age-entry check (DEC-01) | @ArunVijay-VS | 2026-12-15 |
| DD-02 | The caller sends the person's local date as `localDate`; it is accepted only within one day of the server's UTC date, else `AEC-4006` | The age must use the person's local date (DEC-06, AC-03), which the server cannot know | @ArunVijay-VS | 2026-12-15 |
| DD-03 | `dateOfBirth` and `localDate` are text in `YYYY-MM-DD` form | Lets the service refuse unreadable and not-real dates with the AC-05 messages | @ArunVijay-VS | 2026-12-15 |
| DD-04 | The response holds `calculatedAge`, `ageRequirementStatus` (`MET` / `NOT_MET`) and `ageRequirementMessage` | Exactly what AC-01 shows: the age, the result and the message | @ArunVijay-VS | 2026-12-15 |
| DD-05 | No authentication; runs locally only on port 8080; no cloud resources, logging tools or dashboards | Same as the existing age-entry check; members of the public with no sign-in (OUT-05) | @ArunVijay-VS | 2026-12-15 |
| DD-06 | The screen refuses a not-valid date of birth itself and calls the API only for a valid one; it waits up to 10 seconds, and no answer, a network failure, `AEC-4006` or `AEC-5000` all show the could-not-check message | Both must refuse (IN-04 to IN-07); one clear rule for AC-07; same as the age-entry check | @ArunVijay-VS | 2026-12-15 |

---

## 14. OpenAPI Documentation

| Resource | Link |
| --- | --- |
| **OpenAPI Documentation** | [contracts/openapi.yaml](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U018/contracts/openapi.yaml) |
| **Source Repository** | [ArunVijay-VS/voting_check_api](https://github.com/ArunVijay-VS/voting_check_api) |
| **Postman Collection** | – |
| **Developer Portal** | – |

**OpenAPI Version:** 3.0.3

A single OpenAPI specification applies to every environment. Use the base URLs in Section 2 to target one.

---

## 15. References

| Resource | Link |
| --- | --- |
| **OpenAPI Documentation** | [contracts/openapi.yaml](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U018/contracts/openapi.yaml) |
| **Source Repository** | [ArunVijay-VS/voting_check_api](https://github.com/ArunVijay-VS/voting_check_api) |
| **Postman Collection** | – |
| **Developer Portal** | – |
| **Intent / Requirements** | [intent.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U018/intent.md), [requirements.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U018/requirements.md) |
| **Codebase Analysis** | docs/codebase-analysis/voting_check_api.md (commit 0829ed1) |
| **Vendor Documentation** | – |
| **Dashboards** | – |
| **Runbook** | – |
| **Test Data Tool** | – |
| **REST Security Standard** | [OWASP REST Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html) |

---

## Change Log

| Version | Date | Author | Change Summary |
| --- | --- | --- | --- |
| 1.0.0 | 2026-12-15 | @ArunVijay-VS | Initial version |
| 1.0.0 | 2026-12-17 | @ArunVijay-VS | Target Branch changed from `main` to `AXW-C001-U018-api` to match the unit record; no design change |

## Approvals

| Role | Name | Date | Status |
| --- | --- | --- | --- |
| API Architect | @ArunVijay-VS | 2026-12-15 | Approved |
| Security | – | – | Pending |
| Product Owner | – | – | Pending |
