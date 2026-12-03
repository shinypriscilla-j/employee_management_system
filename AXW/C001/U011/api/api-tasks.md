# API Tasks — Odd or Even Number Checker

| | |
|---|---|
| **Project** | AXW — axworks3 |
| **Capability** | AXW-C001 — Features |
| **Unit** | AXW-C001-U011 — Odd or Even Number Checker |
| **Story** | As a visitor, I want to enter a whole number and check whether it is odd or even, so that I can find out the type of number quickly without working it out myself (requirements § 1) |
| **Type** | API + UI — the UI side is in ui-tasks.md |
| **Repo** | Not recorded — Files name the component only |
| **Depends on units** | None |
| **Built from** | requirements.md (a8bee3a) · api-design.md (v1.0.0) · contracts/openapi.yaml (3c1311b) |
| **Status** | Approved |
| **Approved by** | Architect, 2026-12-03 |

## Summary

Builds the one operation, `POST /api/odd-even-checks`. It checks one typed number and returns the number and whether it is Odd or Even, or the reason the entry is refused.
4 development tasks in 4 stages. Nothing blocked.
Size: warning — 18 decision-table rows across AC-01, AC-02 and AC-03, which is more than about 15. The unit's 12 development tasks and 6 error codes pass.

> **How to read this.** Work the phases in order. In Development, each task is one commit with two subtasks to
> tick: Build and Unit test. Tasks in the same stage can run in parallel. Code review and Shoulder check are done
> once, for the whole unit.

## Build order

| Stage | Tasks |
|---|---|
| 1 | B01 |
| 2 | B02 |
| 3 | B03 |
| 4 | B04 |

## Error codes

| Code | Status | When | Message |
|---|---|---|---|
| `OEN-4000` | 400 | The body is not JSON, or `numberToCheck` is not text. Checked before the check rules (FR-02) | "The request is not valid" |
| `OEN-4001` | 400 | Nothing typed, or only spaces (AC-03/Empty, BR-06) | "Please enter a number" |
| `OEN-4002` | 400 | A letter, or no digits left after clean-up (AC-03/Letters only, Digits mixed with letters, Symbols only; BR-07, BR-08) | "Please enter a valid number" |
| `OEN-4003` | 400 | A decimal point (AC-03/Decimal, Decimal with zero fraction; BR-04) | "Please enter a whole number" |
| `OEN-4004` | 400 | Outside -999,999,999 to 999,999,999 (AC-03/Above upper limit, Below lower limit; BR-05) | "Please enter a number between -999999999 and 999999999" |
| `OEN-5000` | 500 | Unexpected failure (FR-01) | "Internal server error" |

## Not needed for this unit

- Authentication and authorization — `None`: any visitor may check (API § 1, § 3 Headers; DEC-01).
- Rate limit — "–" (API § 1).
- Idempotency key — `No key needed`: a check changes nothing (API § 1).
- Downstream dependency calls — None (API § 7).
- Audit trail — not used: nothing is stored (API § 8; OUT-02).

## 1 · Development

#### B01 Add the request, response and error types to match the contract
**Depends on:** none
**Covers:** FR-01, FR-02, BR-05
**Source:** API § 3–5 · contracts/openapi.yaml § components/schemas
**Files:** Odd or Even Number Check service — request, response and error types

- [ ] **Build**
  - Neither api-design.md § 6 nor the stack says whether the types are generated or hand-written. Either way, they match `contracts/openapi.yaml` exactly.
  - `OddEvenCheckRequest`: `numberToCheck` string, required, no other properties.
  - `OddEvenCheckResponse`: `checkedNumber` integer from -999999999 to 999999999; `oddOrEven` enum `EVEN`, `ODD`; both required, no other properties.
  - `ErrorResponse`: `error`, an `ErrorDetail` with `errorCode` (enum `OEN-4000`–`OEN-4004`, `OEN-5000`), `message`, `correlationId` and `timestamp` (date-time), all required; `fieldName` (`numberToCheck`) optional.
- [ ] **Unit test** — the types' unit-test file
  - Every request, response and error example in `contracts/openapi.yaml` → accepted by its type.
  - `checkedNumber` `999999999` → accepted; `1000000000` → rejected.

#### B02 Classify a typed number or name the reason it is refused
**Depends on:** B01
**Covers:** FR-01, FR-02, AC-01, AC-02, AC-03, BR-01–BR-08, `OEN-4001`, `OEN-4002`, `OEN-4003`, `OEN-4004`
**Source:** API § 3 Check rules
**Files:** Odd or Even Number Check service — number checker

- [ ] **Build** — the rules apply in this order, and the first that matches decides.
  - Nothing typed, or only spaces → `OEN-4001` (D-005).
  - Any letter → `OEN-4002`.
  - Clean up: remove every character except digits, `-` and `.`, then remove every `-` that isn't the first character (BR-08).
  - No digits left → `OEN-4002`.
  - Contains `.` → `OEN-4003` (DEC-02).
  - Read as a whole number: leading zeros dropped, `-0` becomes `0`.
  - Below -999,999,999 or above 999,999,999 → `OEN-4004`.
  - Divides by 2 with no remainder → `EVEN`, otherwise `ODD`.
- [ ] **Unit test** — the number checker's unit-test file — **Given** nothing is kept between checks, **when** the typed number is checked (AC-01, AC-02):

  | Input | Result | Covers |
  |---|---|---|
  | `8` | `8`, `EVEN` | AC-01/Positive even, BR-01 |
  | `7` | `7`, `ODD` | AC-01/Positive odd, BR-01 |
  | `0` | `0`, `EVEN` | AC-01/Zero, BR-03 |
  | `-4` | `-4`, `EVEN` | AC-01/Negative even, BR-02 |
  | `-3` | `-3`, `ODD` | AC-01/Negative odd, BR-02 |
  | `999999999` | `999999999`, `ODD` | AC-01/Upper limit, BR-05 |
  | `-999999999` | `-999999999`, `ODD` | AC-01/Lower limit, BR-05 |
  | `" 7 "` | `7`, `ODD` | AC-02/Surrounding spaces, BR-08 |
  | `+8` | `8`, `EVEN` | AC-02/Leading plus sign, BR-08 |
  | `1,000` | `1000`, `EVEN` | AC-02/Thousands separator, BR-08 |
  | `-0` | `0`, `EVEN` | BR-03 (`-0` becomes `0`) |
  | `007` | `7`, `ODD` | Leading zeros dropped |

  **Refused** (AC-03) — each returns its code, with no number and no Odd or Even.

  | Input | Code | Covers |
  |---|---|---|
  | `""` | `OEN-4001` | AC-03/Empty, BR-06 |
  | `abc` | `OEN-4002` | AC-03/Letters only, BR-07 |
  | `12abc` | `OEN-4002` | AC-03/Digits mixed with letters, BR-07, BR-08 |
  | `#$` | `OEN-4002` | AC-03/Symbols only, BR-07, BR-08 |
  | `4.5` | `OEN-4003` | AC-03/Decimal, BR-04 |
  | `4.0` | `OEN-4003` | AC-03/Decimal with zero fraction, BR-04 |
  | `1000000000` | `OEN-4004` | AC-03/Above upper limit, BR-05 |
  | `-1000000000` | `OEN-4004` | AC-03/Below lower limit, BR-05 |
  | `"   "` | `OEN-4001` | BR-06 (only spaces, D-005) |
  | `-` | `OEN-4002` | BR-08 (no digits after clean-up) |
  | `1,000,000,000` | `OEN-4004` | BR-05, BR-08 (range checked after clean-up) |

#### B03 Serve `POST /api/odd-even-checks`
**Depends on:** B02
**Covers:** FR-01, FR-02, `OEN-4000`, `OEN-4001`, `OEN-4002`, `OEN-4003`, `OEN-4004`, `OEN-5000`
**Source:** API § 2–5 · contracts/openapi.yaml § paths `/api/odd-even-checks`
**Files:** Odd or Even Number Check service — check operation

- [ ] **Build**
  - `POST /api/odd-even-checks`, `Content-Type: application/json`. Open to any caller; no `Authorization` header is read.
  - Body not JSON, or `numberToCheck` present but not text → 400 `OEN-4000`, with no `fieldName`.
  - `numberToCheck` missing → 400 `OEN-4001`, with `fieldName` `numberToCheck`.
  - Text in `numberToCheck` goes through B02. A refusal → 400 with its code and `fieldName` `numberToCheck`.
  - A whole number in range → 200 `{ checkedNumber, oddOrEven }`.
  - Any unexpected failure → 500 `OEN-5000`, with no `fieldName`.
  - `X-Correlation-ID`: use the one sent, or generate one if it is absent. Return it as a header on every response and as `error.correlationId`. Every error body also carries the code's message (Error codes table) and `timestamp`.
  - Never store a typed number or a result (OUT-02).
- [ ] **Unit test** — the check operation's unit-test file. AC-01 to AC-03 cases: B02.
  - `{ "numberToCheck": "1,000" }` → 200 `{ "checkedNumber": 1000, "oddOrEven": "EVEN" }`.
  - `{ "numberToCheck": "4.5" }` → 400 `OEN-4003`, "Please enter a whole number", `fieldName` `numberToCheck`, a correlation ID and a timestamp.
  - Body not JSON, `{ "numberToCheck": 7 }` and `{ "numberToCheck": null }` → 400 `OEN-4000`, with no `fieldName`.
  - `{}` → 400 `OEN-4001`.
  - The number checker throws → 500 `OEN-5000`, with no `fieldName`.
  - `X-Correlation-ID` sent → the same value in the response header and in `error.correlationId`. Absent → a generated value in both.
  - The same number sent twice → the same response both times.

#### B04 Log every check
**Depends on:** B03
**Covers:** FR-01, FR-02, `OEN-4000`, `OEN-4001`, `OEN-4002`, `OEN-4003`, `OEN-4004`, `OEN-5000`
**Source:** API § 8
**Files:** Odd or Even Number Check service — check operation logging

- [ ] **Build**
  - Request in: INFO — correlation ID, method, path, timestamp.
  - Refusal: WARN — the code (`OEN-4000`–`OEN-4004`) and the correlation ID.
  - Check completed: INFO — `oddOrEven`.
  - Unexpected failure: ERROR — `OEN-5000`, exception type, stack trace (internal only).
  - Response out: INFO — correlation ID, status code, total latency.
  - Every log entry has `timestamp` (ISO 8601, UTC), `level`, `correlationId`, `service`, `environment`, `endpoint`, `statusCode`, `durationMs` and `message`.
  - Never log the raw `numberToCheck` text.
  - Never log full request or response bodies in production.
- [ ] **Unit test** — the check operation's logging unit-test file
  - Each log point in Build → written at its level, with the mandatory fields.
  - `numberToCheck` `13579` and `abc` → no log line holds `13579` or `abc`.

## 2 · Unit test

- [ ] The full unit-test suite passes in one run.
- [ ] Every AC and decision-table row in Coverage has a passing unit test.

## 3 · Code review

| # | Check | Source | ✓ |
|---|---|---|---|
| 1 | `POST /api/odd-even-checks` matches its method, path, request, response and error body | API § 2–5 · contracts/openapi.yaml | [ ] |
| 2 | Every error code is produced with the exact code, status and message; `fieldName` appears only on `OEN-4001`–`OEN-4004` | API § 5 | [ ] |
| 3 | The check rules run in the stated order: clean-up before the decimal and range checks, and the range checked on the cleaned number | API § 3 Check rules | [ ] |
| 4 | Any caller may call `POST /api/odd-even-checks`; no `Authorization` is read | API § 3 Headers | [ ] |
| 5 | Every log point is written at its level, with the mandatory fields | API § 8 | [ ] |
| 6 | The raw `numberToCheck` is never logged, and full bodies are never logged in production | API § 8 Must NOT Be Logged | [ ] |
| 7 | Nothing out of scope is built: no sign-in, nothing stored | requirements § 2 Out | [ ] |
| 8 | Every Development task has its unit tests in the same commit | § 1 | [ ] |

**Reviewed by:** — · **Date:** —

## 4 · Shoulder check (manual)

| AC | Show | Expect | ✓ |
|---|---|---|---|
| AC-01 Classify a whole number | `POST /api/odd-even-checks` with `8`, `0`, `-3`, `999999999` | 200: `8` `EVEN` · `0` `EVEN` · `-3` `ODD` · `999999999` `ODD` | [ ] |
| AC-02 Clean up the entry before checking | `POST /api/odd-even-checks` with `" 7 "`, `+8`, `1,000` | 200: `7` `ODD` · `8` `EVEN` · `1000` `EVEN` | [ ] |
| AC-03 Refuse an entry that can't be checked | `POST /api/odd-even-checks` with `""`, `12abc`, `#$`, `4.0`, `-1000000000` | 400: `OEN-4001` · `OEN-4002` · `OEN-4002` · `OEN-4003` · `OEN-4004` | [ ] |

**Checked by:** — · **With developer:** — · **Date:** —

## Coverage

| Requirement | Built by | Unit tested by | Shoulder check |
|---|---|---|---|
| FR-01 Classify a whole number | B01, B02, B03, B04 | B01, B02, B03, B04 | — |
| FR-02 Refuse and say why | B01, B02, B03, B04 | B02, B03, B04 | — |
| AC-01 Classify a whole number | B02 | B02 | ✓ |
| AC-02 Clean up the entry before checking | B02 | B02 | ✓ |
| AC-03 Refuse an entry that can't be checked | B02 | B02 | ✓ |
| BR-01 Even/Odd by remainder | B02 | B02 | — |
| BR-02 Negatives follow the same rule | B02 | B02 | — |
| BR-03 Zero is Even | B02 | B02 | — |
| BR-04 Decimals refused | B02 | B02 | — |
| BR-05 Range -999,999,999 to 999,999,999 | B01, B02 | B01, B02 | — |
| BR-06 Empty refused | B02 | B02 | — |
| BR-07 Not a number refused | B02 | B02 | — |
| BR-08 Clean-up before checking | B02 | B02 | — |
| `OEN-4000` | B03, B04 | B03 | — |
| `OEN-4001` | B02, B03, B04 | B02, B03 | — |
| `OEN-4002` | B02, B03, B04 | B02 | — |
| `OEN-4003` | B02, B03, B04 | B02, B03 | — |
| `OEN-4004` | B02, B03, B04 | B02 | — |
| `OEN-5000` | B03, B04 | B03 | — |

Awaiting QA validation: contract tests of `POST /api/odd-even-checks` against `contracts/openapi.yaml`.

All requirements built and unit tested ✓

## Change log

| Date | Change | By |
|---|---|---|
| 2026-12-03 | v1 — initial tasks | Architect |
