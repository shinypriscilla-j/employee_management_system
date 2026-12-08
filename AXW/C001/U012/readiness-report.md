# Readiness – AXW-C001-U012 view-my-profile

**Not ready**: 1 blocker · 1 major · 1 minor
The HTML mock-up has no Loading state, although ui-design.md §5 defines one.

| | |
|---|---|
| **Type** | API + UI |
| **Date** | 2026-12-08 |
| **Checked by** | @shinypriscilla-j |
| **Status** | designed, unchanged · signal `blocking` |
| **Models** | completeness: haiku · spec review: opus |
| **Documents** | [intent.md](https://github.com/shinypriscilla-j/employee_management_system/blob/9f5c3a35c70584e3ddc958e6c1e9f7eb7dbca644/AXW/C001/U012/intent.md) · [requirements.md](https://github.com/shinypriscilla-j/employee_management_system/blob/f90e465d7b6e7ccb6763af1b827060d87230eace/AXW/C001/U012/requirements.md) · [api-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/a4d3ee7af2b24e76ac8e57e9c7edf9472be92b9f/AXW/C001/U012/api/api-design.md) · [openapi.yaml](https://github.com/shinypriscilla-j/employee_management_system/blob/c931d0346a5793e058fb9d5c73eba9d24d46ceb3/AXW/C001/U012/contracts/openapi.yaml) · [ui-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/5ad26f36e634afa7044a18991fdab7fb21104e5c/AXW/C001/U012/ui/ui-design.md) · [screens.html](https://github.com/shinypriscilla-j/employee_management_system/blob/27173a66058005454b5afbb152be94d5783917fb/AXW/C001/U012/contracts/screens.html) |

## Findings

| ID | Severity | Problem | Where | Fix by |
|---|---|---|---|---|
| F-01 | blocker | The mock-up has no Loading state, so it doesn't show every UI §5 state; D-009 records the gap but doesn't remove it. | contracts/screens.html · ui-design.md §5 Loading, §9 D-009 | architect-unit-design |
| F-02 | major | ui-design.md gives three different rules for "Try again" during a load: shown only with the load message (§4), hidden or disabled (§5 Loading), disabled (§5 Edge Cases). | ui-design.md §4, §5 | architect-unit-design |
| F-03 | minor | No FR cites its IN-ID, so each IN → FR link holds by content only. | requirements.md §2, §3 | ba-unit-requirements |

## Completeness

All required documents are present and filled in.

## Traceability

**Scope → FR**

| IN | Scope item | FR | Result |
|---|---|---|---|
| IN-01 | Profile service | FR-01 | ⚠ F-03 |
| IN-02 | Read-only My Profile page | FR-03 | ⚠ F-03 |
| IN-03 | "Not provided" | FR-03 | ⚠ F-03 |
| IN-04 | Load-failure message | FR-04 | ⚠ F-03 |
| IN-05 | Refuse not signed in | FR-02 | ⚠ F-03 |
| IN-06 | Redirect to login | FR-05 | ⚠ F-03 |

**Functional requirements**

| FR | API | UI | Result |
|---|---|---|---|
| FR-01 | GET /api/profile (§2) · ProfileResponse (§4) | – | ✓ |
| FR-02 | GET /api/profile (§2) · PRF-4010 (§5) | – | ✓ |
| FR-03 | – | Screen 1 My Profile (§4) | ✓ |
| FR-04 | – | Screen 1 My Profile (§4) | ⚠ F-02 |
| FR-05 | – | Screen 1 My Profile (§4) | ✓ |

**Acceptance criteria** — one row per AC, or per decision-table case

| AC | Case | API | UI | Mock-up | Result |
|---|---|---|---|---|---|
| AC-01 | – | ProfileResponse (§4) | – | Loaded | ✓ |
| AC-02 | Never signed in | PRF-4010 (§5) | No Permission (§5) | Not signed in | ✓ |
| AC-02 | Session ended | PRF-4010 (§5) | No Permission (§5) | Not signed in | ✓ |
| AC-03 | All details held | ProfileResponse (§4) | Success (§5) | Loaded | ✓ |
| AC-03 | One detail not held | ProfileResponse (§4) | Partial Data (§5) | Detail not provided | ✓ |
| AC-04 | – | – | Read-only fields (§4) | Loaded | ✓ |
| AC-05 | Profile unavailable | PRF-5000 · PRF-5030 (§5) | Error (§5) | Can't be loaded | ✓ |
| AC-05 | No profile record | PRF-4040 (§5) | Error (§5) | Can't be loaded | ✓ |
| AC-06 | Now available | – | Try again (§4) · Success (§5) | Loaded | ⚠ F-02 |
| AC-06 | Still unavailable | PRF-4040 · PRF-5000 · PRF-5030 (§5) | Try again (§4) · Error (§5) | Can't be loaded | ⚠ F-02 |
| AC-07 | – | PRF-4010 (§5) | No Permission (§5) | Not signed in | ✓ |
| AC-08 | – | PRF-4010 (§5) | Return after signing in (§4) | Not signed in | ✓ |

**Business rules**

| BR | Rule | Enforced by | Result |
|---|---|---|---|
| BR-01 | Own profile only | API: no path parameters (§3) | ✓ |
| BR-02 | Read-only | UI: read-only fields (§4) | ✓ |
| BR-03 | "Not provided" | API: nullable fields (§4) · UI: null → "Not provided" (§4) | ✓ |
| BR-04 | Load-failure message | API: PRF-5000 · PRF-5030 (§5) · UI: Error (§5) | ✓ |
| BR-05 | Signed-in only | API: PRF-4010 (§5) · UI: No Permission (§5) | ✓ |

**Error codes**

| Code | HTTP | Required by | openapi.yaml | Log point | UI handling | Result |
|---|---|---|---|---|---|---|
| PRF-4010 | 401 | AC-02, BR-05 | ✓ | #2 | ✓ | ✓ |
| PRF-4040 | 404 | AC-05 | ✓ | #3 | ✓ | ✓ |
| PRF-5000 | 500 | AC-05, BR-04 | ✓ | #5 | ✓ | ✓ |
| PRF-5030 | 503 | AC-05, BR-04 | ✓ | #4 | ✓ | ✓ |

## Next step

- **architect-unit-design:** F-01, F-02
- **ba-unit-requirements:** F-03

Then re-run ba-unit-readiness.
