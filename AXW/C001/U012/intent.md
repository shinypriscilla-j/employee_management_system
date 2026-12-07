# Intent – View My Profile

| Field | Details |
| --- | --- |
| **Unit** | `AXW-C001-U012 – view-my-profile` |
| **Capability** | `AXW-C001` |
| **Lane** | `new-feature` |
| **Type** | `API + UI` |

## User Story

**As a** signed-in user of the application, **I want** to see my profile details (name, email and phone number), **so that** I can check that my information is correct.

## Scope

| ID | In Scope |
| --- | --- |
| IN-01 | A service that returns the signed-in user's own name, email and phone number. |
| IN-02 | A "My Profile" page that shows the signed-in user's name, email and phone number, read-only. |
| IN-03 | The "My Profile" page shows "Not provided" for any of the three fields that has no value. |
| IN-04 | The "My Profile" page shows the message "Unable to load profile. Please try again." when the profile can't be loaded. |
| IN-05 | The service refuses requests from anyone who isn't signed in. |
| IN-06 | Anyone who isn't signed in and opens the "My Profile" page is sent to the login page. |

| ID | Out of Scope |
| --- | --- |
| OUT-01 | Editing any profile detail. |
| OUT-02 | A profile photo. |
| OUT-03 | Any profile field other than name, email and phone number. |
| OUT-04 | Viewing another user's profile. |

## Business Rules

| ID | Rule | Example |
| --- | --- | --- |
| BR-01 | A user can see only their own profile. | User A signs in and opens My Profile. They see A's name, email and phone, never B's. |
| BR-02 | Profile details are read-only on the My Profile page. | The user can read their email but can't change it on the page. |
| BR-03 | A profile field with no value is shown as "Not provided". | A user has no phone number on file. The phone field shows "Not provided". |
| BR-04 | If the profile can't be loaded, the page shows "Unable to load profile. Please try again." | The profile service is unavailable. The user opens My Profile and sees that message. |
| BR-05 | Only a signed-in user can get profile details. Anyone else is refused, and on the page they are sent to the login page. | A user whose session has ended opens My Profile and lands on the login page. |

## Dependencies

| Depends On | Why It Is Needed |
| --- | --- |
| Existing login / authentication feature | It identifies the signed-in user whose profile is returned, and provides the login page that users who aren't signed in are sent to. |
| Existing user records store | It already holds each user's name, email and phone number, which the profile is read from. |

## Decisions

| ID | Question | Decision | By | Date |
| --- | --- | --- | --- | --- |
| DEC-01 | Which business role is the "logged-in user"? | Any signed-in user of the application. | @shinypriscilla-j | 2026-12-07 |
| DEC-02 | What is shown when a profile field has no value? | "Not provided". | @shinypriscilla-j | 2026-12-07 |
| DEC-03 | What happens when someone who isn't signed in opens My Profile? | They are sent to the login page. | @shinypriscilla-j | 2026-12-07 |
| DEC-04 | What is out of scope? | Editing the profile, a profile photo, fields other than name, email and phone, and viewing other users' profiles. | @shinypriscilla-j | 2026-12-07 |
| DEC-05 | What does the feature depend on? | An existing login / authentication feature and an existing user records store that holds name, email and phone. | @shinypriscilla-j | 2026-12-07 |
| DEC-06 | What is the lane? | new-feature: users can't see their profile today. | @shinypriscilla-j | 2026-12-07 |
