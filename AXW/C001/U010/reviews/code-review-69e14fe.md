# Code review: AXW-C001-U010: Odd or Even Check API (branch AXW-C001-U010-api)

| | |
|---|---|
| Verdict | **REQUEST CHANGES (partial: 2 of 3 reviewers)** |
| Reason | CR01, a major raised by both remaining models: the B01/B03 contract tests read `specs/contracts/openapi.yaml`, which isn't in the repo, so the suite can't pass on a clean checkout. B04 is partial (CR03) |
| Coverage | **PARTIAL: 2 of 3 reviewers**. Failed: B, fable: failed, the API refused it ("Fable 5.2 now requires usage credits") |
| Change | Branch `AXW-C001-U010-api` in shinypriscilla-j/odd_or_even_engg, the unit's own commits only (setup, B01–B04) |
| Base → Head | `523bbbc` → `69e14fe` |
| Size | 27 files, +1054 −0; excluded: none in range. 3 earlier branch commits are out of range (see Not reviewed) |
| Spec | `api/api-design.md` (91fad70) · `api/api-tasks.md` (a8a21eb, B01–B04) · `contracts/openapi.yaml` (3f6e3a0), from the SoR: unit `designed`, `architect-unit-tasks` signal `warning` |
| Repo spec copy | differs: `specs/api/api-design.md` and `specs/api/api-tasks.md` belong to unit AXW-C001-U001 (dated 2026-12-01). The repo has no U010 spec and no `openapi.yaml` |
| Context | none |
| Requested by | user |
| Reviewers | A: opus completed · B: fable failed · C: sonnet completed (config keys: A `reviewer-unit-code.reviewer-a` · B `reviewer-unit-code.reviewer-b` · C `reviewer-unit-code.reviewer-c`) |
| Findings | 0 blocker · 1 major · 9 minor · 1 nit · 1 dismissed |
| Tasks | 3 done · 1 partial · 0 not found · 0 out of scope (UI tasks are not on this branch) · 0 with a declared Blocked by |
| Reviewed on | 2026-12-09 |

## Summary
The branch builds the one operation `POST /odd-even-checks` as a FastAPI service: request, response and error types (B01), the entry classifier (B02), the endpoint with its error format and correlation ID (B03), and structured JSON logging (B04). The core logic is right. The six entry rules run in the designed order, classification works on the digit string with no fixed-size number, all 22 classifier rows are tested, messages match the spec word for word, framework validation is bypassed so no 422s leak, and nothing out of scope is built. The blocking problem is CR01: the contract tests read an `openapi.yaml` that was never committed, so the B01 test module fails at collection and the B03 contract tests fail on any clean checkout or CI run. B04 is partial because `statusCode` is null on log lines written before the response, even when the status is already known. Before merge: commit the U010 contract where the tests read it (CR01). The minor items can be done in the same pass or as follow-ups.

## Verdict rule
Request changes if any blocker, any in-scope task not found (without a declared Blocked by), any major raised by 2 or more models, or a single-model major confirmed in the code. Approve with changes if a major, minor or partial task remains. Approve if only nits or nothing remain. This change: **CR01 is a major raised by both remaining models (2 of 2)**, so Request changes applies. With one reviewer failed, "2 or more" means both of the two that returned.

## Must fix before merge
- `CR01` · Contract tests read `specs/contracts/openapi.yaml`, which isn't in the repo · `tests/test_models.py:10`

## Traceability
Task → design element → code → status. Ordered by severity (not found, partial, done), then agreement (2 of 2 first).

| Task | Title | Design element | Code location | Status | Agreement | Unit tests | Deviations / what's missing | Finding |
|---|---|---|---|---|---|---|---|---|
| B04 | Log every check | API § 8 (log points, mandatory fields, must-not-log) | `src/utility/logger.py:1-102`, `src/middleware/request_logging.py:10-43`, `src/exceptions/exception_handlers.py:58-60`, `src/routes/odd_even_check_routes.py:25` | partial | 1 of 2 (verified) | partial | Build bullet "every log entry has … statusCode" is not met on the refusal WARN and Check completed lines (status already known). The mandatory-field test covers only the success path | CR03, CR10, CR08 |
| B01 | Add the request, response and error types | API § 3–5 · openapi.yaml components/schemas | `src/models/odd_even_check_models.py:1-43`, `src/exceptions/errorcodes/errorcodes.py:1-26` | done | 2 of 2 | partial | Types match the contract. The tests exist row for row but read the missing contract file | CR01 |
| B02 | Classify an entry or name the reason it is refused | API § 3 Entry rules · BR-01–BR-10 · OEC-4001/4002/4003 | `src/services/odd_even_classifier.py:15-46`, `src/exceptions/entry_refused_exception.py:4-9` | done | 2 of 2 | present | — (all 11 accepted and 11 refused rows tested) | — |
| B03 | Serve `POST /odd-even-checks` | API § 2–5 · openapi.yaml paths `/odd-even-checks` · OEC-4000–4003, OEC-5000 | `src/routes/odd_even_check_routes.py:20-45`, `src/exceptions/exception_handlers.py:22-66`, `src/middleware/correlation_id.py:21-44`, `src/main.py:11-29` | done | 2 of 2 | partial | Contract-schema tests read the missing file. Split over two commits. Deeply nested body gives 500. Empty correlation ID is echoed | CR01, CR02, CR04, CR06, CR07 |

**Scope creep** (code with no matching task or design element, or from "Not needed for this unit"): None. No auth, rate limit, idempotency key, downstream call, audit trail or storage. The generated docs endpoints are switched off.

## Findings
Ranked by severity, then agreement (2 of 2 first). Agreement shows how many reviewers raised it independently, Raised by names their models, ✔ means the consolidator confirmed it in the code, and ◐ lower marks lower confidence (raised by one model only, or unverified).

### Blocker
None.

### Major
#### CR01 · Contract tests read `specs/contracts/openapi.yaml`, which isn't in the repo
| Dimension | Location | Spec | Agreement | Raised by | Verified | Confidence |
|---|---|---|---|---|---|---|
| test-coverage | `tests/test_models.py:10` (also `tests/test_odd_even_check_routes.py:19`) | B01 Unit test · B03 · Tasks § 2 Unit test | 2 of 2 | opus, sonnet | ✔ | normal |

**Explanation.** `OPENAPI_PATH` points at `specs/contracts/openapi.yaml`. At `69e14fe` the tree holds only `specs/api/api-design.md` and `specs/api/api-tasks.md` (U001's), and `.gitignore` doesn't cover `specs/`, so the file was never committed. The B01 "every example is accepted" checks and B03's "matches the contract" checks only work on the author's machine.
**Failure.** Fresh clone or CI at `69e14fe`, then `pytest`: `test_models.py` calls `_contract()` inside `@pytest.mark.parametrize` at import time, so the module fails at collection with `FileNotFoundError` and every B01 test is lost. The B03 contract tests fail the same way. The tasks' "full unit-test suite passes in one run" can't hold.
**Suggested fix.** Commit the approved U010 `contracts/openapi.yaml` (SoR ref 3f6e3a0) at the path the tests read, or point the tests at a committed copy. The tests must read this unit's contract, not a hand-placed local file.

### Minor
| ID | Dimension | Location | Spec | Explanation | Suggested fix | Agreement | Raised by | Verified | Confidence |
|---|---|---|---|---|---|---|---|---|---|
| CR02 | correctness | `src/routes/odd_even_check_routes.py:41-45` | API § 5 OEC-4000 · B03 | `_parse_json` catches only `ValueError`. Deeply nested JSON raises `RecursionError` (not a `ValueError`, confirmed), so the body `'[' * 100000` returns 500 OEC-5000 with an ERROR log instead of 400 OEC-4000 | Catch `(ValueError, RecursionError)` and raise `RequestNotValidError`, and add a test | 2 of 2 | opus, sonnet | ✔ | normal |
| CR03 | design-conformance | `src/utility/logger.py:95` (status set at `src/middleware/request_logging.py:27`) | API § 8 Mandatory Fields · B04 | `statusCode` is filled only when the response starts, so the refusal WARN line for `abc` (400 known) and the Check completed line (200 known) carry `statusCode: null`. `tests/test_logging.py:89` locks the null in for "Request in". This makes B04 partial. Severity adjusted from Major (the default for a partial task) to Minor: low impact, and partly a spec gap | Set the status before logging: from `ERROR_DEFINITIONS[code].status` in `_log_refusal`, and 200 before Check completed. Ask the Architect what "Request in" should carry (spec gap) | 2 of 2 | opus, sonnet | ✔ | normal |
| CR04 | task-completion | `tests/test_odd_even_check_routes.py:147-223` (commit `69e14fe`) | B03 · Tasks § 3 Code review #8 | B03 has two commits: `55caa4d` (code) and `69e14fe` (contract tests), which lands after B04. That breaks one commit per task with its tests | Fold `69e14fe` into the B03 commit when the branch is next rewritten | 2 of 2 | opus, sonnet | ✔ | normal |
| CR05 | maintainability | `pyproject.toml:6-9` | setup commit `2cabedb` | `src` imports `pydantic` (and `starlette`) directly, but only `fastapi` and `uvicorn` are declared, so they arrive transitively. The dev dependencies `openapi-schema-validator` and `pyyaml` are used by the B01/B03 contract tests, so they're justified | Declare `pydantic` (and `starlette`) with the versions the code needs | 2 of 2 | opus, sonnet | ✔ | normal |
| CR06 | design-conformance | `src/middleware/correlation_id.py:32-34` | API § 3 Headers X-Correlation-ID · B03 | Only a missing header generates an ID (`is None`). A header sent empty (`X-Correlation-ID:`) is echoed as `""` in the response header, in `error.correlationId` and in every log line | Treat empty or whitespace-only as absent: `… .get(H) or new_correlation_id()`, and add a test. Also a spec gap | 1 of 2 | sonnet | ✔ | ◐ lower |
| CR07 | design-conformance | `src/main.py:14-22` | API § 5 Standard Error Response Format | No handler for Starlette `HTTPException`, so `GET /odd-even-checks` returns 405 `{"detail":"Method Not Allowed"}` and unknown paths return a default 404, both outside the error format, with no code and no correlation ID in the body | Ask the Architect which code and status these get (spec gap). Then register a handler that uses the envelope | 1 of 2 | opus | ✔ | ◐ lower |
| CR08 | design-conformance | `src/middleware/request_logging.py:41`, `src/exceptions/exception_handlers.py:54-55` | API § 8 Mandatory Fields · B04 | The middleware re-raises after its JSON ERROR line. The `Exception` handler runs in Starlette's `ServerErrorMiddleware`, which re-raises after sending the 500, so the ASGI server also writes its own plain-text traceback without the mandatory fields | Turn the unexpected exception into the 500 inside the app (for example in `RequestLoggingMiddleware`), or route the server's error logger through `JsonFormatter` | 1 of 2 | opus | ✔ (code path; relies on Starlette's documented re-raise) | ◐ lower |
| CR09 | design-conformance | `src/settings/settings.py:6,20` | API § 8 Mandatory Fields (environment) · persona: no hard-coded environment value | `ENVIRONMENT` falls back to a hard-coded `"dev"`. A production deploy without it set labels every log line `environment: dev`. No source names the variables `SERVICE_NAME`, `ENVIRONMENT` or `LOG_LEVEL`. Dimension adjusted from security | Require `ENVIRONMENT` at startup, or get the default and names confirmed by the spec owner | 1 of 2 | opus | ✔ | ◐ lower |
| CR10 | test-coverage | `tests/test_logging.py:66-80` | B04 Unit test | The mandatory-field test posts only a whole number. The WARN refusal and ERROR failure lines are never checked for the full mandatory field set | Parametrize the test over a refused entry and the broken-classifier case | 1 of 2 | opus | ✔ | ◐ lower |

### Nit
| ID | Location | Spec | Explanation | Suggested fix | Agreement | Raised by | Confidence |
|---|---|---|---|---|---|---|---|
| CR11 | `src/exceptions/exception_handlers.py:43,49` | B03 | `assert isinstance(exc, …)` is used only for type narrowing. Asserts disappear under `python -O` | Use `typing.cast`, or type the handler parameter | 1 of 2 | sonnet | ◐ lower |

## Per-model summary
| Reviewer | Model | Status | Raw findings | Unique (kept) | Dismissed | Summary |
|---|---|---|---|---|---|---|
| A | opus | completed | 10 | 4 (CR07, CR08, CR09, CR10) | 1 | Broadest review. Caught the framework 404/405 bodies, the server's second traceback, the hard-coded `dev` default and the narrow logging test, and called B04 partial |
| B | fable | failed: the API refused it ("Fable 5.2 now requires usage credits", rate_limit) | — | — | — | No output. Not replaced, per the skill |
| C | sonnet | completed | 7 | 2 (CR06, CR11) | 0 | Caught the empty correlation-ID case. Agreed with A on the missing contract, `RecursionError`, null `statusCode`, the B03 commit split and the undeclared dependencies. Marked B04 done while listing its deviation |

## Open questions
Assumptions and questions the reviewers could not settle. Not findings; they don't move the verdict.

| Kind | Question / assumption | Where | Spec | Raised by | What would settle it |
|---|---|---|---|---|---|
| question | Was "extra properties or non-object JSON → OEC-4000" approved? A test comment calls it an "Approved gap decision" that isn't in the SoR spec | `src/routes/odd_even_check_routes.py:32`, `tests/test_odd_even_check_routes.py:87` | API § 3, § 5 OEC-4000/4001 | opus, sonnet | The Architect, and a change-log entry in api-design.md |
| question | Should `specs/contracts/openapi.yaml` be committed with the unit or pulled before tests? `scripts/pull-specs.sh` fills only `specs/api` / `specs/ui` | `tests/test_models.py:10` | B01 Unit test | opus, sonnet | The developer, or the repo's CI configuration |
| question | Should a request with a missing or wrong Content-Type be refused, and with which code? | `src/routes/odd_even_check_routes.py:21` | API § 3 Headers | sonnet | Architect decision in api-design.md § 3/§ 5 |
| question | Are `SERVICE_NAME`, `ENVIRONMENT` and `LOG_LEVEL` the agreed variable names, and should `ENVIRONMENT` have a default? | `src/settings/settings.py:17-22` | API § 8 | opus | The Architect or the platform team |
| assumption | The service runs under uvicorn behind Starlette's `ServerErrorMiddleware`, which re-raises after the 500 (basis of CR08) | `src/exceptions/exception_handlers.py:66` | — | opus | The deployment config and the pinned Starlette version |
| assumption | There is no request-body size limit at the server or gateway. The route reads the whole body, which fits "any length" (BR-07) but is unbounded | `src/routes/odd_even_check_routes.py:22` | API § 3 (BR-07) | sonnet | The deployment config, and the Architect's view on a maximum body size |

## Design conformance
Grouped by area: structure · interfaces and contracts · data model · error handling · non-functional · extra.

| Area | Design section | Item | Result | Evidence | Finding |
|---|---|---|---|---|---|
| structure | API § 7 | One Odd or Even Check service; no downstream, gateway or storage | conforms | `src/main.py` one app, one router; no outbound client or persistence | — |
| interfaces and contracts | API § 2 · openapi paths | `POST /odd-even-checks` only; docs endpoints off | conforms | `routes:20`; `main.py:14-20` | — |
| interfaces and contracts | API § 3 Headers | `Content-Type: application/json` on the request | not-checked | Any Content-Type is parsed (`routes:22`). No outcome is defined (spec gap) | — |
| interfaces and contracts | API § 3–4 · openapi parameters/headers | X-Correlation-ID optional, generated when absent, returned on 200/400/500 | deviates | Works when the header is missing or set. An empty value is echoed | CR06 |
| interfaces and contracts | openapi CheckRequest | `entry` string, required, additionalProperties false | conforms | `models:16-19` extra=forbid, strict; extra keys → OEC-4000 (`routes:32`) | — |
| interfaces and contracts | API § 4 · openapi CheckResult | `number` with the pattern, `classification` EVEN/ODD, no extras | conforms | `models:22-27`; `routes:26` | — |
| interfaces and contracts | API § 1, § 3 | Security none; no Authorization read | conforms | Only X-Correlation-ID is read | — |
| data model | API § 3–4 · BR-07 | `entry` and `number` are strings, never fixed-size numbers; nothing stored | conforms | `classifier:35-46` works on digits; no `int()` anywhere | — |
| error handling | API § 3 Entry rules | Rule order, steps 1–6 | conforms | `classifier:17-26`; all task rows tested | — |
| error handling | API § 5 | OEC-4000 for non-JSON or non-string entry, no `field` | deviates | Correct for ordinary malformed bodies. A deeply nested body gives 500 | CR02 |
| error handling | API § 3 · B03 | Missing or null `entry` → OEC-4001 with `field` | conforms | `routes:34-35` | — |
| error handling | API § 5 | Envelope; exact messages; `field` only on 4001–4003 | conforms | `errorcodes.py:20-26`; `exclude_none` drops `field` | — |
| error handling | API § 5 | 500 OEC-5000, no `field`, no stack trace in the response | conforms | `exception_handlers.py:54-55` | — |
| error handling | API § 5 | Other methods and paths use the envelope | deviates | 405/404 return the framework default `{detail}` | CR07 |
| non-functional | API § 8 Log Points | Log points 1–5 at their levels | conforms | `request_logging.py:23,34-43`; `exception_handlers.py:60`; `routes:25` | — |
| non-functional | API § 8 Mandatory Fields | Mandatory fields on every log entry | deviates | `statusCode` is null on pre-response lines. The server's traceback line has no fields. `environment` defaults to `dev` | CR03, CR08, CR09 |
| non-functional | API § 8 Must NOT Be Logged | Entry length only; never the raw entry or number; no bodies | conforms | `exception_handlers.py:60` logs `entryLength` only; tests prove `13579` and `abc` are absent | — |
| non-functional | API § 8 · persona | No hard-coded hosts or secrets | conforms | None found | — |
| extra | Tasks "Not needed for this unit" | No auth, rate limit, idempotency, downstream, audit or storage | conforms | None present | — |

## Test coverage
- Designed cases with a test: all task rows exist (B02 22 of 22, B03 table and bullets, B01 bullets, B04 bullets). Missing: none by row, but B01's and B03's contract checks can't run without the contract file (CR01), and B04's mandatory-field check covers only the success path (CR10).
- Error codes produced by at least one test: 5 of 5 (OEC-4000, 4001, 4002, 4003, 5000), judged by reading.
- Weakened, skipped or deleted tests in this change: none.
- Checks run: None. Coverage was judged by reading the code.

## Spec gaps (for the spec owner, not the author)
| Gap | Where | Owner |
|---|---|---|
| `Content-Type: application/json` is "Required: Yes" but no code or status (for example 415) is defined for a missing or wrong one | api-design.md § 3 Headers, § 5 | architect-unit-design |
| Which code covers extra properties, a non-object JSON body, or a body with other keys and no `entry` (the code uses OEC-4000; "entry missing" implies OEC-4001) | api-design.md § 3, § 5; openapi CheckRequest | architect-unit-design |
| No envelope, code or status for methods and paths outside the contract (405/404) | api-design.md § 5 | architect-unit-design |
| "Remove spaces before and after" (BR-08) doesn't say whether tabs, newlines or non-breaking spaces count. The code trims only U+0020, so `7\n` → OEC-4002 | api-design.md § 3 Entry rules | architect-unit-design |
| `statusCode` is mandatory on every log entry, but no value is defined for lines written before a status exists ("Request in") | api-design.md § 8 | architect-unit-design |
| An empty `X-Correlation-ID` value is neither refused nor defined as absent | api-design.md § 3 Headers | architect-unit-design |

## Disagreements and dismissed
Every place the models disagreed, shown rather than hidden. Column B is empty because Reviewer B failed.

| About | Kind | A (opus) | B | C (sonnet) | Resolution |
|---|---|---|---|---|---|
| B04 | task status | partial | — | done (lists the same deviation) | **partial**, verified: the Build bullet "every log entry has … statusCode" isn't met on lines where the status is known |
| B03 tests | task status | partial | — | present | **partial**, verified: the contract-schema tests read the missing file (CR01) |
| CR05 | severity | minor (security) | — | nit (maintainability) | **minor, maintainability**: a real dependency-hygiene gap, not a security issue |
| OEC-4000 handling | design result | deviates | — | conforms | **deviates**, verified: `RecursionError` escapes `_parse_json` (CR02) |
| 405/404 bodies | finding vs spec gap | finding | — | spec gap | **Both**: CR07, plus a spec gap for the missing definition |
| Empty X-Correlation-ID | finding vs spec gap | spec gap | — | finding | **Both**: CR06, plus a spec gap |
| Content-Type row | design result | not-checked | — | conforms | **not-checked**: the spec defines no outcome, so it's a spec gap |

**Dismissed** (raised by one reviewer, disproved in the code):
| Claim | Raised by | Why dismissed |
|---|---|---|
| The ERROR stack trace can carry the raw number through a pydantic `ValidationError` message | opus | Not reachable at head. `classify` builds `CheckResult` only from a string that matched `WHOLE_NUMBER` and was put in plain form (`classifier:21-26`), so the pattern can't fail. `CheckRequest` is validated only after the `str` check (`routes:36-38`). The claim is about a hypothetical future regression |

## Confidence notes
- **Partial:** 2 of 3 reviewers. B (fable) failed because the API requires usage credits. Agreement is out of 2, not 3.
- **Spec not frozen:** the unit is `designed`, `architect-unit-tasks` signalled `warning`, and `ba-unit-readiness` is pending.
- **Unrelated commits on the branch:** `1f8e79f` and `74ab3bd` (U001 spec squash) and `523bbbc` (sor-mcp tooling) are on the branch before the unit's work. They weren't reviewed. Don't merge them by accident.
- **Repo spec copy is another unit's:** `specs/api/*` is AXW-C001-U001's older spec, and the repo has no U010 spec and no contract. The review used the SoR spec.
- **Base choice:** the repo's default branch (`AXW-C001-U001/api-specs`) shares no history with this branch, so the base is the merge-base with `main` (`bc63525`), narrowed to the unit's commits.
- **Checks not run:** tests, lint and mypy weren't executed. Results are from reading the code.
- **CR08** relies on Starlette's re-raise behaviour (an assumption under Open questions).

## Not reviewed
- Commits `1f8e79f`, `74ab3bd` (U001 `specs/api` squash) and `523bbbc` (`sor-mcp/`, `.mcp.example.json`, `CLAUDE.md`): outside the unit's range.
- UI tasks (`ui/ui-tasks.md`): out of scope for this API branch.
- Runtime behaviour against the installed FastAPI, Starlette and pydantic versions.

---
*Recommendation only. A human reviews and merges. Generated by reviewer-unit-code: three independent
reviewers (one failed), consolidated.*
