# UI Tasks — Odd or Even Number Checker

| | |
|---|---|
| **Project** | AXW — axworks3 |
| **Capability** | AXW-C001 — Features |
| **Unit** | AXW-C001-U010 — Odd or Even Number Checker |
| **Story** | As a user, I want to enter a whole number and check whether it is odd or even, so that I can quickly identify the type of number without calculating it myself (requirements § 1) |
| **Type** | API + UI — the API side is in api-tasks.md |
| **Repo** | Not recorded — Files name the component only |
| **Depends on units** | None |
| **Built from** | requirements.md (9eeae01) · ui-design.md (v1.0.0) · api-design.md (v1.0.0, this unit) · contracts/screens.html (216aba2) |
| **Status** | Approved |
| **Approved by** | Architect, 2026-12-02 |

## Summary

Builds the one screen, the Odd or Even Checker: check an entry, show its result or message, and clear it.
7 development and 2 end-to-end tasks in 5 stages. Nothing blocked.
Size: warning — 24 decision-table rows across the unit's ACs (more than about 15); 11 development tasks for the unit and 5 error codes pass.

> **How to read this.** Work the phases in order. Development tasks are one commit each, with Build and Unit test
> to tick; end-to-end tasks have Write and Run. Tasks in the same stage can run in parallel. Code review and
> Shoulder check are done once, for the whole unit.

## Build order

| Stage | Tasks |
|---|---|
| 1 | F01 · F02 |
| 2 | F03 · F07 |
| 3 | F04 · F06 · E01 |
| 4 | F05 |
| 5 | E02 |

## Error codes

As in api-tasks.md § Error codes.

## Not needed for this unit

- Field validation on the screen — none: the service applies every rule (UI § 4 Fields and Validation; IN-04).
- Partial data state — N/A: the response is one number and classification (UI § 5).
- No permission state — N/A: the screen and service are public (UI § 5; D-001).
- Accessibility — N/A: set at project level, not per unit (UI § 7).

## 1 · Development

#### F01 Call `POST /odd-even-checks` from the screen
**Depends on:** api-tasks B01
**Covers:** FR-01, FR-02
**Source:** UI § 8 · API § 2–5
**Files:** Odd or Even Checker screen — API client

- [ ] **Build**
  - Sends `{ "entry": <the field text exactly as typed> }` to `POST /odd-even-checks` with `Content-Type: application/json`; no `Authorization`.
  - 200 → hands back `number` and `classification`.
  - 400 `OEC-4001`, `OEC-4002` or `OEC-4003` → hands back the code.
  - 400 `OEC-4000`, 500 `OEC-5000`, timeout or no network → hands back one "failed" outcome.
- [ ] **Unit test** — the API client's unit-test file
  - Each outcome in Build, with the API stubbed → handed back as stated.
  - Entry `" +007 "` → sent unchanged, spaces and sign included.

#### F02 Add the Odd or Even Checker screen
**Depends on:** none
**Covers:** FR-01, FR-03
**Source:** UI § 3 · UI § 4 Screen 1 Content and Components · contracts/screens.html frame 1
**Files:** Odd or Even Checker screen

- [ ] **Build**
  - The screen opens on its own; leaving it keeps nothing (OUT-01). The route path is not in the design — the developer names it.
  - Page title "Odd or Even Checker".
  - Number: a plain text field, not a numeric field, so the entry stays exactly as typed; empty on open.
  - Check: primary button. Clear: secondary button.
  - On open: no result or message shown.
- [ ] **Unit test** — the screen's unit-test file
  - Opened → the title, an empty text field, Check and Clear; no result or message.

#### F03 Check an entry and show its result
**Depends on:** F01, F02
**Covers:** FR-01, AC-01, BR-07, BR-09
**Source:** UI § 4 Screen 1 User Actions, Result · UI § 5 Success, Edge Cases · contracts/screens.html frames 2, 6
**Files:** Odd or Even Checker screen — check action and Result message

- [ ] **Build**
  - Check sends the field text through F01.
  - On 200: Result message "`<number>` is an Even number" for `EVEN`, "`<number>` is an Odd number" for `ODD`, with `number` exactly as returned.
  - The result replaces any earlier result or message.
  - The full number is always shown, wrapping across lines; never truncated (BR-07).
  - The field keeps the entry as typed (`+007` stays `+007`; the result says "7 is an Odd number").
  - Check clicked again before the answer arrives → only the latest check's answer is shown.
- [ ] **Unit test** — the screen's unit-test file
  - `EVEN` and `ODD` → each sentence as stated.
  - Two checks whose answers arrive out of order → only the second one's result shown.

#### F04 Show the message for a refused or failed check
**Depends on:** F03
**Covers:** FR-02, AC-02, BR-04, BR-05, BR-06, BR-10, `OEC-4000`, `OEC-4001`, `OEC-4002`, `OEC-4003`, `OEC-5000`
**Source:** UI § 4 Screen 1 Message · UI § 5 Error · UI § 8 · contracts/screens.html frames 3, 4
**Files:** Odd or Even Checker screen — inline message

- [ ] **Build**
  - On `OEC-4001`, `OEC-4002` or `OEC-4003`: its message (api-tasks.md § Error codes) under the Number field.
  - On `OEC-4000`, `OEC-5000`, timeout or no network: "Something went wrong. Please try again." under the Number field (D-004).
  - In every case: the entry stays exactly as typed, the earlier result is removed, and no classification is shown.
  - In every case: focus returns to the Number field.
- [ ] **Unit test** — the screen's unit-test file
  - Each code and the "failed" outcome → its message shown as stated, with focus on the Number field.

#### F05 Clear the entry and the result
**Depends on:** F03, F04
**Covers:** FR-03, AC-03
**Source:** UI § 4 Screen 1 Clear · UI § 5 Empty, Edge Cases
**Files:** Odd or Even Checker screen — Clear action

- [ ] **Build**
  - Clear empties the field and removes any result or message.
  - Clear makes no API call.
  - Clear while a check is in progress → that answer is ignored; the screen stays empty.
- [ ] **Unit test** — the screen's unit-test file
  - Clear → no API call made.

#### F06 Show the loading state
**Depends on:** F03
**Covers:** FR-01
**Source:** UI § 5 Loading · contracts/screens.html frame 5
**Files:** Odd or Even Checker screen — loading state

- [ ] **Build**
  - While a check is in progress: Check is disabled; the field and Clear stay usable.
  - The earlier result or message stays until the answer arrives.
- [ ] **Unit test** — the screen's unit-test file
  - Answer arrives → Check enabled again.

#### F07 Lay out the screen for mobile, tablet and desktop
**Depends on:** F02
**Covers:** FR-01, FR-02, FR-03
**Source:** UI § 6 · contracts/screens.html
**Files:** Odd or Even Checker screen — layout

- [ ] **Build**
  - Below 600px: single column, full width with side margins; Check and Clear side by side.
  - 600–1023px: as desktop.
  - 1024px and up: single column, centred, max width 480px.
- [ ] **Unit test** — the screen's unit-test file
  - 599px → mobile layout; 600px → desktop layout.

## 2 · Unit test

- [ ] The full unit-test suite passes in one run.

## 3 · Code review

| # | Check | Source | ✓ |
|---|---|---|---|
| 1 | The screen shows the title, Number text field, Check, Clear, Result message and inline message, as the design and frames 1–6 show | UI § 4 · contracts/screens.html | [ ] |
| 2 | Every message is shown word for word under the Number field: each `OEC-4001`–`OEC-4003` message, and "Something went wrong. Please try again." for `OEC-4000`, `OEC-5000`, timeout and no network | UI § 4, § 8 · api-tasks.md Error codes | [ ] |
| 3 | Loading, Empty, Error and Success are built, with the four edge cases | UI § 5 | [ ] |
| 4 | Check calls `POST /odd-even-checks` with the entry exactly as typed; the screen does no checking of its own | UI § 8 · API § 2 | [ ] |
| 5 | Each breakpoint lays out as stated | UI § 6 | [ ] |
| 6 | Nothing out of scope is built: no history kept, one number at a time | requirements § 2 Out | [ ] |
| 7 | Every Development task has its unit tests in the same commit | § 1 | [ ] |

**Reviewed by:** — · **Date:** —

## 4 · UI end-to-end

#### E01 End-to-end fixtures
**Depends on:** F01, F03
**Covers:** AC-01–AC-03
**Source:** requirements § 4 Setup
**Files:** the end-to-end fixture file

- [ ] **Write**

  | Fixture | State | Used by |
  |---|---|---|
  | Fresh screen | Screen just opened: empty field, no result or message; nothing kept from earlier checks | E02 Other cases |
  | Earlier result 7 | Entry `7` checked; "7 is an Odd number" shown | AC-01, AC-02, AC-03 |
  | Service failing | `POST /odd-even-checks` stubbed to return 400 `OEC-4000`, 500 `OEC-5000`, or no answer | E02 Service failure cases |
  | Service slow | `POST /odd-even-checks` stubbed to answer only when the test releases it | E02 Loading, latest check, Clear during check |

- [ ] **Run** — every end-to-end test starts from exactly these facts.

#### E02 End-to-end — Odd or Even Checker
**Depends on:** F03, F04, F05, F06, F07, E01
**Covers:** FR-01, FR-02, FR-03, AC-01, AC-02, AC-03
**Source:** UI § 4 Screen 1 · UI § 5 · UI § 6 · requirements § 4 AC-01–AC-03
**Files:** the Odd or Even Checker end-to-end test file

- [ ] **Write** — **Given** Earlier result 7, **when** the user replaces the entry with the input and clicks Check (AC-01). The field still shows the input as typed:

  | Input | Result shown | Covers |
  |---|---|---|
  | `8` | "8 is an Even number" | AC-01/Positive even |
  | `7` | "7 is an Odd number" | AC-01/Positive odd |
  | `0` | "0 is an Even number" | AC-01/Zero |
  | `-3` | "-3 is an Odd number" | AC-01/Negative odd |
  | `-4` | "-4 is an Even number" | AC-01/Negative even |
  | `-0` | "0 is an Even number" | AC-01/Negative zero, BR-09 |
  | `" 5 "` | "5 is an Odd number" | AC-01/Spaces before and after |
  | `+5` | "5 is an Odd number" | AC-01/Leading plus, BR-09 |
  | `007` | "7 is an Odd number" | AC-01/Leading zeros, BR-09 |
  | `123456789012345678901234567890` | "123456789012345678901234567890 is an Even number", shown in full and wrapping | AC-01/Beyond standard integer range, BR-07 |

  **Refused** (AC-02) — the code's message under the Number field; the entry exactly as typed; "7 is an Odd number" removed; no classification; focus on the Number field.

  | Input | Code | Covers |
  |---|---|---|
  | `""` | `OEC-4001` | AC-02/Empty, BR-04 |
  | `"   "` | `OEC-4001` | AC-02/Only spaces, BR-04 |
  | `abc` | `OEC-4002` | AC-02/Letters, BR-05 |
  | `#` | `OEC-4002` | AC-02/Symbols, BR-05 |
  | `1e3` | `OEC-4002` | AC-02/Scientific notation, BR-10 |
  | `1,000` | `OEC-4002` | AC-02/Thousands separator, BR-10 |
  | `1 000` | `OEC-4002` | AC-02/Space inside the number, BR-10 |
  | `4.5` | `OEC-4003` | AC-02/Decimal, BR-06 |
  | `4.0` | `OEC-4003` | AC-02/Decimal with zero fraction, BR-06 |

  **Other cases**

  | Case | Given | When | Then | Covers |
  |---|---|---|---|---|
  | Clear | Earlier result 7 | Click Clear | Field empty; no result or message | AC-03 |
  | Clear after a refusal | Entry `abc` refused, its message shown | Click Clear | Field empty; no message | AC-03 |
  | Request not valid | Fresh screen; Service failing with `OEC-4000` | Type `8`, click Check | "Something went wrong. Please try again." under the field; entry `8`; focus on the field | `OEC-4000` |
  | Internal error | Earlier result 7; Service failing with `OEC-5000` | Type `8`, click Check | As above, and "7 is an Odd number" removed | `OEC-5000` |
  | No answer | Fresh screen; Service failing with no answer | Type `8`, click Check | As above | FR-01 |
  | Loading | Earlier result 7; Service slow | Type `8`, click Check | Check disabled; field and Clear usable; "7 is an Odd number" stays until released | FR-01 |
  | Latest check wins | Fresh screen; Service slow | Check `8`, then check `9`; release both, `9` first | Only "9 is an Odd number" shown | FR-01 |
  | Clear during a check | Fresh screen; Service slow | Type `8`, click Check, click Clear, release | Field empty; no result | AC-03 |
  | Mobile | Fresh screen at 375px wide | Open | Single column, full width with side margins; Check and Clear side by side | FR-01 |
  | Desktop | Fresh screen at 1280px wide | Open | Single column, centred, max width 480px | FR-01 |

- [ ] **Run** — all pass.

## 5 · Shoulder check (manual)

| AC / screen | Show | Expect | ✓ |
|---|---|---|---|
| AC-01 Classify a whole number | Check `8`, `-0`, `+5`, `007`, `123456789012345678901234567890` | "8 is an Even number" · "0 is an Even number" · "5 is an Odd number" · "7 is an Odd number" · the long number "is an Even number", in full | [ ] |
| AC-02 Refuse an entry that is not a whole number | With "7 is an Odd number" shown, check `"   "`, `abc`, `1,000`, `4.0` | `OEC-4001` · `OEC-4002` · `OEC-4002` · `OEC-4003` messages under the field; entry as typed; earlier result gone | [ ] |
| AC-03 Clear the entry and the result | Entry `7`, "7 is an Odd number" shown; click Clear | Field empty; no result or message | [ ] |
| Odd or Even Checker — states | Loading · Empty · Error (refused and failed) · Success | As UI § 5 | [ ] |

**Checked by:** — · **With developer:** — · **Date:** —

## Coverage

| Requirement | Built by | Unit tested by | End-to-end | Shoulder check |
|---|---|---|---|---|
| FR-01 Classify and show a whole number | F01, F02, F03, F06, F07 | F01, F02, F03, F06, F07 | E02 | — |
| FR-02 Refuse and say why | F01, F04, F07 | F01, F04 | E02 | — |
| FR-03 Clear | F02, F05, F07 | F02, F05 | E02 | — |
| AC-01 Classify a whole number | F03 | F03 | E02 | ✓ |
| AC-02 Refuse an entry that is not a whole number | F04 | F04 | E02 | ✓ |
| AC-03 Clear the entry and the result | F05 | F05 | E02 | ✓ |
| BR-04 Empty refused | F04 | F04 | E02 | — |
| BR-05 Not a number refused | F04 | F04 | E02 | — |
| BR-06 Decimal refused | F04 | F04 | E02 | — |
| BR-07 No size limit — shown in full | F03 | F03 | E02 | — |
| BR-09 Plain form shown | F03 | F03 | E02 | — |
| BR-10 Not numbers: 1e3, 1,000, 1 000 | F04 | F04 | E02 | — |
| `OEC-4000` | F01, F04 | F01, F04 | E02 | — |
| `OEC-4001` | F01, F04 | F01, F04 | E02 | — |
| `OEC-4002` | F01, F04 | F01, F04 | E02 | — |
| `OEC-4003` | F01, F04 | F01, F04 | E02 | — |
| `OEC-5000` | F01, F04 | F01, F04 | E02 | — |

All requirements built and proved ✓

## Change log

| Date | Change | By |
|---|---|---|
| 2026-12-02 | v1 — initial tasks | Architect |
