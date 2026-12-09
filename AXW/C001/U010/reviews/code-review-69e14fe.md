---
unit_id: AXW-C001-U010
verdict: REQUEST CHANGES
partial: false
panel: {size: 2, completed: 2, failed: 0}
models: {source: "reviewers (default list; no flow or skill override)", slots: [opus, sonnet], check: "passed: 2 distinct higher-level models; both reachable"}
counts: {blocker: 0, major: 1, minor: 9, nit: 1, dismissed: 0, unverified: 1}
must_fix: [CR01]
findings: [{id: CR01, severity: major, agreement: 2/2, location: "tests/test_models.py:10", task: B01}, {id: CR02, severity: minor, agreement: 2/2, location: "src/middleware/correlation_id.py:33", task: B03}, {id: CR03, severity: minor, agreement: 2/2, location: "src/routes/odd_even_check_routes.py:43", task: B03}, {id: CR04, severity: minor, agreement: 2/2, location: "src/main.py:14", task: B03}, {id: CR05, severity: minor, agreement: 2/2, location: "src/routes/odd_even_check_routes.py:22", task: B03}, {id: CR06, severity: minor, agreement: 2/2, location: "src/routes/odd_even_check_routes.py:32", task: B03}, {id: CR07, severity: minor, agreement: 2/2, location: "src/utility/logger.py:95", task: B04}, {id: CR08, severity: minor, agreement: 2/2, location: "tests/test_odd_even_check_routes.py:173", task: B03}, {id: CR09, severity: minor, agreement: 2/2, location: "tests/test_logging.py:66", task: B04}, {id: CR10, severity: minor, agreement: 1/2, location: "src/middleware/request_logging.py:41", task: B04}, {id: CR11, severity: nit, agreement: 2/2, location: "pyproject.toml:6"}]
tasks: {B01: partial, B02: done, B03: partial, B04: partial}
spec_ready: false
readiness: pending
saved_as: "reviews/code-review-69e14fe.md"
---
# Code review: AXW-C001-U010: Odd or Even Check API (branch AXW-C001-U010-api)

| | |
|---|---|
| Verdict | **REQUEST CHANGES** — CR01, a major raised by both models: the B01 and B03 contract tests read `specs/contracts/openapi.yaml`, which isn't committed, so the suite can't pass on a clean checkout |
| Coverage | 2/2 reviewers |
| Models | A opus · B sonnet from `reviewers` (default list, no override); check passed, both reachable |
| Change | Branch `AXW-C001-U010-api`, unit commits only · `523bbbc` → `69e14fe` · 27 files, +1054 −0 |
| Spec | `api/api-design.md` (91fad70), `api/api-tasks.md` (a8a21eb), `contracts/openapi.yaml` (3f6e3a0) from the SoR (unit `designed`) · readiness **pending** · spec ready **no**: 6 gaps, 6 filled by code |
| Saved as | SoR `AXW-C001-U010` · `reviews/code-review-69e14fe.md` · 2026-12-09 (replaces the earlier review of this head) |

## Summary
The branch builds `POST /odd-even-checks` as a FastAPI service: types (B01), classifier (B02), endpoint with error envelope and correlation ID (B03), and JSON logging (B04). The classifier logic is right and B02 is done. The entry rules run in order, classification works on the digit string, messages match the spec word for word, and nothing out of scope is built. B01, B03 and B04 are partial. B01 and B03 are partial mainly because their contract tests read an uncommitted `openapi.yaml` (CR01, must fix), and B04 because `statusCode` is null on log lines whose status is known (CR07) and its mandatory-field test covers only the success path (CR09). The spec wasn't ready: 6 gaps, all filled by the code on its own (extra properties, Content-Type, 404/405 bodies, pre-response `statusCode`, entry length for non-string refusals, empty correlation ID). All six go to `architect-unit-design`.

## Must fix before merge
- `CR01` · major · Contract tests read `specs/contracts/openapi.yaml`, which isn't committed · `tests/test_models.py:10` (also `tests/test_odd_even_check_routes.py:19`)

## Traceability
Task → design element → code → status. Done = every Build bullet met and tests run from committed files.

| Task | Design element | Code | Status | Agreement | Tests | Gaps | Finding |
|---|---|---|---|---|---|---|---|
| B01 | API § 3–5 · openapi components/schemas | `src/models/odd_even_check_models.py:1-43`, `src/exceptions/errorcodes/errorcodes.py:1-26` | partial | 2/2 | not-runnable | `test_models.py` fails at collection: the contract file isn't committed | CR01 |
| B03 | API § 2–5 · openapi paths `/odd-even-checks` | `src/routes/odd_even_check_routes.py:20-45`, `src/exceptions/exception_handlers.py:22-66`, `src/middleware/correlation_id.py:21-44`, `src/main.py:11-29` | partial | 2/2 | partial | Contract tests can't run; empty correlation ID echoed; nested JSON → 500; 404/405 default bodies; Content-Type not enforced; extra properties → OEC-4000; split over two commits | CR01, CR02, CR03, CR04, CR05, CR06, CR08 |
| B04 | API § 8 | `src/utility/logger.py:1-102`, `src/middleware/request_logging.py:10-43`, `src/exceptions/exception_handlers.py:58-60` | partial | 2/2 | partial | `statusCode` null on refusal and Check-completed lines; `entryLength` null for non-string refusals; mandatory-field test covers the success path only | CR07, CR09, CR10 |
| B02 | API § 3 Entry rules · BR-01–BR-10 | `src/services/odd_even_classifier.py:1-46` | done | 2/2 | present | — | — |

Scope creep: None.

## Findings
Ordered by severity, then agreement. Verified: ✔ checked in the code · ? unverified (at most minor) · — not needed. ◐ = raised by one model.

| ID | Severity | Dimension | Location | Spec | Problem and failure | Fix | Agreement | Raised by | Verified |
|---|---|---|---|---|---|---|---|---|---|
| CR01 | major | test-coverage | `tests/test_models.py:10`; `tests/test_odd_even_check_routes.py:19` | B01, B03 Unit test; Tasks § 2 | Both load `specs/contracts/openapi.yaml`, which isn't in the tree at head (only U001's `specs/api/*`), and `pull-specs.sh` doesn't write `contracts/`. On a clean checkout, `test_models.py` fails at collection (all B01 tests lost, including the non-contract ones) and `TestB03MatchesContract` errors. "Full suite passes in one run" can't hold | Commit U010's `contracts/openapi.yaml` (SoR 3f6e3a0) where the tests read it; load it lazily so the non-contract cases still collect | 2/2 | opus, sonnet | ✔ |
| CR02 | minor | correctness | `src/middleware/correlation_id.py:33` | API § 3 Headers | Only `None` triggers generation, so an empty `X-Correlation-ID:` is echoed as `""` in the header, the body and the logs, and the repo's own contract check (`test_odd_even_check_routes.py:223`, truthy header) would fail for it. A gap the code filled | Treat blank as absent (`if not correlation_id`), after the Architect confirms | 2/2 | opus, sonnet | ✔ |
| CR03 | minor | correctness | `src/routes/odd_even_check_routes.py:41-45` | API § 5 OEC-4000; B03 | `_parse_json` catches only `ValueError`. Deeply nested JSON raises `RecursionError` (not a ValueError), so `'['*100000` → 500 OEC-5000 instead of 400 OEC-4000 | Catch `RecursionError` too; add a test | 2/2 | opus, sonnet | ✔ |
| CR04 | minor | design-conformance | `src/main.py:14-22` | API § 5 envelope | No `HTTPException` handler: `GET /odd-even-checks` → 405 `{"detail":…}`, outside the envelope, with no code or correlation ID in the body. A gap the code filled (framework default at the boundary) | Architect decides 404/405; then add a handler using the envelope | 2/2 | opus, sonnet | ✔ |
| CR05 | minor | design-conformance | `src/routes/odd_even_check_routes.py:22` | API § 3 Headers (Content-Type required) | The body is parsed as JSON whatever the Content-Type is: `text/plain` with `{"entry":"7"}` → 200, and no header → 200. A gap the code filled | Architect decides the outcome; enforce and test it | 2/2 | opus, sonnet | ✔ |
| CR06 | minor | design-conformance | `src/routes/odd_even_check_routes.py:32` | API § 3, § 5 OEC-4000/4001; B03 | Extra properties or non-object JSON → OEC-4000, checked before the missing-entry rule: `{"x":1}` → 4000 but `{}` → 4001. The "Approved gap decision" comment (`tests/test_odd_even_check_routes.py:87`) isn't recorded in the SoR | Architect records code and precedence; align the code; drop the claim | 2/2 | opus, sonnet | ✔ |
| CR07 | minor | design-conformance | `src/utility/logger.py:95` (status set at `request_logging.py:27`); `src/exceptions/exception_handlers.py:60` | API § 8 Mandatory Fields, log point 2; B04 | `statusCode` is null on "Request refused" (400 known) and "Check completed" (200 known). `entryLength` is null for OEC-4000 and missing/null OEC-4001 (raised by opus). `test_logging.py:89` asserts null | Set the known status before logging; the Architect defines the pre-response and no-entry values | 2/2 | opus, sonnet | ✔ |
| CR08 | minor | task-completion | `tests/test_odd_even_check_routes.py:173` (commit `69e14fe`) | B03; Tasks § 1 | B03 is split over `55caa4d` and `69e14fe`, with B04 between them (commit table: minor) | Squash `69e14fe` into `55caa4d` | 2/2 | opus, sonnet | ✔ |
| CR09 | minor | test-coverage | `tests/test_logging.py:66-80` | B04 Unit test | The mandatory-field test posts only `13579`; the WARN and ERROR lines are never checked for the full field set or for non-null values | Parametrize over a refusal and a classifier failure, asserting values | 2/2 | opus, sonnet | ✔ |
| CR10 | minor | design-conformance | `src/middleware/request_logging.py:41`; `src/exceptions/exception_handlers.py:66` | API § 8 Mandatory Fields | After the JSON ERROR line the exception is re-raised; Starlette's `ServerErrorMiddleware` re-raises again, so uvicorn writes a plain-text traceback without the mandatory fields. Unverified: depends on the server; settle by forcing a 500 under uvicorn | Route uvicorn's loggers through the JSON formatter, or stop the re-raise | 1/2 ◐ | opus | ? |
| CR11 | nit | maintainability | `pyproject.toml:6-9` | — | `pydantic` (≥2.11 config keys used) and `starlette` are imported directly but arrive only through fastapi | Declare them | 2/2 | opus, sonnet | — |

## Per-model summary
| Reviewer | Model | Status | Findings | Unique kept | Dismissed | Summary |
|---|---|---|---|---|---|---|
| A | opus | completed | 12 | 1 (CR10) | 0 | Raised CR01 twice, as test-coverage and as task-completion (merged); added the `entryLength` gap and the server traceback; called B04's tests partial |
| B | sonnet | completed | 10 | 0 | 0 | Agreed on every shared finding; marked the RecursionError unverified (now verified) and graded the empty correlation ID and logging-test gaps as nits |

## Dimension coverage
| Dimension | Checked by | Result |
|---|---|---|
| Correctness | A, B | CR02, CR03 |
| Security | A, B | clean |
| Performance | A, B | clean |
| Maintainability and coding standards | A, B | CR11 |
| Test coverage | A, B | CR01, CR09 |
| Design conformance | A, B | CR04, CR05, CR06, CR07, CR10 |
| Task completion | A, B | CR08; B01, B03, B04 partial |

## Design conformance
| Area | Section | Item | Result | Evidence | Finding |
|---|---|---|---|---|---|
| structure | API § 7 | One service; no downstream, gateway or storage | conforms | `src/main.py`, one router | — |
| interfaces and contracts | API § 2–4, openapi | Operation, headers, schemas, no auth | deviates | Content-Type not enforced; empty correlation ID; extra properties; 404/405 | CR02, CR04, CR05, CR06 |
| data model | API § 3–4, BR-07 | Strings, never fixed-size numbers; nothing stored | conforms | `classifier:42-46`; no `int()` | — |
| error handling | API § 3, § 5 | Rule order, codes, envelope, messages, 500 | deviates | Nested JSON → 500; extra-property precedence | CR03, CR06 |
| non-functional | API § 1, § 8 | Log points, mandatory fields, must-not-log | deviates | `statusCode` and `entryLength` null; server traceback | CR07, CR10 |
| extra | Not needed | Nothing unasked-for | conforms | None present | — |

## Spec gaps
For the spec owner; they don't move the verdict.

| Gap | Where | Owner | Filled by code | Finding |
|---|---|---|---|---|
| Code and precedence for extra properties or non-object JSON | API § 3, § 5; openapi CheckRequest | architect-unit-design | `src/routes/odd_even_check_routes.py:32` | CR06 |
| Outcome for a missing or non-JSON Content-Type | API § 3 Headers | architect-unit-design | `src/routes/odd_even_check_routes.py:22` | CR05 |
| Responses for other methods and paths (404/405) | API § 2, § 5 | architect-unit-design | `src/main.py:14` | CR04 |
| `statusCode` and `durationMs` on lines written before the response | API § 8 | architect-unit-design | `src/utility/logger.py:95` | CR07 |
| Entry length to log when there is no string entry | API § 8 log point 2 | architect-unit-design | `src/exceptions/exception_handlers.py:60` | CR07 |
| Whether an empty `X-Correlation-ID` counts as absent | API § 3 Headers | architect-unit-design | `src/middleware/correlation_id.py:33` | CR02 |

## Disagreements, dismissals and adjustments
| About | Kind | A | B | Resolution (power and reason) |
|---|---|---|---|---|
| CR01 | — | 2 majors (test-coverage, task-completion) | 1 major | Merged: same root cause (one missing file) |
| CR02 | severity, dimension | minor, correctness | nit, maintainability | minor (tie → higher), correctness: it is wrong behaviour at the boundary, not style |
| CR03 | — | medium | unverified | Verify: `_parse_json` catches only `ValueError`; `RecursionError` confirmed in a plain stdlib check, so the unverified mark is removed |
| CR09 | severity | minor | nit | minor (tie → higher) |
| CR10 | dimension | maintainability | — | Re-classify: it breaks API § 8 mandatory fields → design-conformance |
| B04 tests | test-status | partial | present | partial. Verify: `test_logging.py:66-80` checks mandatory fields on the success path only |
| Error-handling row | design-result | deviates | conforms | deviates. Verify: `RecursionError` escapes `_parse_json` (CR03) |
| 404/405 gap | gap | filled (`main.py:14`) | not filled | Filled: the framework default is answering at the boundary; both raised CR04 |

## Confidence notes
- Panel of 2, set in `models.yaml` (no fable). Agreement is out of 2.
- Readiness not passed: `ba-unit-readiness` is pending, and the unit is `designed`, so the spec isn't frozen. Reviewed anyway (warn only).
- Spec not ready: 6 gaps, all filled by code.
- Spec reused from this session's earlier SoR read (refs 91fad70, a8a21eb, 3f6e3a0); not re-fetched for this run.
- CR10 is unverified. Checks not run: tests, lint and mypy were judged by reading.
- Earlier run's findings no reviewer raised this time (not carried over): `ENVIRONMENT` defaults to `dev`, ASCII-only whitespace trim, `.5` read as a decimal.
- Not reviewed: branch commits `1f8e79f`, `74ab3bd`, `523bbbc` (U001 spec squash, sor-mcp tooling), which sit before the unit's work and shouldn't be merged with it; `specs/api/*` (U001); UI tasks.

---
*Recommendation only. A human reviews and merges.*
