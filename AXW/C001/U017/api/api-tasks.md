# API Tasks — Age Eligibility Checker

| | |
|---|---|
| **Project** | AXW — axworks3 |
| **Capability** | AXW-C001 — Features |
| **Unit** | AXW-C001-U017 — age-eligibility-checker |
| **Story** | As a member of the public, I want to enter my age and check whether I am eligible to vote, so that I can easily understand my voting eligibility based on my age (requirements § 1) |
| **Type** | API + UI — the UI side is in ui-tasks.md |
| **Repo** | `arunvijay-vs/voting_check_api` @ `main` · repo and test layout not recorded — Files name the component only |
| **Depends on units** | None |
| **Built from** | requirements.md (40582a2) · api-design.md (v1.0.0, 35ba10b) · contracts/openapi.yaml (ee7999b) |
| **Status** | Approved — B03 blocked by readiness F-01 |
| **Approved by** | @shinypriscilla-j, 2026-12-14 |

## Summary

One operation, `POST /age-eligibility-checks`, that answers eligible or not eligible for a valid age and refuses a blank or not-valid one.
5 development tasks in 4 stages. B03 blocked by readiness F-01 (`checkedAge` in the response).
Size: warning — 26 decision-table rows across AC-01, AC-02, AC-03 and AC-05 (above about 15); 13 development tasks across both files.

> **How to read this.** Work the phases in order. In Development, each task is one commit with two subtasks to
> tick: Build and Unit test. Tasks in the same stage can run in parallel. Code review and Shoulder check are done
> once, for the whole unit.

## Build order

| Stage | Tasks |
|---|---|
| 1 | B01 · B02 |
| 2 | B03 |
| 3 | B04 |
| 4 | B05 |

## Error codes

| Code | Status | When | Message |
|---|---|---|---|
| `AEC-4001` | 400 | Age blank, spaces only, missing or null, or body missing or not valid JSON (AC-03, BR-03, BR-04) | "Please enter your age." |
| `AEC-4002` | 400 | Age not a whole number from 1 to 120: e.g. 0, -5, 17.5, 18.0, +18, 121, abc (AC-03, BR-02, BR-04) | "Please enter a valid age between 1 and 120." |
| `AEC-5000` | 500 | Unexpected failure inside the service (AC-04) | "We couldn't check your eligibility right now. Please try again." |

## Not needed for this unit

- Authentication and authorization — None, members of the public, no sign-in (API § 1, § 10).
- Rate limiting — "–" (API § 1).
- Idempotency key — No, the check stores and changes nothing (API § 1).
- Data model and storage — N/A, the unit stores no data (API § 6).
- Audit trail — N/A, no operation changes data (API § 8).
- Third-party and downstream calls — None (API § 7, § 9).
- Metrics and alarms — N/A, not deployed (API § 8).

## 1 · Development

#### B01 Add the request, response and error types that match the contract
**Depends on:** none
**Covers:** FR-02, FR-03, FR-04, FR-05
**Source:** contracts/openapi.yaml § components · API § 3–5
**Files:** the service's contract types module

- [ ] **Build**
  - `AgeEligibilityCheckRequest`: `enteredAge`, string, nullable.
  - `AgeEligibilityCheckResponse`: `checkedAge` integer 1–120, `eligibilityStatus` enum `ELIGIBLE` / `NOT_ELIGIBLE`, `eligibilityMessage` enum "You are eligible to vote." / "You are not eligible to vote.", all required.
  - `ErrorResponse` with `error` of type `ErrorDetail`: `code` enum `AEC-4001` / `AEC-4002` / `AEC-5000`, `message`, optional `field`, `correlationId`, `timestamp` (date-time); all but `field` required.
  - Types match contracts/openapi.yaml field for field; the stack record doesn't say whether they are generated or hand-written.
- [ ] **Unit test** — the contract types test
  - Each type serialises to the field names, types and enum values in Build.
  - An `AEC-5000` error serialises without `field`.

#### B02 Decide whether an entered age is blank, not valid or a valid age
**Depends on:** none
**Covers:** FR-03, FR-04, BR-02, BR-03, BR-04, AEC-4001, AEC-4002
**Source:** API § 3 Request Body Schema
**Files:** the service's age validation module

- [ ] **Build**
  - Remove spaces before and after the entered text (BR-04).
  - Empty after that, or missing or null → blank → `AEC-4001` (BR-03).
  - Otherwise digits only, no sign, no decimal point; else → `AEC-4002` (BR-02, BR-04).
  - Leading zeros allowed; the value is read as a whole number ("018" → 18).
  - Value from 1 to 120 inclusive; else → `AEC-4002` (BR-02).
  - A valid age returns its whole-number value.
- [ ] **Unit test** — the age validation test
  - 1 and 120 valid; 0 and 121 → `AEC-4002` (boundaries).
  - "   " → `AEC-4001`; " 18 " → 18; "018" → 18; "0018" → 18.
  - "-5", "+18", "17.5", "18.0", "abc" → `AEC-4002`.

#### B03 Answer `POST /age-eligibility-checks` with the eligibility outcome or a refusal
**Depends on:** B01, B02
**Covers:** FR-02, FR-03, FR-04, AC-01, AC-03, BR-01, BR-03, AEC-4001, AEC-4002
**Source:** API § 2–5 · contracts/openapi.yaml `checkAgeEligibility`
**Files:** the service's age eligibility check handler
**Blocked by:** readiness F-01 — `checkedAge` is in the design but no FR or AC requires it, and the screen doesn't read it yet; kept by @shinypriscilla-j (2026-12-14). Returning `checkedAge` waits on architect-unit-design; everything else can be built.

- [ ] **Build**
  - `POST /age-eligibility-checks` under base path `/age-eligibility/v1`, port 8080; no authentication.
  - Body `enteredAge` checked by B02; missing body, not valid JSON, missing or null `enteredAge` → 400 `AEC-4001`.
  - Refusal → 400 `ErrorResponse` with `code`, `message`, `field` = `enteredAge`, `correlationId`, `timestamp`; no outcome.
  - Valid age 18 or above → `ELIGIBLE`, below 18 → `NOT_ELIGIBLE` (BR-01).
  - Success → 200 with `checkedAge` (the B02 value), `eligibilityStatus`, `eligibilityMessage`.
  - `X-Correlation-ID` read from the request, or created when missing; returned on every response.
  - Never store the entered age or the outcome (OUT-03).
- [ ] **Unit test** — the check handler test — **Given** a check request sent straight to the service, **when** it carries the age below (AC-01, AC-03):

  | Input | Result | Covers |
  |---|---|---|
  | "18" | 200 `ELIGIBLE`, `checkedAge` 18 | AC-01/Lowest eligible age, AC-03/Valid age, for contrast |
  | "17" | 200 `NOT_ELIGIBLE`, `checkedAge` 17 | AC-01/Just below eligible age |
  | "1" | 200 `NOT_ELIGIBLE` | AC-01/Lowest valid age |
  | "120" | 200 `ELIGIBLE` | AC-01/Highest valid age |
  | " 18 " | 200 `ELIGIBLE`, `checkedAge` 18 | AC-01/Spaces around the age, BR-04 |
  | "018" | 200 `ELIGIBLE`, `checkedAge` 18 | AC-01/Leading zero, BR-04 |

  **Refused** — each returns 400 with its code, `field` `enteredAge`, and no outcome.

  | Input | Code | Covers |
  |---|---|---|
  | "" | `AEC-4001` | AC-03/Blank |
  | "   " | `AEC-4001` | AC-03/Spaces only |
  | "0" | `AEC-4002` | AC-03/Below lowest valid age |
  | "17.5" | `AEC-4002` | AC-03/Decimal |
  | "+18" | `AEC-4002` | AC-03/Leading plus sign |
  | "121" | `AEC-4002` | AC-03/Above highest valid age |
  | "abc" | `AEC-4002` | AC-03/Not a number |
  | no body · `{}` · `{"enteredAge": null}` · not valid JSON | `AEC-4001` | BR-03 |

  - `X-Correlation-ID` sent → the same value returned; not sent → one is returned.

#### B04 Return `AEC-5000` when the check fails unexpectedly
**Depends on:** B03
**Covers:** FR-05, AC-04, AEC-5000
**Source:** API § 5
**Files:** the service's error handler

- [ ] **Build**
  - Any unexpected failure while checking → 500 `ErrorResponse` with `AEC-5000`, `correlationId`, `timestamp`; no `field`; no outcome.
  - `X-Correlation-ID` returned on the 500 response.
- [ ] **Unit test** — the error handler test
  - A failure forced inside the check → 500 `AEC-5000`, no `field`, no outcome.

#### B05 Write the log points and keep the age out of the logs
**Depends on:** B03, B04
**Covers:** FR-02, FR-03, FR-04, FR-05, AEC-4001, AEC-4002, AEC-5000
**Source:** API § 8
**Files:** the service's logging setup and the check handler

- [ ] **Build**
  - Request In, INFO: correlation ID, method, path, timestamp.
  - Request Validation, WARN: `AEC-4001` or `AEC-4002` and field name `enteredAge`.
  - Business Logic, INFO: `eligibilityStatus` decided.
  - Exception Handling, ERROR: `AEC-5000`, exception type, stack trace.
  - Response Out, INFO: correlation ID, status code, duration.
  - Every entry has `timestamp` (ISO 8601 UTC), `level`, `correlationId`, `service` `age-eligibility-service`, `environment` `local`, `endpoint`, `statusCode`, `durationMs`, `message`; output to the console.
  - Never log `enteredAge` or `checkedAge`.
  - Never log full request or response bodies.
- [ ] **Unit test** — the logging test
  - Each log point in Build is written once per request at its level, with every mandatory field and one correlation ID.
  - A refused and a successful request: no log line holds the entered or checked age, or a body.

## 2 · Unit test

- [ ] The full unit-test suite passes in one run.
- [ ] Every AC and decision-table row in Coverage has a passing unit test.

## 3 · Code review

| # | Check | Source | ✓ |
|---|---|---|---|
| 1 | `POST /age-eligibility-checks` matches its method, path, request and response | API § 2–4 · contracts/openapi.yaml | [ ] |
| 2 | Every error code is returned with the exact code, status and message; no outcome on a refusal | API § 5 | [ ] |
| 3 | Every log point is written at its level, with the mandatory fields | API § 8 | [ ] |
| 4 | `enteredAge`, `checkedAge` and full bodies are never logged | API § 8 Must NOT Be Logged · § 10 | [ ] |
| 5 | Nothing is stored; no criterion other than age; no country rules; no sign-in | requirements § 2 Out | [ ] |
| 6 | Every Development task has its unit tests in the same commit | § 1 | [ ] |

**Reviewed by:** — · **Date:** —

## 4 · Shoulder check (manual)

| AC | Show | Expect | ✓ |
|---|---|---|---|
| AC-01 Eligibility outcome for a valid age | Send "18", "17", "1", "120", " 18 ", "018" | 200; eligible, not eligible, not eligible, eligible, eligible, eligible | [ ] |
| AC-03 Refused by the backend | Send blank, "   ", "0", "17.5", "+18", "121", "abc"; then "18" | 400 `AEC-4001` for the first two, `AEC-4002` for the rest; "18" → 200 eligible | [ ] |
| AC-04 Check cannot be done | Force an unexpected failure while checking "25" | 500 `AEC-5000` | [ ] |

**Checked by:** — · **With developer:** — · **Date:** —

## Coverage

| Requirement | Built by | Unit tested by | Shoulder check |
|---|---|---|---|
| FR-02 Decide and return the outcome | B01, B03, B05 | B03 | — |
| FR-03 Refuse a blank age | B02, B03, B05 | B02, B03 | — |
| FR-04 Refuse a not-valid age | B02, B03, B05 | B02, B03 | — |
| FR-05 Tell when the check can't be done | B04, B05 | B04 | — |
| AC-01 Outcome for a valid age (6 rows) | B03 | B03 | ✓ |
| AC-03 Refused by the backend (8 rows) | B03 | B03 | ✓ |
| AC-04 Check cannot be done | B04 | B04 | ✓ |
| BR-01 18 or above is eligible | B03 | B03 | — |
| BR-02 Whole number 1–120 | B02 | B02, B03 | — |
| BR-03 Blank refused | B02, B03 | B02, B03 | — |
| BR-04 Spaces, leading zeros, sign, decimal | B02 | B02, B03 | — |
| `AEC-4001` | B02, B03 | B02, B03, B05 | — |
| `AEC-4002` | B02, B03 | B02, B03, B05 | — |
| `AEC-5000` | B04 | B04, B05 | — |

FR-01, FR-06, AC-02, AC-05 and AC-06 are screen-only and are built in ui-tasks.md.

Awaiting QA validation: contract tests of `POST /age-eligibility-checks` against contracts/openapi.yaml.

All requirements built and unit tested ✓

## Change log

| Date | Change | By |
|---|---|---|
| 2026-12-14 | v1 — initial tasks; approved, proceeding despite the size warning | @shinypriscilla-j |
