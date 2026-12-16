---
report: codebase-analysis
template_version: 1.0.0
codebase: voting_check_ui
location: https://github.com/ArunVijay-VS/voting_check_ui
part: UI
branch: feature-dev
commit: b8a3e817fcf83e32fba92b4411e3e1ac1c79febf
focus: whole codebase
layers: UI
analysed_on: 2026-12-16
model: sonnet
files_in_scope: 22
files_read: 22
coverage: complete
risk_counts: { high: 0, medium: 2, low: 5 }
open_questions: 5
---

# Codebase analysis – voting_check_ui (whole codebase)

## 0. Summary

**What it is:** A single-screen React web app, the Age Eligibility Checker, where a member of the public types their age and is told whether they can vote, by calling an Age Eligibility Check API.
**Stack:** TypeScript, React 19 (^19.3.1), Vite (^8.4.3), Vitest (^5.1.2) in real Chromium via Playwright, oxlint, Prettier.
**Shape:** Single app, 5 modules, 0 endpoints served (1 consumed), 1 screen, 0 entities.
**Health:** Not built or run (read-only analysis). The one screen, the client and the validator all have tests. There is no CI, no Dockerfile and no production API routing. 0 high risks, 2 medium risks (build/deploy).

**Top risks:** RISK-01 (Medium) API base URL is a relative path and only the dev server proxies it; production routing is not in the repo · RISK-02 (Medium) no CI or deploy configuration, and tests need a manually installed Chromium

## 1. Overview

| Item | Value | Source |
|---|---|---|
| Purpose | Age Eligibility Checker screen: the user enters an age and is told whether they are eligible to vote | README.md:3 |
| Repository layout | Single app (Vite project, source under `src/`) | root listing |
| Languages | TypeScript (`typescript ~7.0.2`, target ES2023) | package.json:32, tsconfig.app.json:4 |
| Frameworks | React ^19.3.1, React DOM ^19.3.1; Vite ^8.4.3; Vitest ^5.1.2 | package.json:17-18, 33-34 |
| Runtime | Node.js 22 or later (README only; no `engines`, `.nvmrc` or Dockerfile) | README.md:8 |
| Size | 22 files in scope, 1,236 lines (source, tests, CSS, config, docs) | git ls-files, wc -l |
| Entry points | `index.html` loads `/src/main.tsx`, which renders `App` in StrictMode | index.html:10, src/main.tsx:5-9 |
| Documentation | README present (install, run, test; no build, env vars or API notes). Code comments cite `ui-design.md`, `api-design.md`, `api-tasks.md`, `contracts/openapi.yaml` and `contracts/screens.html`, none of which are in this repo | README.md, src/pages/AgeEligibilityChecker.tsx:1, src/services/ageEligibilityClient.ts:1 |

## 2. Architecture

A small client-side single-page app with no router and no store. `main.tsx` renders `App`, which renders one page component. The page keeps all state locally with React hooks, validates the age through a pure utility, and calls the API through a service function that is passed in as a prop (`checkAge`, defaulting to the real client). The client posts JSON with `fetch`, applies a 10 second timeout, and maps the HTTP result to a typed `CheckResult`.

```mermaid
flowchart LR
  main[main.tsx] --> App[App.tsx]
  App --> Page[pages/AgeEligibilityChecker.tsx]
  Page --> Val[utils/ageValidation.ts]
  Page --> Client[services/ageEligibilityClient.ts]
  Client --> Cfg[config.ts]
  Client -->|POST /age-eligibility-checks| API[(Age Eligibility Check API)]
  Vite[vite dev proxy /age-eligibility] -.-> API
```

| Layer / component | Responsibility | Lives in | Talks to |
|---|---|---|---|
| Bootstrap | Mount React root | src/main.tsx, src/App.tsx | Page |
| Page | Screen, local state, focus management, messages | src/pages/ | Validation, Client |
| Service | HTTP call, timeout, cancellation, result mapping | src/services/ | Config, external API |
| Utility | Client-side age rule | src/utils/ | none |
| Config | API base URL from `VITE_API_BASE_URL` | src/config.ts | none |

**Conventions observed**
- Prettier: no semicolons, single quotes, width 100 – .prettierrc.json:2-4
- Tests sit beside the code as `*.test.ts(x)` – src/
- Tests are named by feature IDs (F01 to F08) – src/pages/AgeEligibilityChecker.test.tsx:22
- Dependencies are injected as parameters or props (`checkAge`, `fetchFn`, `baseUrl`) – src/pages/AgeEligibilityChecker.tsx:28-32, src/services/ageEligibilityClient.ts:16-21
- Errors are returned as typed result values, not thrown – src/services/ageEligibilityClient.ts:10-14
- Config is read through one `config` object from Vite env – src/config.ts:2-4
- No logging anywhere in the source.

## 3. Modules

| ID | Module | Path | Responsibility | Depends on | Tests | Source |
|---|---|---|---|---|---|---|
| MOD-01 | App bootstrap and config | src/App.tsx, src/main.tsx, src/config.ts | Mount the root and expose the API base URL | MOD-02, DEP-01, DEP-02 | none | src/main.tsx:5 |
| MOD-02 | Checker page | src/pages/ | The Age Eligibility Checker screen and its CSS | MOD-03, MOD-04, DEP-01 | yes | src/pages/AgeEligibilityChecker.tsx:32 |
| MOD-03 | API client | src/services/ | POST the age, apply timeout and cancel, map results | MOD-01 (config.ts) | yes | src/services/ageEligibilityClient.ts:26 |
| MOD-04 | Age validation | src/utils/ | Client-side age rule (blank, digits only, 1 to 120) | none | yes | src/utils/ageValidation.ts:10 |
| MOD-05 | Build and tooling config | vite.config.ts, tsconfig*.json, .oxlintrc.json, .prettierrc.json | Build, dev proxy, test runner, lint, format | DEP-07 to DEP-15 | none | vite.config.ts:7 |

## 4. API layer

Applies: no – this repo serves no routes; it only calls an external API (see INT-01).

**Style and contract:** Consumed API is JSON over HTTP, `POST {base}/age-eligibility-checks`. The comments cite `contracts/openapi.yaml` (`checkAgeEligibility`), which is not in this repo, so agreement with the contract cannot be checked here – src/services/ageEligibilityClient.ts:1
**Auth:** None sent by the client; no auth header or cookie handling – src/services/ageEligibilityClient.ts:34-39
**Error format:** The client reads `{ error: { code, message } }` on HTTP 400 and accepts only `AEC-4001` and `AEC-4002` – src/services/ageEligibilityClient.ts:53-58

None found. (No EP rows: no routes, controllers or contract files exist in this repo.)

## 5. UI layer

Applies: yes – React components, a page, CSS and `index.html`.

**Framework and routing:** React 19 with `createRoot`; no router, a single page rendered by `App` – src/main.tsx:5, src/App.tsx:3-5
**State management:** Local `useState` and `useRef` in the page (age text, field error, outcome, could-not-check flag, checking flag, running `AbortController`) – src/pages/AgeEligibilityChecker.tsx:35-42
**API calls:** `checkAgeEligibility` from the service module, injectable through the `checkAge` prop; base URL from `config.apiBaseUrl` (default `/age-eligibility/v1`) – src/pages/AgeEligibilityChecker.tsx:32, src/config.ts:4

| ID | Screen / route | Components | State used | Calls | Source |
|---|---|---|---|---|---|
| SCR-01 | `/` (only screen; no router) | `AgeEligibilityChecker` (form with age field, Check and Clear buttons, status region, alert region; icons ErrorIcon, TickIcon, CrossIcon, WarningIcon) | Local state | External API `POST /age-eligibility-checks` (INT-01) | src/pages/AgeEligibilityChecker.tsx:32 |

Screen states in the code:
- **Loading:** Check shows "Checking…" and is `aria-disabled`; the field and Clear stay usable – src/pages/AgeEligibilityChecker.tsx:127-134.
- **Empty:** the status and alert regions render empty containers – :140-155.
- **Outcome:** a tick or cross icon plus the message from the API – :141-146.
- **Field error:** message under the field and focus to the field – :119-124, :58-59.
- **Could not check:** an alert and focus on Check – :149-154, :81-83.
- **Not handled in code:** offline detection beyond a failed fetch, session expiry (no auth in the app).

## 6. Data model and persistence

**Store(s):** None found. There is no database, local storage, cookie or cache in the code (checked all of src/).
**Migrations / schema management:** None found.

None found. (No entities: only transient component state.)

## 7. Dependencies and integrations

**Internal** (between modules): see the Depends on column in 3 Modules; cycles found: none.

| ID | Package | Version | Kind | Used by | Notes (outdated, deprecated, licence, known advisory) | Source |
|---|---|---|---|---|---|---|
| DEP-01 | react | ^19.3.1 | runtime | MOD-01, MOD-02 | Range, not pinned | package.json:17 |
| DEP-02 | react-dom | ^19.3.1 | runtime | MOD-01 | Range, not pinned | package.json:18 |
| DEP-03 | @testing-library/react | ^16.3.3 | dev | MOD-02 tests | – | package.json:21 |
| DEP-04 | @testing-library/user-event | ^14.6.15 | dev | MOD-02 tests | – | package.json:22 |
| DEP-05 | @types/node | ^26.6.12 | dev | MOD-05 | Used by tsconfig.node.json and `vite.config.ts` | package.json:23 |
| DEP-06 | @types/react, @types/react-dom | ^19.3.3, ^19.3.0 | dev | MOD-01, MOD-02 | – | package.json:24-25 |
| DEP-07 | @vitejs/plugin-react | ^6.3.1 | build | MOD-05 | – | package.json:26 |
| DEP-08 | @vitest/browser-playwright | ^5.1.2 | dev | MOD-05 | Tests need a Chromium install | package.json:27 |
| DEP-09 | axe-core | ^4.14.1 | dev | MOD-02 tests | Accessibility scans | package.json:28 |
| DEP-10 | oxlint | ^1.97.0 | dev | MOD-05 | Two rules configured (hooks, only-export-components) | package.json:29 |
| DEP-11 | playwright | ^1.66.0 | dev | MOD-05 | – | package.json:30 |
| DEP-12 | prettier | ^3.10.3 | dev | MOD-05 | – | package.json:31 |
| DEP-13 | typescript | ~7.0.2 | dev | MOD-05 | Tilde range | package.json:32 |
| DEP-14 | vite | ^8.4.3 | build | MOD-05 | – | package.json:33 |
| DEP-15 | vitest | ^5.1.2 | dev | MOD-05 | – | package.json:34 |

No deprecation or advisory information is visible in the repo (no audit file, no CI result). All dependencies use ranges; `package-lock.json` is present but was not read.

| ID | External system | Direction | Protocol | Config / secrets from | Failure handling | Source |
|---|---|---|---|---|---|---|
| INT-01 | Age Eligibility Check API (`POST {base}/age-eligibility-checks`) | outbound | HTTP/JSON via `fetch` | `VITE_API_BASE_URL` (default `/age-eligibility/v1`); dev proxy target `VITE_API_PROXY_TARGET` (default `http://localhost:8080`); no secrets | 10 s timeout (`CHECK_TIMEOUT_MS`), no retry; any network, timeout, non-200 or unknown-400 result becomes `couldNotCheck`; manual abort becomes `cancelled` | src/services/ageEligibilityClient.ts:5, 31-45, src/config.ts:4, vite.config.ts:15 |

## 8. Current behavior and key flows

| ID | Flow | Trigger | Steps (as implemented) | Outcome / failure handling | Source |
|---|---|---|---|---|---|
| FLOW-01 | Check an age | SCR-01 form submit (Check button or Enter) | 1. Ignore if a check is already running → 2. `validateAge` (blank gives AEC-4001, non-digits or outside 1 to 120 gives AEC-4002) → 3. On refusal show message, focus field, no API call → 4. On valid: clear messages, create `AbortController`, show "Checking…" → 5. `checkAge(age, {signal})` → 6. Discard the answer if the check was replaced or cancelled → 7. Show outcome, field error or could-not-check | 200 shows the API message with tick or cross; 400 with AEC-4001/4002 shows the API message under the field; anything else shows the could-not-check alert and focuses Check | src/pages/AgeEligibilityChecker.tsx:51-85 |
| FLOW-02 | Clear | Clear button | Abort the running check → reset age, field error, outcome and alert → focus the field | Late answer from an aborted check is never shown | src/pages/AgeEligibilityChecker.tsx:44-49, 87-94 |
| FLOW-03 | Edit the age | Typing in the field | Set age → remove the outcome → abort a running check. Field error and could-not-check stay until the next Check or Clear | – | src/pages/AgeEligibilityChecker.tsx:96-100 |
| FLOW-04 | API call with timeout | `checkAgeEligibility` | Create a timeout controller (10 s) → combine with caller signal → POST `{enteredAge}` as typed text → read result | Any thrown error returns `cancelled` if the caller signal is aborted, else `couldNotCheck`; the timer is always cleared | src/services/ageEligibilityClient.ts:26-60 |

```mermaid
sequenceDiagram
  %% FLOW-01 as it runs today
  actor U as User
  participant P as AgeEligibilityChecker
  participant V as validateAge
  participant C as checkAgeEligibility
  participant A as API
  U->>P: Check / Enter
  P->>V: validateAge(age)
  alt invalid
    V-->>P: AEC-4001 or AEC-4002
    P-->>U: field error, focus field
  else valid
    P->>C: age, signal
    C->>A: POST /age-eligibility-checks {enteredAge}
    alt 200
      A-->>C: eligibilityStatus, eligibilityMessage
      C-->>P: outcome
      P-->>U: outcome message
    else 400 AEC-4001/4002
      A-->>C: error
      C-->>P: fieldError
      P-->>U: message under field
    else other status, network failure, 10 s timeout
      C-->>P: couldNotCheck
      P-->>U: alert, focus Check
    end
  end
```

No scheduled jobs, workers or event handlers exist.

## 9. Tests and coverage

| Item | Finding | Source |
|---|---|---|
| Frameworks | Vitest in real Chromium through `@vitest/browser-playwright`; Testing Library (react, user-event); axe-core | package.json:21-22, 27-28, 34, vite.config.ts:18-26 |
| Test types present | Unit and component tests in 3 files: `AgeEligibilityChecker.test.tsx` (screen, layout, accessibility, focus, animation), `ageEligibilityClient.test.ts` (8 cases), `ageValidation.test.ts` (3 `it.each` groups). No e2e or contract test against a real API | src/pages/AgeEligibilityChecker.test.tsx, src/services/ageEligibilityClient.test.ts, src/utils/ageValidation.test.ts |
| Coverage | Not measured (no coverage config or report) | vite.config.ts |
| Untested modules | MOD-01 (App, main, config), MOD-05 | – |
| How to run | `npm test` (after `npx playwright install chromium`) | README.md:9-13, 30 |

## 10. Build and deployment

| Item | Finding | Source |
|---|---|---|
| Build tool and command | `npm run build` runs `tsc -b && vite build`; `npm run dev` runs `vite`; `preview`, `lint` (oxlint), `format`, `format:check`, `typecheck`. The README does not mention `build` | package.json:7-14 |
| Configuration and environments | `.env.example` lists `VITE_API_BASE_URL` and `VITE_API_PROXY_TARGET`, placeholders only; `.env` is git-ignored. No per-environment profiles | .env.example:3-4, .gitignore:27 |
| Containerisation | None found | root listing |
| CI/CD | None found (no `.github/` or pipeline file) | git ls-files |
| Infrastructure as code | None found | git ls-files |
| Observability | None found: no logging, metrics or error reporting in the source | src/ |

## 11. Risks, tech debt and gaps

Sorted by severity (High, Medium, Low), then by ID.

| ID | Severity | Category | Finding | Evidence | Impact | Suggested action |
|---|---|---|---|---|---|---|
| RISK-01 | Medium | build-deploy | The API base URL is a relative path. Only the Vite dev server forwards it to the API; the comment says the API sends no cross-origin headers. Nothing in the repo routes `/age-eligibility` in a built or hosted setup. | vite.config.ts:12-16, src/config.ts:4 | A production build served from another origin than the API would fail every check and show "could not check". | Confirm how the built app and the API are served together and document it. |
| RISK-02 | Medium | build-deploy | No CI pipeline, container or deploy file; tests require a manually installed Chromium. | README.md:9-13, root listing | Lint, type-check and tests run only if someone runs them; the deploy path is undocumented. | Record how the app is built, tested and deployed. |
| RISK-03 | Low | maintainability | 86 PNG test-failure screenshots under `.vitest/` are committed and not git-ignored. | .gitignore, .vitest/attachments/ | Repository noise and diffs on every test run that fails. | Decide whether `.vitest/` belongs in version control. |
| RISK-04 | Low | reliability | A 200 response body is destructured without checking its shape. A missing or unknown `eligibilityStatus` is not mapped (class lookup gives `undefined`; cross icon is shown for any non-ELIGIBLE value). | src/services/ageEligibilityClient.ts:49-52, src/pages/AgeEligibilityChecker.tsx:23-26, 142-143 | A changed API response would show a wrongly styled or empty outcome instead of the could-not-check message. | Validate the 200 body against the contract. |
| RISK-05 | Low | documentation | README omits `build`, the env variables, the API dependency and the proxy. Comments cite design and contract files not in this repo. | README.md, src/pages/AgeEligibilityChecker.tsx:1, 11, src/utils/ageValidation.ts:1 | A new developer cannot tell which API to run or where the contract lives. | Add the missing sections and link the contract. |
| RISK-06 | Low | test gap | No tests for `App`, `main` or `config`; no coverage measure; several tests wait a fixed 50 ms or 20 ms. | src/pages/AgeEligibilityChecker.test.tsx:162, 231, 332 | Wiring changes go unchecked; fixed waits can be flaky. | Measure coverage; replace fixed waits with `waitFor`. |
| RISK-07 | Low | maintainability | The age rule and the field-error messages are duplicated in the UI; they must match the API's by hand. | src/utils/ageValidation.ts:1-20, src/pages/AgeEligibilityChecker.tsx:12-16 | The UI and API can drift apart. | Keep a contract test or a shared source for the rule. |

## 12. Open questions and assumptions

| ID | Question / assumption | Why it matters | Who can answer | Related |
|---|---|---|---|---|
| Q-01 | How is the built app served in production, and does something forward `/age-eligibility` to the API? | Decides whether the relative base URL works outside dev | Tech lead / DevOps | RISK-01, INT-01 |
| Q-02 | Where do `ui-design.md`, `api-design.md`, `api-tasks.md`, `contracts/openapi.yaml` and `contracts/screens.html` live? | Needed to check the client and messages against the contract | Architect | INT-01, RISK-05 |
| Q-03 | Is `.vitest/attachments` meant to be committed? | Decides whether 86 PNGs are noise | Developer | RISK-03 |
| Q-04 | Is there a deploy pipeline outside this repo? | The repo has none | DevOps | RISK-02 |
| Q-05 | Does the API itself enforce the same age rule and return the same messages? | The UI repeats the rule and the messages | API owner | RISK-07 |
| A-01 | Package versions in package.json (for example `typescript ~7.0.2`, `vite ^8.4.3`) are assumed to be valid, installable releases; the analysis could not check a registry. | If wrong, install and build fail | Developer | DEP-01 to DEP-15 |

## Analysis coverage

| Item | Value |
|---|---|
| Files in scope | 22 |
| Files read in full | 22 |
| Excluded (and why) | `package-lock.json` (lock file); `*.png` under `.vitest/attachments/` (86 images, binary); no `node_modules/`, `dist/`, `build/`, `vendor/` files were tracked |
| Not read | None in scope. The excluded `package-lock.json` and PNGs were not read. |
| Commands run | `mktemp -d`; `git clone --depth 1 --single-branch --branch feature-dev https://github.com/ArunVijay-VS/voting_check_ui.git`; `git rev-parse HEAD`; `git branch --show-current`; `git ls-files`; `wc -l`; `ls -a`; `git log --oneline`; `cat` of in-scope files |
