# Book a Meeting Room – Requirements

| Field | Details |
|---|---|
| Unit ID | AXW-C001-U019 |
| Capability | AXW-C001 |
| Source Intent | AXW-C001-U019/intent.md (SoR artifact) |
| Status | success |

## 1. Story

**As an** office employee, **I want** to book one of the office's three meeting rooms myself for a date and time, **so that** I can be sure the room is mine without double-bookings or asking the office team.

## 2. Scope

**In:**
- Choosing one of the three fixed meeting rooms.
- Requesting a booking with a date, start time, end time, name and number of people, without signing in.
- Checking the request against the booking rules and refusing it with every reason in plain English.
- Never letting two bookings of the same room overlap, including when two requests arrive at the same moment.
- Confirming an accepted booking straight away, with a booking number and the booking details.
- Showing a friendly try-again message when a fault on the office's side stops the booking, keeping what was typed.
- Clearing the form.
- A booking page that works on a phone and on a laptop, and with a keyboard only or a screen reader.

**Out:**
- Seeing existing bookings, which is planned as the next request.
- Cancelling a booking, which is planned as the next request.
- Repeating bookings.
- Sign-in, accounts, or checking who someone really is.
- Emails or calendar invites.
- Adding, removing or changing rooms. IT maintains the room list.

## 3. Functional Requirements

| ID | Requirement | From |
|---|---|---|
| FR-01 | The system shall offer the office's meeting rooms, each with its number of seats, for the employee to choose from. | IN-01, IN-11, Q-08 |
| FR-02 | The system shall let an employee request a booking by giving a room, a date, a start time, an end time, their name and the number of people attending, without signing in, on a phone or a laptop, and using a keyboard only or a screen reader. | IN-02, IN-03, IN-08, IN-09, Q-05 |
| FR-03 | The system shall refuse a booking request that breaks any booking rule, telling the employee every reason it was refused in plain English. | IN-05, IN-10, BR-02, BR-03, BR-04, BR-05, BR-06, BR-07, BR-08, BR-09, BR-10, DEC-01, DEC-02, DEC-03, DEC-04, Q-01, Q-02, Q-03, Q-07 |
| FR-04 | The system shall never let two bookings of the same room overlap in time, including when the requests arrive at the same moment, and shall tell the refused employee that the room is already booked. | IN-05, BR-01, BR-11 |
| FR-05 | The system shall record an accepted booking and straight away show a confirmation with a booking number and the booking details. | IN-04, Q-04 |
| FR-06 | The system shall, when a booking cannot be made because of a fault on the office's side, show a friendly try-again message and keep what the employee typed. | IN-06, IN-10 |
| FR-07 | The system shall let the employee clear the form and start again. | IN-07, Q-04 |

## 4. Acceptance Criteria

**Setup**
- Today is Thursday 17 December 2026, and the time is 10:00 India Standard Time (the office's local time).
- The rooms are Room A (4 seats), Room B (8 seats) and Room C (12 seats).
- Room B is already booked on 18 December 2026 from 10:00 to 11:00. There are no other bookings.
- The employee booking is Employee 1, who has not signed in.

**AC-01 – Rooms offered (FR-01)**
- Given Employee 1 opens the booking page
- When they choose a room
- Then exactly three rooms are offered: Room A (4 seats), Room B (8 seats) and Room C (12 seats)

**AC-02 – Booking confirmed (FR-02, FR-05)**
- Given Employee 1 has not signed in, and Room C is free on 18 December 2026 from 10:00 to 11:00
- When they book Room C for 18 December 2026, 10:00 to 11:00, name "Employee 1", 6 people
- Then they straight away see a confirmation showing a booking number, Room C, 18 December 2026, 10:00, 11:00, Employee 1 and 6 people, and the form is cleared for a new booking

**AC-03 – Booking rules (FR-03)**
- Given Employee 1 has filled in the booking form
- When they press Book
- Then the outcome for each case below

| Case | Room | Date | Start | End | People | Name | Outcome |
|---|---|---|---|---|---|---|---|
| Last half hour of the day | Room C | 18 Dec 2026 | 17:30 | 18:00 | 6 | Employee 1 | Booked |
| Ends after office hours | Room C | 18 Dec 2026 | 17:30 | 18:30 | 6 | Employee 1 | Refused: the meeting must be between 9:00 am and 6:00 pm |
| Starts before office hours | Room C | 18 Dec 2026 | 08:30 | 09:30 | 6 | Employee 1 | Refused: the meeting must be between 9:00 am and 6:00 pm |
| Not on the hour or half hour | Room C | 18 Dec 2026 | 10:15 | 11:00 | 6 | Employee 1 | Refused: the meeting must start and end on the hour or half hour |
| Shortest meeting | Room C | 18 Dec 2026 | 10:00 | 10:30 | 6 | Employee 1 | Booked |
| End equals start | Room C | 18 Dec 2026 | 10:00 | 10:00 | 6 | Employee 1 | Refused: the end time must be after the start time |
| End before start | Room C | 18 Dec 2026 | 11:00 | 10:00 | 6 | Employee 1 | Refused: the end time must be after the start time |
| Exactly 3 hours | Room C | 18 Dec 2026 | 09:00 | 12:00 | 6 | Employee 1 | Booked |
| Longer than 3 hours | Room C | 18 Dec 2026 | 09:00 | 12:30 | 6 | Employee 1 | Refused: a booking can be at most 3 hours |
| People equal to the seats | Room A | 18 Dec 2026 | 10:00 | 11:00 | 4 | Employee 1 | Booked |
| People over the seats | Room A | 18 Dec 2026 | 10:00 | 11:00 | 5 | Employee 1 | Refused: Room A holds up to 4 people |
| No people | Room C | 18 Dec 2026 | 10:00 | 11:00 | 0 | Employee 1 | Refused: at least 1 person must attend |
| Date has passed | Room C | 16 Dec 2026 | 10:00 | 11:00 | 6 | Employee 1 | Refused: that date has passed |
| Last day of the window (30 days ahead) | Room C | 16 Jan 2027 | 10:00 | 11:00 | 6 | Employee 1 | Booked |
| Beyond the window | Room C | 17 Jan 2027 | 10:00 | 11:00 | 6 | Employee 1 | Refused: you can book up to 30 days ahead |
| Today, starting now | Room C | 17 Dec 2026 | 10:00 | 10:30 | 6 | Employee 1 | Booked |
| Today, already started | Room C | 17 Dec 2026 | 09:30 | 10:30 | 6 | Employee 1 | Refused: that time has already started |
| Weekend day | Room C | 19 Dec 2026 (Saturday) | 10:00 | 11:00 | 6 | Employee 1 | Booked |
| Name empty | Room C | 18 Dec 2026 | 10:00 | 11:00 | 6 | (empty) | Refused: please enter your name |
| Name only spaces | Room C | 18 Dec 2026 | 10:00 | 11:00 | 6 | "   " | Refused: please enter your name |
| Name of 50 characters | Room C | 18 Dec 2026 | 10:00 | 11:00 | 6 | a 50-character name | Booked |
| Name of 51 characters | Room C | 18 Dec 2026 | 10:00 | 11:00 | 6 | a 51-character name | Refused: the name can be up to 50 characters |
| Name with spaces around it | Room C | 18 Dec 2026 | 10:00 | 11:00 | 6 | "  Employee 1  " | Booked; the confirmation shows "Employee 1" |

These apply to every row:
- Each "Booked" row is tested on its own, starting from the Setup.
- A refused request books nothing.
- After a refusal, every value Employee 1 entered stays in the form.
- Every message is in plain English, with no technical codes.

**AC-04 – No double-booking (FR-04)**
- Given Room B is booked on 18 December 2026 from 10:00 to 11:00
- When Employee 1 books the room and times below on 18 December 2026, name "Employee 1", 4 people
- Then the outcome for each case below

| Case | Room | Start | End | Outcome |
|---|---|---|---|---|
| Starts as the existing booking ends | Room B | 11:00 | 12:00 | Booked |
| Ends as the existing booking starts | Room B | 09:30 | 10:00 | Booked |
| Overlaps part of the existing booking | Room B | 10:30 | 11:30 | Refused: the room is already booked for part of that time |
| Same slot as the existing booking | Room B | 10:00 | 11:00 | Refused: the room is already booked for part of that time |
| Same slot, different room | Room A | 10:00 | 11:00 | Booked |

After a refusal, the existing booking is unchanged and nothing new is booked.

**AC-05 – Two people book the same slot at the same moment (FR-04)**
- Given Room C is free on 18 December 2026 from 14:00 to 15:00
- When Employee 1 and Employee 2 both press Book for Room C, 18 December 2026, 14:00 to 15:00, at the same moment
- Then exactly one of them sees a confirmation. The other is told the room is already booked for part of that time, and nothing is booked for them.

**AC-06 – Several problems at once (FR-03)**
- Given Employee 1 has filled in Room A, 18 December 2026, 10:15 to 14:00, name "Employee 1", 6 people
- When they press Book
- Then they are refused, and all three reasons are shown together:
  - the meeting must start and end on the hour or half hour
  - a booking can be at most 3 hours
  - Room A holds up to 4 people
- Nothing is booked, and every value entered stays in the form.

**AC-07 – Office time, not device time (FR-03)**
- Given Employee 1's device is set to a time zone where it is 04:30 on 17 December 2026, while it is 10:00 India Standard Time
- When they book Room C for 17 December 2026, 09:30 to 10:30
- Then they are refused with "that time has already started", exactly as an employee in the office would be

**AC-08 – Fault on the office's side (FR-06)**
- Given the booking cannot be recorded because of a fault on the office's side
- When Employee 1 books Room C for 18 December 2026, 10:00 to 11:00, name "Employee 1", 6 people
- Then they see "We couldn't book the room right now, please try again", with no technical codes. Nothing is booked, and every value entered stays in the form.

**AC-09 – Clear the form (FR-07)**
- Given Employee 1 has values in the form and the message below on screen
- When they choose to clear the form
- Then every field is empty, no confirmation or refusal message is shown, and no booking is added or changed

| Case | Message on screen | Outcome |
|---|---|---|
| After a refusal | Refused: Room A holds up to 4 people | Form empty, message removed |
| After a confirmation | Confirmation of a booking in Room C | Form empty, confirmation removed; the booking stays booked |

**AC-10 – Phone and laptop (FR-02)**
- Given Employee 1 opens the booking page on the screen below
- When they make the booking in AC-02
- Then every field and the Book and Clear controls can be seen and used without scrolling sideways, and the booking is confirmed

| Case | Screen width | Outcome |
|---|---|---|
| Smallest phone | 320 px | Usable, no sideways scrolling, booking confirmed |
| Laptop | 1366 px | Usable, no sideways scrolling, booking confirmed |

**AC-11 – Keyboard and screen reader (FR-02)**
- Given Employee 1 uses only a keyboard together with a screen reader
- When they make the booking in AC-02
- Then:
  - every field and the Book and Clear controls can be reached and used by keyboard, in a logical order
  - the screen reader announces each field's label and the confirmation or refusal message when it appears
  - the page meets WCAG 2.1 level AA

**AC-12 – Incomplete form (FR-03)**
- Given Employee 1 has filled in Room C, 18 December 2026, 10:00 to 11:00, name "Employee 1", 6 people, except for what each case below leaves out
- When they press Book
- Then the outcome for each case below

| Case | Left out | Name | Outcome |
|---|---|---|---|
| No room | Room | Employee 1 | Refused: please choose a room, a date, a start time and an end time, and enter the number of people |
| No date | Date | Employee 1 | Refused: please choose a room, a date, a start time and an end time, and enter the number of people |
| No start time | Start time | Employee 1 | Refused: please choose a room, a date, a start time and an end time, and enter the number of people |
| No end time | End time | Employee 1 | Refused: please choose a room, a date, a start time and an end time, and enter the number of people |
| No number of people | Number of people | Employee 1 | Refused: please choose a room, a date, a start time and an end time, and enter the number of people |
| No room and no name | Room | (empty) | Refused, with both reasons shown together: please choose a room, a date, a start time and an end time, and enter the number of people · please enter your name |

These apply to every row: nothing is booked, and every value Employee 1 entered stays in the form.

**AC-13 – Rooms cannot be loaded (FR-01)**
- Given the room list cannot be loaded because of a fault on the office's side
- When Employee 1 opens the booking page
- Then they see "We couldn't load the rooms right now, please try again", with no technical codes, and Book cannot be pressed

## Business Rules

| ID | Rule | Used In |
|---|---|---|
| BR-01 | Two bookings of the same room can never overlap in time; a booking may start exactly when another ends; different rooms never clash. | AC-04, AC-05 |
| BR-02 | A meeting must start and end between 9:00 am and 6:00 pm, on any day of the week. | AC-03 |
| BR-03 | A meeting starts and ends on the hour or half hour. | AC-03, AC-06 |
| BR-04 | The end time must be after the start time; the shortest booking is 30 minutes. | AC-03 |
| BR-05 | A single booking is at most 3 hours. | AC-03, AC-06 |
| BR-06 | The number of people is at least 1 and no more than the room's seats. | AC-03, AC-06 |
| BR-07 | A booking can be made from today up to 30 days ahead, inclusive. | AC-03 |
| BR-08 | For today, the start time must not be earlier than the current time; starting at exactly the current time is allowed. | AC-03, AC-07 |
| BR-09 | "Today", "now" and office hours are judged in India Standard Time (Asia/Kolkata), not the employee's device or the server. | AC-03, AC-07 |
| BR-10 | The booker's name is required, 1 to 50 characters, after removing spaces at the start and end. | AC-03, AC-12 |
| BR-11 | When two requests for overlapping times in the same room arrive at the same moment, only one succeeds; the other is told the room is already booked for part of that time. | AC-05 |

## Clarifications

| ID | Question | Decision and Reason | Affects | Status |
|---|---|---|---|---|
| Q-01 | Which time zone is the office's local time? | India Standard Time (Asia/Kolkata). The office is in India; "today", "now" and office hours are judged in it. | FR-03, AC-03, AC-07, BR-09 | Answered |
| Q-02 | When a request breaks more than one rule, is the employee shown every problem or only the first? | Every problem at once, so they can fix everything in one go. | FR-03, AC-06 | Answered |
| Q-03 | How are spaces in the name treated? | Spaces at the start and end are removed; a name of only spaces counts as empty; the 50-character limit applies after removal. | FR-03, AC-03, BR-10 | Answered |
| Q-04 | What does the confirmation show, what happens to the form after success, and what does clearing do? | The confirmation shows the booking number, room, date, start time, end time, name and number of people. The form clears after a successful booking. Clearing empties every field and removes any confirmation or refusal message. | FR-05, FR-07, AC-02, AC-09 | Answered |
| Q-05 | What measurable targets apply to phone/laptop use and accessibility? | WCAG 2.1 level AA; usable without sideways scrolling from a 320 px-wide screen up to a laptop. | FR-02, AC-10, AC-11 | Answered |
| Q-06 | The unit has 7 FRs, above the guide of about 6. Accept it as one unit? | Accepted. Size was settled at intent, and the FRs are one booking flow. | FR-01 to FR-07 | Answered |
| Q-07 | What is the employee told when the room, date, start time, end time or number of people is missing, and are the other reasons shown too? | "Please choose a room, a date, a start time and an end time, and enter the number of people.", shown together with every other reason that can still be checked (e.g. "Please enter your name."), so every problem is shown at once as in Q-02. | FR-03, AC-12 | Answered |
| Q-08 | What is the employee told when the room list cannot be loaded? | "We couldn't load the rooms right now, please try again.", and Book cannot be pressed until the rooms load. | FR-01, AC-13 | Answered |
