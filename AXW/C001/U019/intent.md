# Intent – Book a Meeting Room

| Field | Details |
| --- | --- |
| **Unit** | `AXW-C001-U019 – book-meeting-room` |
| **Capability** | `AXW-C001` |
| **Lane** | `new-feature` |
| **Type** | `API + UI` |

## User Story

**As an** office employee, **I want** to book one of the office's three meeting rooms myself for a date and time, **so that** I can be sure the room is mine without double-bookings or asking the office team.

## Scope

| ID | In Scope |
| --- | --- |
| IN-01 | An employee chooses one of the three meeting rooms: Room A, Room B or Room C. |
| IN-02 | An employee chooses the date, start time and end time of the meeting. |
| IN-03 | An employee enters their name and the number of people attending, without signing in. |
| IN-04 | An employee presses a button to book and straight away sees a confirmation with a booking number and the booking details. |
| IN-05 | When a booking is refused, the employee straight away sees a plain-English message saying why, so they can fix it and try again. |
| IN-06 | When the booking can't be made because of a fault on the office's side, the employee sees a friendly "we couldn't book the room right now, please try again" message, and what they typed is kept. |
| IN-07 | An employee can clear the form and start again. |
| IN-08 | The booking page works on a phone and on a laptop. |
| IN-09 | The booking page can be used with only a keyboard or with a screen reader. |
| IN-10 | All messages are in plain English, with no technical codes. |
| IN-11 | The three rooms and their seat counts are a fixed list that IT maintains: Room A 4 seats, Room B 8 seats, Room C 12 seats. |

| ID | Out of Scope |
| --- | --- |
| OUT-01 | Seeing existing bookings. |
| OUT-02 | Cancelling a booking. |
| OUT-03 | Repeating bookings (e.g. every Monday). |
| OUT-04 | Sign-in, accounts, or checking who someone really is. |
| OUT-05 | Sending emails or calendar invites. |
| OUT-06 | A screen for adding, removing or changing rooms. |

## Business Rules

All examples assume that today is 17 December 2026 and the time is 10:00 am office local time.

| ID | Rule | Example |
| --- | --- | --- |
| BR-01 | **No double-booking.** Two meetings can never be in the same room at overlapping times, even by a few minutes. A meeting may start exactly when the previous one ends. Different rooms never clash. | Room B is booked 18 Dec 10:00–11:00. A request for Room B 11:00–12:00 is booked. A request for Room B 10:30–11:30 is refused: "the room is already booked for part of that time". A request for Room A 10:00–11:00 is booked. |
| BR-02 | **Office hours only.** A meeting must start and end between 9:00 am and 6:00 pm. This applies on every day of the week. | 17:30–18:00 is booked. 17:30–18:30 is refused: outside office hours. A Saturday 10:00–11:00 is booked. |
| BR-03 | **Half-hour slots.** A meeting starts and ends on the hour or the half hour. | 10:00–11:00 is booked. 10:15–11:00 is refused: it must be on the hour or half hour. |
| BR-04 | **End after start.** The end time must be after the start time, so the shortest booking is 30 minutes. | 10:00–10:30 is booked. 10:00–10:00 and 11:00–10:00 are refused. |
| BR-05 | **Three hours at most.** No single booking may be longer than 3 hours. | 09:00–12:00 (exactly 3 hours) is booked. 09:00–12:30 is refused: longer than 3 hours. |
| BR-06 | **Room size.** The number of people must be at least 1 and no more than the room's seats. | Room A with 4 people is booked. Room A with 5 people is refused: Room A holds up to 4 people. 0 people is refused. |
| BR-07 | **Booking window.** A booking can be made for any date from today up to 30 days ahead, inclusive. Past dates are refused. | 16 Jan 2027 is booked. 17 Jan 2027 is refused: more than 30 days ahead. 16 Dec 2026 is refused: the date has passed. |
| BR-08 | **Not already started.** For today, the start time must not be earlier than the current time. A meeting that starts at exactly the current time is allowed. | At 10:00, today 10:00–10:30 is booked. Today 09:30–10:30 is refused: that time has already started. |
| BR-09 | **Office local time.** "Today", "now" and office hours are judged in the office's local time zone, not the time on the employee's device or the server. | An employee whose phone is set to another time zone gets the same result as one in the office. |
| BR-10 | **Name required.** Every booking needs the booker's name. Spaces at the start and end are removed first; the name left must be at least 1 and at most 50 characters. | Name left empty or only spaces is refused: "please enter your name". A 51-character name is refused. |
| BR-11 | **First come, first served.** If two people try to book overlapping times in the same room at the same moment, only one succeeds. The other is told the room is already booked for part of that time. | Priya and Sam both submit Room B 18 Dec 10:00–11:00 at the same moment. One is booked; the other sees that the room is already booked for part of that time. |

## Dependencies

None.

## Decisions

| ID | Question | Decision | By | Date |
| --- | --- | --- | --- | --- |
| DEC-01 | Which time zone decides "today", "already started" and office hours? | The office's local time zone. | `@ArunVijay-VS` | 2026-12-18 |
| DEC-02 | Can a meeting start today at exactly the current half hour? | Yes. A start time equal to the current time is allowed. | `@ArunVijay-VS` | 2026-12-18 |
| DEC-03 | Can rooms be booked on weekends and public holidays? | Yes, on any day of the week, between 9:00 am and 6:00 pm. | `@ArunVijay-VS` | 2026-12-18 |
| DEC-04 | Must the end time be after the start time? | Yes. The shortest booking is 30 minutes; an end time equal to or before the start is refused. | `@ArunVijay-VS` | 2026-12-18 |
| DEC-05 | What are the lane and type? | Lane: new-feature. Type: API + UI. | `@ArunVijay-VS` | 2026-12-18 |
| DEC-06 | What is the other person told when they lose a simultaneous booking (BR-11)? | The same as any overlap: the room is already booked for part of that time (readiness finding F-05). | `@ArunVijay-VS` | 2026-12-18 |
