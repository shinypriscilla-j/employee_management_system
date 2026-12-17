# UI Tasks — Date-of-Birth Age Eligibility Checker

| | |
|---|---|
| **Project** | AXW — axworks3 |
| **Capability** | AXW-C001 — Features |
| **Unit** | AXW-C001-U018 — dob-age-eligibility-checker |
| **Story** | As a member of the public, I want to enter my date of birth and have my age worked out for me, so that I can find out accurately whether I meet the minimum voting age of 18 without having to calculate my age myself, while still being able to enter my age directly if I prefer (requirements § 1) |
| **Type** | API + UI — the API side is in api-tasks.md |
| **Repo** | ArunVijay-VS/voting_check_ui @ AXW-C001-U018-ui · layout not recorded — Files name the component only |
| **Depends on units** | AXW-C001-U017 — the existing age-entry screen (SCR-01) and its age check (handed-off) |
| **Built from** | requirements.md (049438d) · ui-design.md (v1.1.0, 6334dc3) · contracts/screens.html (18bc8f9) · api-design.md (v1.0.0, 8d4980d, this unit) |
| **Status** | Approved |
| **Approved by** | @ArunVijay-VS, 2026-12-17 |

## Summary

Adds a separate date-of-birth screen at `/date-of-birth` and links it both ways with the unchanged age-entry screen at `/`.
8 development and 3 end-to-end tasks in 5 stages. Nothing blocked.
Size: warning — 31 decision-table rows across the unit's ACs (above about 15); 13 development tasks and 5 error codes pass.

> **How to read this.** Work the phases in order. Development tasks are one commit each, with Build and Unit test
> to tick; end-to-end tasks have Write and Run. Tasks in the same stage can run in parallel. Code review and
> Shoulder check are done once, for the whole unit.

## Build order

| Stage | Tasks |
|---|---|
| 1 | F01 · F02 |
| 2 | F03 · E01 |
| 3 | F04 · F05 · F06 · F07 · F08 |
| 4 | E02 |
| 5 | E03 |

## Error codes

As in api-tasks.md § Error codes.

## Not needed for this unit

- No Permission state — N/A, every member of the public may use both screens (UI § 5).
- Partial Data and Empty states — N/A, a check answers all or nothing (UI § 5).

## 1 · Development

#### F01 Call the date-of-birth check with the device's local date, within 10 seconds
**Depends on:** api-tasks B04
**Covers:** FR-02, FR-04, AC-03, AC-07, BR-03, AEC-4003, AEC-4004, AEC-4005, AEC-4006, AEC-5000
**Source:** UI § 4 Screen 2 User Actions, § 8 · API § 2–5
**Files:** the UI's API client service

- [ ] **Build**
  - `POST /date-of-birth-eligibility-checks` with `dateOfBirth` and `localDate` = the device's local date, both `YYYY-MM-DD`.
  - `200` → `calculatedAge`, `ageRequirementStatus`, `ageRequirementMessage`.
  - `AEC-4003`, `AEC-4004`, `AEC-4005` → a field refusal carrying the response's `error.message`.
  - `AEC-4006`, `AEC-5000`, a network failure, or no answer within 10 seconds → "could not check" (D-004).
  - A running call can be cancelled; a cancelled call reports nothing.
- [ ] **Unit test** — the API client's unit-test file
  - Each outcome in Build → returned as stated.
  - Device local date 2026-12-16 while UTC is 2026-12-15 → `localDate` sent is 2026-12-16 (AC-03).
  - Answer at 9.9 s → used; no answer at 10 s → could not check.

#### F02 Open the right screen from the address and link the two screens
**Depends on:** none
**Covers:** FR-06, FR-07, AC-10, AC-11
**Source:** UI § 3, § 4 Screen 1, D-006
**Files:** the app's root component; SCR-01 age-entry screen component

- [ ] **Build**
  - `/` shows the existing age-entry screen, otherwise unchanged (FR-06).
  - `/date-of-birth` shows the date-of-birth screen.
  - The screen is chosen from the URL path; no router library is added (D-006).
  - Age-entry screen: link "Check using your date of birth instead" below the card, to `/date-of-birth`.
  - Date-of-birth screen: link "Enter your age instead" below the card, to `/`.
  - Following either link opens the other screen in its starting state: field empty, no result or outcome (AC-11).
  - Tab title on the date-of-birth screen is "Check using your date of birth".
- [ ] **Unit test** — the root component's unit-test file
  - Each path in Build → its screen.
  - Each link → its destination path.

#### F03 Show the date-of-birth screen and its age, result and message
**Depends on:** F01, F02
**Covers:** FR-01, FR-02, AC-01, AC-02, BR-09, BR-11
**Source:** UI § 4 Screen 2 Content and Components, User Actions · contracts/screens.html
**Files:** a new date-of-birth screen component

- [ ] **Build**
  - h1 "Check using your date of birth"; date field labelled "Your date of birth": a picker that also allows typing.
  - Buttons Check Eligibility (primary) and Clear (secondary); Enter in the field does the same as Check Eligibility.
  - A valid date → calls F01 and shows the result in a result area; the date stays in the field; no error shown.
  - Age as "Your age: <calculatedAge>".
  - `MET` → "Requirement met", `NOT_MET` → "Requirement not met", each with its icon and text, never colour alone.
  - Message: the response's `ageRequirementMessage`, shown as received (BR-09, BR-11).
- [ ] **Unit test** — the date-of-birth screen's unit-test file
  - With F01 stubbed: a `MET` and a `NOT_MET` answer → shown as stated in Build.

#### F04 Refuse a not-valid date of birth on the screen without calling the API
**Depends on:** F03
**Covers:** FR-03, AC-04, BR-04, BR-06, BR-07, BR-10, AEC-4003, AEC-4004, AEC-4005
**Source:** UI § 4 Screen 2 Fields and Validation, D-003
**Files:** the date-of-birth screen component; a date-of-birth validation helper

- [ ] **Build**
  - Checked against the device's local date, in this order.
  - Nothing entered → the `AEC-4003` message under the field.
  - Incomplete or not a real calendar date (29 February only in a leap year) → the `AEC-4004` message (BR-04).
  - An incomplete or impossible typed date counts as not valid, not empty.
  - Later than today → the `AEC-4005` message (BR-06).
  - Age above 120 → the `AEC-4004` message (BR-07).
  - On any refusal: no API call, no age or result, entered value kept, focus moves to the field.
- [ ] **Unit test** — the validation helper's unit-test file
  - Each rule in Build → its message.
  - On 2026-12-15: 1905-12-16 accepted, 1905-12-15 refused; 2026-12-15 accepted, 2026-12-16 refused.

#### F05 Show loading, and clear or drop the result when asked
**Depends on:** F03
**Covers:** FR-05, AC-08, AC-09
**Source:** UI § 4 Screen 2 User Actions, § 5 Loading, Initial, Edge Cases
**Files:** the date-of-birth screen component

- [ ] **Build**
  - While a check runs: Check Eligibility disabled and labelled "Checking…"; field, Clear and link stay usable; further presses ignored.
  - Changing the field while a result is shown removes the age, result and message; nothing new until Check Eligibility (AC-09).
  - A field error or could-not-check message stays when the field changes, until Check Eligibility or Clear.
  - Clear empties the field and removes every age, result, field error and could-not-check message; focus moves to the field (AC-08).
  - Changing the field, Clear, or leaving by the link while a check runs → the late answer is discarded.
- [ ] **Unit test** — the date-of-birth screen's unit-test file
  - Each behaviour in Build → as stated.
  - Answer arriving after Clear → screen stays cleared.

#### F06 Show the backend's refusal under the field, or the could-not-check message
**Depends on:** F03
**Covers:** FR-04, AC-06, AC-07, AEC-4003, AEC-4004, AEC-4005, AEC-4006, AEC-5000
**Source:** UI § 8 UI Handling on Failure, § 5 Error – field, Error – could not check
**Files:** the date-of-birth screen component

- [ ] **Build**
  - On `AEC-4003`, `AEC-4004` or `AEC-4005`: the response's `error.message` under the field; focus moves to the field.
  - On `AEC-4006`, `AEC-5000`, network failure or no answer within 10 seconds: the `AEC-5000` message in an alert area; focus stays on Check Eligibility.
  - In every case the date stays in the field and no age or result is shown.
- [ ] **Unit test** — the date-of-birth screen's unit-test file
  - Each code and failure in Build → its message, place and focus, with F01 stubbed.

#### F07 Lay out both screens for mobile, tablet and desktop
**Depends on:** F03
**Covers:** FR-01, FR-07
**Source:** UI § 6
**Files:** the date-of-birth screen's stylesheet; SCR-01 stylesheet (link only)

- [ ] **Build**
  - Below 600px: single column; full-width field; buttons stacked full width, Check Eligibility first; link below the card.
  - 600px and up: one centred card up to 480px wide; buttons side by side; link below the card.
- [ ] **Unit test** — the date-of-birth screen's unit-test file
  - At 599px and 600px → layout as stated.

#### F08 Meet WCAG 2.2 AA on the date-of-birth screen and the new link
**Depends on:** F03
**Covers:** FR-01, FR-02, FR-04, FR-07
**Source:** UI § 7
**Files:** the date-of-birth screen component and stylesheet

- [ ] **Build**
  - The field has a visible label; its error is linked to it and it is marked invalid while an error shows.
  - Age, status and message sit in a polite live region; the could-not-check message in an assertive one.
  - Result and error icons are decorative and hidden from screen readers.
  - Focus order: date field → Check Eligibility → Clear → link; the focus indicator is visible.
  - Buttons and links have at least a 44×44px target; text and controls at 4.5:1 or better.
  - No animations.
- [ ] **Unit test** — the date-of-birth screen's unit-test file
  - Each item in Build → present in the rendered screen.

## 2 · Unit test

- [ ] The full unit-test suite passes in one run.

## 3 · Code review

| # | Check | Source | ✓ |
|---|---|---|---|
| 1 | The date-of-birth screen shows the content, components and link listed, and the age-entry screen gains only its link | UI § 4 · contracts/screens.html | [ ] |
| 2 | Every message is the one its code or field rule names, shown where the design says | UI § 4 Fields, § 8 · api-tasks.md Error codes | [ ] |
| 3 | Every state is built: Initial, Loading, Error – field, Error – could not check, Success | UI § 5 | [ ] |
| 4 | The screen calls only `POST /date-of-birth-eligibility-checks`, sending `dateOfBirth` and the device's `localDate` | UI § 8 · API § 2–3 | [ ] |
| 5 | The two screens are chosen by path with no router library, and each links to the other | UI § 3, D-006 | [ ] |
| 6 | Every ticked accessibility item is met | UI § 7 | [ ] |
| 7 | Nothing out of scope is built: no other change to the age-entry check, nothing stored, both checks never on one screen | requirements § 2 Out | [ ] |
| 8 | Every Development task has its unit tests in the same commit | § 1 | [ ] |

**Reviewed by:** — · **Date:** —

## 4 · UI end-to-end

#### E01 End-to-end fixtures
**Depends on:** F01
**Covers:** AC-01–AC-11
**Source:** requirements § 4 Setup
**Files:** the UI end-to-end fixture file

- [ ] **Write**

  | Fixture | State | Used by |
  |---|---|---|
  | Public visitor | No sign-in; nothing stored between checks | All |
  | Local date | Browser clock 2026-12-15 | AC-01, AC-04, AC-06–AC-11 |
  | 29 February dates | Browser clock 2026-02-28, then 2026-03-01 | AC-02 |
  | Local date ahead of UTC | Browser local date 2026-12-16 while UTC is 2026-12-15 | AC-03 |
  | Date-of-birth API | Running service from api-tasks.md, or a stub returning its contract answers | AC-01–AC-04, AC-08, AC-09 |
  | Refusing API | Stub answering 2008-12-15 with `400` `AEC-4004` | AC-06 |
  | Unreachable API | Stub with no answer | AC-07, AC-08/After the check could not be done |
  | Age-entry API | The existing age check from AXW-C001-U017 | AC-10 |

- [ ] **Run** — every end-to-end test starts from exactly these facts.

#### E02 End-to-end — Age-entry screen
**Depends on:** F02, E01
**Covers:** FR-06, FR-07, AC-10, AC-11
**Source:** UI § 4 Screen 1 · requirements § 4 AC-10, AC-11
**Files:** the age-entry screen's end-to-end test file

- [ ] **Write** — **Given** the age-entry screen at `/`, **when** the age below is entered and Check pressed (AC-10); the outcome is exactly as before this change:

  | Age entered | Outcome | Covers |
  |---|---|---|
  | 18 | "You are eligible to vote." | AC-10/Eligible age |
  | 17 | "You are not eligible to vote." | AC-10/Below eligible age |
  | (nothing) | "Please enter your age." | AC-10/Blank |
  | 0 | "Please enter a valid age between 1 and 120." | AC-10/Below lowest valid age |
  | 121 | "Please enter a valid age between 1 and 120." | AC-10/Above highest valid age |

  | Case | Given | When | Then | Covers |
  |---|---|---|---|---|
  | Link to date of birth | Age-entry screen | Follow "Check using your date of birth instead" | Date-of-birth screen opens, field empty, no result | AC-11/From age entry |
  | Link by keyboard | Age-entry screen | Tab to the link, press Enter | Same as above | AC-11, UI § 7 |

- [ ] **Run** — all pass.

#### E03 End-to-end — Date-of-birth screen
**Depends on:** F03, F04, F05, F06, F07, F08, E01
**Covers:** FR-01, FR-02, FR-03, FR-04, FR-05, FR-07, AC-01, AC-02, AC-03, AC-04, AC-06, AC-07, AC-08, AC-09, AC-11
**Source:** UI § 4 Screen 2, § 5, § 7 · requirements § 4
**Files:** the date-of-birth screen's end-to-end test file

- [ ] **Write** — **Given** the date-of-birth screen at `/date-of-birth` on local date 2026-12-15, **when** the date below is entered and Check Eligibility pressed (AC-01); the date stays, no error shows, and no text says "eligible to vote":

  | Date of birth | Shown | Covers |
  |---|---|---|
  | 2001-06-15 | Your age: 25 · Requirement met · its message | AC-01/Aged 25 |
  | 2008-12-15 | Your age: 18 · Requirement met · its message | AC-01/18th birthday is today |
  | 2008-12-16 | Your age: 17 · Requirement not met · its message | AC-01/18th birthday is tomorrow |
  | 2026-12-15 | Your age: 0 · Requirement not met · its message | AC-01/Born today |
  | 1905-12-16 | Your age: 120 · Requirement met · its message | AC-01/Highest valid age |
  | 2004-02-29 | Your age: 22 · Requirement met · its message | AC-01/Born on 29 Feb of a leap year |

  **Refused on the screen** (AC-04) — the message under the field, no age or result, value kept, no API call:

  | Date of birth entered | Code's message | Covers |
  |---|---|---|
  | (nothing) | `AEC-4003` | AC-04/Empty |
  | 2005-06 (no day) | `AEC-4004` | AC-04/Incomplete date |
  | 2007-02-30 | `AEC-4004` | AC-04/Day that does not exist |
  | 2007-02-29 | `AEC-4004` | AC-04/29 Feb in a non-leap year |
  | 1905-12-15 | `AEC-4004` | AC-04/Age above 120 |
  | 2026-12-16 | `AEC-4005` | AC-04/Tomorrow |

  | Case | Given | When | Then | Covers |
  |---|---|---|---|---|
  | 29 Feb, day before 1 March | Local date 2026-02-28, 2008-02-29 entered | Check Eligibility | Your age: 17 · Requirement not met | AC-02/Day before 1 March |
  | 29 Feb, 1 March | Local date 2026-03-01, 2008-02-29 entered | Check Eligibility | Your age: 18 · Requirement met | AC-02/1 March |
  | Local date ahead of UTC | Local 2026-12-16, UTC 2026-12-15, 2008-12-16 entered | Check Eligibility | Your age: 18 · Requirement met · its message | AC-03 |
  | Backend refuses | Refusing API, 2008-12-15 entered | Check Eligibility | `AEC-4004` message under the field; 2008-12-15 kept; no age or result; focus on field | AC-06, `AEC-4004` |
  | Cannot be reached | Unreachable API, 2001-06-15 entered | Check Eligibility, wait 10 s | `AEC-5000` message; 2001-06-15 kept; no age or result; focus on Check Eligibility | AC-07, `AEC-5000` |
  | Clear after a result | 2001-06-15, result age 25 shown | Clear | Field empty; no age, result or message; focus on field | AC-08/After a result |
  | Clear after a refusal | 2026-12-16, `AEC-4005` message shown | Clear | Field empty; no message | AC-08/After a refusal |
  | Clear after could not check | 2001-06-15, could-not-check shown | Clear | Field empty; no message | AC-08/After the check could not be done |
  | Change removes result | 2001-06-15, result age 25 shown | Change to 2010-01-01 | Age 25 result gone; nothing new until Check Eligibility | AC-09 |
  | Loading | Slow API, 2008-12-15 entered | Check Eligibility | Button disabled, "Checking…"; field and Clear usable | UI § 5 Loading |
  | Link to age entry | Result shown | Follow "Enter your age instead" | Age-entry screen opens, age field empty, no outcome | AC-11/From date of birth |
  | Keyboard and screen reader | Initial | Tab through; submit an empty field | Focus order field → Check Eligibility → Clear → link; error linked to the field; result in polite, alert in assertive live region | UI § 7 |
  | Mobile layout | Viewport 375px | Open the screen | Buttons stacked full width, Check Eligibility first | UI § 6 |

- [ ] **Run** — all pass.

## 5 · Shoulder check (manual)

| AC / screen | Show | Expect | ✓ |
|---|---|---|---|
| AC-01 Age and result | Enter 2001-06-15, 2008-12-15, 2008-12-16, 2026-12-15, 1905-12-16, 2004-02-29 on 2026-12-15 | 25 met · 18 met · 17 not met · 0 not met · 120 met · 22 met, each with its message | [ ] |
| AC-02 29 February birthday | Enter 2008-02-29 on 2026-02-28, then 2026-03-01 | 17 not met, then 18 met | [ ] |
| AC-03 Person's local date | Device local date 2026-12-16 (UTC 2026-12-15), enter 2008-12-16 | 18, Requirement met | [ ] |
| AC-04 Refused on the screen | Enter (nothing), 2005-06, 2007-02-30, 2007-02-29, 1905-12-15, 2026-12-16 | `AEC-4003` · `AEC-4004` × 4 · `AEC-4005` messages; no API call | [ ] |
| AC-06 Backend refusal shown | Backend refuses 2008-12-15 with `AEC-4004` | Its message; 2008-12-15 kept; no result | [ ] |
| AC-07 Cannot be reached | Stop the API, enter 2001-06-15 | `AEC-5000` message; 2001-06-15 kept; no result | [ ] |
| AC-08 Clear | Clear after a result, a refusal, and a could-not-check | Field empty; nothing shown | [ ] |
| AC-09 Change removes result | Result for 2001-06-15 shown, change to 2010-01-01 | Result gone; nothing new until Check Eligibility | [ ] |
| AC-10 Age-entry unchanged | Ages 18, 17, (nothing), 0, 121 on the age-entry screen | Same outcomes as before | [ ] |
| AC-11 Moving between screens | Follow each link | Other screen opens empty, no result | [ ] |
| Date-of-birth screen — states | Initial · Loading · Error – field · Error – could not check · Success | as UI § 5 | [ ] |

**Checked by:** — · **With developer:** — · **Date:** —

## Coverage

| Requirement | Built by | Unit tested by | End-to-end | Shoulder check |
|---|---|---|---|---|
| FR-01 Enter or pick a date of birth | F03, F07, F08 | F03 | E03 | — |
| FR-02 Show age, result and message | F01, F03, F08 | F01, F03 | E03 | — |
| FR-03 Refuse not-valid date on the screen | F04 | F04 | E03 | — |
| FR-04 Show refusal or could not check | F01, F06, F08 | F01, F06 | E03 | — |
| FR-05 Clear, drop result on change | F05 | F05 | E03 | — |
| FR-06 Age-entry check unchanged | F02 | F02 | E02 | — |
| FR-07 Links between the screens | F02, F07, F08 | F02 | E02, E03 | — |
| AC-01 Age and result (6 rows) | F03 | F03 | E03 | ✓ |
| AC-02 29 February birthday (2 rows) | F03 | F03 | E03 | ✓ |
| AC-03 Person's local date | F01 | F01 | E03 | ✓ |
| AC-04 Refused on the screen (6 rows) | F04 | F04 | E03 | ✓ |
| AC-06 Backend refusal shown | F06 | F06 | E03 | ✓ |
| AC-07 Cannot be reached | F01, F06 | F01, F06 | E03 | ✓ |
| AC-08 Clear (3 rows) | F05 | F05 | E03 | ✓ |
| AC-09 Change removes result | F05 | F05 | E03 | ✓ |
| AC-10 Age-entry unchanged (5 rows) | F02 | F02 | E02 | ✓ |
| AC-11 Moving between screens (2 rows) | F02 | F02 | E02, E03 | ✓ |
| BR-03 Person's local date | F01 | F01 | E03 | — |
| BR-04 29 February only in a leap year | F04 | F04 | E03 | — |
| BR-06 Future not valid | F04 | F04 | E03 | — |
| BR-07 Age 0–120 | F04 | F04 | E03 | — |
| BR-09 Result messages | F03 | F03 | E03 | — |
| BR-10 One message per problem | F04 | F04 | E03 | — |
| BR-11 Never "eligible to vote" | F03 | F03 | E03 | — |
| `AEC-4003` | F01, F04, F06 | F01, F04, F06 | E03 | — |
| `AEC-4004` | F01, F04, F06 | F01, F04, F06 | E03 | — |
| `AEC-4005` | F01, F04, F06 | F01, F04, F06 | E03 | — |
| `AEC-4006` | F01, F06 | F01, F06 | — | — |
| `AEC-5000` | F01, F06 | F01, F06 | E03 | — |

Checked by unit test only: `AEC-4006` in F01, F06 — because the screen always sends a valid `localDate`, so end-to-end can't make the API return it.

All requirements built and proved ✓

## Change log

| Date | Change | By |
|---|---|---|
| 2026-12-17 | v1 — initial tasks | @ArunVijay-VS |
| 2026-12-17 | v1 approved, size warning accepted (31 decision-table rows) | @ArunVijay-VS |
