# Readiness – AXW-C001-U012 view-my-profile

**Ready with gaps**: 0 blocker · 0 major · 1 minor
Everything traces into the design. The only gap is that four mock-up state names differ from the UI §5 state names.

| | |
|---|---|
| **Type** | API + UI |
| **Date** | 2026-12-08 |
| **Checked by** | @shinypriscilla-j |
| **Status** | designed → ready · signal `warning` |
| **Models** | completeness: haiku · spec review: opus |
| **Documents** | [intent.md](https://github.com/shinypriscilla-j/employee_management_system/blob/9f5c3a35c70584e3ddc958e6c1e9f7eb7dbca644/AXW/C001/U012/intent.md) · [requirements.md](https://github.com/shinypriscilla-j/employee_management_system/blob/d61a1b65c5e424a6d36f74207085bf387b3c95e0/AXW/C001/U012/requirements.md) · [api-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/a4d3ee7af2b24e76ac8e57e9c7edf9472be92b9f/AXW/C001/U012/api/api-design.md) · [openapi.yaml](https://github.com/shinypriscilla-j/employee_management_system/blob/c931d0346a5793e058fb9d5c73eba9d24d46ceb3/AXW/C001/U012/contracts/openapi.yaml) · [ui-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/9abbe4c02609ff404c683f5d15219b5b3d2f9c46/AXW/C001/U012/ui/ui-design.md) · [screens.html](https://github.com/shinypriscilla-j/employee_management_system/blob/6dfe13cc74973309d74db0ebf0d1d60b7b279f0e/AXW/C001/U012/contracts/screens.html) |

## Findings

| ID | Severity | Problem | Where | Fix by |
|---|---|---|---|---|
| F-01 | minor | Four mock-up state names (Loaded, Detail not provided, Can't be loaded, Not signed in) differ from the UI §5 names (Success, Partial Data, Error, No Permission) and match only by content. | contracts/screens.html state labels · ui-design §4 Mock-up, §5 | architect-unit-design |

## Completeness

All required documents are present and filled in.

## Traceability

**Scope → FR** — from each FR's From cell

| IN | Scope item | FR | Result |
|---|---|---|---|
| IN-01 | Own name, email, phone | FR-01 | ✓ |
| IN-02 | My Profile page, read-only | FR-03 | ✓ |
| IN-03 | "Not provided" | FR-03 | ✓ |
| IN-04 | Load-failure message | FR-04 | ✓ |
| IN-05 | Refuse not signed in | FR-02 | ✓ |
| IN-06 | Not signed in → login | FR-05 | ✓ |

**Functional requirements**

| FR | API | UI | Result |
|---|---|---|---|
| FR-01 | GET /api/profile (§2) · ProfileResponse (§4) | – | ✓ |
| FR-02 | GET /api/profile (§2) · PRF-4010 (§5) | – | ✓ |
| FR-03 | GET /api/profile (§2) · ProfileResponse (§4) | Screen 1 – My Profile (§4) | ✓ |
| FR-04 | GET /api/profile (§2) · PRF-4040, PRF-5000, PRF-5030 (§5) | Screen 1 – My Profile (§4) | ✓ |
| FR-05 | PRF-4010 (§5) | Screen 1 – My Profile (§4) | ✓ |

**Acceptance criteria** — one row per AC, or per decision-table case
The Mock-up column matches by content; four state names differ from UI §5 (◐ F-01).

| AC | Case | API | UI | Mock-up | Result |
|---|---|---|---|---|---|
| AC-01 | – | ProfileResponse 200 (§4) | Success (§5) | Loaded | ✓ |
| AC-02 | Never signed in | PRF-4010 (§5) | No Permission (§5) | Not signed in | ✓ |
| AC-02 | Session ended | PRF-4010 (§5) | No Permission (§5) | Not signed in | ✓ |
| AC-03 | All details held | ProfileResponse 200 (§4) | Success (§5) | Loaded | ✓ |
| AC-03 | One detail not held | ProfileResponse, null field (§4) | Partial Data (§5) | Detail not provided | ✓ |
| AC-04 | – | – | Read-only text (§4) | Loaded | ✓ |
| AC-05 | Profile unavailable | PRF-5000, PRF-5030 (§5) | Error (§5) | Can't be loaded | ✓ |
| AC-05 | No profile record | PRF-4040 (§5) | Error (§5) | Can't be loaded | ✓ |
| AC-06 | Now available | ProfileResponse 200 (§4) | Try again (§4) · Loading, Success (§5) | Loading, Loaded | ✓ |
| AC-06 | Still unavailable | PRF-4040, PRF-5000, PRF-5030 (§5) | Try again (§4) · Error (§5) | Can't be loaded | ✓ |
| AC-07 | – | PRF-4010 (§5) | No Permission (§5) | Not signed in | ✓ |
| AC-08 | – | – | Return after signing in (§4) | Not signed in, Loaded | ✓ |

**Business rules**

| BR | Rule | Enforced by | Result |
|---|---|---|---|
| BR-01 | Own profile only | API: user from token, no path parameter (§3) | ✓ |
| BR-02 | Read-only | UI: read-only text (§4) | ✓ |
| BR-03 | "Not provided" | API: nullable fields (§4) · UI: Partial Data (§5) | ✓ |
| BR-04 | Load-failure message | API: PRF-5000, PRF-5030 (§5) · UI: Error (§5) | ✓ |
| BR-05 | Signed-in only, else login | API: PRF-4010 (§5) · UI: No Permission (§5) | ✓ |

**Error codes**

| Code | HTTP | Required by | In openapi.yaml | Log point (API §8) | UI state (UI §8) | Result |
|---|---|---|---|---|---|---|
| PRF-4010 | 401 | AC-02, AC-07, BR-05 | ✓ | Authentication | No Permission | ✓ |
| PRF-4040 | 404 | AC-05 | ✓ | Business Logic – Key Steps | Error | ✓ |
| PRF-5000 | 500 | AC-05, BR-04 | ✓ | Exception Handling | Error | ✓ |
| PRF-5030 | 503 | AC-05, BR-04 | ✓ | Database Operations | Error | ✓ |

## Next step

Ready with gaps: run architect-unit-tasks. F-01 can be tidied by architect-unit-design at any time; it does not block tasks.
