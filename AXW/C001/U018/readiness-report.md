# Readiness – AXW-C001-U018 dob-age-eligibility-checker

**Ready with gaps**: 0 blocker · 0 major · 2 minor
The two-screen redesign now covers every FR, AC row, BR and error code; two wording/record gaps remain, neither blocks tasks.

| | |
|---|---|
| **Type** | API + UI |
| **API target repo** | ArunVijay-VS/voting_check_api @ AXW-C001-U018-api |
| **UI target repo** | ArunVijay-VS/voting_check_ui @ AXW-C001-U018-ui |
| **Date** | 2026-12-17 |
| **Checked by** | @ArunVijay-VS |
| **Status** | designed → ready · signal `warning` |
| **Model** | spec review: inherit (main session; the reviewer agent could not reach the SoR) |
| **Documents** | [intent.md](https://github.com/shinypriscilla-j/employee_management_system/blob/9e067729b55a4fe44fc2f26ccfb521d2ea821d5d/AXW/C001/U018/intent.md) · [requirements.md](https://github.com/shinypriscilla-j/employee_management_system/blob/049438d348cab48fa905957fefc31f2dec92335e/AXW/C001/U018/requirements.md) · [api-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/8d4980dc06c35d8f99091d4df963d39e685c3353/AXW/C001/U018/api/api-design.md) · [openapi.yaml](https://github.com/shinypriscilla-j/employee_management_system/blob/38f1e1ca42381f5e62c286b7538bf59ad0ce7fce/AXW/C001/U018/contracts/openapi.yaml) · [ui-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/6334dc3e10c44fb5195abf9a776d6658d3e72321/AXW/C001/U018/ui/ui-design.md) · [screens.html](https://github.com/shinypriscilla-j/employee_management_system/blob/18bc8f9c681ce5aab3a924188e08b49e60113967/AXW/C001/U018/contracts/screens.html) |
| **Notes** | Config value `ba-unit-readiness.spec-review: opus` not used: the reviewer agent has no SoR access, so the trace was run in the main session |

## Findings

| ID | Severity | Problem | Where | Fix by |
|---|---|---|---|---|
| F-01 | minor | The API design still names its consumer as the "date-of-birth section of the checker page", the one-page layout replaced by ui-design v1.1.0 D-006. | api-design.md Overview, §7 Consumers | architect-unit-design |
| F-02 | minor | Both codebase reports record branch `main`, not `feature-dev`; the commits (b8a3e81 UI, 0829ed1 API) equal the current `feature-dev` tips, so the content is current. | docs/codebase-analysis/voting_check_ui.md, voting_check_api.md headers | architect-unit-design |

## Completeness

All required documents are present and filled in.

## Traceability

**Scope → FR** — from each FR's From cell

| IN | Scope item | FR | Result |
|---|---|---|---|
| IN-01 | Enter or pick date of birth | FR-01 | ✓ |
| IN-02 | Backend works out age and requirement | FR-02 | ✓ |
| IN-03 | Show age, result, message | FR-02 | ✓ |
| IN-04 | Refuse empty | FR-03 | ✓ |
| IN-05 | Refuse not real / unreadable | FR-03 | ✓ |
| IN-06 | Refuse future | FR-03 | ✓ |
| IN-07 | Refuse age above 120 | FR-03 | ✓ |
| IN-08 | Show backend refusal | FR-04 | ✓ |
| IN-09 | Clear and start again | FR-05 | ✓ |
| IN-10 | Age-entry check stays, own screen | FR-06, FR-07 | ✓ |

**Functional requirements**

| FR | API | UI | Result |
|---|---|---|---|
| FR-01 | `dateOfBirth` (§3) | Screen 2 date field, Check Eligibility (§4) | ✓ |
| FR-02 | POST /date-of-birth-eligibility-checks (§2) · DateOfBirthEligibilityCheckResponse (§4) | Screen 2 result (§4), Success (§5) | ✓ |
| FR-03 | `dateOfBirth` constraints (§3) · AEC-4003/4004/4005 (§5) | Fields and Validation (§4), Error – field (§5) | ✓ |
| FR-04 | Error Code Reference (§5) | API refuses / could not check (§4), API Dependencies (§8) | ✓ |
| FR-05 | – | Clear, Change the date (§4) | ✓ |
| FR-06 | POST /age-eligibility-checks reused (§2) | Screen 1 unchanged (§4) | ✓ |
| FR-07 | – | Screen 1 and Screen 2 links (§4), D-006 (§9) | ✓ |

**Acceptance criteria** — one row per AC, or per decision-table case

| AC | Case | API | UI | Mock-up | Result |
|---|---|---|---|---|---|
| AC-01 | Aged 25 | Age rule (§3) · MET (§4) | Success (§5) | Result – met | ✓ |
| AC-01 | 18th birthday today | Age rule (§3) · MET (§4) | Success (§5) | Result – met | ✓ |
| AC-01 | 18th birthday tomorrow | Age rule (§3) · NOT_MET (§4) | Success (§5) | Result – not met | ✓ |
| AC-01 | Born today | Age 0–120 (§3) · NOT_MET (§4) | Edge Cases (§5) | Result – not met | ✓ |
| AC-01 | Highest valid age | Age 0–120 (§3) | Edge Cases (§5) | Result – met | ✓ |
| AC-01 | Born on 29 Feb of a leap year | Real date rule (§3) | Success (§5) | Result – met | ✓ |
| AC-02 | Day before 1 March | Age rule (§3) | Edge Cases (§5) | Result – not met | ✓ |
| AC-02 | 1 March | Age rule (§3) | Edge Cases (§5) | Result – met | ✓ |
| AC-03 | – | `localDate` (§3) | API Call `localDate` (§4) | Result – met | ✓ |
| AC-04 | Empty | – | Fields and Validation (§4) | Error – empty | ✓ |
| AC-04 | Incomplete date | – | Fields and Validation (§4) | Error – not valid | ✓ |
| AC-04 | Day that does not exist | – | Fields and Validation (§4) | Error – not valid | ✓ |
| AC-04 | 29 Feb in a non-leap year | – | Fields and Validation (§4) | Error – not valid | ✓ |
| AC-04 | Age above 120 | – | Fields and Validation (§4) | Error – not valid | ✓ |
| AC-04 | Tomorrow | – | Fields and Validation (§4) | Error – future | ✓ |
| AC-05 | Empty | AEC-4003 · dateOfBirth (§3) | – | – | ✓ |
| AC-05 | Not a date | AEC-4004 · dateOfBirth (§3) | – | – | ✓ |
| AC-05 | Day that does not exist | AEC-4004 · dateOfBirth (§3) | – | – | ✓ |
| AC-05 | 29 Feb in a non-leap year | AEC-4004 · dateOfBirth (§3) | – | – | ✓ |
| AC-05 | Age above 120 | AEC-4004 · dateOfBirth (§3) | – | – | ✓ |
| AC-05 | Tomorrow | AEC-4005 · dateOfBirth (§3) | – | – | ✓ |
| AC-05 | Valid date, for contrast | 200 MET (§4) | – | – | ✓ |
| AC-06 | – | AEC-4004 (§5) | API refuses the date (§4), Error – field (§5) | Error – not valid | ✓ |
| AC-07 | – | AEC-5000 (§5) | Error – could not check (§5) | Error – could not check | ✓ |
| AC-08 | After a result | – | Clear (§4) | Initial | ✓ |
| AC-08 | After a refusal | – | Clear (§4) | Initial | ✓ |
| AC-08 | After the check could not be done | – | Clear (§4) | Initial | ✓ |
| AC-09 | – | – | Change the date (§4) | Initial | ✓ |
| AC-10 | Eligible age | EP-01 unchanged (§2) | Screen 1 unchanged (§4) | Screen 1 | ✓ |
| AC-10 | Below eligible age | EP-01 unchanged (§2) | Screen 1 unchanged (§4) | Screen 1 | ✓ |
| AC-10 | Blank | EP-01 unchanged (§2) | Screen 1 unchanged (§4) | Screen 1 | ✓ |
| AC-10 | Below lowest valid age | EP-01 unchanged (§2) | Screen 1 unchanged (§4) | Screen 1 | ✓ |
| AC-10 | Above highest valid age | EP-01 unchanged (§2) | Screen 1 unchanged (§4) | Screen 1 | ✓ |
| AC-11 | From age entry | – | Screen 1 link (§4) | Screen 1 → Initial | ✓ |
| AC-11 | From date of birth | – | Screen 2 link (§4) | Screen 2 → Screen 1 | ✓ |

**Business rules**

| BR | Rule | Enforced by | Result |
|---|---|---|---|
| BR-01 | Completed years | API: Age rule (§3) | ✓ |
| BR-02 | 18 or above meets | API: `ageRequirementStatus` (§4) | ✓ |
| BR-03 | Person's local date | API: `localDate` (§3) · UI: API Call (§4) | ✓ |
| BR-04 | 29 Feb only in leap year | API: `dateOfBirth` (§3) · UI: Fields and Validation (§4) | ✓ |
| BR-05 | 29 Feb birthday on 1 March | API: Age rule (§3) | ✓ |
| BR-06 | Future not valid | API: AEC-4005 (§3) · UI: Fields and Validation (§4) | ✓ |
| BR-07 | Age 0–120 | API: `dateOfBirth` (§3) · UI: Fields and Validation (§4) | ✓ |
| BR-08 | Age 0 valid, not met | API: Age 0–120 (§3) | ✓ |
| BR-09 | Result messages | API: `ageRequirementMessage` (§4) | ✓ |
| BR-10 | One message per problem | API: Error Code Reference (§5) · UI: Fields and Validation (§4) | ✓ |
| BR-11 | Never "eligible to vote" | API: `ageRequirementMessage` (§4) · UI: Result message (§4) | ✓ |

**Error codes**

| Code | HTTP | Required by | In openapi.yaml | Log point (API §8) | UI state (UI §8) | Result |
|---|---|---|---|---|---|---|
| AEC-4003 | 400 | AC-05 Empty, BR-10 | ✓ | Request Validation | Error – field | ✓ |
| AEC-4004 | 400 | AC-05, AC-06, BR-04, BR-07 | ✓ | Request Validation | Error – field | ✓ |
| AEC-4005 | 400 | AC-05 Tomorrow, BR-06 | ✓ | Request Validation | Error – field | ✓ |
| AEC-4006 | 400 | AC-03 (DD-02) | ✓ | Request Validation | Error – could not check | ✓ |
| AEC-5000 | 500 | AC-07 | ✓ | Exception Handling | Error – could not check | ✓ |

## Next step

Ready with gaps: run architect-unit-tasks. F-01 and F-02 can be fixed by architect-unit-design at any time; no task depends on them.
