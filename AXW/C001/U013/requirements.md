# Add a Task to My To-Do List – Requirements

| Field | Details |
|---|---|
| Unit ID | AXW-C001-U013 |
| Capability | AXW-C001 |
| Source Intent | AXW-C001-U013/intent.md (SoR artifact) |
| Status | success |

## 1. Story

**As a** signed-in user, **I want** to add a task to my to-do list, **so that** I can keep track of what I need to do.

## 2. Scope

**In:** Adding a task with a title to the signed-in user's own list. Checking that the title is present and no longer than 100 characters. Showing the user's saved tasks, newest first, both when the screen opens and straight after a task is added. Telling the user when there are no tasks, when a task can't be saved and when the list can't be loaded. Refusing anyone who isn't signed in.

**Out:** Editing, deleting, completing or reordering tasks. Due dates. Shared lists. Signing in and user accounts, which the existing sign-in provides.

## 3. Functional Requirements

| ID | Requirement | From |
|---|---|---|
| FR-01 | The system shall save a task with the title the signed-in user enters, give it its own ID, and keep it in that user's list. | IN-01, IN-02, BR-02, BR-04, Q-03, Q-04 |
| FR-02 | The system shall show a newly saved task in the user's list as soon as it is saved. | IN-03, BR-06, Q-01 |
| FR-03 | The system shall show all of the user's saved tasks, newest first, when the user opens the to-do list screen. | IN-04, DEC-02, BR-06, Q-01, Q-02, Q-04 |
| FR-04 | The system shall refuse a task whose title is empty, contains only spaces, or is longer than 100 characters, tell the user why, and save nothing. | IN-06, BR-01, BR-02, BR-03, DEC-03, DEC-04 |
| FR-05 | The system shall let a user see and add tasks only in their own list, and shall refuse anyone who is not signed in. | IN-05, BR-05, DEC-01, Q-05 |

## 4. Acceptance Criteria

**Setup**
- User 1 and User 2 are existing users of the existing sign-in.
- Unless an AC says otherwise, User 1 is signed in and is on the to-do list screen.

**AC-01 – Add a valid task (FR-01, FR-02)**
- Given User 1's list contains the task "Pay rent"
- When User 1 types "Buy milk" in the text box and selects Add
- Then "Buy milk" is saved with its own ID and appears at the top of the list, above "Pay rent", and the text box is cleared

**AC-02 – Title checks on the screen (FR-01, FR-04)**
- Given User 1's list contains the task "Pay rent"
- When User 1 types the title below and selects Add
- Then the outcome for each case below

| Case | Title entered | Outcome |
|---|---|---|
| Empty | "" (nothing) | The message "Task title is required" appears. Nothing is saved. |
| Only spaces | "   " (3 spaces) | The message "Task title is required" appears. Nothing is saved. |
| Spaces at the ends | "  Buy milk  " | Saved as "Buy milk" and shown at the top of the list. |
| Shortest | "A" (1 character) | Saved and shown at the top of the list. |
| At the limit | 100 characters | Saved and shown at the top of the list. |
| Over the limit | 101 characters | The message "Task title must be 100 characters or fewer" appears. Nothing is saved. |
| At the limit after removing end spaces | 100 characters with 2 spaces at the start and 2 at the end (104 typed) | Saved as the 100 characters, without the spaces, and shown at the top of the list. |

When a title is refused, the list still shows only "Pay rent".

**AC-03 – Duplicate title (FR-01)**
- Given User 1's list contains the task "Buy milk"
- When User 1 adds the title "Buy milk"
- Then a second "Buy milk" task is saved with a different ID, and both tasks are shown in the list

**AC-04 – Title checks when the title is sent to the system without the screen (FR-04)**
- Given User 1 is signed in
- When the title below is sent to the system as a new task for User 1, without using the screen
- Then the outcome for each case below

| Case | Title sent | Outcome |
|---|---|---|
| Empty | "" (nothing) | Refused as an invalid request. Nothing is saved. |
| Only spaces | "   " (3 spaces) | Refused as an invalid request. Nothing is saved. |
| At the limit | 100 characters | Saved. The saved task is returned with its ID and title. |
| Over the limit | 101 characters | Refused as an invalid request. Nothing is saved. |

**AC-05 – Task can't be saved (FR-01)**
- Given the system cannot save tasks at the moment, and User 1's list contains "Pay rent"
- When User 1 types "Buy milk" and selects Add
- Then the message "Your task could not be saved. Please try again." appears, "Buy milk" stays in the text box, and the list still shows only "Pay rent"

**AC-06 – Saved tasks shown newest first when the screen opens (FR-03)**
- Given on an earlier visit User 1 added "Pay rent" and then "Buy milk"
- When User 1 opens the to-do list screen
- Then the list shows "Buy milk" first, then "Pay rent"

**AC-07 – No tasks yet (FR-03)**
- Given User 1 has no saved tasks
- When User 1 opens the to-do list screen
- Then the message "You have no tasks yet" is shown, and no tasks are listed

**AC-08 – Tasks can't be loaded (FR-03)**
- Given the system cannot load tasks at the moment
- When User 1 opens the to-do list screen
- Then the message "Your tasks could not be loaded. Please try again." is shown, and no tasks are listed

**AC-09 – A user sees only their own tasks (FR-05)**
- Given User 1 has the task "Buy milk", and User 2 has the task "Call plumber"
- When User 1 opens the to-do list screen
- Then the list shows "Buy milk" and does not show "Call plumber"

**AC-10 – A new task is added only to its owner's list (FR-05)**
- Given User 1 has just added the task "Buy milk", and User 2 has no tasks
- When User 2 opens the to-do list screen
- Then User 2 sees "You have no tasks yet", and "Buy milk" is not shown

**AC-11 – Someone who isn't signed in is refused (FR-05)**
- Given the person is not signed in
- When they take the action below
- Then the outcome for each case below

| Case | Action | Outcome |
|---|---|---|
| Opens the screen | Opens the to-do list screen | Refused and sent to the existing sign-in. No tasks are shown. |
| Adds a task without the screen | Sends the title "Buy milk" to the system as a new task | Refused and sent to the existing sign-in. Nothing is saved. |

## Business Rules

| ID | Rule | Used In |
|---|---|---|
| BR-01 | A task title is required. A title that is empty or contains only spaces is refused with "Task title is required". | AC-02, AC-04 |
| BR-02 | A task title can be at most 100 characters, counted after spaces at the start and end are removed. The spaces are not saved. | AC-02, AC-04 |
| BR-03 | A title longer than 100 characters is refused with "Task title must be 100 characters or fewer" on the screen, and as an invalid request when it is sent without the screen. | AC-02, AC-04 |
| BR-05 | A task belongs to the user who added it, and only that user sees it. | AC-09, AC-10 |
| BR-06 | Tasks are listed newest first. | AC-01, AC-02, AC-06 |

## Dependencies

| Depends On | Provides | Needed For |
|---|---|---|
| Existing user sign-in | Who the signed-in user is, and the sign-in page that people who aren't signed in are sent to | FR-01, FR-03, FR-05 |

## Clarifications

| ID | Question | Decision and Reason | Affects | Status |
|---|---|---|---|---|
| Q-01 | What order are tasks shown in? | Newest first, so a new task appears at the top of the list (@shinypriscilla-j). | FR-02, FR-03, AC-01, AC-02, AC-06 | Answered |
| Q-02 | What does the screen show when the user has no tasks yet? | The message "You have no tasks yet" (@shinypriscilla-j). | FR-03, AC-07, AC-10 | Answered |
| Q-03 | What happens to the text box after a task is added? | It is cleared, ready for the next task (@shinypriscilla-j). | FR-01, AC-01 | Answered |
| Q-04 | What happens if a task can't be saved or the list can't be loaded? | If saving fails: "Your task could not be saved. Please try again.", and the typed title stays in the box. If loading fails: "Your tasks could not be loaded. Please try again." (@shinypriscilla-j). | FR-01, FR-03, AC-05, AC-08 | Answered |
| Q-05 | What happens if someone who isn't signed in opens the screen or tries to add a task? | They are refused and sent to the existing sign-in. Nothing is saved or shown (@shinypriscilla-j). | FR-05, AC-11 | Answered |
