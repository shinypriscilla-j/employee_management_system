# UI Tasks — Age Eligibility Checker

| | |
|---|---|
| **Project** | AXW — axworks3 |
| **Capability** | AXW-C001 — Features |
| **Unit** | AXW-C001-U017 — age-eligibility-checker |
| **Story** | As a member of the public, I want to enter my age and check whether I am eligible to vote, so that I can easily understand my voting eligibility based on my age (requirements § 1) |
| **Type** | API + UI — the API side is in api-tasks.md |
| **Repo** | `arunvijay-vs/voting_check_ui` @ `main` · repo and test layout not recorded — Files name the component only |
| **Depends on units** | None |
| **Built from** | requirements.md (40582a2) · ui-design.md (v1.0.0, d0e699c) · api-design.md (v1.0.0, 35ba10b, this unit) · contracts/screens.html (f04796f) |
| **Status** | Approved |
| **Approved by** | @shinypriscilla-j, 2026-12-14 |

## Summary

One screen, Screen 1 – Age Eligibility Checker, that checks an age and shows the outcome, a field error or a could-not-check message.
8 development and 2 end-to-end tasks in 5 stages. Nothing blocked.
Size: warning — 26 decision-table rows across AC-01, AC-02, AC-03 and AC-05 (above about 15); 13 development tasks across both files.

> **How to read this.** Work the phases in order. Development tasks are one commit each, with Build and Unit test
> to tick; end-to-end tasks have Write and Run. Tasks in the same stage can run in parallel. Code review and
> Shoulder check are done once, for the whole unit.

## Build order

| Stage | Tasks |
|---|---|
| 1 | F01 · F02 · E01 |
| 2 | F03 · F04 · F07 |
| 3 | F05 · F06 |
| 4 | F08 |
| 5 | E02 |

## Error codes

As in api-tasks.md § Error codes.

## Not needed for this unit

- Empty state — N/A, a successful check always returns an outcome (UI § 5).
- Partial data state — N/A, the response is all or nothing (UI § 5).
- No permission state — N/A, every member of the public may use the page (UI § 5).
- Design system — None, one plain page (UI § 2, D-005).

## 1 · Development

#### F01 Add the API client for `POST /age-eligibility-checks`
**Depends on:** api-tasks B01
**Covers:** FR-02, FR-05, AEC-4001, AEC-4002, AEC-5000
**Source:** UI § 8 · API § 2–5
**Files:** the screen's API client module

- [ ] **Build**
  - Sends `POST /age-eligibility-checks` to `http://localhost:8080/age-eligibility/v1` with `{"enteredAge": <text as typed>}`, as text (D-001).
  - Gives up after 10 seconds (D-004).
  - 200 → outcome with `eligibilityStatus` and `eligibilityMessage`.
  - 400 `AEC-4001` / `AEC-4002` → field error with its code and `error.message`.
  - 500 `AEC-5000`, a network failure or the 10-second limit → could-not-check.
  - A check can be cancelled so its late answer is discarded.
- [ ] **Unit test** — the API client test
  - Each response in Build → its result, with the API stubbed.
  - No answer within 10 seconds → could-not-check.

#### F02 Show the checker screen with its age field and buttons
**Depends on:** none
**Covers:** FR-01, AC-01
**Source:** UI § 4 Screen 1 Content and Components · contracts/screens.html Initial
**Files:** the Age Eligibility Checker screen component

- [ ] **Build**
  - Heading (h1) "Check if you can vote".
  - Text input labelled "Your age", numeric keypad on mobile, no length limit; a text box, not a number box.
  - Primary button "Check"; secondary button "Clear", always enabled.
  - Pressing Enter in the field does the same as Check.
  - An empty polite status region for the outcome and an empty assertive alert region for the could-not-check message.
  - Opens directly with no sign-in; nothing is stored (OUT-03, OUT-04).
- [ ] **Unit test** — the screen component test
  - Initial render shows the content in Build with no message.
  - Enter in the field triggers Check.

#### F03 Refuse a blank or not-valid age on the screen
**Depends on:** F02
**Covers:** FR-03, FR-04, AC-02, BR-02, BR-03, BR-04, AEC-4001, AEC-4002
**Source:** UI § 4 Fields and Validation · User Actions
**Files:** the screen's age validation module and the screen component

- [ ] **Build**
  - Remove spaces before and after the entered text; empty → blank → the `AEC-4001` message under the field.
  - Otherwise digits only, leading zeros allowed, no sign or decimal point, value 1 to 120 inclusive; else → the `AEC-4002` message under the field.
  - On a refusal: no API call (D-003), no outcome, the entered value stays, focus moves to the age field.
  - The field error is linked to the field and the field is marked invalid.
  - The field error stays when the age is changed, until Check or Clear.
- [ ] **Unit test** — the screen validation test
  - 1 and 120 pass; 0 and 121 → `AEC-4002` message (boundaries).
  - A refusal makes no API call.

#### F04 Show the loading state and the eligibility outcome
**Depends on:** F01, F02
**Covers:** FR-02, FR-06, AC-01, AC-06, BR-01
**Source:** UI § 4 User Actions · § 5 Loading, Success, Edge Cases · contracts/screens.html Loading, Success – eligible, Success – not eligible
**Files:** the screen component

- [ ] **Build**
  - While a check runs: Check disabled and labelled "Checking…"; the age field and Clear stay usable.
  - Check pressed again while a check runs is ignored.
  - On 200: `eligibilityMessage` shown in the status region with an icon (tick for eligible, cross for not eligible, both decorative); the age stays; no error shown.
  - Changing the age while an outcome is shown removes the outcome; nothing new until Check (AC-06).
  - Changing the age while a check runs discards the late answer.
- [ ] **Unit test** — the outcome state test
  - Each state in Build → shown as stated, with the API stubbed.
  - Age changed during a check → the late answer is never shown.

#### F05 Clear the age and every message
**Depends on:** F03, F04
**Covers:** FR-06, AC-05
**Source:** UI § 4 User Actions Clear · § 5 Initial, Edge Cases
**Files:** the screen component

- [ ] **Build**
  - Clear empties the age field and removes any outcome, field error and could-not-check message.
  - Focus moves to the age field.
  - Clear while a check runs discards the late answer; the page stays cleared.
- [ ] **Unit test** — the clear test
  - Clear during a running check → the late answer is never shown.

#### F06 Show the API's refusals and the could-not-check message
**Depends on:** F01, F03, F04
**Covers:** FR-03, FR-04, FR-05, AC-04, AEC-4001, AEC-4002, AEC-5000
**Source:** UI § 8 UI Handling on Failure · § 5 Error – could not check, Offline / Timeout · contracts/screens.html Error – could not check
**Files:** the screen component

- [ ] **Build**
  - On `AEC-4001` or `AEC-4002`: its message under the age field; focus to the age field.
  - On `AEC-5000`, a network failure or no answer within 10 seconds: the `AEC-5000` message in the alert region with a warning icon; focus stays on Check.
  - In every case the age is kept and no outcome is shown.
  - The could-not-check message stays when the age is changed, until Check or Clear.
- [ ] **Unit test** — the failure handling test
  - Each failure in Build → its message and focus, with the API stubbed.

#### F07 Lay out the screen for mobile, tablet and desktop
**Depends on:** F02
**Covers:** FR-01
**Source:** UI § 6
**Files:** the screen's styles

- [ ] **Build**
  - Below 600px: single column, full-width age field; Check and Clear stacked full width, Check first.
  - 600px and above: centred card up to 480px wide; Check and Clear side by side.
- [ ] **Unit test** — the layout test
  - At 599px the buttons stack with Check first; at 600px and 1024px they sit side by side in a card no wider than 480px.

#### F08 Meet WCAG 2.2 AA on the screen
**Depends on:** F02, F03, F04, F05, F06
**Covers:** FR-01, FR-02, FR-03, FR-04, FR-05
**Source:** UI § 7
**Files:** the screen component and its styles

- [ ] **Build**
  - Text and controls at a contrast of 4.5:1 or better.
  - Focus order: age field → Check → Clear; a visible focus indicator on each.
  - The outcome region is polite; the could-not-check region is assertive.
  - Icons are marked decorative; status is never shown by color alone.
  - Buttons at least 44×44px.
  - No animations.
- [ ] **Unit test** — the accessibility test
  - An automated accessibility scan of each state finds no violation.

## 2 · Unit test

- [ ] The full unit-test suite passes in one run.

## 3 · Code review

| # | Check | Source | ✓ |
|---|---|---|---|
| 1 | Screen 1 shows the heading, labelled age field, Check, Clear and the two live regions as listed | UI § 4 | [ ] |
| 2 | Every message is shown word for word, where the design says | UI § 4 Fields · Error codes | [ ] |
| 3 | Initial, Loading, Success, Error – field and Error – could not check are built as described | UI § 5 | [ ] |
| 4 | The screen calls only `POST /age-eligibility-checks`, and only for a valid age | UI § 8 · API § 2 | [ ] |
| 5 | Layout follows the three breakpoints | UI § 6 | [ ] |
| 6 | Every ticked accessibility item is met | UI § 7 | [ ] |
| 7 | Nothing is stored; no criterion other than age; no country rules; no sign-in | requirements § 2 Out | [ ] |
| 8 | Every Development task has its unit tests in the same commit | § 1 | [ ] |

**Reviewed by:** — · **Date:** —

## 4 · UI end-to-end

#### E01 End-to-end fixtures
**Depends on:** none
**Covers:** AC-01–AC-06
**Source:** requirements § 4 Setup
**Files:** the end-to-end fixtures file

- [ ] **Write**

  | Fixture | State | Used by |
  |---|---|---|
  | Open screen | The person is on the age eligibility checker screen; no sign-in | AC-01–AC-06 |
  | API running | The service answers `POST /age-eligibility-checks` | AC-01, AC-02, AC-05, AC-06 |
  | API unreachable | The service can't be reached | AC-04, AC-05/After the check could not be done |
  | Nothing stored | No age or outcome is kept between tests | AC-01–AC-06 |

- [ ] **Run** — every end-to-end test starts from exactly these facts.

#### E02 End-to-end — Screen 1 Age Eligibility Checker
**Depends on:** F01, F02, F03, F04, F05, F06, F07, F08, E01
**Covers:** FR-01, FR-02, FR-03, FR-04, FR-05, FR-06, AC-01, AC-02, AC-04, AC-05, AC-06
**Source:** UI § 4 Screen 1 · requirements § 4 AC-01, AC-02, AC-04, AC-05, AC-06
**Files:** the Screen 1 end-to-end test

- [ ] **Write** — **Given** Open screen and API running, **when** the person enters the age and presses Check (AC-01): the outcome below is shown, the age stays in the box, and no error is shown.

  | Age entered | Outcome | Covers |
  |---|---|---|
  | 18 | "You are eligible to vote." | AC-01/Lowest eligible age |
  | 17 | "You are not eligible to vote." | AC-01/Just below eligible age |
  | 1 | "You are not eligible to vote." | AC-01/Lowest valid age |
  | 120 | "You are eligible to vote." | AC-01/Highest valid age |
  | " 18 " | "You are eligible to vote." | AC-01/Spaces around the age |
  | 018 | "You are eligible to vote." | AC-01/Leading zero |

  **Refused on screen** — same Given and When (AC-02): the code's message under the field, no outcome, the value stays, no API call.

  | Age entered | Code | Covers |
  |---|---|---|
  | (nothing) | `AEC-4001` | AC-02/Blank |
  | "   " | `AEC-4001` | AC-02/Spaces only |
  | 0 | `AEC-4002` | AC-02/Zero |
  | -5 | `AEC-4002` | AC-02/Negative |
  | 17.5 | `AEC-4002` | AC-02/Decimal |
  | 18.0 | `AEC-4002` | AC-02/Whole number written as decimal |
  | +18 | `AEC-4002` | AC-02/Leading plus sign |
  | 121 | `AEC-4002` | AC-02/Above highest valid age |
  | abc | `AEC-4002` | AC-02/Not a number |

  | Case | Given | When | Then | Covers |
  |---|---|---|---|---|
  | Check cannot be done | API unreachable; 25 entered | Press Check | `AEC-5000` message shown; 25 stays; no outcome | AC-04, AEC-5000 |
  | Clear after an outcome | 25 entered; "You are eligible to vote." shown | Press Clear | Age box empty; no outcome or message | AC-05/After an outcome |
  | Clear after a refusal | abc entered; `AEC-4002` message shown | Press Clear | Age box empty; no outcome or message | AC-05/After a refusal |
  | Clear after could not check | 25 entered; `AEC-5000` message shown | Press Clear | Age box empty; no outcome or message | AC-05/After the check could not be done |
  | Changing the age | 25 entered; "You are eligible to vote." shown | Change the age to 16 | The outcome is gone; no new outcome until Check | AC-06 |
  | Keyboard only | Open screen | Tab through and check 18 with Enter | Focus goes age field → Check → Clear; the outcome is announced | FR-01 |
  | Accessibility scan | Each state above | Run an automated accessibility scan | No violation | FR-01 |

- [ ] **Run** — all pass.

## 5 · Shoulder check (manual)

| AC / screen | Show | Expect | ✓ |
|---|---|---|---|
| AC-01 Eligibility outcome | Check 18, 17, 1, 120, " 18 ", 018 | Eligible, not eligible, not eligible, eligible, eligible, eligible; age stays | [ ] |
| AC-02 Refused on screen | Check blank, "   ", 0, -5, 17.5, 18.0, +18, 121, abc | `AEC-4001` message for the first two, `AEC-4002` message for the rest; value stays; no outcome | [ ] |
| AC-04 Check cannot be done | Stop the service, enter 25, press Check | `AEC-5000` message; 25 stays; no outcome | [ ] |
| AC-05 Clear | Clear after an outcome, a refusal and a could-not-check | Age box empty; nothing shown | [ ] |
| AC-06 Changing the age | Check 25, then change it to 16 | The outcome disappears; nothing new until Check | [ ] |
| Screen 1 — states | Initial · Loading · Success · Error – field · Error – could not check, at mobile, tablet and desktop widths | as UI § 5, § 6 | [ ] |

**Checked by:** — · **With developer:** — · **Date:** —

## Coverage

| Requirement | Built by | Unit tested by | End-to-end | Shoulder check |
|---|---|---|---|---|
| FR-01 Enter an age and ask for a check | F02, F07, F08 | F02, F07, F08 | E02 | — |
| FR-02 Show the outcome | F01, F04 | F01, F04 | E02 | — |
| FR-03 Refuse a blank age | F03, F06 | F03, F06 | E02 | — |
| FR-04 Refuse a not-valid age | F03, F06 | F03, F06 | E02 | — |
| FR-05 Tell when the check can't be done | F01, F06 | F01, F06 | E02 | — |
| FR-06 Start again | F04, F05 | F04, F05 | E02 | — |
| AC-01 Outcome for a valid age (6 rows) | F02, F04 | F04 | E02 | ✓ |
| AC-02 Refused on screen (9 rows) | F03 | F03 | E02 | ✓ |
| AC-04 Check cannot be done | F06 | F06 | E02 | ✓ |
| AC-05 Clear (3 rows) | F05 | F05 | E02 | ✓ |
| AC-06 Changing the age | F04 | F04 | E02 | ✓ |
| BR-01 18 or above is eligible | F04 | F04 | E02 | — |
| BR-02 Whole number 1–120 | F03 | F03 | E02 | — |
| BR-03 Blank refused | F03 | F03 | E02 | — |
| BR-04 Spaces, leading zeros, sign, decimal | F03 | F03 | E02 | — |
| `AEC-4001` | F01, F03, F06 | F01, F03, F06 | E02 | — |
| `AEC-4002` | F01, F03, F06 | F01, F03, F06 | E02 | — |
| `AEC-5000` | F01, F06 | F01, F06 | E02 | — |

Checked by unit test only: the API's `AEC-4001` / `AEC-4002` refusals reaching the screen (F06) — because the screen refuses those ages itself and never sends them (D-003).

AC-03 is backend-only and is built in api-tasks.md.

All requirements built and proved ✓

## Change log

| Date | Change | By |
|---|---|---|
| 2026-12-14 | v1 — initial tasks; approved, proceeding despite the size warning | @shinypriscilla-j |
| 2026-12-15 | Repo changed from `arunvijay-vs/voting_check_api` to `arunvijay-vs/voting_check_ui` @ `main`; Built from updated to ui-design.md d0e699c. No task changed | @ArunVijay-VS |
