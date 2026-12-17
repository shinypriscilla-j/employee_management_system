# API Tasks — Date-of-Birth Age Eligibility Checker

| | |
|---|---|
| **Project** | AXW — axworks3 |
| **Capability** | AXW-C001 — Features |
| **Unit** | AXW-C001-U018 — dob-age-eligibility-checker |
| **Story** | As a member of the public, I want to enter my date of birth and have my age worked out for me, so that I can find out accurately whether I meet the minimum voting age of 18 without having to calculate my age myself, while still being able to enter my age directly if I prefer (requirements § 1) |
| **Type** | API + UI — the UI side is in ui-tasks.md |
| **Repo** | ArunVijay-VS/voting_check_api @ AXW-C001-U018-api · layout not recorded — Files name the component only |
| **Depends on units** | AXW-C001-U017 — the existing age eligibility service, its `POST /age-eligibility-checks` operation, error format and correlation-ID middleware (handed-off) |
| **Built from** | requirements.md (049438d) · api-design.md (v1.0.0, 8d4980d) · contracts/openapi.yaml (38f1e1c) |
| **Status** | Approved |
| **Approved by** | @ArunVijay-VS, 2026-12-17 |

## Summary

Adds `POST /date-of-birth-eligibility-checks` to the existing age eligibility service, beside the unchanged age-entry check.
5 development tasks in 3 stages. Nothing blocked.
Size: warning — 31 decision-table rows across the unit's ACs (above about 15); 13 development tasks and 5 error codes pass.

> **How to read this.** Work the phases in order. In Development, each task is one commit with two subtasks to
> tick: Build and Unit test. Tasks in the same stage can run in parallel. Code review and Shoulder check are done
> once, for the whole unit.

## Build order

| Stage | Tasks |
|---|---|
| 1 | B01 · B02 · B03 |
| 2 | B04 |
| 3 | B05 |

## Error codes

| Code | Status | When | Message |
|---|---|---|---|
| `AEC-4003` | 400 | `dateOfBirth` missing, null, empty or spaces only, or the body is missing or not valid JSON (AC-05 Empty, BR-10) | "Please enter your date of birth." |
| `AEC-4004` | 400 | `dateOfBirth` not `YYYY-MM-DD`, not a real calendar date, 29 February in a non-leap year, or giving an age above 120 (AC-05, BR-04, BR-07, BR-10) | "Please enter a valid date of birth." |
| `AEC-4005` | 400 | `dateOfBirth` later than `localDate` (AC-05 Tomorrow, BR-06, BR-10) | "Date of birth cannot be in the future." |
| `AEC-4006` | 400 | `localDate` missing, not a real `YYYY-MM-DD` date, or more than one day from the server's UTC date (AC-03, DD-02) | "We couldn't check your eligibility right now. Please try again." |
| `AEC-5000` | 500 | Unexpected failure inside the service (AC-07) | "We couldn't check your eligibility right now. Please try again." |

## Not needed for this unit

- Authentication and roles — None, any member of the public may call (API § 1, § 3 Headers).
- Rate limit — "–" (API § 1).
- Idempotency key — No, the check stores and changes nothing (API § 1).
- Data model — N/A, the unit stores no data (API § 6).
- Audit trail — N/A, no operation changes data (API § 8).
- Downstream and third-party calls — None (API § 7, § 9).
- Metrics and alarms — N/A, not deployed (API § 8).

## 1 · Development

#### B01 Add the date-of-birth check request, response and error types to match the contract
**Depends on:** none
**Covers:** FR-02, FR-03, AEC-4003, AEC-4004, AEC-4005, AEC-4006
**Source:** contracts/openapi.yaml § components.schemas · API § 3–5
**Files:** the age eligibility service's request/response model module

- [ ] **Build**
  - `DateOfBirthEligibilityCheckRequest`: `dateOfBirth` string, `localDate` string, both required; held as text, not a date type (DD-03).
  - `DateOfBirthEligibilityCheckResponse`: `calculatedAge` integer 0–120, `ageRequirementStatus` enum `MET` · `NOT_MET`, `ageRequirementMessage` string; all required.
  - Add `AEC-4003`, `AEC-4004`, `AEC-4005`, `AEC-4006` to the service's existing error codes, each with its status and message; `AEC-5000` reused unchanged.
  - Reuse the existing `ErrorResponse` / `ErrorDetail` shape; `field` is `dateOfBirth` for 4003–4005, `localDate` for 4006, absent for 5000.
  - Types match the contract field for field (generated or hand-written: the stack records neither).
- [ ] **Unit test** — the model module's unit-test file
  - Each contract example (request `eighteenToday`, responses `met` / `notMet`, errors `AEC-4003`–`AEC-5000`) round-trips through the types unchanged.

#### B02 Work out the age in completed years and the requirement result
**Depends on:** none
**Covers:** FR-02, AC-01, AC-02, BR-01, BR-02, BR-05, BR-08, BR-09, BR-11
**Source:** API § 3 Age rule, § 4
**Files:** the age eligibility service's domain-rule module

- [ ] **Build**
  - age = year of `localDate` − year of `dateOfBirth`, minus 1 when `localDate`'s month and day come before `dateOfBirth`'s (BR-01).
  - 29 February is compared as month 2, day 29, so the birthday falls on 1 March in a non-leap year (BR-05).
  - age ≥ 18 → `MET`; age < 18 → `NOT_MET` (BR-02).
  - `MET` → "You meet the minimum age requirement of 18 years."; `NOT_MET` → "You must be at least 18 years old to meet the minimum age requirement." (BR-09).
  - Never returns wording that says the person is eligible or registered to vote (BR-11).
- [ ] **Unit test** — the domain-rule unit-test file — **Given** local date 2026-12-15 unless the row says otherwise (AC-01, AC-02):

  | Date of birth | Local date | Result | Covers |
  |---|---|---|---|
  | 2001-06-15 | 2026-12-15 | 25 · `MET` | AC-01/Aged 25 |
  | 2008-12-15 | 2026-12-15 | 18 · `MET` | AC-01/18th birthday is today, BR-01 |
  | 2008-12-16 | 2026-12-15 | 17 · `NOT_MET` | AC-01/18th birthday is tomorrow, BR-01 |
  | 2026-12-15 | 2026-12-15 | 0 · `NOT_MET` | AC-01/Born today, BR-08 |
  | 1905-12-16 | 2026-12-15 | 120 · `MET` | AC-01/Highest valid age |
  | 2004-02-29 | 2026-12-15 | 22 · `MET` | AC-01/Born on 29 Feb of a leap year |
  | 2008-02-29 | 2026-02-28 | 17 · `NOT_MET` | AC-02/Day before 1 March, BR-05 |
  | 2008-02-29 | 2026-03-01 | 18 · `MET` | AC-02/1 March, BR-05 |

  - Each result carries its BR-09 message; neither message contains "eligible to vote" (BR-11).

#### B03 Refuse a not-valid date of birth or local date, in the checking order
**Depends on:** none
**Covers:** FR-03, BR-04, BR-06, BR-07, BR-10, AEC-4003, AEC-4004, AEC-4005, AEC-4006
**Source:** API § 3 Request Body Schema and check order, § 5
**Files:** the age eligibility service's request-validation module

- [ ] **Build**
  - Checks run in this order; the first failure decides the answer.
  - `dateOfBirth` missing, null, empty or spaces only → `AEC-4003`.
  - `dateOfBirth` not exactly `YYYY-MM-DD` or not a real calendar date (29 February only in a leap year) → `AEC-4004` (BR-04).
  - `localDate` missing, not a real `YYYY-MM-DD` date, or more than one day before or after the server's current UTC date → `AEC-4006` (DD-02).
  - `dateOfBirth` later than `localDate` → `AEC-4005` (BR-06).
  - Age on `localDate` above 120 → `AEC-4004` (BR-07).
- [ ] **Unit test** — the request-validation unit-test file
  - Each refusal in Build → its code and field.
  - Order: empty `dateOfBirth` with a bad `localDate` → `AEC-4003`; `abc` with a bad `localDate` → `AEC-4004`; future `dateOfBirth` with a bad `localDate` → `AEC-4006`.
  - "   " (spaces only) → `AEC-4003`; 2005-06 → `AEC-4004`.
  - `localDate` = server UTC date ± 1 day → accepted; ± 2 days → `AEC-4006`.

#### B04 Add `POST /date-of-birth-eligibility-checks` beside the unchanged age-entry check
**Depends on:** B01, B02, B03
**Covers:** FR-02, FR-03, FR-06, AC-03, AC-05, AC-10, AEC-4003, AEC-4004, AEC-4005, AEC-4006, AEC-5000
**Source:** API § 2, § 3, § 4, § 5 · contracts/openapi.yaml `checkDateOfBirthEligibility`
**Files:** the age eligibility service's routing / controller module

- [ ] **Build**
  - `POST /age-eligibility/v1/date-of-birth-eligibility-checks`, JSON in and out, no authentication.
  - Validates with B03; on success returns `200` with B02's `calculatedAge`, `ageRequirementStatus`, `ageRequirementMessage`.
  - A refusal returns `400` with `ErrorResponse` (code, message, field, correlationId, timestamp); no age or result.
  - A missing body or one that is not valid JSON → `AEC-4003`.
  - Any unexpected failure → `500` `AEC-5000`, no `field`.
  - `X-Correlation-ID` handled by the existing middleware and returned on every response.
  - Nothing is stored and no other system is called (OUT-04, OUT-07).
  - `POST /age-eligibility-checks` and its codes `AEC-4001`, `AEC-4002`, `AEC-5000` are left unchanged (FR-06).
- [ ] **Unit test** — the controller unit-test file — **Given** the server's UTC date is 2026-12-15 and `localDate` is 2026-12-15, **when** the request carries the date of birth below (AC-05):

  | Date of birth sent | Result | Covers |
  |---|---|---|
  | 2008-12-15 | `200` · 18 · `MET` | AC-05/Valid date, for contrast |

  **Refused** — each returns `400`, its code, no age and no result.

  | Date of birth sent | Code | Covers |
  |---|---|---|
  | (nothing) | `AEC-4003` | AC-05/Empty |
  | abc | `AEC-4004` | AC-05/Not a date |
  | 2007-02-30 | `AEC-4004` | AC-05/Day that does not exist |
  | 2007-02-29 | `AEC-4004` | AC-05/29 Feb in a non-leap year, BR-04 |
  | 1905-12-15 | `AEC-4004` | AC-05/Age above 120, BR-07 |
  | 2026-12-16 | `AEC-4005` | AC-05/Tomorrow, BR-06 |

  - AC-03: server UTC date 2026-12-15, `localDate` 2026-12-16, `dateOfBirth` 2008-12-16 → `200` · 18 · `MET`.
  - No body, and a body that is not JSON → `400` `AEC-4003`.
  - A forced internal failure → `500` `AEC-5000`, no `field`.
  - `X-Correlation-ID` sent is returned; when missing, one is created and returned.
  - AC-10: the existing age-entry unit tests pass unchanged.

#### B05 Log each check at its log points, never the dates or the age
**Depends on:** B04
**Covers:** FR-03, AEC-4003, AEC-4004, AEC-4005, AEC-4006, AEC-5000
**Source:** API § 8 Log Points, Mandatory Fields, Must NOT Be Logged
**Files:** the age eligibility service's routing / controller module

- [ ] **Build**
  - Request Validation: `AEC-4003`, `AEC-4004`, `AEC-4005` with field `dateOfBirth`, `AEC-4006` with field `localDate`, at WARN.
  - Business Logic: the decided `ageRequirementStatus` (`MET` / `NOT_MET`) at INFO.
  - Exception Handling: `AEC-5000` with exception type and stack trace at ERROR.
  - Request In and Response Out stay with the existing middleware.
  - Every entry carries `timestamp`, `level`, `correlationId`, `service` = `age-eligibility-service`, `environment` = `local`, `endpoint`, `statusCode`, `durationMs`, `message`.
  - Never log `dateOfBirth`, `localDate` or `calculatedAge`.
  - Never log full request or response bodies.
- [ ] **Unit test** — the controller unit-test file
  - Each log point in Build → written at its level with the mandatory fields.
  - For a success and for each refusal, no log line contains the sent date of birth, the local date or the age.

## 2 · Unit test

- [ ] The full unit-test suite passes in one run.
- [ ] Every AC and decision-table row in Coverage has a passing unit test.

## 3 · Code review

| # | Check | Source | ✓ |
|---|---|---|---|
| 1 | `POST /date-of-birth-eligibility-checks` matches its path, request, `200` response and error responses | API § 2–4 · contracts/openapi.yaml | [ ] |
| 2 | Every error code is produced with the exact code, status and field, in the checking order, with no age or result on a refusal | API § 3, § 5 | [ ] |
| 3 | The operation needs no authentication | API § 3 Headers, § 10 | [ ] |
| 4 | Every log point is written at its level, with the mandatory fields | API § 8 | [ ] |
| 5 | `dateOfBirth`, `localDate`, `calculatedAge` and full bodies are never logged | API § 8 Must NOT Be Logged, § 10 | [ ] |
| 6 | `POST /age-eligibility-checks` and its codes are unchanged | API § 2 · FR-06 | [ ] |
| 7 | Nothing out of scope is built: nothing stored, no external call, no criterion other than age | requirements § 2 Out | [ ] |
| 8 | Every Development task has its unit tests in the same commit | § 1 | [ ] |

**Reviewed by:** — · **Date:** —

## 4 · Shoulder check (manual)

| AC | Show | Expect | ✓ |
|---|---|---|---|
| AC-01 Age and result | Send 2001-06-15, 2008-12-15, 2008-12-16, 2026-12-15, 1905-12-16, 2004-02-29 with `localDate` 2026-12-15 | 25 `MET` · 18 `MET` · 17 `NOT_MET` · 0 `NOT_MET` · 120 `MET` · 22 `MET`, each with its message | [ ] |
| AC-02 29 February birthday | Send 2008-02-29 with `localDate` 2026-02-28, then 2026-03-01 | 17 `NOT_MET`, then 18 `MET` | [ ] |
| AC-03 Person's local date | Send 2008-12-16 with `localDate` 2026-12-16 while UTC is 2026-12-15 | 18 `MET` | [ ] |
| AC-05 Backend refusal | Send (nothing), abc, 2007-02-30, 2007-02-29, 1905-12-15, 2026-12-16, 2008-12-15 with `localDate` 2026-12-15 | `AEC-4003` · `AEC-4004` × 4 · `AEC-4005` · `200` 18 `MET` | [ ] |
| AC-10 Age-entry check unchanged | Send ages 18, 17, (nothing), 0, 121 to `POST /age-eligibility-checks` | Same answers as before this change | [ ] |

**Checked by:** — · **With developer:** — · **Date:** —

## Coverage

| Requirement | Built by | Unit tested by | Shoulder check |
|---|---|---|---|
| FR-02 Work out age and result | B01, B02, B04 | B02, B04 | — |
| FR-03 Refuse not-valid date of birth | B01, B03, B04, B05 | B03, B04 | — |
| FR-06 Age-entry check unchanged | B04 | B04 | — |
| AC-01 Age and result for a valid date (6 rows) | B02 | B02 | ✓ |
| AC-02 29 February birthday (2 rows) | B02 | B02 | ✓ |
| AC-03 Age uses the person's local date | B04 | B04 | ✓ |
| AC-05 Refused by the backend (7 rows) | B04 | B04 | ✓ |
| AC-10 Age-entry check unchanged | B04 | B04 | ✓ |
| BR-01 Completed years | B02 | B02 | — |
| BR-02 18 or above meets | B02 | B02 | — |
| BR-04 29 February only in a leap year | B03 | B03, B04 | — |
| BR-05 29 February birthday on 1 March | B02 | B02 | — |
| BR-06 Future not valid | B03 | B03, B04 | — |
| BR-07 Age 0–120 | B03 | B03, B04 | — |
| BR-08 Age 0 valid, not met | B02 | B02 | — |
| BR-09 Result messages | B02 | B02 | — |
| BR-10 One message per problem | B03 | B03, B04 | — |
| BR-11 Never "eligible to vote" | B02 | B02 | — |
| `AEC-4003` | B01, B03, B04, B05 | B03, B04, B05 | — |
| `AEC-4004` | B01, B03, B04, B05 | B03, B04, B05 | — |
| `AEC-4005` | B01, B03, B04, B05 | B03, B04, B05 | — |
| `AEC-4006` | B01, B03, B04, B05 | B03, B05 | — |
| `AEC-5000` | B04, B05 | B04, B05 | — |

Awaiting QA validation: contracts/openapi.yaml — contract tests of `POST /date-of-birth-eligibility-checks`.

All requirements built and unit tested ✓

## Change log

| Date | Change | By |
|---|---|---|
| 2026-12-17 | v1 — initial tasks | @ArunVijay-VS |
| 2026-12-17 | v1 approved, size warning accepted (31 decision-table rows) | @ArunVijay-VS |
