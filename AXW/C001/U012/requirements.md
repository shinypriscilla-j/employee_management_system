# View My Profile – Requirements

| Field | Details |
|---|---|
| Unit ID | AXW-C001-U012 |
| Capability | AXW-C001 |
| Source Intent | AXW-C001-U012/intent.md (SoR artifact) |
| Status | success |

## 1. Story

**As a** signed-in user of the application, **I want** to see my profile details (name, email and phone number), **so that** I can check that my information is correct.

## 2. Scope

**In:**
- Providing the signed-in user's own name, email and phone number, and refusing anyone who isn't signed in.
- A read-only My Profile page that shows the three details, with "Not provided" for any detail that has no value.
- An error message with a "Try again" button when the profile can't be loaded, including when no profile record is held for the signed-in user.
- Sending anyone who isn't signed in from My Profile to the login page, then back to My Profile once they have signed in.

**Out:**
- Editing any profile detail.
- A profile photo.
- Any profile detail other than name, email and phone number.
- Viewing another user's profile.
- A link or menu entry that leads to My Profile. The page is reached by its own address.

## 3. Functional Requirements

| ID | Requirement | From |
|---|---|---|
| FR-01 | The system shall provide the signed-in user's own name, email and phone number. | IN-01, BR-01, DEC-01, DEC-05 |
| FR-02 | The system shall refuse a profile request from anyone who isn't signed in. | IN-05, BR-05 |
| FR-03 | The system shall show the signed-in user's name, email and phone number on a read-only My Profile page, with "Not provided" for any detail that has no value. | IN-02, IN-03, BR-02, BR-03, DEC-02, Q-03 |
| FR-04 | The system shall tell the user when their profile can't be loaded and let them try loading it again. | IN-04, BR-04, Q-01, Q-02 |
| FR-05 | The system shall send anyone who isn't signed in from the My Profile page to the login page, and return them to My Profile once they have signed in. | IN-06, BR-05, DEC-03, Q-04 |

## 4. Acceptance Criteria

**Setup**
- User 1 has name "User 1", email user1@example.com and phone number 555-0101.
- User 2 has name "User 2", email user2@example.com and phone number 555-0102.
- The My Profile page labels the details "Name", "Email" and "Phone number".

**AC-01 – Own profile provided (FR-01)**
- Given User 1 is signed in
- When User 1 requests their profile
- Then the name "User 1", the email user1@example.com and the phone number 555-0101 are provided, and none of User 2's details are provided

**AC-02 – Profile request refused when not signed in (FR-02)**
- Given the requester is in the sign-in state below
- When the requester asks for a profile
- Then the outcome for each case below

| Case | Sign-in state | Outcome |
|---|---|---|
| Never signed in | No sign-in | Refused as not signed in |
| Session ended | User 1's session has ended | Refused as not signed in |

No profile details are provided in either case.

**AC-03 – Profile shown on My Profile (FR-03)**
- Given User 1 is signed in and has the details below on file
- When User 1 opens My Profile
- Then the outcome for each case below

| Case | Name on file | Email on file | Phone number on file | Outcome |
|---|---|---|---|---|
| All details held | User 1 | user1@example.com | 555-0101 | Name: User 1 · Email: user1@example.com · Phone number: 555-0101 |
| One detail not held | User 1 | user1@example.com | none | Name: User 1 · Email: user1@example.com · Phone number: Not provided |

Only User 1's own details are shown, never User 2's.

**AC-04 – Details are read-only (FR-03)**
- Given User 1 is signed in and viewing My Profile
- When User 1 tries to change the email user1@example.com
- Then the email can't be changed on the page and still shows user1@example.com

**AC-05 – Profile can't be loaded (FR-04)**
- Given User 1 is signed in and the profile can't be loaded for the reason below
- When User 1 opens My Profile
- Then the outcome for each case below

| Case | Reason | Outcome |
|---|---|---|
| Profile unavailable | The profile can't be retrieved | "Unable to load profile. Please try again." with a "Try again" button |
| No profile record | No profile record is held for User 1 | "Unable to load profile. Please try again." with a "Try again" button |

No name, email or phone number is shown in either case.

**AC-06 – Try again (FR-04)**
- Given User 1 is on My Profile seeing "Unable to load profile. Please try again." and the profile is now in the state below
- When User 1 selects "Try again"
- Then the outcome for each case below

| Case | Profile state | Outcome |
|---|---|---|
| Now available | Can be retrieved | Name: User 1 · Email: user1@example.com · Phone number: 555-0101; the message is gone |
| Still unavailable | Still can't be retrieved | "Unable to load profile. Please try again." with a "Try again" button stays on the page |

**AC-07 – Not signed in, sent to login (FR-05)**
- Given a visitor isn't signed in
- When the visitor opens My Profile
- Then the visitor is sent to the login page and no profile details are shown

**AC-08 – Return to My Profile after signing in (FR-05)**
- Given User 1 was sent from My Profile to the login page
- When User 1 signs in
- Then User 1 lands on My Profile and sees Name: User 1 · Email: user1@example.com · Phone number: 555-0101

## Business Rules

| ID | Rule | Used In |
|---|---|---|
| BR-01 | A user can see only their own profile. | AC-01, AC-03 |
| BR-02 | Profile details are read-only on the My Profile page. | AC-04 |
| BR-03 | A profile detail with no value is shown as "Not provided". | AC-03 |
| BR-04 | If the profile can't be loaded, the page shows "Unable to load profile. Please try again." | AC-05, AC-06 |
| BR-05 | Only a signed-in user can get profile details. Anyone else is refused, and on the page they are sent to the login page. | AC-02, AC-07, AC-08 |

## Dependencies

| Depends On | Provides | Needed For |
|---|---|---|
| Existing login / authentication feature | Identifies the signed-in user, provides the login page, and returns a user to the page they came from after they sign in | FR-01, FR-02, FR-05 |
| Existing user records store | Each user's name, email and phone number | FR-01, FR-03 |

## Clarifications

| ID | Question | Decision and Reason | Affects | Status |
|---|---|---|---|---|
| Q-01 | Does the error message come with a way to retry? | A "Try again" button reloads the profile. The message invites the user to try again, so the page gives them a way to do it. | FR-04, AC-05, AC-06 | Answered |
| Q-02 | What happens when a signed-in user has no profile record? | It is treated like a failed load: "Unable to load profile. Please try again." is shown. There is no profile to show. | AC-05 | Answered |
| Q-03 | What labels does the page show? | "Name", "Email", "Phone number". Testers need exact text to check. | FR-03, AC-03 | Answered |
| Q-04 | Where does a user land after signing in from the redirect? | Back on My Profile, the page they asked for. | FR-05, AC-08 | Answered |
| Q-05 | Is a link or menu entry to My Profile part of this unit? | No. The page is reached by its own address, so the link is in Scope Out. | Scope Out | Answered |
