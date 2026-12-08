# Readiness – AXW-C001-U012 view-my-profile

**Ready with gaps**: 0 blocker · 0 major · 1 minor
Every IN item, FR, AC case, BR and error code traces to a design element by its ID. The only gap is that the design cites one out-of-scope item without an ID.

| | |
|---|---|
| **Type** | API + UI |
| **Date** | 2026-12-08 |
| **Checked by** | @shinypriscilla-j |
| **Status** | ready, unchanged (re-run) · signal `warning` |
| **Model** | spec review: opus |
| **Documents** | [intent.md](https://github.com/shinypriscilla-j/employee_management_system/blob/9f5c3a35c70584e3ddc958e6c1e9f7eb7dbca644/AXW/C001/U012/intent.md) · [requirements.md](https://github.com/shinypriscilla-j/employee_management_system/blob/d61a1b65c5e424a6d36f74207085bf387b3c95e0/AXW/C001/U012/requirements.md) · [api-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/a4d3ee7af2b24e76ac8e57e9c7edf9472be92b9f/AXW/C001/U012/api/api-design.md) · [openapi.yaml](https://github.com/shinypriscilla-j/employee_management_system/blob/c931d0346a5793e058fb9d5c73eba9d24d46ceb3/AXW/C001/U012/contracts/openapi.yaml) · [ui-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/9abbe4c02609ff404c683f5d15219b5b3d2f9c46/AXW/C001/U012/ui/ui-design.md) · [screens.html](https://github.com/shinypriscilla-j/employee_management_system/blob/6dfe13cc74973309d74db0ebf0d1d60b7b279f0e/AXW/C001/U012/contracts/screens.html) |

## Findings

| ID | Severity | Problem | Where | Fix by |
|---|---|---|---|---|
| F-01 | minor | The missing navigation link is justified by "requirements Scope Out", which has no OUT ID, and Q-05, the clarification that records it, is not cited. | ui-design §1 Overview, §9 D-007 | architect-unit-design |

## Completeness

All required documents are present and filled in.

## Traceability

**Scope → FR** — from each FR's From cell

| IN | Scope item | FR | Result |
|---|---|---|---|
| IN-01 | Service returns own name, email, phone | FR-01 | ✓ |
| IN-02 | Read-only My Profile page | FR-03 | ✓ |
| IN-03 | "Not provided" for empty field | FR-03 | ✓ |
| IN-04 | Load-failure message | FR-04 | ✓ |
| IN-05 | Service refuses non-signed-in | FR-02 | ✓ |
| IN-06 | Non-signed-in sent to login | FR-05 | ✓ |

**Functional requirements**

| FR | API | UI | Result |
|---|---|---|---|
| FR-01 | GET /api/profile (§2) · ProfileResponse (§4) | Screen 1 My Profile (§4) | ✓ |
| FR-02 | Authorization header (§3) · PRF-4010 (§5) | No Permission (§5) | ✓ |
| FR-03 | ProfileResponse (§4) | Screen 1 My Profile (§4) | ✓ |
| FR-04 | PRF-4040 · PRF-5000 · PRF-5030 (§5) | Load message · Try again (§4) | ✓ |
| FR-05 | PRF-4010 (§5) | Open when not signed in · Return after signing in (§4) | ✓ |

**Acceptance criteria** — one row per AC, or per decision-table case

| AC | Case | API | UI | Mock-up | Result |
|---|---|---|---|---|---|
| AC-01 | – | 200 ProfileResponse (§4) | Success (§5) | Loaded | ✓ |
| AC-02 | Never signed in | PRF-4010 (§5) | No Permission (§5) | Not signed in | ✓ |
| AC-02 | Session ended | PRF-4010 (§5) | No Permission (§5) | Not signed in | ✓ |
| AC-03 | All details held | 200 ProfileResponse (§4) | Success (§5) | Loaded | ✓ |
| AC-03 | One detail not held | phoneNumber null (§4) | Partial Data (§5) | Detail not provided | ✓ |
| AC-04 | – | – | Read-only text · Try to change a detail (§4) | Loaded | ✓ |
| AC-05 | Profile unavailable | PRF-5000 · PRF-5030 (§5) | Error (§5) | Can't be loaded | ✓ |
| AC-05 | No profile record | PRF-4040 (§5) | Error (§5) | Can't be loaded | ✓ |
| AC-06 | Now available | 200 ProfileResponse (§4) | Try again (§4) · Loading → Success (§5) | Loading · Loaded | ✓ |
| AC-06 | Still unavailable | PRF-4040 · PRF-5000 · PRF-5030 (§5) | Error (§5) | Can't be loaded | ✓ |
| AC-07 | – | – | No Permission (§5) | Not signed in | ✓ |
| AC-08 | – | – | Return after signing in (§4) | Not signed in → Loaded | ✓ |

**Business rules**

| BR | Rule | Enforced by | Result |
|---|---|---|---|
| BR-01 | Own profile only | API: token-only identity, no path parameter (§3) · UI: Success (§5) | ✓ |
| BR-02 | Read-only | UI: read-only text, not inputs (§4) | ✓ |
| BR-03 | Empty → "Not provided" | API: nullable fields (§4) · UI: Partial Data (§5) | ✓ |
| BR-04 | Load-failure message | API: PRF-5000 · PRF-5030 (§5) · UI: Error (§5) | ✓ |
| BR-05 | Signed-in only; sent to login | API: PRF-4010 (§5) · UI: No Permission (§5) | ✓ |

**Error codes**

| Code | HTTP | Required by | In openapi.yaml | Log point (API §8) | UI state (UI §8) | Result |
|---|---|---|---|---|---|---|
| PRF-4010 | 401 | AC-02, BR-05 | ✓ | Authentication | No Permission | ✓ |
| PRF-4040 | 404 | AC-05 | ✓ | Business Logic – Key Steps | Error | ✓ |
| PRF-5000 | 500 | AC-05, BR-04 | ✓ | Exception Handling | Error | ✓ |
| PRF-5030 | 503 | AC-05, BR-04 | ✓ | Database Operations | Error | ✓ |

## Next step

Ready with gaps: run architect-unit-tasks. F-01 can be fixed with architect-unit-design at any time.
