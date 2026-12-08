# Readiness – AXW-C001-U012 view-my-profile

| | |
|---|---|
| **Type** | API + UI |
| **Date** | 2026-12-08 |
| **Checked by** | @shinypriscilla-j |
| **Status** | unchanged (designed) · signal blocking |
| **Checked** | intent.md (9f5c3a35c70584e3ddc958e6c1e9f7eb7dbca644) · requirements.md (f90e465d7b6e7ccb6763af1b827060d87230eace) · api/api-design.md (a4d3ee7af2b24e76ac8e57e9c7edf9472be92b9f) · contracts/openapi.yaml (c931d0346a5793e058fb9d5c73eba9d24d46ceb3) · ui/ui-design.md (5ad26f36e634afa7044a18991fdab7fb21104e5c) · contracts/screens.html (27173a66058005454b5afbb152be94d5783917fb) |
| **Models** | completeness: haiku · spec-review: opus |
| **Notes** | – |

Out of scope: NFRs, service levels and other project- or capability-level quality.

## Verdict

**Not ready** — 1 blocker, 1 major, 2 minors. The HTML mock-up has no Loading state although ui-design.md §5 defines one, and a mismatch with the mock-up is a blocker because engineering builds from it.

## Completeness

| Artifact / item | Status | Detail |
|---|---|---|
| intent.md – Type set | Present | API + UI |
| intent.md – User Story | Present | – |
| intent.md – ≥1 IN item | Present | IN-01 to IN-06 |
| requirements.md – Header Status `success` | Present | – |
| requirements.md – ≥1 FR | Present | FR-01 to FR-05 |
| requirements.md – ≥1 AC | Present | AC-01 to AC-08 |
| requirements.md – every Clarification Answered | Present | Q-01 to Q-05 |
| api-design.md – §2 Endpoint Summary | Present | `GET /api/profile` |
| api-design.md – §3 Authorization roles and request fields | Present | Any signed-in user (DEC-01). Path, query and body are N/A |
| api-design.md – §4 Response | Present | `ProfileResponse` |
| api-design.md – §5 Error Code Reference | Present | PRF-4010, PRF-4040, PRF-5000, PRF-5030 |
| api-design.md – §6 link to contracts/openapi.yaml | Present | – |
| api-design.md – §8 Log Points | Present | 6 log points |
| openapi.yaml – stored, at least one operation | Present | `getMyProfile` |
| ui-design.md – §2 Screens link | Present | contracts/screens.html |
| ui-design.md – §3 User Flow | Present | – |
| ui-design.md – §4 one spec per screen | Present | Screen 1 – My Profile |
| ui-design.md – §4 Mock-up link | Present | contracts/screens.html |
| ui-design.md – §5 UI States | Present | – |
| ui-design.md – §8 API Dependencies | Present | `GET /api/profile` |
| contracts/screens.html | Present | Stored, 4 states |
| Other linked contracts/* files | Present | None beyond openapi.yaml and screens.html |

## Traceability

`AC-nn/<Case>` is one row of AC-nn's decision table.

| ID | Requirement | Design element | Result | Finding |
|---|---|---|---|---|
| IN-01 | Service returns own name, email, phone | FR-01 by content (no IN-ID written) → API §2 `GET /api/profile` | Covered | 1 |
| IN-02 | Read-only My Profile page | FR-03 by content (no IN-ID written) → UI §4 Screen 1 | Covered | 1 |
| IN-03 | "Not provided" for an empty detail | FR-03 by content (no IN-ID written) → UI §4 `null` → "Not provided", UI §5 Partial Data | Covered | 1 |
| IN-04 | Load-failure message | FR-04 by content (no IN-ID written) → UI §4 Load message, UI §5 Error | Covered | 1 |
| IN-05 | Service refuses anyone not signed in | FR-02 by content (no IN-ID written) → API §5 PRF-4010 | Covered | 1 |
| IN-06 | Not signed in → login page | FR-05 by content (no IN-ID written) → UI §5 No Permission, D-002 | Covered | 1 |
| FR-01 | Provide own name, email, phone | API §2 `GET /api/profile` · API §4 `ProfileResponse` | Covered | – |
| FR-02 | Refuse if not signed in | API §2 · API §5 PRF-4010 | Covered | – |
| FR-03 | Read-only page, "Not provided" | UI §4 Screen 1 | Covered | – |
| FR-04 | Load failure + retry | UI §4 Load message, Try again · UI §5 Error | Covered | – |
| FR-05 | To login and back | UI §4 actions · UI §5 No Permission · D-002 | Covered | – |
| AC-01 | Own profile, never User 2's | API §4 200 example · API §3 user from token only (BR-01) | Covered | – |
| AC-02/Never signed in | Refused | API §5 PRF-4010 | Covered | – |
| AC-02/Session ended | Refused | API §5 PRF-4010 · UI §4 Session ended | Covered | – |
| AC-03/All details held | All three values shown | UI §4 Name, Email, Phone number · UI §5 Success · mock-up `#state-loaded` | Covered | 4 |
| AC-03/One detail not held | "Not provided" | API §4 null example · UI §5 Partial Data · mock-up `#state-not-provided` | Covered | – |
| AC-04 | Details read-only | UI §4 text, not inputs · mock-up note | Covered | – |
| AC-05/Profile unavailable | Message + Try again, no details | API §5 PRF-5000, PRF-5030 · UI §5 Error · UI §8 · mock-up `#state-error` | Covered | – |
| AC-05/No profile record | Message + Try again, no details | API §5 PRF-4040 · UI §5 Error · mock-up `#state-error` | Covered | – |
| AC-06/Now available | Details show, message gone | UI §4 Try again · UI §5 Success · mock-up `#state-loaded` | Covered | 2 |
| AC-06/Still unavailable | Message + Try again stay | UI §4 Try again · mock-up `#state-error` | Covered | 2 |
| AC-07 | Not signed in → login | UI §5 No Permission · UI §8 PRF-4010 · mock-up `#state-not-signed-in` | Covered | – |
| AC-08 | Back on My Profile after sign-in | D-002 `returnTo=/my-profile` · UI §4 Return after signing in | Covered | – |
| BR-01 | Own profile only | API §3 user from token only, no path or query parameter | Covered | – |
| BR-02 | Read-only | UI §4 values are text, not inputs | Covered | – |
| BR-03 | Empty → "Not provided" | API §4 nullable fields · UI §4 · UI §5 Partial Data | Covered | – |
| BR-04 | Load-failure message | UI §4 Load message · PRF-5000, PRF-5030 | Covered | – |
| BR-05 | Signed-in only, others to login | PRF-4010 · UI §4 Session ended · UI §5 No Permission | Covered | – |
| PRF-4010 | 401 Not signed in | AC-02, BR-05 · openapi.yaml · API §8 #2 · UI §8 | Covered | – |
| PRF-4040 | 404 No profile record | AC-05/No profile record · openapi.yaml · API §8 #3 · UI §8 | Covered | – |
| PRF-5000 | 500 Unexpected failure | AC-05/Profile unavailable, BR-04 · openapi.yaml · API §8 #5 · UI §8 | Covered | – |
| PRF-5030 | 503 Records store fails | AC-05/Profile unavailable, BR-04 · openapi.yaml · API §8 #4 · UI §8 | Covered | – |

## Findings

| # | Severity | Type | Finding | Source | Fix by |
|---|---|---|---|---|---|
| 1 | minor | Missing ID | requirements.md cites no IN-ID, so the IN-01..IN-06 → FR links aren't written. By content they map to FR-01, FR-03, FR-03, FR-04, FR-02 and FR-05 | requirements.md §3, FR-01..FR-05 | ba-unit-requirements |
| 2 | major | Inconsistency | ui-design.md gives three different rules for "Try again" during a load: §4 "shown only with the load message", §5 Loading "hidden or disabled", §5 Edge Cases "disabled while a load is in progress" | ui-design.md §4 Try again · §5 Loading · §5 Edge Cases | architect-unit-design |
| 3 | blocker | Inconsistency | contracts/screens.html has no Loading state, while ui-design.md §5 defines one: heading, "Loading profile…", no values, "Try again" hidden or disabled. D-009 records the gap but doesn't remove it | ui-design.md §5 Loading, §9 D-009 · contracts/screens.html | architect-unit-design |
| 4 | minor | Missing ID | The Email row cites only BR-03. The Name and Phone number rows also cite AC-03 | ui-design.md §4 Screen 1, Email row | architect-unit-design |

## Next step

Not ready. Fix these, then re-run ba-unit-readiness:
- architect-unit-design: findings 2, 3, 4. Finding 3 needs a Loading state added to contracts/screens.html by its owner, or the Loading state brought in line with the mock-up.
- ba-unit-requirements: finding 1.
