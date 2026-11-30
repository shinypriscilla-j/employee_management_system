# Tasks — Celsius to Fahrenheit Converter

| | |
|---|---|
| **Project** | AXW — axworks3 |
| **Capability** | AXW-C001 — Features |
| **Unit** | AXW-C001-U009 — Celsius to Fahrenheit Converter |
| **Story** | As a user, I want to enter a temperature in Celsius and convert it to Fahrenheit, so that I can easily understand the temperature in a different unit (requirements § 1) |
| **Surface** | API + UI |
| **Repos** | Not recorded — no project stack record; Files name the component only |
| **Depends on units** | None |
| **Built from** | requirements.md (d747e6d) · api-design.md (v1.0.0, 623c27b) · ui-design.md (v1.0.0, 092905f) · contracts/openapi.yaml (5dfbeeb) · contracts/screen.xml (6e60200) |
| **Status** | Approved |
| **Approved by** | Architect, 2026-11-30 |

## Summary

One operation, `POST /api/v1/temperature-conversions`, and one screen, Temperature Converter.
5 backend, 7 frontend and 9 QA tasks in 6 stages. Nothing blocked.
Size: warning — 26 decision-table rows across AC-01 and AC-05 (more than about 15); 12 development tasks and 3 error codes pass. The user chose to proceed.

> **How to read this.** Each task is one commit with two subtasks to tick: Build + Verify (development) or
> Write + Run (QA). Tasks in the same stage can run in parallel.

## Build order

| Stage | Tasks |
|---|---|
| 1 | B01 · F02 |
| 2 | B02 · B03 · F01 · F06 · Q02 |
| 3 | B04 · F03 |
| 4 | B05 · F04 · F05 · Q01 |
| 5 | F07 · Q03 · Q04 · Q05 · Q06 · Q07 · Q08 |
| 6 | Q09 |

## Error codes

| Code | Status | When | Message |
|---|---|---|---|
| `TMP-4001` | 400 | `celsius` is missing, null or empty (BR-06; AC-01/Empty, AC-05/Empty) | "Please enter a temperature" |
| `TMP-4002` | 400 | `celsius` is not a plain number or is out of range, including a body that isn't JSON and a `celsius` that isn't text (BR-04, BR-05, BR-07; AC-01 refusal rows, AC-02, AC-05) | "Please enter a valid temperature" |
| `TMP-5000` | 500 | Unexpected failure (AC-04). The screen also shows this message for any other 5xx, a network failure or no answer in 5 s (D-004) | "Unable to convert the temperature. Please try again." |

## Not needed for this unit

- Authentication and authorization — None; no sign-in, no `401`/`403` (API § 1, D-001).
- Rate limiting — "–" (API § 1).
- Idempotency key — not needed; a conversion has no side effect (API § 1).
- Data, audit trail — nothing stored; no database or audit log points (API § 8, OUT-02).
- Downstream calls and "didn't answer" cases on the API — Downstream Dependencies: None (API § 7).
- Non-functional measurement — Service Levels "–" (API § 7).

## Development

### Backend

#### B01 Add the request, response and error types for the conversion operation
**Depends on:** none
**Covers:** FR-01, FR-02
**Source:** contracts/openapi.yaml § components.schemas · API § 3–§ 5
**Files:** Temperature conversion service — request/response types

- [ ] **Build**
  - Request `ConversionRequest`: `celsius` string, required; no other properties.
  - Response `ConversionResult`: `fahrenheit` string, required; no other properties.
  - Error `ErrorEnvelope` { `error`: `ErrorBody` }; `ErrorBody` has `code`, `message`, `correlationId` (uuid), `timestamp` (date-time), all required, and `field` (`celsius`) optional.
  - `code` is one of `TMP-4001`, `TMP-4002`, `TMP-5000`; `message` is one of their three messages exactly.
  - Types are written to match `contracts/openapi.yaml` (neither the stack nor API § 6 says whether they are generated).
- [ ] **Verify** — the service's type tests
  - The openapi.yaml examples (`valid`, `positive`, `absoluteZero`, `upperLimit`, `empty`, `invalid`, `unexpected`) serialise to and from the types unchanged.

#### B02 Refuse an empty, non-plain or out-of-range temperature
**Depends on:** B01
**Covers:** FR-02, AC-01, AC-05, BR-04, BR-05, BR-06, BR-07, `TMP-4001`, `TMP-4002`
**Source:** API § 3 Request Body Schema · contracts/openapi.yaml `ConversionRequest.celsius`
**Files:** Temperature conversion service — request validation

- [ ] **Build**
  - `celsius` missing, null or `""` → 400 `TMP-4001`, `field` = `celsius`.
  - Body that isn't JSON, or `celsius` that isn't a JSON string (e.g. the number `25`) → 400 `TMP-4002`, `field` = `celsius`.
  - `celsius` must match `^-?(?:(?:0|[1-9][0-9]*)(?:\.[0-9]*)?|\.[0-9]+)$`: optional `-`; whole part `0` or not starting with `0`, left out only when decimals follow; optional `.` and decimals; at least one digit. Otherwise → 400 `TMP-4002`.
  - The text is checked exactly as received: never trimmed or normalised first (so `+25`, ` 25 `, `1,000`, `1e3` fail the pattern).
  - Value below -273.15 or above 1000000, compared in exact decimal → 400 `TMP-4002`. Both limits are accepted.
  - A refusal returns no `fahrenheit`.
- [ ] **Verify** — the service's validation tests
  - Each refusal in Build → its status, code and `field`; no result.
  - Boundaries: `-273.15` accepted, `-273.16` refused; `1000000` accepted, `1000000.01` refused.
  - `0`, `-0`, `0.5`, `.5`, `5.` accepted; `025`, `.`, `-`, `00.5` refused with `TMP-4002`.
  - `null` and a missing `celsius` → `TMP-4001`.

#### B03 Convert a valid Celsius temperature to Fahrenheit
**Depends on:** B01
**Covers:** FR-01, AC-01, AC-05, BR-01, BR-02, BR-03
**Source:** API § 4 Response Body Schema · contracts/openapi.yaml `ConversionResult`
**Files:** Temperature conversion service — conversion

- [ ] **Build**
  - `fahrenheit` = (C × 9/5) + 32, worked out in exact decimal arithmetic (never binary floating point).
  - Negative and decimal temperatures are converted like any other.
  - Rounded to 2 decimal places, ties away from zero (D-005).
  - Written with exactly 2 decimal places and no thousands separator (`1800032.00`).
  - A result that rounds to zero is `0.00`, never `-0.00` (D-005).
- [ ] **Verify** — the service's conversion tests
  - Every AC-01 success row (Q03) and AC-05/Valid (Q07) → its result.
  - Tie: `0.0125` → `32.03` (D-005).
  - Rounds to zero: `-17.78` → `0.00`.

#### B04 Expose `POST /api/v1/temperature-conversions`
**Depends on:** B02, B03
**Covers:** FR-01, FR-02, FR-04, AC-04, AC-05, `TMP-4001`, `TMP-4002`, `TMP-5000`
**Source:** API § 2 · § 3 Headers · § 4 · § 5 · contracts/openapi.yaml `convertTemperature`
**Files:** Temperature conversion service — `convertTemperature` operation

- [ ] **Build**
  - `POST /temperature-conversions` under `/api/v1`, `Content-Type: application/json`; no authentication.
  - Validates with B02, then converts with B03 → 200 `{ "fahrenheit": "<value>" }`.
  - Every response carries the request's `X-Correlation-ID` header.
  - Error body: `{ "error": { code, message, field, correlationId, timestamp } }`; `timestamp` ISO 8601 UTC; `correlationId` = the request's `X-Correlation-ID`.
  - Any unexpected failure → 500 `TMP-5000`, no `field`, no stack trace or exception detail in the body.
  - Stores nothing; calls nothing downstream (OUT-02).
- [ ] **Verify** — the service's operation tests
  - Success and each refusal in Build → status, code, body shape and `X-Correlation-ID` header.
  - A failure forced inside the conversion → 500 `TMP-5000` with no `field`.

#### B05 Log each conversion request
**Depends on:** B04
**Covers:** FR-02, FR-04, `TMP-4001`, `TMP-4002`, `TMP-5000`
**Source:** API § 8 Log Points · Mandatory Fields · Must NOT Be Logged
**Files:** Temperature conversion service — request logging

- [ ] **Build**
  - Request In — INFO: correlation ID, method, path, timestamp.
  - Request Validation — WARN: the code (`TMP-4001` or `TMP-4002`) and field `celsius`.
  - Exception Handling — ERROR: `TMP-5000`, exception type, stack trace (logs only).
  - Response Out — INFO: correlation ID, status code, latency.
  - Every entry has `timestamp` (ISO 8601 UTC), `level`, `correlationId`, `service`, `environment`, `endpoint` (method + path), `statusCode`, `durationMs`, `message`.
  - Never log secrets of any kind.
  - Never log full request or response bodies in production.
- [ ] **Verify** — the service's logging tests
  - Success, `TMP-4001`, `TMP-4002` and `TMP-5000` each write the entries in Build, with the mandatory fields.
  - In the production environment no entry contains the request or response body.

### Frontend

#### F01 Add the API client for the conversion
**Depends on:** B01
**Covers:** FR-01, FR-02, FR-04, AC-04, `TMP-5000`
**Source:** UI § 8 · API § 3 · contracts/openapi.yaml · D-004, D-006
**Files:** Converter API client

- [ ] **Build**
  - `POST /api/v1/temperature-conversions` with `{ "celsius": "<the field's text exactly as typed>" }`, sent as a string, empty included (D-006, D-007).
  - Headers: `Content-Type: application/json` and a new uuid `X-Correlation-ID` per request.
  - 200 → returns `fahrenheit` unchanged.
  - 400 → returns `error.code` and `error.message`.
  - `TMP-5000`, any other 5xx, a network failure, or no answer within 5 s → returns the "unavailable" outcome (D-004).
  - Never retries automatically.
- [ ] **Verify** — the converter API client tests
  - Each outcome in Build from a stubbed server; the 5 s limit with a server that never answers.

#### F02 Show the Temperature Converter screen
**Depends on:** none
**Covers:** FR-01, FR-03
**Source:** UI § 3 Entry points · § 4 Content and Components · contracts/screen.xml
**Files:** Temperature Converter screen component

- [ ] **Build**
  - Opening the converter shows the Temperature Converter screen: a single centred column, max width 480 px.
  - Heading: Typography h1 "Celsius to Fahrenheit Converter".
  - Field: TextField labelled "Temperature (°C)", type text (not number), placeholder "Enter temperature...".
  - Convert: primary Button; Clear: secondary Button, side by side under the field.
  - Result area below the buttons: Typography, empty on open.
  - On open the field is empty, no result or message, focus in the field.
- [ ] **Verify** — the screen component tests
  - Every element in Build renders with its text and component; focus starts in the field.

#### F03 Convert on Convert or Enter and show the result
**Depends on:** F01, F02
**Covers:** FR-01, FR-02, AC-01, AC-02
**Source:** UI § 4 User Actions · § 5 Loading, Success · § 5 Edge Cases
**Files:** Temperature Converter screen component

- [ ] **Build**
  - Selecting Convert, or pressing Enter in the field, sends the field's text through F01 — no validation on the screen (D-007).
  - On Convert: the earlier result and message are removed first (AC-02).
  - While the request is in progress Convert is disabled and no result or message is shown; a second select sends nothing.
  - On 200: `fahrenheit` shown in the result area exactly as returned, number only (Q-03).
  - The field keeps its value after every outcome.
  - Editing the value after a result leaves the result shown until the next Convert or Clear.
  - Convert is enabled again when the request ends.
- [ ] **Verify** — the screen component tests
  - Success, the removal of the earlier result, and the disabled Convert while loading, each as in Build.

#### F04 Clear the temperature and the result
**Depends on:** F03
**Covers:** FR-03, AC-03
**Source:** UI § 4 User Actions — Clear · § 5 Initial · § 5 Edge Cases
**Files:** Temperature Converter screen component

- [ ] **Build**
  - Clear is always enabled.
  - Selecting Clear empties the field and removes the result and any message.
  - Focus goes to the field.
  - Clear while a conversion is in progress clears the screen; the response that arrives afterwards is ignored.
- [ ] **Verify** — the screen component tests
  - Clear after a result, after a message, and while loading (late response ignored).

#### F05 Show the refusal and unavailable messages
**Depends on:** F03
**Covers:** FR-02, FR-04, AC-01, AC-02, AC-04, BR-06, `TMP-4001`, `TMP-4002`, `TMP-5000`
**Source:** UI § 4 Fields and Validation · § 5 Error, Offline / Timeout · § 8 UI Handling on Failure
**Files:** Temperature Converter screen component

- [ ] **Build**
  - On `TMP-4001` or `TMP-4002`: the API's `error.message` shown as the field's error helper text.
  - On the unavailable outcome (`TMP-5000`, any other 5xx, network failure, no answer in 5 s): `TMP-5000`'s message, set by the screen, shown as the field's error helper text.
  - With any message: no result is shown and the field keeps its value.
  - With any message: focus goes to the field.
  - Only one of result or message is shown at a time.
  - No automatic retry; the user may select Convert again.
- [ ] **Verify** — the screen component tests
  - Each code and the unavailable outcome → its message under the field, no result, value kept, focus in the field.

#### F06 Lay out the screen for mobile, tablet and desktop
**Depends on:** F02
**Covers:** FR-01
**Source:** UI § 6 · § 5 Edge Cases (largest result)
**Files:** Temperature Converter screen component

- [ ] **Build**
  - Below 600 px: the column fills the width with 16 px side margins; Convert and Clear stay side by side.
  - 600 px and wider: centred column, max width 480 px.
  - The largest result (`1800032.00`) fits on one line at every width.
- [ ] **Verify** — the screen component tests
  - Layout at 360 px, 768 px and 1280 px as in Build.

#### F07 Make the screen accessible to WCAG 2.2 AA
**Depends on:** F05
**Covers:** FR-01, FR-02, FR-04
**Source:** UI § 7
**Files:** Temperature Converter screen component

- [ ] **Build**
  - The field has the accessible label "Temperature (°C)".
  - The message is linked to the field and announced when it appears.
  - The result area is a polite live region.
  - Keyboard: Tab order field → Convert → Clear; Enter in the field converts; focus indicator visible.
  - Colour contrast and touch targets from the MUI 6.1 default theme, unchanged.
  - Status is always text, never colour alone.
  - No images, icons or animations are added.
- [ ] **Verify** — the screen component tests
  - An automated WCAG 2.2 AA check of the Initial, Success and Error states finds no violations.

## QA

#### Q01 Acceptance-test fixtures — API
**Depends on:** B04
**Covers:** AC-01, AC-02, AC-03, AC-05
**Source:** requirements § 4 Setup
**Files:** API acceptance-test fixtures

- [ ] **Write**

  | Fixture | State | Used by |
  |---|---|---|
  | Conversion service running | The service answers `POST /api/v1/temperature-conversions` | AC-01, AC-02, AC-03, AC-05 |

- [ ] **Run** — every acceptance test starts from exactly these facts.

#### Q02 Acceptance-test fixtures — screen
**Depends on:** F02
**Covers:** AC-01, AC-02, AC-03, AC-04
**Source:** requirements § 4 Setup · AC-04 Given
**Files:** screen acceptance-test fixtures

- [ ] **Write**

  | Fixture | State | Used by |
  |---|---|---|
  | Converter open | The user is on the converter screen; field empty, no result, no message | AC-01, AC-02, AC-03, AC-04 |
  | Conversion service unavailable | The service is replaced by a stub that answers 500 `TMP-5000`, answers 503, drops the connection, or never answers | AC-04 |

- [ ] **Run** — every acceptance test starts from exactly these facts.

#### Q03 Acceptance test AC-01 — Convert a temperature
**Depends on:** F05, Q01, Q02
**Covers:** FR-01, FR-02, AC-01
**Source:** requirements § 4 AC-01
**Files:** screen acceptance tests

- [ ] **Write** — **Given** no result is shown, **when** the user enters the temperature and selects Convert:

  | Input | Result | Covers |
  |---|---|---|
  | `25` | 77.00 | AC-01/Positive whole number, BR-01 |
  | `0` | 32.00 | AC-01/Zero, BR-04 |
  | `-0` | 32.00 | AC-01/Negative zero, BR-04 |
  | `-40` | -40.00 | AC-01/Where the scales meet, BR-03 |
  | `-10.5` | 13.10 | AC-01/Negative decimal, BR-03 |
  | `37.77` | 99.99 | AC-01/Rounded up, BR-02 |
  | `25.123456` | 77.22 | AC-01/More than 2 decimal places, BR-02 |
  | `0.5` | 32.90 | AC-01/Single zero before the point, BR-04 |
  | `.5` | 32.90 | AC-01/No digit before the point, BR-04 |
  | `5.` | 41.00 | AC-01/Nothing after the point, BR-04 |
  | `-273.15` | -459.67 | AC-01/Absolute zero, BR-05 |
  | `1000000` | 1800032.00 | AC-01/Upper limit, BR-07 |

  **Refused** — each shows its code's message under the field; no result; the entered temperature unchanged.

  | Input | Code | Covers |
  |---|---|---|
  | (nothing) | `TMP-4001` | AC-01/Empty, BR-06 |
  | `025` | `TMP-4002` | AC-01/Leading zero, BR-04 |
  | `-273.16` | `TMP-4002` | AC-01/Below absolute zero, BR-05 |
  | `1000000.01` | `TMP-4002` | AC-01/Above upper limit, BR-07 |
  | `+25` | `TMP-4002` | AC-01/Leading plus, BR-04 |
  | `" 25 "` | `TMP-4002` | AC-01/Surrounding spaces, BR-04 |
  | `1,000` | `TMP-4002` | AC-01/Thousands separator, BR-04 |
  | `1e3` | `TMP-4002` | AC-01/Scientific notation, BR-04 |
  | `abc` | `TMP-4002` | AC-01/Not a number, BR-04 |

- [ ] **Run** — all pass.

#### Q04 Acceptance test AC-02 — A failed attempt removes the earlier result
**Depends on:** F05, Q01, Q02
**Covers:** FR-02, AC-02, `TMP-4002`
**Source:** requirements § 4 AC-02
**Files:** screen acceptance tests

- [ ] **Write**

  | Case | Given | When | Then | Covers |
  |---|---|---|---|---|
  | Stale result removed | `25` converted, 77.00 shown | The temperature is changed to `abc` and Convert selected | `TMP-4002`'s message under the field; 77.00 no longer shown; `abc` stays in the field | AC-02, BR-04 |

- [ ] **Run** — all pass.

#### Q05 Acceptance test AC-03 — Clear
**Depends on:** F04, Q01, Q02
**Covers:** FR-03, AC-03
**Source:** requirements § 4 AC-03
**Files:** screen acceptance tests

- [ ] **Write**

  | Case | Given | When | Then | Covers |
  |---|---|---|---|---|
  | Clear a result | `25` entered, 77.00 shown | Clear selected | Field empty; no result; no message; focus in the field | AC-03 |
  | Clear a message | `abc` entered, `TMP-4002`'s message shown | Clear selected | Field empty; no result; no message | AC-03 |

- [ ] **Run** — all pass.

#### Q06 Acceptance test AC-04 — Conversion unavailable
**Depends on:** F05, Q02
**Covers:** FR-04, AC-04, `TMP-5000`
**Source:** requirements § 4 AC-04 · UI § 5 Offline / Timeout · D-004
**Files:** screen acceptance tests

- [ ] **Write** — **when** the user enters `25` and selects Convert, each case shows `TMP-5000`'s message under the field; no result; `25` stays in the field; focus in the field; exactly one request sent (no automatic retry); Convert enabled again.

  | Case | Given | Covers |
  |---|---|---|
  | Service refuses unexpectedly | Stub answers 500 `TMP-5000` | `TMP-5000` |
  | Other server error | Stub answers 503 | AC-04 |
  | Network failure | Stub drops the connection | AC-04 |
  | No answer | Stub never answers; the message appears after 5 s | AC-04 |

- [ ] **Run** — all pass.

#### Q07 Acceptance test AC-05 — The conversion service refuses invalid input
**Depends on:** B04, Q01
**Covers:** FR-01, FR-02, AC-05
**Source:** requirements § 4 AC-05 · API § 3–§ 5
**Files:** API acceptance tests

- [ ] **Write** — **Given** the service is running, **when** `POST /api/v1/temperature-conversions` is sent with `{ "celsius": <Input> }`:

  | Input | Result | Covers |
  |---|---|---|
  | `"25"` | 200 `{ "fahrenheit": "77.00" }` | AC-05/Valid, BR-01 |

  **Refused** — each returns 400 with its code, its message and `field` = `celsius`; no `fahrenheit`.

  | Input | Code | Covers |
  |---|---|---|
  | `""` | `TMP-4001` | AC-05/Empty, BR-06 |
  | `"abc"` | `TMP-4002` | AC-05/Not a number, BR-04 |
  | `"-273.16"` | `TMP-4002` | AC-05/Below absolute zero, BR-05 |
  | `"1000000.01"` | `TMP-4002` | AC-05/Above upper limit, BR-07 |

- [ ] **Run** — all pass.

#### Q08 Contract tests
**Depends on:** B04, Q01
**Covers:** FR-01, FR-02, FR-04, `TMP-4001`, `TMP-4002`, `TMP-5000`
**Source:** contracts/openapi.yaml
**Files:** API contract tests

- [ ] **Write** — every response from Q07 validates against `contracts/openapi.yaml` for its status code, plus:
  - A body that isn't JSON → 400 `TMP-4002`, valid `ErrorEnvelope`.
  - `{ "celsius": 25 }` (a JSON number) → 400 `TMP-4002`, valid `ErrorEnvelope`.
  - `{}` and `{ "celsius": null }` → 400 `TMP-4001`, valid `ErrorEnvelope`.
  - An unexpected failure forced in the service → 500 `TMP-5000`, valid `ErrorEnvelope`, no `field`.
  - Every response carries the request's `X-Correlation-ID` header, and `error.correlationId` equals it.
- [ ] **Run** — all pass.

#### Q09 UI end-to-end — Temperature Converter
**Depends on:** F04, F06, F07, Q01, Q02
**Covers:** FR-01, FR-02, FR-03, FR-04, AC-01, AC-03
**Source:** UI § 3–§ 7
**Files:** screen end-to-end tests

- [ ] **Write**

  | Case | Given | When | Then | Covers |
  |---|---|---|---|---|
  | Initial state | — | The converter is opened | Field empty, no result or message, focus in the field | FR-01 |
  | Enter converts | `25` typed | Enter pressed in the field | 77.00 shown | AC-01 |
  | Double select | Service answer delayed | Convert selected twice quickly | One request sent; Convert disabled until the answer | FR-01 |
  | Clear while loading | Service answer delayed, `25` sent | Clear selected, then the answer arrives | Field empty; no result shown | AC-03 |
  | Edit after result | 77.00 shown | The field is changed to `30` | 77.00 still shown | FR-01 |
  | Largest result on mobile | 360 px wide | `1000000` converted | 1800032.00 on one line, no separator | FR-01 |
  | Mobile layout | 360 px wide | The converter is opened | Column full width with 16 px margins; Convert and Clear side by side | FR-01 |
  | Desktop layout | 1280 px wide | The converter is opened | Centred column, max width 480 px | FR-01 |
  | Keyboard | Converter open | Tab pressed repeatedly | Focus field → Convert → Clear, indicator visible | FR-01, FR-03 |
  | Screen reader | Converter open | `abc` converted, then `25` converted | Field announced as "Temperature (°C)"; the message is announced and linked to the field; 77.00 announced by the polite live region | FR-02 |
  | WCAG 2.2 AA scan | Initial, Success and Error states | Automated scan run | No violations (contrast, target size, labels) | FR-01, FR-04 |

- [ ] **Run** — all pass.

## Coverage

| Requirement | Built by | Proved by |
|---|---|---|
| FR-01 Convert and show result | B01 · B03 · B04 · F01 · F02 · F03 · F06 · F07 | Q03 · Q07 · Q08 · Q09 |
| FR-02 Refuse with a message | B01 · B02 · B04 · B05 · F01 · F03 · F05 · F07 | Q03 · Q04 · Q07 · Q08 · Q09 |
| FR-03 Clear | F02 · F04 | Q05 · Q09 |
| FR-04 Tell the user when it can't convert | B04 · B05 · F01 · F05 · F07 | Q06 · Q08 · Q09 |
| AC-01 Convert a temperature (21 rows) | B02 · B03 · F03 · F05 | Q03 · Q09 |
| AC-02 Failed attempt removes earlier result | F03 · F05 | Q04 |
| AC-03 Clear | F04 | Q05 · Q09 |
| AC-04 Conversion unavailable | B04 · F01 · F05 | Q06 |
| AC-05 Service refuses invalid input (5 rows) | B02 · B03 · B04 | Q07 |
| BR-01 F = C × 9/5 + 32 (intent) | B03 | Q03 · Q07 |
| BR-02 Round to 2 places (intent) | B03 | Q03 |
| BR-03 Negative and decimal accepted (intent) | B03 | Q03 |
| BR-04 Plain numbers only | B02 | Q03 · Q04 · Q07 |
| BR-05 Not below absolute zero | B02 | Q03 · Q07 |
| BR-06 Empty → "Please enter a temperature" | B02 · F05 | Q03 · Q07 |
| BR-07 Not above 1,000,000 | B02 | Q03 · Q07 |
| `TMP-4001` | B02 · B04 · B05 · F05 | Q03 · Q07 · Q08 |
| `TMP-4002` | B02 · B04 · B05 · F05 | Q03 · Q04 · Q07 · Q08 |
| `TMP-5000` | B04 · B05 · F01 · F05 | Q06 · Q08 |

Checked by Verify only: B05 — log output isn't observable by the acceptance tests.

All requirements built and proved ✓

## Change log

| Date | Change | By |
|---|---|---|
| 2026-11-30 | v1 — initial tasks | Architect |
