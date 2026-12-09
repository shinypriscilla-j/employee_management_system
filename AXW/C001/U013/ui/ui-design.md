# My Tasks – UI Design Specification

| Field | Details |
|---|---|
| **Project** | `AXW` |
| **Feature** | `Add a Task to My To-Do List (AXW-C001-U013)` |
| **Epic / Ticket** | – |
| **Version** | `v1.0.1` |
| **Status** | `In Review` |
| **UI/UX Designer** | – |
| **Product Owner** | – |
| **Technical Lead** | – |
| **Last Updated** | `2026-12-09` |

---

## 1. Overview

Lets a signed-in user add a task to their own to-do list and see all their saved tasks, newest first, so they can keep track of what they need to do. The user is told when they have no tasks, when a title is refused, when a task can't be saved and when the list can't be loaded. Anyone who isn't signed in is sent to log in.

**Requirements and goals:** [requirements.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U013/requirements.md)
**In scope:** The My Tasks page: loading the user's tasks (FR-03), adding a task (FR-01, FR-02), refusing an invalid title (FR-04), and sending anyone who isn't signed in to login (FR-05).
**Out of scope:** Editing (OUT-01), deleting (OUT-02), completing (OUT-03) or reordering (OUT-04) tasks, due dates (OUT-05), shared lists (OUT-06), and signing in itself (OUT-07).

## 2. Design Reference

| Item | Details |
|---|---|
| **Screens** | [contracts/screens.html](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U013/contracts/screens.html) |
| **Design System / Version** | – |
| **API Documentation** | [api-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U013/api/api-design.md) |

---

## 3. User Flow

**Entry points:** The user opens `/my-tasks` (D-011), or returns there after signing in.
**Exit points:** The user leaves the page, or is sent to the login page when not signed in (AC-11).

```mermaid
flowchart TD
    Entry(["Open My Tasks"]) --> SignedIn{"Signed in"}
    SignedIn -.->|"No (AC-11)"| Login(["Login page"])
    SignedIn -->|"Yes"| Loading["My Tasks loading"]
    Loading -->|"Tasks loaded (AC-06, AC-09)"| List["My Tasks with list"]
    Loading -->|"No tasks (AC-07, AC-10)"| Empty["My Tasks with no tasks message"]
    Loading -.->|"Cannot be loaded (AC-08)"| LoadError["My Tasks with load message"]
    Loading -.->|"Session ended (AC-11)"| Login
    Empty -->|"Add valid title (AC-01)"| List
    List -->|"Add valid or duplicate title (AC-01, AC-03)"| List
    List -.->|"Add invalid title (AC-02)"| TitleError["My Tasks with title message"]
    Empty -.->|"Add invalid title (AC-02)"| TitleError
    TitleError -->|"Add valid title (AC-01)"| List
    List -.->|"Save fails (AC-05)"| SaveError["My Tasks with save message"]
    SaveError -->|"Add again and saved (AC-01)"| List
    List -.->|"Session ended (AC-11)"| Login
    List --> Leave(["Leave the page"])
```

---

## 4. Screen Specifications

### Screen 1 – My Tasks

| Attribute | Details |
|---|---|
| **Purpose** | Show the signed-in user's saved tasks, newest first (FR-03), let them add a task (FR-01, FR-02), refuse an invalid title with the reason (FR-04), and send anyone who isn't signed in to login (FR-05) |
| **Entry Points** | Opening `/my-tasks`, or returning from the login page |
| **Primary Action** | Add a task |
| **Mock-up** | [contracts/screens.html](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U013/contracts/screens.html) – My Tasks |
| **Linked Requirements** | FR-01, FR-02, FR-03, FR-04, FR-05, AC-01 to AC-11 |

#### Content and Components

| Element | Component | Data Source / Field | Behavior / Notes |
|---|---|---|---|
| Heading | Page title | – | "My Tasks" |
| Task title | Text input with visible label "Task title" | Sent as `POST /api/tasks` → `taskTitle` | No character limit on typing, because a 100-character title with spaces at the ends must be accepted (AC-02). Shown only in the Loaded and Empty states (D-014). Cleared after a successful add (AC-01). Keeps the typed title when the save fails (AC-05) |
| Add | Primary button | – | Disabled, with the label "Adding…", while a save is in progress (D-006). Shown with the Task title box |
| Title message | Inline field error, linked to the Task title box | Screen check, or `TSK-4001` / `TSK-4002` `message` | "Task title is required" or "Task title must be 100 characters or fewer" (AC-02, BR-01, BR-03). Cleared when Add is selected again |
| Save message | Inline error message above the list | `TSK-5000`, `TSK-5030`, no network, or no answer within 5 seconds | "Your task could not be saved. Please try again." (AC-05). Cleared when Add is selected again |
| Task list | List | `GET /api/tasks` → `tasks[].taskTitle`; `POST /api/tasks` → `taskTitle` | One row per task, in the order returned, newest first (BR-06, AC-06). A new task goes to the top (AC-01). Duplicates are shown as separate rows (AC-03) |
| No tasks message | Text | `GET /api/tasks` → `tasks` is empty | "You have no tasks yet" (AC-07, AC-10). Removed once a task is added |
| Load message | Inline error message | `TSK-5001`, `TSK-5031`, no network, or no answer within 5 seconds | "Your tasks could not be loaded. Please try again." No tasks are listed (AC-08) |

#### User Actions

| Action | Trigger | Result | API Call |
|---|---|---|---|
| Open My Tasks while signed in | Open `/my-tasks` with a sign-in token | The user's own tasks, newest first (AC-06, AC-09), or "You have no tasks yet" (AC-07, AC-10). Then the Task title box and Add show | `GET /api/tasks` |
| Open My Tasks when the list can't be loaded | Open `/my-tasks`, and `TSK-5001` or `TSK-5031` comes back, there's no network, or there's no answer within 5 seconds | "Your tasks could not be loaded. Please try again." No tasks listed, and no Task title box (AC-08, D-014) | `GET /api/tasks` |
| Add a valid task | Type a title that is 1–100 characters after trimming, and select Add | The saved task appears at the top of the list, the box is cleared, and focus returns to the box (AC-01, AC-02/Spaces at the ends, Shortest, At the limit, At the limit after removing end spaces, AC-03) | `POST /api/tasks` |
| Add an empty or all-spaces title | Select Add with nothing or only spaces in the box | "Task title is required". Nothing is sent or saved, and the list is unchanged (AC-02/Empty, Only spaces) | None (screen check, D-007). `TSK-4001` from the API is shown the same way |
| Add a title over 100 characters | Select Add with over 100 characters after trimming | "Task title must be 100 characters or fewer". Nothing is sent or saved, and the list is unchanged (AC-02/Over the limit) | None (screen check, D-007). `TSK-4002` from the API is shown the same way |
| Add when the task can't be saved | Select Add, and `TSK-5000` or `TSK-5030` comes back, there's no network, or there's no answer within 5 seconds | "Your task could not be saved. Please try again." The title stays in the box, and the list is unchanged (AC-05) | `POST /api/tasks` |
| Open My Tasks when not signed in | Open `/my-tasks` with no sign-in token | Sent to `/login?returnTo=/my-tasks` straight away. No tasks shown (AC-11, D-009) | None |
| Session ended | `TSK-4010` comes back from a load or an add | Sent to `/login?returnTo=/my-tasks`. Nothing is shown or saved (AC-11, D-009) | `GET /api/tasks` or `POST /api/tasks` |

#### Fields and Validation

| Field | Type | Required | Validation Rule | Error Message |
|---|---|---|---|---|
| Task title | text | Yes | Remove spaces at the start and end first (BR-02). Then 1–100 characters (BR-01, BR-03). The same rule as `CreateTaskRequest.taskTitle` | Empty or only spaces: "Task title is required". Over 100 characters: "Task title must be 100 characters or fewer" |

---

## 5. UI States and Behavior

| State | Trigger | What the User Sees | Applies to Screen(s) |
|---|---|---|---|
| **Loading** | `GET /api/tasks` in progress on open | The heading and "Loading your tasks…". No list, and no Task title box (D-014) | Screen 1 |
| **Empty** | `200` with no tasks (AC-07, AC-10) | "You have no tasks yet", with the Task title box and Add | Screen 1 |
| **Error** | Load: `TSK-5001`, `TSK-5031`, no network or no answer within 5 seconds (AC-08). Save: `TSK-5000`, `TSK-5030`, no network or no answer within 5 seconds (AC-05). Title: the screen check, `TSK-4001` or `TSK-4002` (AC-02) | Load: "Your tasks could not be loaded. Please try again.", no tasks, no Task title box. Save: "Your task could not be saved. Please try again." above the list, the title kept, focus on the Task title box. Title: the field message under the box, focus on the box | Screen 1 |
| **Success** | `200` with tasks (AC-06, AC-09), or `201` after Add (AC-01, AC-03) | The tasks, newest first. After Add, the new task at the top, the box cleared and focused | Screen 1 |
| **Saving** | `POST /api/tasks` in progress | Add disabled, with the label "Adding…". The typed title stays in the box (D-006) | Screen 1 |
| **Partial Data** | N/A – a task always has both `taskId` and `taskTitle` | – | – |
| **No Permission** | No sign-in token, or `TSK-4010` comes back (AC-11) | Sent to `/login?returnTo=/my-tasks`. No tasks shown | Screen 1 |

### Edge Cases

| Case | Expected Behavior |
|---|---|
| Add clicked several times quickly | Only one save, because Add is disabled while a save is in progress (D-006) |
| Exactly 100 characters, or 100 characters with spaces at the ends | Saved without the spaces (AC-02/At the limit, At the limit after removing end spaces) |
| 101 characters | Refused on the screen before any call (AC-02/Over the limit) |
| A very long title in the list | Wraps onto the next line and is never cut off |
| Many tasks | All shown in one list. The page scrolls (D-012) |
| The session ends while the page is open | The next add returns `TSK-4010` → sent to `/login?returnTo=/my-tasks` (AC-11) |

---

## 6. Responsive Behavior

| Breakpoint | Width | Layout Changes |
|---|---|---|
| Mobile | < 600px | Single column, full width with side margins. Add sits under the Task title box at full width |
| Tablet | 600–1023px | As desktop |
| Desktop | ≥ 1024px | Single column, centred, max width 600px. Add sits beside the Task title box |

---

## 7. Accessibility

N/A – because accessibility is set at project level, not per unit.

## 8. API Dependencies

| Method | Endpoint | Used by Screen | Purpose | UI Handling on Failure |
|---|---|---|---|---|
| `GET` | `/api/tasks` | Screen 1 | Load the signed-in user's tasks, newest first (FR-03, FR-05) | `TSK-4010` → send to `/login?returnTo=/my-tasks`, no message (AC-11). `TSK-5001`, `TSK-5031`, no network or no answer within 5 seconds → "Your tasks could not be loaded. Please try again.", no tasks, no Task title box, focus on the message (AC-08) |
| `POST` | `/api/tasks` | Screen 1 | Add a task (FR-01, FR-02, FR-04) | `TSK-4001` → "Task title is required" (AC-02). `TSK-4002` → "Task title must be 100 characters or fewer" (AC-02). For both, focus goes to the Task title box. `TSK-4010` → send to `/login?returnTo=/my-tasks` (AC-11). `TSK-5000`, `TSK-5030`, no network or no answer within 5 seconds → "Your task could not be saved. Please try again.", the title kept, the list unchanged, focus on the Task title box (AC-05) |

---

## 9. Assumptions, Decisions and Open Questions

### Assumptions

None.

### Decisions

| ID | Decision | Rationale | Decided By | Date |
|---|---|---|---|---|
| D-001 | REST, JSON over HTTPS, built in Python, called with a JWT bearer token from the existing login feature | Same stack and sign-in as earlier units | @shinypriscilla-j | 2026-12-09 |
| D-002 | Two operations: `POST /api/tasks` (add) and `GET /api/tasks` (list) | The add path is from the original specification. The list is needed for FR-03 | @shinypriscilla-j | 2026-12-09 |
| D-003 | The request is `CreateTaskRequest` with `taskTitle`. The responses are `TaskResponse` (`taskId`, `taskTitle`) and `TaskListResponse` (`tasks`). The server trims the title | Fields named for what they hold. AC-04 needs the ID and title back | @shinypriscilla-j | 2026-12-09 |
| D-004 | Error codes use the prefix `TSK`: `TSK-4001`, `TSK-4002`, `TSK-4010`, `TSK-5000`, `TSK-5001`, `TSK-5030`, `TSK-5031` | Tasks. Kept apart from other units' codes, and permanent once stored | @shinypriscilla-j | 2026-12-09 |
| D-005 | `taskId` is an increasing whole number assigned by the store. Newest first means highest `taskId` first | Stable order with no ties and no stored creation time (BR-06) | @shinypriscilla-j | 2026-12-09 |
| D-006 | Add is disabled while a save is in progress | Stops a double click saving two tasks, because duplicates are allowed (BR-04) | @shinypriscilla-j | 2026-12-09 |
| D-007 | The screen checks the title with the same rule before calling the API, and the API checks it again | AC-02 is met with no call. AC-04 is met at the API | @shinypriscilla-j | 2026-12-09 |
| D-008 | The page waits up to 5 seconds for a save or load, then shows the AC-05 or AC-08 message | The user must not wait indefinitely. Same as U011 and U012 | @shinypriscilla-j | 2026-12-09 |
| D-009 | Someone who isn't signed in is sent to `/login?returnTo=/my-tasks` | Meets AC-11 through the existing login page. Same as U012 | @shinypriscilla-j | 2026-12-09 |
| D-010 | Tasks are kept in a new tasks table in the existing user records store, filtered by the owner user id | Answer to the design question | @shinypriscilla-j | 2026-12-09 |
| D-011 | The page address is `/my-tasks` | Answer to the design question | @shinypriscilla-j | 2026-12-09 |
| D-012 | `GET /api/tasks` returns every task in one response, with no paging | Answer to the design question. FR-03 says all saved tasks | @shinypriscilla-j | 2026-12-09 |
| D-013 | Superseded 2026-12-09: Screens and Mock-up now link `contracts/screens.html`. Was: the mock-up link stays a placeholder until `contracts/screens.html` is stored | The mock-up was stored | @shinypriscilla-j | 2026-12-09 |
| D-014 | The Task title box and Add show only once the list has loaded or the empty message shows | A task is never added to a list that failed to load or is still loading | @shinypriscilla-j | 2026-12-09 |

### Open Questions

None.
