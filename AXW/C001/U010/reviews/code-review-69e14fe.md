---
unit_id: AXW-C001-U010
verdict: REQUEST CHANGES
partial: false
panel: {completed: 3, failed: 0}
models: {source: "reviewers (default list; no flow or skill override)", slots: [opus, fable, sonnet], check: "passed: 3 distinct higher-level models; all reachable"}
counts: {blocker: 0, major: 1, minor: 10, nit: 3, dismissed: 1, unverified: 1}
must_fix: [CR01]
findings: [{id: CR01, severity: major, agreement: 3/3, location: "tests/test_models.py:10", task: B01}, {id: CR02, severity: minor, agreement: 3/3, location: "src/routes/odd_even_check_routes.py:32", task: B03}, {id: CR03, severity: minor, agreement: 3/3, location: "src/utility/logger.py:95", task: B04}, {id: CR04, severity: minor, agreement: 3/3, location: "tests/test_odd_even_check_routes.py:173", task: B03}, {id: CR05, severity: minor, agreement: 2/3, location: "src/routes/odd_even_check_routes.py:41", task: B03}, {id: CR06, severity: minor, agreement: 2/3, location: "src/middleware/correlation_id.py:33", task: B03}, {id: CR07, severity: minor, agreement: 2/3, location: "src/routes/odd_even_check_routes.py:22", task: B03}, {id: CR08, severity: minor, agreement: 2/3, location: "src/settings/settings.py:6", task: B04}, {id: CR09, severity: minor, agreement: 1/3, location: "src/exceptions/exception_handlers.py:66", task: B04}, {id: CR10, severity: minor, agreement: 1/3, location: "src/main.py:14", task: B03}, {id: CR11, severity: minor, agreement: 1/3, location: "tests/test_logging.py:66", task: B04}, {id: CR12, severity: nit, agreement: 2/3, location: "src/services/odd_even_classifier.py:17", task: B02}, {id: CR13, severity: nit, agreement: 1/3, location: "src/services/odd_even_classifier.py:10", task: B02}, {id: CR14, severity: nit, agreement: 1/3, location: "src/exceptions/entry_refused_exception.py:12", task: B03}]
tasks: {B01: partial, B02: done, B03: partial, B04: partial}
spec_ready: false
readiness: pending
saved_as: "reviews/code-review-69e14fe.md"
---
# Code review: AXW-C001-U010: Odd or Even Check API (branch AXW-C001-U010-api)

| | |
|---|---|
| Verdict | **REQUEST CHANGES** — CR01, a major raised by all three models: the B01 and B03 contract tests read `specs/contracts/openapi.yaml`, which isn't committed, so the suite can't pass on a clean checkout |
| Coverage | 3/3 reviewers |
| Models | A opus · B fable · C sonnet from `reviewers` (default list, no override); check passed, all three reachable |
| Change | Branch `AXW-C001-U010-api`, unit commits only · `523bbbc` → `69e14fe` · 27 files, +1054 −0 |
| Spec | `api/api-design.md` (91fad70), `api/api-tasks.md` (a8a21eb), `contracts/openapi.yaml` (3f6e3a0) from the SoR (unit `designed`) · readiness **pending** · spec ready **no**: 9 gaps, 8 filled by code |
| Saved as | SoR `AXW-C001-U010` · `reviews/code-review-69e14fe.md` · 2026-12-09 (replaces the earlier review of the same head) |

## Summary
The branch builds `POST /odd-even-checks` as a FastAPI service: types (B01), classifier (B02), endpoint with error envelope and correlation ID (B03), and JSON logging (B04). The core logic is right. The entry rules run in order, classification works on the digit string with no numeric conversion, messages match the spec word for word, and nothing out of scope is built. All three reviewers agree B02 is done. B01, B03 and B04 are partial. B01 and B03 are partial mainly because their contract tests read an uncommitted `openapi.yaml` (CR01, must fix), and B04 because `statusCode` is null on log lines whose status is already known (CR03). The spec wasn't ready for development: 9 gaps, 8 of which the code filled on its own (extra properties, Content-Type, whitespace, leading-dot decimals, empty correlation ID, pre-response `statusCode`, 404/405 bodies, config names). They go to `architect-unit-design`, plus `ba-unit-requirements` for the whitespace rule.

## Must fix before merge
- `CR01` · major · Contract tests read `specs/contracts/openapi.yaml`, which isn't committed · `tests/test_models.py:10` (also `tests/test_odd_even_check_routes.py:19`)

## Traceability
Task → design element → code → status. Done = every Build bullet met and tests run from committed files.

| Task | Design element | Code | Status | Agreement | Tests | Gaps | Finding |
|---|---|---|---|---|---|---|---|
| B01 | API § 3–5 · openapi components/schemas | `src/models/odd_even_check_models.py:1-43`, `src/exceptions/errorcodes/errorcodes.py:1-26` | partial | 3/3 | not-runnable | `test_models.py` fails at collection: the contract file isn't committed | CR01 |
| B03 | API § 2–5 · openapi paths `/odd-even-checks` | `src/routes/odd_even_check_routes.py:20-45`, `src/exceptions/exception_handlers.py:22-66`, `src/middleware/correlation_id.py:21-44`, `src/main.py:11-29` | partial | 3/3 | partial | Contract tests can't run; extra properties → OEC-4000 before the missing-entry rule; nested JSON → 500; Content-Type not enforced; empty correlation ID echoed; split over two commits | CR01, CR02, CR04, CR05, CR06, CR07, CR10 |
| B04 | API § 8 | `src/utility/logger.py:33-102`, `src/middleware/request_logging.py:10-43`, `src/exceptions/exception_handlers.py:58-60`, `src/settings/settings.py:1-22` | partial | 3/3 | partial | `statusCode` null on refusal and Check-completed lines; mandatory-field test covers the success path only | CR03, CR08, CR09, CR11 |
| B02 | API § 3 Entry rules · BR-01–BR-10 | `src/services/odd_even_classifier.py:1-46` | done | 3/3 | present | — | CR12, CR13 (nits) |

Scope creep: None.

## Findings
Ordered by severity, then agreement. Verified: ✔ checked in the code · ? unverified (at most minor) · — not needed. ◐ = raised by one model.

| ID | Severity | Dimension | Location | Spec | Problem and failure | Fix | Agreement | Raised by | Verified |
|---|---|---|---|---|---|---|---|---|---|
| CR01 | major | test-coverage | `tests/test_models.py:10`; `tests/test_odd_even_check_routes.py:19` | B01, B03 Unit test; Tasks § 2 | Both load `specs/contracts/openapi.yaml`, which isn't in the tree at head (only U001's `specs/api/*`), and `pull-specs.sh` doesn't fetch it. On a clean checkout, `test_models.py` fails at collection (FileNotFoundError, all B01 tests lost) and `TestB03MatchesContract` (10 tests) errors. "Full suite passes in one run" can't hold | Commit U010's `contracts/openapi.yaml` (SoR 3f6e3a0) where the tests read it; load it outside module-level parametrize | 3/3 | opus, fable, sonnet | ✔ |
| CR02 | minor | design-conformance | `src/routes/odd_even_check_routes.py:32` | API § 3, § 5 OEC-4000/4001; B03 | Extra properties or non-object JSON → OEC-4000, and this runs before the missing/null check: `{"entry":null,"x":1}` → 4000, not 4001. A gap the code filled; the "Approved gap decision" comment (`tests/test_odd_even_check_routes.py:87`) isn't in the SoR | Architect records the rule and its order; then align the code and drop the claim | 3/3 | opus, fable, sonnet | ✔ |
| CR03 | minor | design-conformance | `src/utility/logger.py:95` (status set at `request_logging.py:27`) | API § 8 Mandatory Fields; B04 | `statusCode` is null on "Request refused" (400 known) and "Check completed" (200 known). `test_logging.py:89` asserts null for "Request in" | Set the known status before logging; the Architect defines "Request in" | 3/3 | opus, fable, sonnet | ✔ |
| CR04 | minor | task-completion | `tests/test_odd_even_check_routes.py:173` (commit `69e14fe`) | B03; Tasks § 3 row 8 | B03 is split over `55caa4d` and `69e14fe`, with B04 between them (commit table: minor) | Squash `69e14fe` into `55caa4d` | 3/3 | opus, fable, sonnet | ✔ |
| CR05 | minor | correctness | `src/routes/odd_even_check_routes.py:41-45` | API § 5 OEC-4000; B03 | `_parse_json` catches only `ValueError`. Deeply nested JSON raises `RecursionError` (not a ValueError), so `'['*100000` returns 500 OEC-5000 instead of 400 OEC-4000 | Catch `RecursionError` too; add a test | 2/3 | fable, sonnet | ✔ |
| CR06 | minor | design-conformance | `src/middleware/correlation_id.py:33` | API § 3 Headers; B03 | Only `None` triggers generation; an empty `X-Correlation-ID:` is echoed as `""` in the header, the body and every log line. A gap the code filled | Treat empty or blank as absent (after the Architect confirms); add a test | 2/3 | fable, sonnet | ✔ |
| CR07 | minor | design-conformance | `src/routes/odd_even_check_routes.py:22` | API § 3 Headers (Content-Type required); B03 | Body parsed as JSON whatever the Content-Type: `text/plain` with `{"entry":"7"}` → 200. A gap the code filled | Architect decides the outcome; enforce and test it | 2/3 | opus, fable | ✔ |
| CR08 | minor | maintainability | `src/settings/settings.py:6,20` | API § 8 (environment) | `ENVIRONMENT` defaults to a hard-coded `"dev"`, so a deploy without it labels prod logs `dev`. Variable names aren't in any spec (gap filled) | Require `ENVIRONMENT` at startup, or record names and default in the design | 2/3 | opus, fable | ✔ |
| CR09 | minor | design-conformance | `src/exceptions/exception_handlers.py:66`; `src/middleware/request_logging.py:41` | API § 8 Mandatory Fields | After the JSON ERROR line, the exception reaches Starlette's `ServerErrorMiddleware`, which re-raises, so the server writes a plain-text traceback without the mandatory fields. Unverified: depends on the server; settle by forcing a classifier failure under uvicorn | Turn the failure into the 500 inside the app, or route the server's logger through the JSON formatter | 1/3 ◐ | fable | ? |
| CR10 | minor | design-conformance | `src/main.py:14-22` | API § 5 envelope | No `HTTPException` handler: `GET /odd-even-checks` → 405 `{"detail":…}`, outside the envelope and without a correlation ID. Raised from a gap the code filled | Architect defines 404/405; then add a handler using the envelope | 1/3 ◐ | sonnet (gap) | ✔ |
| CR11 | minor | test-coverage | `tests/test_logging.py:66-80` | B04 Unit test | The mandatory-field test posts only a whole number; the WARN and ERROR lines are never checked for the full field set | Parametrize over a refused entry and a classifier failure | 1/3 ◐ | opus | ✔ |
| CR12 | nit | design-conformance | `src/services/odd_even_classifier.py:17` | API § 3 step 1; BR-08 | `strip(" ")` trims only U+0020: `"5\t"` → OEC-4002. A gap the code filled | BA defines which whitespace BR-08 covers | 2/3 | opus, fable | ✔ |
| CR13 | nit | design-conformance | `src/services/odd_even_classifier.py:10` | API § 3 step 4a | `DECIMAL_NUMBER` also matches `.5` → OEC-4003; the spec's examples all have a leading digit. A gap the code filled | Architect states whether `.5` is 4a or 4b | 1/3 ◐ | fable | ✔ |
| CR14 | nit | maintainability | `src/exceptions/entry_refused_exception.py:12`; `src/exceptions/exception_handlers.py:43,49`; `pyproject.toml:6-9` | — | `RequestNotValidError` lives in the entry-refused module; `assert isinstance` for narrowing; `pydantic` and `starlette` imported directly but undeclared; redundant `CheckRequest` re-validation (`routes:38`) | Own module, `typing.cast`, declare the dependencies | 1/3 ◐ | sonnet | — |

## Per-model summary
| Reviewer | Model | Status | Findings | Unique kept | Dismissed | Summary |
|---|---|---|---|---|---|---|
| A | opus | completed | 9 | 1 (CR11) | 0 | Split the missing-contract problem into two majors (merged here); caught the narrow logging test; agreed on Content-Type, the `dev` default and the whitespace trim |
| B | fable | completed | 10 | 2 (CR09, CR13) | 1 | Most spec gaps (7); caught the server traceback and the leading-dot decimal; its stack-trace leak claim was dismissed |
| C | sonnet | completed | 7 | 1 (CR14) + the gap behind CR10 | 0 | Caught the empty correlation ID and the 404/405 gap; agreed on CR01–CR05 |

## Dimension coverage
| Dimension | Checked by | Result |
|---|---|---|
| Correctness | A, B, C | CR05 |
| Security | A, B, C | clean (B's stack-trace claim dismissed) |
| Performance | A, B, C | clean |
| Maintainability and coding standards | A, B, C | CR08, CR14 |
| Test coverage | A, B, C | CR01, CR11 |
| Design conformance | A, B, C | CR02, CR03, CR06, CR07, CR09, CR10, CR12, CR13 |
| Task completion | A, B, C | CR04; B01, B03, B04 partial |

## Design conformance
| Area | Section | Item | Result | Evidence | Finding |
|---|---|---|---|---|---|
| structure | API § 7 | One service; no downstream, gateway or storage | conforms | `src/main.py`, one router | — |
| interfaces and contracts | API § 2–4, openapi | Operation, headers, schemas, no auth | deviates | Content-Type not enforced; extra properties; 404/405 default bodies; empty correlation ID | CR02, CR06, CR07, CR10 |
| data model | API § 3–4, BR-07 | Strings, never fixed-size numbers; nothing stored | conforms | `classifier:35-46`; no `int()` | — |
| error handling | API § 3, § 5 | Rule order, codes, envelope, messages, 500 | deviates | Nested JSON → 500; extra-property precedence | CR02, CR05 |
| non-functional | API § 1, § 8 | Log points, mandatory fields, must-not-log, config | deviates | `statusCode` null; server traceback; `dev` default | CR03, CR08, CR09 |
| extra | Not needed | Nothing unasked-for | conforms | None present | — |

## Spec gaps
For the spec owner; they don't move the verdict.

| Gap | Where | Owner | Filled by code | Finding |
|---|---|---|---|---|
| Code and order for extra properties or non-object JSON vs missing/null entry | API § 3, § 5; openapi CheckRequest | architect-unit-design | `src/routes/odd_even_check_routes.py:32` | CR02 |
| Outcome for a missing or non-JSON Content-Type | API § 3 Headers | architect-unit-design | `src/routes/odd_even_check_routes.py:22` | CR07 |
| Which characters count as "spaces" (BR-08) | API § 3 step 1; BR-08 | ba-unit-requirements | `src/services/odd_even_classifier.py:17` | CR12 |
| Whether `.5` is step 4a or 4b | API § 3 step 4a | architect-unit-design | `src/services/odd_even_classifier.py:10` | CR13 |
| Whether an empty `X-Correlation-ID` counts as absent | API § 3 Headers | architect-unit-design | `src/middleware/correlation_id.py:33` | CR06 |
| `statusCode` on lines written before the response | API § 8 | architect-unit-design | `src/utility/logger.py:95` | CR03 |
| Responses for other methods and paths (404/405) | API § 2, § 5 | architect-unit-design | `src/main.py:14` | CR10 |
| Names and defaults of the service and environment settings | API § 8 | architect-unit-design | `src/settings/settings.py:17-22` | CR08 |
| Entry length to log for OEC-4000 and a missing entry | API § 8 log point 2 | architect-unit-design | — | — |

## Disagreements, dismissals and adjustments
| About | Kind | A | B | C | Resolution (power and reason) |
|---|---|---|---|---|---|
| CR01 | — | 2 majors | 1 major | 1 major | Merged: same root cause (one missing file) |
| B04 tests | test-status | partial | present | present | partial. Verify: `test_logging.py:66-80` checks mandatory fields on the success path only |
| CR06 | severity | — | nit | minor (unverified) | minor (tie → higher). Verify: `correlation_id.py:33` checks only `is None`, so the unverified mark is removed |
| CR08 | severity | minor | nit | — | minor (tie → higher) |
| CR07 | finding vs gap | finding | finding | gap (filled) | Finding: a gap the code filled |
| CR10 | gap | gap | gap | gap (filled `main.py:14`) | Raise from a gap: verified, no `HTTPException` handler |
| CR09 | dimension | — | non-functional | — | Correct: not one of the seven dimensions → design-conformance |
| Interfaces row | design-result | deviates | deviates | conforms | deviates. Verify: Content-Type and extra properties |
| Error-handling row | design-result | conforms | deviates | deviates | deviates. Verify: `RecursionError` escapes `_parse_json` |
| Stack trace may carry the raw number | dismissed | — | minor (security, unverified) | — | Dismiss: not reachable at head. `classify` builds `CheckResult` only from a string that matched `WHOLE_NUMBER` (`classifier:21-26`); `CheckRequest` is validated after the str check (`routes:36-38`) |

## Confidence notes
- Readiness not passed: `ba-unit-readiness` is pending, and the unit is `designed`, so the spec isn't frozen. Reviewed anyway (warn only).
- Spec not ready: 9 gaps, 8 filled by code.
- CR09 is unverified (depends on the ASGI server at runtime).
- Checks not run: tests, lint and mypy were judged by reading.
- Not reviewed: branch commits `1f8e79f`, `74ab3bd` (U001 spec squash) and `523bbbc` (sor-mcp tooling), which sit before the unit's work and should not be merged with it; `specs/api/*` (U001's spec); UI tasks (out of scope on this branch).

---
*Recommendation only. A human reviews and merges.*
