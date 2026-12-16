---
report: codebase-analysis
template_version: 1.0.0
codebase: voting_check_api
location: https://github.com/ArunVijay-VS/voting_check_api
part: API + UI
branch: feature-dev
commit: 0829ed18a2131be4cb80a604f37134f8554e1832
focus: whole codebase
layers: API
analysed_on: 2026-12-16
model: sonnet
files_in_scope: 32
files_read: 32
coverage: complete
risk_counts: { high: 1, medium: 4, low: 4 }
open_questions: 6
---

# Codebase analysis – voting_check_api (whole codebase)

## 0. Summary

**What it is:** A single-endpoint Python HTTP API that tells a member of the public whether an entered age (as text) is eligible to vote (18 or over, valid range 1–120).
**Stack:** Python 3.13, FastAPI >=0.168.0, pydantic-settings >=2.16.4, uvicorn >=0.56.0; uv for build and dependencies; pytest and ruff for dev.
**Shape:** Single app, layered; 8 source modules in 1 package, 1 endpoint, 0 screens, 0 persistent entities.
**Health:** Unit tests exist for every source module (8 test files, coverage not measured); no CI, no container; the repo has no UI code although the unit part is "API + UI"; 1 high risk (UI missing), 4 medium.

**Top risks:** RISK-01 (High) no UI code in a repo declared "API + UI" · RISK-02 (Medium) success response omits `checkedAge`, which the response schema requires · RISK-03 (Medium) framework-default errors for unknown paths, wrong methods and wrong content types bypass the error envelope · RISK-04 (Medium) no CORS configuration for a browser UI · RISK-05 (Medium) no CI or deployment definition

## 1. Overview

| Item | Value | Source |
|---|---|---|
| Purpose | Age Eligibility Check API: tells a member of the public whether the entered age is eligible to vote | README.md:3 |
| Repository layout | Single app, `src/` layout, one package `voting_check_api` | pyproject.toml:16-17 |
| Languages | Python 3.13 (`>=3.13`, `.python-version` 3.13) | pyproject.toml:9, .python-version:1 |
| Frameworks | FastAPI >=0.168.0 (lock 0.168.0), pydantic-settings >=2.16.4, uvicorn >=0.56.0 | pyproject.toml:11-13, uv.lock:64-65 |
| Runtime | CPython 3.13 under uvicorn | .python-version:1, src/voting_check_api/main.py:24 |
| Size | 32 files in scope (9 empty `__init__.py`), about 889 lines incl. config and docs | git ls-files, wc -l |
| Entry points | Console script `voting-check-api` -> `voting_check_api.main:run`; app factory `create_app` | pyproject.toml:17, src/voting_check_api/main.py:12,21 |
| Documentation | README present (install, run, test; no endpoint docs). Comments cite `contracts/openapi.yaml`, "API §", "api-tasks.md", "readiness F-01", DD-03; none of these files are in the repo | README.md, src/voting_check_api/schemas/age_eligibility.py:1, src/voting_check_api/api/routes/age_eligibility_checks.py:23 |

## 2. Architecture

Small layered FastAPI service: route -> validation service -> error catalog, with a schema module for wire types, a settings module and a structured-logging module. An HTTP middleware (`log_request`) binds a correlation ID and logs request in/out. The route reads the raw body itself, validates through `validate_entered_age`, decides eligibility and returns a JSON dict. Errors are raised as `ApiError` subclasses and rendered by exception handlers into one error envelope.

```mermaid
flowchart LR
  Client --> MW[log_request middleware]
  MW --> Route[POST /age-eligibility-checks]
  Route --> Svc[validate_entered_age]
  Svc --> Err[errors.py catalog]
  Route --> Sch[schemas]
  Route -->|ApiError| EH[error_handler]
  EH --> Sch
  MW --> Log[logging_setup JSON logger]
  Cfg[config Settings] --> Main[main.create_app]
  Main --> MW
```

| Layer / component | Responsibility | Lives in | Talks to |
|---|---|---|---|
| App wiring | Build app, middleware, router, handlers; run uvicorn | src/voting_check_api/main.py | all modules |
| Route | Read body, validate, decide, respond | src/voting_check_api/api/routes/age_eligibility_checks.py | services, errors, schemas, logging |
| Error handler | Map exceptions to error envelope | src/voting_check_api/api/error_handler.py | errors, schemas, logging |
| Service | Age text validation | src/voting_check_api/services/age_validation.py | errors |
| Errors | Error catalog (code, status, message, field) | src/voting_check_api/errors.py | schemas |
| Schemas | Pydantic contract types | src/voting_check_api/schemas/age_eligibility.py | none |
| Config | Env-driven settings | src/voting_check_api/config.py | none |
| Logging | JSON formatter, correlation ID, request logging | src/voting_check_api/logging_setup.py | config |

**Conventions observed**
- Wire names camelCase via alias generator, Python names snake_case – src/voting_check_api/schemas/age_eligibility.py:11-14
- Errors defined once as class attributes, raised without args – src/voting_check_api/errors.py:8-17
- Config from env vars with prefix `VOTING_CHECK_API_` and optional `.env` – src/voting_check_api/config.py:9
- Logging: one JSON line per entry on stdout; age and bodies never logged – src/voting_check_api/logging_setup.py:1-5
- Tests grouped in classes named after task IDs (B01–B05) mirroring `src` layout – tests/unit/
- Modules carry docstrings citing design sections – src/voting_check_api/api/error_handler.py:1

## 3. Modules

| ID | Module | Path | Responsibility | Depends on | Tests | Source |
|---|---|---|---|---|---|---|
| MOD-01 | error handler | src/voting_check_api/api/error_handler.py | Render ApiError and unexpected failures as error envelope | MOD-04, MOD-05, MOD-07, DEP-01 | yes | src/voting_check_api/api/error_handler.py:46 |
| MOD-02 | eligibility route | src/voting_check_api/api/routes/age_eligibility_checks.py | POST endpoint, eligibility rule (>=18) | MOD-04, MOD-05, MOD-06, MOD-07, DEP-01 | yes | src/voting_check_api/api/routes/age_eligibility_checks.py:52 |
| MOD-03 | config | src/voting_check_api/config.py | Settings from environment | DEP-03 | partial | src/voting_check_api/config.py:6 |
| MOD-04 | errors | src/voting_check_api/errors.py | Error catalog | MOD-05 | yes | src/voting_check_api/errors.py:8 |
| MOD-05 | schemas | src/voting_check_api/schemas/age_eligibility.py | Contract types and enums | DEP-02 | yes | src/voting_check_api/schemas/age_eligibility.py:11 |
| MOD-06 | age validation | src/voting_check_api/services/age_validation.py | Blank / not-valid / valid age rules | MOD-04 | yes | src/voting_check_api/services/age_validation.py:16 |
| MOD-07 | logging | src/voting_check_api/logging_setup.py | JSON logs, correlation ID, request middleware | MOD-03, DEP-01 | yes | src/voting_check_api/logging_setup.py:81,90 |
| MOD-08 | app entry | src/voting_check_api/main.py | Wiring and server start | MOD-01, MOD-02, MOD-03, MOD-07, DEP-04 | partial | src/voting_check_api/main.py:12,21 |

Import cycles: none (src/voting_check_api/errors.py imports schemas only; schemas import nothing internal).

## 4. API layer

Applies: yes – one FastAPI route.

**Style and contract:** REST/JSON, one POST. Code cites `contracts/openapi.yaml` but no OpenAPI file is in the repo; FastAPI would generate one at runtime, but the route takes a raw `Request` and returns `JSONResponse`, so no request or response model appears in it – src/voting_check_api/schemas/age_eligibility.py:1, src/voting_check_api/api/routes/age_eligibility_checks.py:52-53.
**Auth:** None. No auth dependency, middleware or key check anywhere; the endpoint is open – src/voting_check_api/main.py:12-18.
**Error format:** `{"error": {"code", "message", "field"?, "correlationId", "timestamp"}}` plus header `X-Correlation-ID`; codes AEC-4001 (400), AEC-4002 (400), AEC-5000 (500) – src/voting_check_api/api/error_handler.py:17-32, src/voting_check_api/errors.py:20-37.

| ID | Method | Path | Handler | Auth | Request / response | Source |
|---|---|---|---|---|---|---|
| EP-01 | POST | `{base_path}/age-eligibility-checks` (default `/age-eligibility/v1/age-eligibility-checks`) | check_age_eligibility (operation_id checkAgeEligibility) | open | `{"enteredAge": "<text>"}` -> 200 `{"eligibilityStatus": "ELIGIBLE" or "NOT_ELIGIBLE", "eligibilityMessage": "..."}`; 400 AEC-4001/4002; 500 AEC-5000 | src/voting_check_api/api/routes/age_eligibility_checks.py:52 |

## 5. UI layer

Applies: no – no UI framework, templates, static files or routes in the repo (checked all of `git ls-files`; the only HTML-free Python package is the API).

**Framework and routing:** None found.
**State management:** None found.
**API calls:** None found.

| ID | Screen / route | Components | State used | Calls | Source |
|---|---|---|---|---|---|
| – | None found. | – | – | – | git ls-files |

## 6. Data model and persistence

**Store(s):** None. No database, file or cache access; the service is stateless – src/voting_check_api/services/age_validation.py, src/voting_check_api/api/routes/age_eligibility_checks.py.
**Migrations / schema management:** None found.

| ID | Entity / table | Key fields | Relations | Owned by | Source |
|---|---|---|---|---|---|
| – | None found. (Pydantic wire types only: AgeEligibilityCheckRequest, AgeEligibilityCheckResponse, ErrorDetail, ErrorResponse) | – | – | MOD-05 | src/voting_check_api/schemas/age_eligibility.py:31-50 |

## 7. Dependencies and integrations

**Internal** (between modules): see the Depends on column in 3 Modules; cycles found: none.

| ID | Package | Version | Kind | Used by | Notes (outdated, deprecated, licence, known advisory) | Source |
|---|---|---|---|---|---|---|
| DEP-01 | fastapi | >=0.168.0 (lock 0.168.0) | runtime | MOD-01, MOD-02, MOD-07, MOD-08 | Open-ended range; no upper bound | pyproject.toml:11 |
| DEP-02 | pydantic (transitive) | lock 2.14.4 | runtime | MOD-05 | Not declared directly; used via fastapi | uv.lock:167 |
| DEP-03 | pydantic-settings | >=2.16.4 | runtime | MOD-03 | Open-ended range | pyproject.toml:12 |
| DEP-04 | uvicorn | >=0.56.0 | runtime | MOD-08 | Open-ended range | pyproject.toml:13 |
| DEP-05 | httpx | >=0.29.0 | dev | tests (TestClient) | – | pyproject.toml:25 |
| DEP-06 | pytest | >=9.2.0 | dev | tests | – | pyproject.toml:26 |
| DEP-07 | ruff | >=0.17.7 | dev | lint/format | – | pyproject.toml:27 |
| DEP-08 | uv_build | >=0.11.32,<0.12.0 | build | build | Only bounded range | pyproject.toml:20 |

No advisory or audit file exists in the repo.

| ID | External system | Direction | Protocol | Config / secrets from | Failure handling | Source |
|---|---|---|---|---|---|---|
| – | None found. No outbound calls, queues or SDKs. | – | – | – | – | git ls-files |

## 8. Current behavior and key flows

| ID | Flow | Trigger | Steps (as implemented) | Outcome / failure handling | Source |
|---|---|---|---|---|---|
| FLOW-01 | Check age eligibility | EP-01 | middleware binds correlation ID and logs "Request in" -> route reads raw body, parses JSON, takes `enteredAge` -> if not string/None: AEC-4002; None, blank (spaces only) -> AEC-4001; non-ASCII-digit text -> AEC-4002; >3 significant digits -> AEC-4002; outside 1–120 -> AEC-4002 -> age >=18 ELIGIBLE else NOT_ELIGIBLE -> log "Eligibility decided" -> JSON response without `checkedAge` -> middleware logs "Response out" | Invalid JSON, non-object body, missing/null age are all treated as blank (AEC-4001); ApiError logged WARN and re-raised to envelope; any other exception logged ERROR with stack trace and becomes AEC-5000 | src/voting_check_api/api/routes/age_eligibility_checks.py:35-80, src/voting_check_api/services/age_validation.py:16-31 |
| FLOW-02 | Correlation ID handling | every request | use `X-Correlation-ID` request header if non-empty, else new UUID4 -> store on `request.state` -> echo in response header and error body | Error handler creates one if absent | src/voting_check_api/logging_setup.py:38-42, src/voting_check_api/api/error_handler.py:17-32 |

```mermaid
sequenceDiagram
  participant C as Client
  participant M as log_request
  participant R as check_age_eligibility
  participant V as validate_entered_age
  participant E as error_handler
  C->>M: POST /age-eligibility-checks
  M->>R: request (correlationId bound)
  R->>V: enteredAge
  alt invalid
    V-->>R: BlankAgeError / NotValidAgeError
    R-->>E: raise ApiError
    E-->>C: 400 error envelope
  else valid
    V-->>R: age
    R-->>C: 200 status + message
  end
  M-->>M: log Response out
```

Scheduled jobs, workers, event handlers: none found.

## 9. Tests and coverage

| Item | Finding | Source |
|---|---|---|
| Frameworks | pytest, FastAPI TestClient (httpx), monkeypatch | pyproject.toml:24-28, tests/conftest.py:2 |
| Test types present | Unit and in-process HTTP tests only; 8 test files; no integration or e2e | tests/unit/ |
| Coverage | not measured (no report, no CI threshold) | pyproject.toml:30-32 |
| Untested modules | None fully untested; `main.run` and settings from env/`.env` (only defaults tested) are not exercised: MOD-03, MOD-08 partial | tests/unit/test_config.py:6, src/voting_check_api/main.py:21 |
| How to run | `uv run pytest`; `uv run ruff check .`; `uv run ruff format --check .` | README.md:23-29 |

## 10. Build and deployment

| Item | Finding | Source |
|---|---|---|
| Build tool and command | uv; `uv sync`, `uv run voting-check-api`; build backend `uv_build` | README.md:10-21, pyproject.toml:19-21 |
| Configuration and environments | Env vars prefixed `VOTING_CHECK_API_` (host, port, base path, service name, environment) from env or `.env`; `.env` git-ignored; no secrets defined | .env.example:3-7, src/voting_check_api/config.py:9, .gitignore:10 |
| Containerisation | None found | git ls-files |
| CI/CD | None found | git ls-files |
| Infrastructure as code | None found | git ls-files |
| Observability | JSON structured logs to stdout with correlation ID, level, duration; uvicorn access log disabled; no metrics or tracing | src/voting_check_api/logging_setup.py:49-108, src/voting_check_api/main.py:23-24 |

## 11. Risks, tech debt and gaps

| ID | Severity | Category | Finding | Evidence | Impact | Suggested action |
|---|---|---|---|---|---|---|
| RISK-01 | High | documentation | The unit part for this repo is "API + UI" but the repo holds only the API; no UI code, templates or static files | git ls-files; src/voting_check_api/main.py:12-18 | UI part cannot be built from or analysed in this repo | Confirm which repo holds the UI and analyse it separately (Q-01) |
| RISK-02 | Medium | documentation | Success body omits `checkedAge`, while the response schema declares it required and the test of the schema expects it; held back by a comment referencing "readiness F-01" | src/voting_check_api/api/routes/age_eligibility_checks.py:23-24,80; src/voting_check_api/schemas/age_eligibility.py:36 | Schema, contract and actual response disagree; consumers may expect the field | Settle F-01 and align schema, contract and handler |
| RISK-03 | Medium | reliability | Only `ApiError` and uncaught exceptions use the envelope; unknown paths, wrong methods and framework errors use FastAPI defaults (`detail` shape). Handler also reads the raw body so wrong content type still parses | src/voting_check_api/main.py:17; src/voting_check_api/api/error_handler.py:46-48 | Clients see two error formats | Decide whether HTTP-level errors must also use the envelope |
| RISK-04 | Medium | security | No CORS middleware and no auth; a browser UI on another origin cannot call the API, and any caller can | src/voting_check_api/main.py:12-18 | Browser integration blocked or needs ad hoc change; endpoint open | Confirm UI origin and access policy (Q-02, Q-03) |
| RISK-05 | Medium | build-deploy | No CI, Dockerfile, deploy config; default host is `localhost` | git ls-files; src/voting_check_api/config.py:11 | No automated checks or defined deployment; default bind is not reachable from outside a container/host | Record how and where the service is deployed (Q-04) |
| RISK-06 | Low | security | Client-supplied `X-Correlation-ID` is echoed in response header, error body and logs with no length or format check (logs are JSON-encoded) | src/voting_check_api/logging_setup.py:40 | Arbitrary strings in logs and headers | Validate or bound the header value |
| RISK-07 | Low | maintainability | Request model `AgeEligibilityCheckRequest` is not used by the route (hand-parses JSON) and is used only in tests; eligibility threshold lives in the route module | src/voting_check_api/api/routes/age_eligibility_checks.py:18,35-43; src/voting_check_api/schemas/age_eligibility.py:31 | Duplicate/dead contract type; generated API docs show no request body | Use or remove the unused model |
| RISK-08 | Low | dependency | All dependencies use open `>=` ranges; reproducibility depends on `uv.lock` | pyproject.toml:11-13,25-27 | Upgrade may change behaviour | Keep lock in use; consider upper bounds |
| RISK-09 | Low | test gap | `main.run`, `.env` loading and non-default settings have no tests; no coverage measured | src/voting_check_api/main.py:21-24; tests/unit/test_config.py:6 | Startup misconfiguration undetected | Add startup/settings tests |

## 12. Open questions and assumptions

| ID | Question / assumption | Why it matters | Who can answer | Related |
|---|---|---|---|---|
| Q-01 | Which repo holds the UI part of the unit? | Decides whether this repo is API-only | Product owner / architect | RISK-01, section 5 |
| Q-02 | Is the endpoint meant to be public with no auth? | Auth and rate-limit needs | Architect | Section 4, RISK-04 |
| Q-03 | From which origin will the UI call the API (CORS)? | CORS and base URL settings | UI owner | RISK-04 |
| Q-04 | Where and how is the service deployed? | Host/port config, container, CI | Delivery lead | RISK-05, section 10 |
| Q-05 | Where are `contracts/openapi.yaml`, `api-tasks.md` and the design (API §, DD-03, BR-02, BR-04, F-01) the code cites? | Needed to check the code against its contract | Architect | RISK-02, section 4 |
| Q-06 | Is treating invalid JSON / missing body as blank (AEC-4001) intended? | Defines error codes for malformed requests | BA / architect | FLOW-01 |
| A-01 | The cited design documents live outside this repo; their content was not read | Contract-conformance statements are unverified | Architect | Q-05 |

## Analysis coverage

| Item | Value |
|---|---|
| Files in scope | 32 |
| Files read in full | 32 (9 are empty `__init__.py` files, 0 lines) |
| Excluded (and why) | `uv.lock` (lock file; versions consulted only for the transitive DEP rows) |
| Not read | None |
| Commands run | mktemp -d; git clone --depth 1 --single-branch --branch feature-dev https://github.com/ArunVijay-VS/voting_check_api.git; git rev-parse HEAD; git branch --show-current; git ls-files; wc -l; cat; grep on uv.lock |
