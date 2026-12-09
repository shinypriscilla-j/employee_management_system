# Readiness – AXW-C001-U013 add-todo-task

**Not ready**: 8 blocker · 2 major · 0 minor
The API and UI designs trace cleanly to the requirements. The HTML mock-up doesn't match them, and openapi.yaml refuses extra request fields with no error code for that refusal.

| | |
|---|---|
| **Type** | API + UI |
| **Date** | 2026-12-09 |
| **Checked by** | @shinypriscilla-j |
| **Status** | designed, unchanged · signal `blocking` |
| **Model** | spec review: opus |
| **Documents** | [intent.md](https://github.com/shinypriscilla-j/employee_management_system/blob/f054f8220b9ec20dbd9e8c7d43b51f21672a4f95/AXW/C001/U013/intent.md) · [requirements.md](https://github.com/shinypriscilla-j/employee_management_system/blob/43060a6453d49d9a4534d5b6e5225d65e64a8b64/AXW/C001/U013/requirements.md) · [api-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/662f29d0aad3e0612aed82c6db513ba798296a3f/AXW/C001/U013/api/api-design.md) · [openapi.yaml](https://github.com/shinypriscilla-j/employee_management_system/blob/7bfc2c0b8293721195bd06bee5d301635a3eb92e/AXW/C001/U013/contracts/openapi.yaml) · [ui-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/389888ad7fe85e44b3b3a92af183b20172a30560/AXW/C001/U013/ui/ui-design.md) · [screens.html](https://github.com/shinypriscilla-j/employee_management_system/blob/2b9b2795f5a4e49f64e73d5c33e2602b181ae373/AXW/C001/U013/contracts/screens.html) |

## Findings

| ID | Severity | Problem | Where | Fix by |
|---|---|---|---|---|
| F-01 | blocker | The mock-up lists tasks oldest first and adds a new task at the bottom, but BR-06, AC-01, AC-02 and AC-06 require newest first, with a new task at the top. | screens.html `render`, submit handler | architect-unit-design |
| F-02 | blocker | The mock-up's over-limit message is "Title must be 100 characters or fewer", but AC-02/Over the limit and BR-03 require "Task title must be 100 characters or fewer". | screens.html submit handler | architect-unit-design |
| F-03 | blocker | The mock-up's empty-list message is "No tasks yet. Add your first one above.", but AC-07 and AC-10 require "You have no tasks yet". | screens.html `render` | architect-unit-design |
| F-04 | blocker | The mock-up's "0 / 100" counter counts untrimmed text and turns red, so AC-02/At the limit after removing end spaces (104 typed, accepted) looks over the limit, against BR-02. | screens.html `#count` | architect-unit-design |
| F-05 | blocker | The mock-up leaves out these UI §5 states: Loading, Saving, Error–Load, Error–Save and No Permission. It also leaves out the Load message and Save message elements from §4. | screens.html vs ui-design §4, §5 | architect-unit-design |
| F-06 | blocker | The mock-up's API panel uses `title`, `id` and `{ "error": "..." }`, and shows an over-limit title being sent as a POST. openapi.yaml uses `taskTitle`, `taskId` and `ErrorResponse`, and UI §4 (D-007) makes no call. | screens.html `#api` panel | architect-unit-design |
| F-07 | blocker | The mock-up clears the title message as soon as the user types, but UI §4 clears it when Add is selected again. | screens.html `input` listener vs ui-design §4 | architect-unit-design |
| F-08 | blocker | openapi.yaml refuses a request with extra fields (`additionalProperties: false`), but api-design §3 doesn't state this rule and §5 has no error code for it. | openapi.yaml `CreateTaskRequest` · api-design §3, §5 | architect-unit-design |
| F-09 | major | The mock-up adds a "Task added." message, a subtitle, placeholder text and a "#id" on each task row, which no FR, AC or UI §4 element asks for. | screens.html `.toast`, `.sub`, `placeholder`, `li .id` | architect-unit-design |
| F-10 | major | The 201 response sends a `Location` header for `/api/tasks/{taskId}`, an operation that isn't in API §2 and that no FR or AC needs. | api-design §4 POST · openapi.yaml POST 201 | architect-unit-design |

## Completeness

All required documents are present and filled in.

## Traceability

**Scope → FR** — from each FR's From cell

| IN | Scope item | FR | Result |
|---|---|---|---|
| IN-01 | Enter title, Add | FR-01 | ✓ |
| IN-02 | Saved with an ID | FR-01 | ✓ |
| IN-03 | Appears once saved | FR-02 | ✓ |
| IN-04 | All saved tasks on open | FR-03 | ✓ |
| IN-05 | Own list only | FR-05 | ✓ |
| IN-06 | Empty / over-long refused | FR-04 | ✓ |

**Functional requirements**

| FR | API | UI | Result |
|---|---|---|---|
| FR-01 | POST /api/tasks (§2) · CreateTaskRequest (§3) · TaskResponse (§4) | Screen 1 My Tasks (§4) | ✓ |
| FR-02 | POST /api/tasks (§2) · TaskResponse (§4) | Task list (§4) | ✓ |
| FR-03 | GET /api/tasks (§2) · TaskListResponse (§4) | Task list (§4) | ✓ |
| FR-04 | taskTitle (§3) · TSK-4001, TSK-4002 (§5) | Task title rule (§4) · Error (§5) | ✓ |
| FR-05 | Authorization (§3) · TSK-4010 (§5) | No Permission (§5) | ✓ |

**Acceptance criteria** — one row per AC, or per decision-table case

| AC | Case | API | UI | Mock-up | Result |
|---|---|---|---|---|---|
| AC-01 | – | TaskResponse 201 (§4) | Success (§5) | Task list | ✗ F-01 |
| AC-02 | Empty | TSK-4001 (§5) | Title message (§4) | Title message | ✓ |
| AC-02 | Only spaces | TSK-4001 (§5) | Title message (§4) | Title message | ✓ |
| AC-02 | Spaces at the ends | taskTitle trim (§3) | Success (§5) | Task list | ✗ F-01 |
| AC-02 | Shortest | taskTitle (§3) | Success (§5) | Task list | ✗ F-01 |
| AC-02 | At the limit | taskTitle (§3) | Success (§5) | Task list | ✗ F-01 |
| AC-02 | Over the limit | TSK-4002 (§5) | Title message (§4) | Title message · API panel | ✗ F-02, F-06 |
| AC-02 | At the limit after removing end spaces | taskTitle trim (§3) | Success (§5) | Counter · Task list | ✗ F-01, F-04 |
| AC-03 | – | taskId (§4) | Task list (§4) | Task list | ✓ |
| AC-04 | Empty | TSK-4001 (§5) | – | – | ✓ |
| AC-04 | Only spaces | TSK-4001 (§5) | – | – | ✓ |
| AC-04 | At the limit | TaskResponse 201 (§4) | – | – | ✓ |
| AC-04 | Over the limit | TSK-4002 (§5) | – | – | ✓ |
| AC-05 | – | TSK-5000, TSK-5030 (§5) | Save message (§4) · Error (§5) | not shown | ✗ F-05 |
| AC-06 | – | TaskListResponse (§4) | Task list (§4) | Task list | ✗ F-01 |
| AC-07 | – | `tasks: []` (§4) | Empty (§5) | Empty text | ✗ F-03 |
| AC-08 | – | TSK-5001, TSK-5031 (§5) | Load message (§4) · Error (§5) | not shown | ✗ F-05 |
| AC-09 | – | Authorization (§3) · owner filter (§7) | Task list (§4) | – | ✓ |
| AC-10 | – | owner filter (§7) | Empty (§5) | Empty text | ✗ F-03 |
| AC-11 | Opens the screen | – | No Permission (§5) | not shown | ✗ F-05 |
| AC-11 | Adds a task without the screen | TSK-4010 (§5) | – | – | ✓ |

**Business rules**

| BR | Rule | Enforced by | Result |
|---|---|---|---|
| BR-01 | Title required | API: taskTitle (§3) · TSK-4001 (§5) · UI: Task title rule (§4) | ✓ |
| BR-02 | Max 100 after trimming | API: taskTitle trim (§3) · UI: Task title rule (§4) | ✗ F-04 |
| BR-03 | Over-limit message | API: TSK-4002 (§5) · UI: Title message (§4) | ✗ F-02 |
| BR-04 | Duplicates allowed | API: taskTitle (§3) · UI: Saving (§5) | ✓ |
| BR-05 | Owner only | API: Authorization (§3) · owner filter (§7) | ✓ |
| BR-06 | Newest first | API: TaskListResponse order (§4) · UI: Task list (§4) | ✗ F-01 |

**Error codes**

| Code | HTTP | Required by | In openapi.yaml | Log point (API §8) | UI state (UI §8) | Result |
|---|---|---|---|---|---|---|
| TSK-4001 | 400 | AC-02, AC-04, BR-01 | ✓ | Request Validation | Error | ✓ |
| TSK-4002 | 400 | AC-02, AC-04, BR-03 | ✓ | Request Validation | Error | ✓ |
| TSK-4010 | 401 | AC-11 | ✓ | Authentication | No Permission | ✓ |
| TSK-5000 | 500 | AC-05 | ✓ | Exception Handling | Error | ✓ |
| TSK-5030 | 503 | AC-05 | ✓ | Database Operations | Error | ✓ |
| TSK-5001 | 500 | AC-08 | ✓ | Exception Handling | Error | ✓ |
| TSK-5031 | 503 | AC-08 | ✓ | Database Operations | Error | ✓ |

## Next step

- **architect-unit-design:** F-01 to F-10

Then re-run ba-unit-readiness.
