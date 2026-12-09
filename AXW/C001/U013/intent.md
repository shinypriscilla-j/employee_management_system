# Intent – Add a Task to My To-Do List

| Field | Details |
| --- | --- |
| **Unit** | `AXW-C001-U013 – add-todo-task` |
| **Capability** | `AXW-C001` |
| **Lane** | `new-feature` |
| **Type** | `API + UI` |

## User Story

**As a** signed-in user, **I want** to add a task to my to-do list, **so that** I can keep track of what I need to do.

## Scope

| ID | In Scope |
| --- | --- |
| IN-01 | A signed-in user can enter a task title in a text box and add it to their own to-do list with an "Add" button. |
| IN-02 | A newly added task is saved and is given an ID that identifies it. |
| IN-03 | A newly added task appears in the user's list once it has been saved. |
| IN-04 | When the user opens the to-do list screen, it shows all the tasks they have saved, including ones from earlier visits. |
| IN-05 | Each user sees and adds tasks only in their own list, never in another user's list. |
| IN-06 | An empty or over-long title is rejected with a message, and nothing is saved. |

| ID | Out of Scope |
| --- | --- |
| OUT-01 | Editing a task. |
| OUT-02 | Deleting a task. |
| OUT-03 | Marking a task as complete. |
| OUT-04 | Reordering tasks. |
| OUT-05 | Due dates on tasks. |
| OUT-06 | A shared list used by more than one user. |
| OUT-07 | Signing in and user accounts. These are provided by the existing login. |

## Business Rules

| ID | Rule | Example |
| --- | --- | --- |
| BR-01 | A task title is required. If the title is empty or contains only spaces, the message "Task title is required" appears and nothing is saved. | A title of `"   "` shows "Task title is required", and the list does not change. |
| BR-02 | A task title can be at most 100 characters, counted after spaces at the start and end are removed. | `"  Buy milk  "` is saved as `"Buy milk"` (8 characters). A title of exactly 100 characters is accepted. |
| BR-03 | If the title is longer than 100 characters, the message "Task title must be 100 characters or fewer" appears and nothing is saved. When the title is sent straight to the system without the screen, it is rejected as a bad request. | A 101-character title shows the message and is not saved. |
| BR-04 | Duplicate task titles are allowed. | Adding "Buy milk" twice gives two separate tasks, each with its own ID. |
| BR-05 | A task belongs to the user who added it. | A task Alice adds appears only in Alice's list, not in Bob's. |

## Dependencies

| Depends On | Why It Is Needed |
| --- | --- |
| Existing user login (sign-in) | Each list belongs to a signed-in user, so the system has to know who the user is before it can save or show their tasks. |

## Decisions

| ID | Question | Decision | By | Date |
| --- | --- | --- | --- | --- |
| DEC-01 | Whose list is it? | Each signed-in user has their own private list. Login already exists. | @shinypriscilla-j | 2026-12-09 |
| DEC-02 | Which tasks does the list show? | All saved tasks, shown when the screen opens, including ones from earlier visits. Loading them is in scope. | @shinypriscilla-j | 2026-12-09 |
| DEC-03 | Does a title of only spaces count as empty, and do spaces at the ends count towards the limit? | A title of only spaces counts as empty. Spaces at the start and end are removed before the 100-character limit is checked. | @shinypriscilla-j | 2026-12-09 |
| DEC-04 | What does the user see if the title is over 100 characters? | The message "Task title must be 100 characters or fewer" appears, and nothing is saved. | @shinypriscilla-j | 2026-12-09 |
| DEC-05 | Are duplicate titles allowed, and what is out of scope? | Duplicate titles are allowed. Editing, deleting, completing, reordering and due dates are out of scope. | @shinypriscilla-j | 2026-12-09 |
