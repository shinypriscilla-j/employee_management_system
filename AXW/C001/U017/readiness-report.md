# Readiness – AXW-C001-U017 age-eligibility-checker

**Ready with gaps**: 0 blocker · 1 major · 1 minor
Every IN, FR, AC case, BR and error code is covered; `checkedAge` is returned but not yet required or shown.

| | |
|---|---|
| **Type** | API + UI |
| **Target repo** | arunvijay-vs/voting_check_api @ main |
| **Date** | 2026-12-14 |
| **Checked by** | @shinypriscilla-j |
| **Status** | designed → ready · signal `warning` |
| **Model** | spec review: opus |
| **Documents** | [intent.md](https://github.com/shinypriscilla-j/employee_management_system/blob/a5edd4672f8fb2fb5465f298a0539bda9a684d6d/AXW/C001/U017/intent.md) · [requirements.md](https://github.com/shinypriscilla-j/employee_management_system/blob/40582a299b6c3ca59107ed140cb1faa10823fcc3/AXW/C001/U017/requirements.md) · [api-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/35ba10bc3b2ba29220a9f79d4c5fc196d10e677d/AXW/C001/U017/api/api-design.md) · [openapi.yaml](https://github.com/shinypriscilla-j/employee_management_system/blob/ee7999b0f2043c74204468e43595d04c3d955757/AXW/C001/U017/contracts/openapi.yaml) · [ui-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/4d46711d5db61b69fbd5b2c915a5ae8f2be638c3/AXW/C001/U017/ui/ui-design.md) · [screens.html](https://github.com/shinypriscilla-j/employee_management_system/blob/f04796f48aacc655e630429b37a25749bc32d6e5/AXW/C001/U017/contracts/screens.html) |

## Findings

| ID | Severity | Problem | Where | Fix by |
|---|---|---|---|---|
| F-01 | major | The response field `checkedAge` is required by no FR or AC, is never read by the screen, and returns personal data. | api-design.md §4 · openapi.yaml `AgeEligibilityCheckResponse` | architect-unit-design |
| F-02 | minor | The Endpoint Summary cites FR-02, FR-03 and FR-04 but not FR-05, which `AEC-5000` serves. | api-design.md §2 | architect-unit-design |

## Completeness

All required documents are present and filled in.

## Traceability

**Scope → FR** — from each FR's From cell

| IN | Scope item | FR | Result |
|---|---|---|---|
| IN-01 | Enter age and ask for a check | FR-01 | ✓ |
| IN-02 | Backend decides the outcome | FR-02, FR-05 | ✓ |
| IN-03 | Screen shows the outcome | FR-02, FR-05 | ✓ |
| IN-04 | Blank age refused | FR-03 | ✓ |
| IN-05 | Not-valid age refused | FR-04 | ✓ |
| IN-06 | Clear and start again | FR-06 | ✓ |

**Functional requirements**

| FR | API | UI | Result |
|---|---|---|---|
| FR-01 | – | Screen 1 (§4) | ✓ |
| FR-02 | POST /age-eligibility-checks (§2) · AgeEligibilityCheckResponse (§4) | Success (§5) | ✓ |
| FR-03 | POST /age-eligibility-checks (§2) · AEC-4001 (§5) | Error – field (§5) | ✓ |
| FR-04 | POST /age-eligibility-checks (§2) · AEC-4002 (§5) | Error – field (§5) | ✓ |
| FR-05 | AEC-5000 (§5) | Error – could not check (§5) | ◐ F-02 |
| FR-06 | – | Clear, Change the age (§4) · Initial (§5) | ✓ |

**Acceptance criteria** — one row per AC, or per decision-table case

| AC | Case | API | UI | Mock-up | Result |
|---|---|---|---|---|---|
| AC-01 | Lowest eligible age | enteredAge (§3) · ELIGIBLE (§4) | Success (§5) | Success – eligible | ✓ |
| AC-01 | Just below eligible age | enteredAge (§3) · NOT_ELIGIBLE (§4) | Success (§5) | Success – not eligible | ✓ |
| AC-01 | Lowest valid age | enteredAge (§3) · NOT_ELIGIBLE (§4) | Success (§5) | Success – not eligible | ✓ |
| AC-01 | Highest valid age | enteredAge (§3) · ELIGIBLE (§4) | Success (§5) | Success – eligible | ✓ |
| AC-01 | Spaces around the age | enteredAge (§3) | Your age rule (§4) | Success – eligible | ✓ |
| AC-01 | Leading zero | enteredAge (§3) | Your age rule (§4) | Success – eligible | ✓ |
| AC-02 | Blank | AEC-4001 (§5) | Error – field (§5) | Error – field, blank | ✓ |
| AC-02 | Spaces only | AEC-4001 (§5) | Error – field (§5) | Error – field, blank | ✓ |
| AC-02 | Zero | AEC-4002 (§5) | Error – field (§5) | Error – field, not valid | ✓ |
| AC-02 | Negative | AEC-4002 (§5) | Error – field (§5) | Error – field, not valid | ✓ |
| AC-02 | Decimal | AEC-4002 (§5) | Error – field (§5) | Error – field, not valid | ✓ |
| AC-02 | Whole number written as decimal | AEC-4002 (§5) | Error – field (§5) | Error – field, not valid | ✓ |
| AC-02 | Leading plus sign | AEC-4002 (§5) | Error – field (§5) | Error – field, not valid | ✓ |
| AC-02 | Above highest valid age | AEC-4002 (§5) | Error – field (§5) | Error – field, not valid | ✓ |
| AC-02 | Not a number | AEC-4002 (§5) | Error – field (§5) | Error – field, not valid | ✓ |
| AC-03 | Blank | AEC-4001 (§5) | – | – | ✓ |
| AC-03 | Spaces only | AEC-4001 (§5) | – | – | ✓ |
| AC-03 | Below lowest valid age | AEC-4002 (§5) | – | – | ✓ |
| AC-03 | Decimal | AEC-4002 (§5) | – | – | ✓ |
| AC-03 | Leading plus sign | AEC-4002 (§5) | – | – | ✓ |
| AC-03 | Above highest valid age | AEC-4002 (§5) | – | – | ✓ |
| AC-03 | Not a number | AEC-4002 (§5) | – | – | ✓ |
| AC-03 | Valid age, for contrast | ELIGIBLE (§4) | – | – | ✓ |
| AC-04 | – | AEC-5000 (§5) | Error – could not check (§5) | Error – could not check | ✓ |
| AC-05 | After an outcome | – | Clear (§4) · Initial (§5) | Initial | ✓ |
| AC-05 | After a refusal | – | Clear (§4) · Initial (§5) | Initial | ✓ |
| AC-05 | After the check could not be done | – | Clear (§4) · Initial (§5) | Initial | ✓ |
| AC-06 | – | – | Change the age (§4) · Initial (§5) | Initial | ✓ |

**Business rules**

| BR | Rule | Enforced by | Result |
|---|---|---|---|
| BR-01 | 18 or above is eligible | API: eligibilityStatus (§4) · UI: Success (§5) | ✓ |
| BR-02 | Whole number 1–120 | API: enteredAge (§3), AEC-4002 (§5) · UI: Your age rule (§4) | ✓ |
| BR-03 | Blank refused on both sides | API: enteredAge (§3), AEC-4001 (§5) · UI: Your age rule (§4) | ✓ |
| BR-04 | Trim spaces; leading zeros; no sign or decimal | API: enteredAge (§3) · UI: Your age rule (§4) | ✓ |

**Error codes**

| Code | HTTP | Required by | In openapi.yaml | Log point (API §8) | UI state (UI §8) | Result |
|---|---|---|---|---|---|---|
| AEC-4001 | 400 | AC-02, AC-03, BR-03 | ✓ | Request Validation | Error – field | ✓ |
| AEC-4002 | 400 | AC-02, AC-03, BR-02, BR-04 | ✓ | Request Validation | Error – field | ✓ |
| AEC-5000 | 500 | AC-04 | ✓ | Exception Handling | Error – could not check | ✓ |

## Next step

Run architect-unit-tasks. The gaps (F-01, F-02) stay open for architect-unit-design.
