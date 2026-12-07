# Readiness – AXW-C001-U012 view-my-profile

| | |
|---|---|
| **Type** | API + UI |
| **Date** | 2026-12-07 |
| **Checked by** | @shinypriscilla-j |
| **Checked** | intent.md (9f5c3a35c70584e3ddc958e6c1e9f7eb7dbca644) · requirements.md (f90e465d7b6e7ccb6763af1b827060d87230eace) · api/api-design.md (a4d3ee7af2b24e76ac8e57e9c7edf9472be92b9f) · contracts/openapi.yaml (c931d0346a5793e058fb9d5c73eba9d24d46ceb3) · ui/ui-design.md (0e302db5dd1fc6298b1424b74efc62e0f5e1513f) · contracts/<mockup>.html (not stored) |
| **Models** | completeness: haiku · spec-review: not run (stopped at completeness) |

## Verdict

**Not ready** — the HTML mock-up isn't stored in `contracts/`, and `ui-design.md` still holds the placeholder mock-up links.

## Completeness

| Artifact / item | Status | Detail |
|---|---|---|
| intent.md – Type set | Present | API + UI |
| intent.md – User Story | Present | – |
| intent.md – ≥1 IN item | Present | IN-01 to IN-06 |
| requirements.md – Header Status `success` | Present | – |
| requirements.md – ≥1 FR | Present | FR-01 to FR-05 |
| requirements.md – every FR has ≥1 AC | Present | FR-01 AC-01 · FR-02 AC-02 · FR-03 AC-03, AC-04 · FR-04 AC-05, AC-06 · FR-05 AC-07, AC-08 |
| requirements.md – no Clarification `Deferred` | Present | Q-01 to Q-05 Answered |
| api-design.md – §2 Endpoint Summary | Present | `GET /api/profile` |
| api-design.md – §3 Authorization roles and request fields | Present | Any signed-in user (DEC-01). Path, query and body are N/A |
| api-design.md – §4 Response | Present | `ProfileResponse` |
| api-design.md – §5 Error Code Reference | Present | PRF-4010, PRF-4040, PRF-5000, PRF-5030 |
| api-design.md – §6 link to contracts/openapi.yaml | Present | – |
| api-design.md – §8 Log Points | Present | – |
| openapi.yaml – every operation in API §2 | Present | `getMyProfile` |
| openapi.yaml – every error code in API §5 | Present | All four codes |
| ui-design.md – §2 Screens links the HTML mock-up | Incomplete | Still the placeholder `<HTML mock-up in contracts/, e.g. contracts/screens.html>` |
| ui-design.md – §3 User Flow | Present | – |
| ui-design.md – §4 one spec per screen | Present | Screen 1 – My Profile |
| ui-design.md – §4 Mock-up link | Incomplete | Still the placeholder `<this screen in the HTML mock-up, e.g. contracts/screens.html — My Profile>` |
| ui-design.md – §5 UI States | Present | – |
| ui-design.md – §8 API Dependencies | Present | `GET /api/profile` |
| HTML mock-up in contracts/ | Missing | No HTML file stored in the unit's `contracts/` |
| Every contracts/* file a design file links | Present | contracts/openapi.yaml stored and not empty |

## Next step

Store the HTML mock-up of the My Profile screen (all of its states: loading, details shown, "Not provided", the load-failure message with "Try again") as `contracts/screens.html` on AXW-C001-U012. Then re-run architect-unit-design to link it in `ui-design.md` §2 Screens and §4 Mock-up, and then re-run ba-unit-readiness.
