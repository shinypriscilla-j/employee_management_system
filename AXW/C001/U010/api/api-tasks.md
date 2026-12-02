# API Tasks — Odd or Even Number Checker

| | |
|---|---|
| **Project** | AXW — axworks3 |
| **Capability** | AXW-C001 — Features |
| **Unit** | AXW-C001-U010 — Odd or Even Number Checker |
| **Story** | As a user, I want to enter a whole number and check whether it is odd or even, so that I can quickly identify the type of number without calculating it myself (requirements § 1) |
| **Type** | API + UI — the UI side is in ui-tasks.md |
| **Repo** | Not recorded — Files name the component only |
| **Depends on units** | None |
| **Built from** | requirements.md (9eeae01) · api-design.md (v1.0.0) · contracts/openapi.yaml (3f6e3a0) |
| **Status** | Approved |
| **Approved by** | Architect, 2026-12-02 |

## Summary

Builds the one operation `POST /odd-even-checks`: it checks one entry and returns the number and its classification, or the reason the entry was refused.
4 development tasks in 4 stages. Nothing blocked.
Size: warning — 24 decision-table rows across AC-01, AC-02 and AC-04 (more than about 15); 11 development tasks for the unit and 5 error codes pass.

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
| `OEC-4000` | 400 | Body is not JSON, or `entry` is not a string (FR-04) | "The request is not valid" |
| `OEC-4001` | 400 | Entry missing, `null`, empty or only spaces (AC-02/Empty, AC-02/Only spaces, AC-04/Empty; BR-04, BR-08) | "Please enter a number" |
| `OEC-4002` | 400 | Entry is not a number (AC-02/Letters, Symbols, Scientific notation, Thousands separator, Space inside the number; AC-04/Not a number; BR-05, BR-10) | "Please enter a valid number" |
| `OEC-4003` | 400 | Entry has a decimal point (AC-02/Decimal, AC-02/Decimal with zero fraction; AC-04/Decimal; BR-06) | "Please enter a whole number" |
| `OEC-5000` | 500 | Unexpected failure (FR-04) | "Internal server error" |

## Not needed for this unit

- Authentication and authorization — `None`: public, any caller may check (API § 1, § 3 Headers; D-001).
- Rate limit — "–" (API § 1).
- Idempotency key — `No key needed`: the check changes no state (API § 1).
- Downstream dependency calls — None (API § 7).
- Audit trail — not used: nothing is stored (API § 8; OUT-01).

## 1 · Development

#### B01 Add the request, response and error types to match the contract
**Depends on:** none
**Covers:** FR-04, BR-07
**Source:** API § 3–5 · contracts/openapi.yaml § components/schemas
**Files:** Odd or Even Check service — request, response and error types

- [ ] **Build**
  - Neither api-design.md § 6 nor the stack says whether the types are generated or hand-written: either way they match `contracts/openapi.yaml` exactly.
  - `CheckRequest`: `entry` string, required, no other properties.
  - `CheckResult`: `number` string matching `^(0|-?[1-9][0-9]*)$`; `classification` enum `EVEN`, `ODD`; both required, no other properties.
  - `ErrorResponse`: `error` with `code` (enum `OEC-4000`–`OEC-4003`, `OEC-5000`), `message`, `correlationId`, `timestamp` (date-time), all required; `field` (`entry`) optional.
  - `entry` and `number` are text, never a fixed-size number type, so no digits are lost (BR-07).
- [ ] **Unit test** — the types' unit-test file
  - Every request, response and error example in `contracts/openapi.yaml` is accepted by its type.
  - `number` `"007"`, `"+7"` and `"-0"` are rejected by the `number` pattern.
  - `"123456789012345678901234567890"` survives a round trip through `CheckRequest` and `CheckResult` unchanged.

#### B02 Classify an entry or name the reason it is refused
**Depends on:** B01
**Covers:** FR-01, FR-02, FR-04, AC-01, AC-02, BR-01–BR-10, `OEC-4001`, `OEC-4002`, `OEC-4003`
**Source:** API § 3 Entry rules
**Files:** Odd or Even Check service — entry classifier

- [ ] **Build** — the rules apply in this order; the first that matches decides.
  - Remove spaces before and after the entry (BR-08).
  - Trimmed entry empty → `OEC-4001`.
  - Optional single `+` or `-`, then one or more digits 0–9 and nothing else → whole number.
  - Optional single `+` or `-`, then digits with exactly one `.` and at least one digit (e.g. `4.5`, `4.0`, `-4.`) → `OEC-4003` (DEC-01).
  - Anything else (letters, symbols, `1e3`, `1,000`, `1 000`, a sign alone) → `OEC-4002`.
  - Plain form of a whole number: drop `+`, drop leading zeros keeping one `0`, `-0` becomes `0` (BR-09).
  - Last digit of the plain number 0, 2, 4, 6 or 8 → `EVEN`; otherwise `ODD`. Work on the digits; never convert to a fixed-size number (BR-07).
- [ ] **Unit test** — the classifier's unit-test file — **Given** no earlier entries are kept, **when** the entry is classified (AC-01):

  | Input | Result | Covers |
  |---|---|---|
  | `8` | `8`, `EVEN` | AC-01/Positive even, BR-01 |
  | `7` | `7`, `ODD` | AC-01/Positive odd, BR-01 |
  | `0` | `0`, `EVEN` | AC-01/Zero, BR-02 |
  | `-3` | `-3`, `ODD` | AC-01/Negative odd, BR-03 |
  | `-4` | `-4`, `EVEN` | AC-01/Negative even, BR-03 |
  | `-0` | `0`, `EVEN` | AC-01/Negative zero, BR-09 |
  | `" 5 "` | `5`, `ODD` | AC-01/Spaces before and after, BR-08 |
  | `+5` | `5`, `ODD` | AC-01/Leading plus, BR-08, BR-09 |
  | `007` | `7`, `ODD` | AC-01/Leading zeros, BR-09 |
  | `123456789012345678901234567890` | `123456789012345678901234567890`, `EVEN` | AC-01/Beyond standard integer range, BR-07 |
  | `000` | `0`, `EVEN` | BR-09 (keep one `0`) |

  **Refused** (AC-02) — each returns its code; no number or classification.

  | Input | Code | Covers |
  |---|---|---|
  | `""` | `OEC-4001` | AC-02/Empty, BR-04 |
  | `"   "` | `OEC-4001` | AC-02/Only spaces, BR-04, BR-08 |
  | `abc` | `OEC-4002` | AC-02/Letters, BR-05 |
  | `#` | `OEC-4002` | AC-02/Symbols, BR-05 |
  | `1e3` | `OEC-4002` | AC-02/Scientific notation, BR-10 |
  | `1,000` | `OEC-4002` | AC-02/Thousands separator, BR-10 |
  | `1 000` | `OEC-4002` | AC-02/Space inside the number, BR-10 |
  | `+` | `OEC-4002` | BR-05 (sign alone) |
  | `4.5` | `OEC-4003` | AC-02/Decimal, BR-06 |
  | `4.0` | `OEC-4003` | AC-02/Decimal with zero fraction, BR-06 |
  | `-4.` | `OEC-4003` | BR-06 |

#### B03 Serve `POST /odd-even-checks`
**Depends on:** B02
**Covers:** FR-04, AC-04, `OEC-4000`, `OEC-4001`, `OEC-4002`, `OEC-4003`, `OEC-5000`
**Source:** API § 2–5 · contracts/openapi.yaml § paths `/odd-even-checks`
**Files:** Odd or Even Check service — check operation

- [ ] **Build**
  - `POST /odd-even-checks`, `Content-Type: application/json`; open to any caller, no `Authorization` header read.
  - Body not JSON, or `entry` present but not a string → 400 `OEC-4000`, no `field`.
  - `entry` missing or `null` → 400 `OEC-4001`, `field` `entry`.
  - A string `entry` goes through B02; a refusal → 400 with its code and `field` `entry`.
  - A whole number → 200 `{ number, classification }`.
  - Any unexpected failure → 500 `OEC-5000`, no `field`.
  - `X-Correlation-ID`: use the one sent, or generate one when absent; return it as a header on every response and as `error.correlationId`. Every error body also carries the code's message (Error codes table) and `timestamp`.
  - Never store an entry or a result (OUT-01).
- [ ] **Unit test** — the check operation's unit-test file — **Given** a caller of the service, **when** the caller sends `POST /odd-even-checks` with the entry (AC-04):

  | Input | Result | Covers |
  |---|---|---|
  | `7` | 200 `{ "number": "7", "classification": "ODD" }` | AC-04/Whole number |
  | `+007` | 200 `{ "number": "7", "classification": "ODD" }` | AC-04/Whole number, after spaces and signs are removed |

  **Refused** — each returns 400, its code, its message, `field` `entry`, the correlation ID and a timestamp; no classification.

  | Input | Code | Covers |
  |---|---|---|
  | `""` | `OEC-4001` | AC-04/Empty |
  | `abc` | `OEC-4002` | AC-04/Not a number |
  | `4.5` | `OEC-4003` | AC-04/Decimal |

  - Body not JSON, and `{ "entry": 7 }` → 400 `OEC-4000`, no `field`.
  - `{}` and `{ "entry": null }` → 400 `OEC-4001`.
  - The classifier throws → 500 `OEC-5000`, no `field`.
  - `X-Correlation-ID` sent → the same value in the response header and in `error.correlationId`; absent → a generated one in both.
  - The same entry sent twice → the same response both times.

#### B04 Log every check
**Depends on:** B03
**Covers:** FR-04, `OEC-4000`, `OEC-4001`, `OEC-4002`, `OEC-4003`, `OEC-5000`
**Source:** API § 8
**Files:** Odd or Even Check service — check operation logging

- [ ] **Build**
  - Request in: INFO — correlation ID, method, path, timestamp.
  - Refusal: WARN — the code (`OEC-4000`–`OEC-4003`), correlation ID and the entry's length.
  - Check completed: INFO — `classification`.
  - Unexpected failure: ERROR — `OEC-5000`, exception type, stack trace (internal only).
  - Response out: INFO — correlation ID, status code, total latency.
  - Every log entry has `timestamp` (ISO 8601, UTC), `level`, `correlationId`, `service`, `environment`, `endpoint`, `statusCode`, `durationMs`, `message`.
  - Never log the raw `entry` or `number`.
  - Never log full request or response bodies in production.
- [ ] **Unit test** — the check operation's logging unit-test file
  - Each log point in Build → written at its level with the mandatory fields.
  - Entry `13579` (Odd) and entry `abc` → no log line holds `13579` or `abc`; the refusal line holds length `3`.

## 2 · Unit test

- [ ] The full unit-test suite passes in one run.
- [ ] Every AC and decision-table row in Coverage has a passing unit test.

## 3 · Code review

| # | Check | Source | ✓ |
|---|---|---|---|
| 1 | `POST /odd-even-checks` matches its method, path, request, response and error body | API § 2–5 · contracts/openapi.yaml | [ ] |
| 2 | Every error code is produced with the exact code, status and message; `field` only on `OEC-4001`–`OEC-4003` | API § 5 | [ ] |
| 3 | The entry rules run in order and classification works on the digits, with no fixed-size number anywhere | API § 3 Entry rules | [ ] |
| 4 | Any caller may call `POST /odd-even-checks`; no `Authorization` is read | API § 3 Headers | [ ] |
| 5 | Every log point is written at its level, with the mandatory fields | API § 8 | [ ] |
| 6 | The raw `entry` and `number` are never logged; full bodies are never logged in production | API § 8 Must NOT Be Logged | [ ] |
| 7 | Nothing out of scope is built: nothing is stored, one entry per request | requirements § 2 Out | [ ] |
| 8 | Every Development task has its unit tests in the same commit | § 1 | [ ] |

**Reviewed by:** — · **Date:** —

## 4 · Shoulder check (manual)

| AC | Show | Expect | ✓ |
|---|---|---|---|
| AC-01 Classify a whole number | `POST /odd-even-checks` with `8`, `-0`, `+5`, `007`, `123456789012345678901234567890` | 200: `8` `EVEN` · `0` `EVEN` · `5` `ODD` · `7` `ODD` · `123456789012345678901234567890` `EVEN` | [ ] |
| AC-02 Refuse an entry that is not a whole number | `POST /odd-even-checks` with `"   "`, `abc`, `1e3`, `1,000`, `4.0` | 400: `OEC-4001` · `OEC-4002` · `OEC-4002` · `OEC-4002` · `OEC-4003` | [ ] |
| AC-04 Check through the service | `POST /odd-even-checks` with `7`, `+007`, `""`, `abc`, `4.5` | 200 `7` `ODD` · 200 `7` `ODD` · 400 `OEC-4001` · 400 `OEC-4002` · 400 `OEC-4003` | [ ] |

**Checked by:** — · **With developer:** — · **Date:** —

## Coverage

| Requirement | Built by | Unit tested by | Shoulder check |
|---|---|---|---|
| FR-01 Classify a whole number | B02 | B02 | — |
| FR-02 Refuse an entry that is not a whole number | B02 | B02 | — |
| FR-04 Check as a service | B01, B02, B03, B04 | B01, B03, B04 | — |
| AC-01 Classify a whole number | B02 | B02 | ✓ |
| AC-02 Refuse an entry that is not a whole number | B02 | B02 | ✓ |
| AC-04 Check through the service | B03 | B03 | ✓ |
| BR-01 Even/Odd by remainder | B02 | B02 | — |
| BR-02 Zero is Even | B02 | B02 | — |
| BR-03 Negatives accepted | B02 | B02 | — |
| BR-04 Empty refused | B02 | B02 | — |
| BR-05 Not a number refused | B02 | B02 | — |
| BR-06 Decimal refused | B02 | B02 | — |
| BR-07 No size limit | B01, B02 | B01, B02 | — |
| BR-08 Spaces and leading plus | B02 | B02 | — |
| BR-09 Plain form | B02 | B02 | — |
| BR-10 Not numbers: 1e3, 1,000, 1 000 | B02 | B02 | — |
| `OEC-4000` | B03, B04 | B03 | — |
| `OEC-4001` | B02, B03, B04 | B02, B03 | — |
| `OEC-4002` | B02, B03, B04 | B02, B03 | — |
| `OEC-4003` | B02, B03, B04 | B02, B03 | — |
| `OEC-5000` | B03, B04 | B03, B04 | — |

Awaiting QA validation: contract tests of `POST /odd-even-checks` against `contracts/openapi.yaml`.

All requirements built and unit tested ✓

## Change log

| Date | Change | By |
|---|---|---|
| 2026-12-02 | v1 — initial tasks | Architect |
