# UI Tasks — Odd or Even Number Checker

| | |
|---|---|
| **Project** | AXW — axworks3 |
| **Capability** | AXW-C001 — Features |
| **Unit** | AXW-C001-U011 — Odd or Even Number Checker |
| **Story** | As a visitor, I want to enter a whole number and check whether it is odd or even, so that I can find out the type of number quickly without working it out myself (requirements § 1) |
| **Type** | API + UI — the API side is in api-tasks.md |
| **Repo** | Not recorded — Files name the component only |
| **Depends on units** | None |
| **Built from** | requirements.md (a8bee3a) · ui-design.md (v1.0.1) · api-design.md (v1.0.0, this unit) · contracts/screens.html (219c642) |
| **Status** | Approved |
| **Approved by** | Architect, 2026-12-03 |

## Summary

Builds the one screen, the Odd or Even Checker: check a typed number, show its result or a message, and clear it.
8 development and 2 end-to-end tasks in 5 stages. Nothing blocked.
Size: warning — 18 decision-table rows across the unit's ACs, which is more than about 15. The unit's 12 development tasks and 6 error codes pass.

> **How to read this.** Work the phases in order. Development tasks are one commit each, with Build and Unit test
> to tick; end-to-end tasks have Write and Run. Tasks in the same stage can run in parallel. Code review and
> Shoulder check are done once, for the whole unit.

## Build order

| Stage | Tasks |
|---|---|
| 1 | F01 · F02 |
| 2 | F03 · F08 |
| 3 | F04 · F05 · F07 · E01 |
| 4 | F06 |
| 5 | E02 |

## Error codes

As in api-tasks.md § Error codes.

## Not needed for this unit

- Field validation on the screen — none: the service applies every rule (UI § 4 Fields and Validation).
- Partial data state — N/A: the response is a single number and its type (UI § 5).
- No permission state — N/A: the screen and the service are open to any visitor (UI § 5; DEC-01).
- Accessibility — N/A: set at project level, not per unit (UI § 7).

## 1 · Development

#### F01 Call `POST /api/odd-even-checks` from the screen
**Depends on:** api-tasks B01
**Covers:** FR-01, FR-02, AC-04
**Source:** UI § 8 · API § 2–5
**Files:** Odd or Even Checker screen — API client

- [ ] **Build**
  - Sends `{ "numberToCheck": <the field text exactly as typed> }` to `POST /api/odd-even-checks` with `Content-Type: application/json`, and no `Authorization`.
  - 200 → hands back `checkedNumber` and `oddOrEven`.
  - 400 `OEN-4001`, `OEN-4002`, `OEN-4003` or `OEN-4004` → hands back the code.
  - 400 `OEN-4000`, any `5xx`, no network, or no answer within 5 seconds → hands back one "can't be reached" outcome (D-004).
- [ ] **Unit test** — the API client's unit-test file
  - Each outcome in Build, with the API stubbed → handed back as stated.
  - An answer arriving after 5 seconds → "can't be reached"; the late answer is ignored.
  - Entry `" +1,000 "` → sent unchanged, including spaces, sign and comma.

#### F02 Add the Odd or Even Checker screen
**Depends on:** none
**Covers:** FR-01, FR-03
**Source:** UI § 3 · UI § 4 Screen 1 Content and Components · contracts/screens.html frame 1
**Files:** Odd or Even Checker screen

- [ ] **Build**
  - The screen opens without sign-in. Leaving it keeps nothing (OUT-02). The design doesn't give the route path; the developer names it.
  - Page title "Odd or Even Checker".
  - Number: a plain text field rather than a numeric field, so the entry stays exactly as typed. Empty on open.
  - Check: primary button. Clear: secondary button.
  - On open: no result or message shown.
- [ ] **Unit test** — the screen's unit-test file
  - Opened → the title, an empty text field, Check and Clear, with no result or message.

#### F03 Check a number and show its result
**Depends on:** F01, F02
**Covers:** FR-01, AC-01, AC-02, BR-08
**Source:** UI § 4 Screen 1 User Actions, Result · UI § 5 Success, Edge Cases · contracts/screens.html frame 2
**Files:** Odd or Even Checker screen — check action and Result message

- [ ] **Build**
  - Check sends the field text through F01.
  - On 200: the Result message reads "`<checkedNumber>` is an Even number" for `EVEN`, or "`<checkedNumber>` is an Odd number" for `ODD`, using `checkedNumber` exactly as returned.
  - The result replaces any earlier result or message.
  - The field keeps the entry as typed: `1,000` stays `1,000`, and the result says "1000 is an Even number".
  - Check clicked again before the answer arrives → only the latest check's answer is shown.
- [ ] **Unit test** — the screen's unit-test file
  - `EVEN` and `ODD` → each sentence as stated.
  - Two checks whose answers arrive out of order → only the second one's result is shown.

#### F04 Show the message for a refused number
**Depends on:** F03
**Covers:** FR-02, AC-03, BR-04, BR-05, BR-06, BR-07, `OEN-4001`, `OEN-4002`, `OEN-4003`, `OEN-4004`
**Source:** UI § 4 Screen 1 Message · UI § 5 Error · UI § 8 · contracts/screens.html frames 3, 6
**Files:** Odd or Even Checker screen — inline message

- [ ] **Build**
  - On `OEN-4001`, `OEN-4002`, `OEN-4003` or `OEN-4004`: show its message (api-tasks.md § Error codes) under the Number field.
  - The message replaces the earlier result. The entry stays exactly as typed.
  - Focus returns to the Number field.
- [ ] **Unit test** — the screen's unit-test file
  - Each code → its message shown as stated, with focus on the Number field.

#### F05 Show the try-again message when the checker can't be reached
**Depends on:** F03
**Covers:** FR-01, AC-04, `OEN-4000`, `OEN-5000`
**Source:** UI § 4 Screen 1 User Actions · UI § 5 Error · UI § 8 · contracts/screens.html frame 4
**Files:** Odd or Even Checker screen — inline message

- [ ] **Build**
  - On the "can't be reached" outcome from F01 (`OEN-4000`, any `5xx`, no network, or no answer within 5 seconds): show "Unable to check the number right now. Please try again." under the Number field.
  - The message replaces the earlier result. The entry stays exactly as typed.
  - Focus returns to the Number field.
- [ ] **Unit test** — the screen's unit-test file
  - "Can't be reached" → the message as stated, with focus on the Number field.

#### F06 Clear the entry and the result
**Depends on:** F03, F04, F05
**Covers:** FR-03, AC-05, AC-06
**Source:** UI § 4 Screen 1 Clear · UI § 5 Empty, Edge Cases · contracts/screens.html frame 1
**Files:** Odd or Even Checker screen — Clear action

- [ ] **Build**
  - Clear is always available.
  - Clear empties the field and removes any result or message.
  - On an empty screen, Clear changes nothing and shows no message.
  - Clear makes no API call.
  - Clear while a check is in progress → that answer is ignored and the screen stays empty.
- [ ] **Unit test** — the screen's unit-test file
  - Clear → no API call made.

#### F07 Show the loading state
**Depends on:** F03
**Covers:** FR-01
**Source:** UI § 5 Loading · contracts/screens.html frame 5
**Files:** Odd or Even Checker screen — loading state

- [ ] **Build**
  - While a check is in progress, Check is disabled; the field and Clear stay usable.
  - The earlier result or message stays until the answer arrives.
- [ ] **Unit test** — the screen's unit-test file
  - When the answer arrives, or the 5-second wait runs out → Check is enabled again.

#### F08 Lay out the screen for mobile, tablet and desktop
**Depends on:** F02
**Covers:** FR-01, FR-02, FR-03
**Source:** UI § 6 · contracts/screens.html
**Files:** Odd or Even Checker screen — layout

- [ ] **Build**
  - Below 600px: single column, full width with side margins, with Check and Clear side by side.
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
| 2 | Every message is shown word for word under the Number field: each `OEN-4001`–`OEN-4004` message, and "Unable to check the number right now. Please try again." when the checker can't be reached | UI § 4, § 8 · api-tasks.md Error codes | [ ] |
| 3 | Loading, Empty, Error and Success are built, with the four edge cases | UI § 5 | [ ] |
| 4 | Check calls `POST /api/odd-even-checks` with the entry exactly as typed, waits at most 5 seconds, and the screen does no checking of its own | UI § 8 · API § 2 | [ ] |
| 5 | Each breakpoint lays out as stated | UI § 6 | [ ] |
| 6 | Nothing out of scope is built: no sign-in, no history kept | requirements § 2 Out | [ ] |
| 7 | Every Development task has its unit tests in the same commit | § 1 | [ ] |

**Reviewed by:** — · **Date:** —

## 4 · UI end-to-end

#### E01 End-to-end fixtures
**Depends on:** F01, F03
**Covers:** AC-01–AC-06
**Source:** requirements § 4 Setup
**Files:** the end-to-end fixture file

- [ ] **Write**

  | Fixture | State | Used by |
  |---|---|---|
  | Fresh screen | Screen just opened by a visitor, with no sign-in: empty field, no result or message | AC-06, Other cases |
  | Earlier result 7 | `7` checked and "7 is an Odd number" shown | AC-01, AC-02, AC-03, AC-05 |
  | Checker unreachable | `POST /api/odd-even-checks` stubbed to return 400 `OEN-4000` or 500 `OEN-5000`, to fail with no network, or to not answer for more than 5 seconds | AC-04 |
  | Checker slow | `POST /api/odd-even-checks` stubbed to answer only when the test releases it, within 5 seconds | Loading, latest check, Clear during a check |

- [ ] **Run** — every end-to-end test starts from exactly these facts.

#### E02 End-to-end — Odd or Even Checker
**Depends on:** F03, F04, F05, F06, F07, F08, E01
**Covers:** FR-01, FR-02, FR-03, AC-01, AC-02, AC-03, AC-04, AC-05, AC-06
**Source:** UI § 4 Screen 1 · UI § 5 · UI § 6 · requirements § 4 AC-01–AC-06
**Files:** the Odd or Even Checker end-to-end test file

- [ ] **Write** — **Given** Earlier result 7, **when** the visitor replaces the entry with the input and clicks Check (AC-01, AC-02). The field still shows the input as typed:

  | Input | Result shown | Covers |
  |---|---|---|
  | `8` | "8 is an Even number" | AC-01/Positive even |
  | `7` | "7 is an Odd number" | AC-01/Positive odd |
  | `0` | "0 is an Even number" | AC-01/Zero |
  | `-4` | "-4 is an Even number" | AC-01/Negative even |
  | `-3` | "-3 is an Odd number" | AC-01/Negative odd |
  | `999999999` | "999999999 is an Odd number" | AC-01/Upper limit |
  | `-999999999` | "-999999999 is an Odd number" | AC-01/Lower limit |
  | `" 7 "` | "7 is an Odd number" | AC-02/Surrounding spaces, BR-08 |
  | `+8` | "8 is an Even number" | AC-02/Leading plus sign, BR-08 |
  | `1,000` | "1000 is an Even number" | AC-02/Thousands separator, BR-08 |

  **Refused** (AC-03) — the code's message under the Number field. The entry stays exactly as typed, "7 is an Odd number" is replaced, and focus is on the Number field.

  | Input | Code | Covers |
  |---|---|---|
  | `""` | `OEN-4001` | AC-03/Empty, BR-06 |
  | `abc` | `OEN-4002` | AC-03/Letters only, BR-07 |
  | `12abc` | `OEN-4002` | AC-03/Digits mixed with letters, BR-07 |
  | `#$` | `OEN-4002` | AC-03/Symbols only, BR-07 |
  | `4.5` | `OEN-4003` | AC-03/Decimal, BR-04 |
  | `4.0` | `OEN-4003` | AC-03/Decimal with zero fraction, BR-04 |
  | `1000000000` | `OEN-4004` | AC-03/Above upper limit, BR-05 |
  | `-1000000000` | `OEN-4004` | AC-03/Below lower limit, BR-05 |

  **Other cases**

  | Case | Given | When | Then | Covers |
  |---|---|---|---|---|
  | Request not valid | Earlier result 7, with Checker unreachable returning `OEN-4000` | Type `7`, click Check | "Unable to check the number right now. Please try again." under the field; entry `7`; "7 is an Odd number" replaced; focus on the field | AC-04, `OEN-4000` |
  | Internal error | Earlier result 7, with Checker unreachable returning `OEN-5000` | Type `7`, click Check | As above | AC-04, `OEN-5000` |
  | No network | Fresh screen, with Checker unreachable and no network | Type `7`, click Check | The same message under the field; entry `7` | AC-04 |
  | No answer in 5 seconds | Fresh screen, with Checker unreachable and no answer | Type `7`, click Check | After 5 seconds, the same message under the field; entry `7` | AC-04 |
  | Clear | Earlier result 7 | Click Clear | Field empty; no result or message | AC-05 |
  | Clear on an empty screen | Fresh screen | Click Clear | Field stays empty; no result or message | AC-06 |
  | Loading | Earlier result 7, with Checker slow | Type `8`, click Check | Check disabled; field and Clear usable; "7 is an Odd number" stays until released | FR-01 |
  | Latest check wins | Fresh screen, with Checker slow | Check `8`, then check `9`; release both, `9` first | Only "9 is an Odd number" shown | FR-01 |
  | Clear during a check | Fresh screen, with Checker slow | Type `8`, click Check, click Clear, release | Field empty; no result | AC-05 |
  | Mobile | Fresh screen at 375px wide | Open | Single column, full width with side margins; Check and Clear side by side | FR-01 |
  | Desktop | Fresh screen at 1280px wide | Open | Single column, centred, max width 480px | FR-01 |

- [ ] **Run** — all pass.

## 5 · Shoulder check (manual)

| AC / screen | Show | Expect | ✓ |
|---|---|---|---|
| AC-01 Classify a whole number | Check `8`, `0`, `-3`, `999999999` | "8 is an Even number" · "0 is an Even number" · "-3 is an Odd number" · "999999999 is an Odd number" | [ ] |
| AC-02 Clean up the entry before checking | Check `" 7 "`, `+8`, `1,000` | "7 is an Odd number" · "8 is an Even number" · "1000 is an Even number"; the field keeps each entry as typed | [ ] |
| AC-03 Refuse an entry that can't be checked | With "7 is an Odd number" shown, check `""`, `12abc`, `#$`, `4.0`, `-1000000000` | `OEN-4001` · `OEN-4002` · `OEN-4002` · `OEN-4003` · `OEN-4004` messages under the field; entry as typed; earlier result replaced | [ ] |
| AC-04 Checker can't be reached | Stop the service, type `7`, click Check | "Unable to check the number right now. Please try again."; entry stays `7` | [ ] |
| AC-05 Clear the entry and result | Entry `7`, "7 is an Odd number" shown; click Clear | Field empty; no result or message | [ ] |
| AC-06 Clear on an empty screen | Fresh screen; click Clear | Nothing changes; no message | [ ] |
| Odd or Even Checker — states | Loading · Empty · Error (refused, and can't be reached) · Success | As UI § 5 | [ ] |

**Checked by:** — · **With developer:** — · **Date:** —

## Coverage

| Requirement | Built by | Unit tested by | End-to-end | Shoulder check |
|---|---|---|---|---|
| FR-01 Classify and show a whole number | F01, F02, F03, F05, F07, F08 | F01, F02, F03, F05, F07, F08 | E02 | — |
| FR-02 Refuse and say why | F01, F04, F08 | F01, F04 | E02 | — |
| FR-03 Clear | F02, F06, F08 | F02, F06 | E02 | — |
| AC-01 Classify a whole number | F03 | F03 | E02 | ✓ |
| AC-02 Clean up the entry before checking | F03 | F03 | E02 | ✓ |
| AC-03 Refuse an entry that can't be checked | F04 | F04 | E02 | ✓ |
| AC-04 Checker can't be reached | F01, F05 | F01, F05 | E02 | ✓ |
| AC-05 Clear the entry and result | F06 | F06 | E02 | ✓ |
| AC-06 Clear on an empty screen | F06 | F06 | E02 | ✓ |
| BR-04 Decimals refused | F04 | F04 | E02 | — |
| BR-05 Range -999,999,999 to 999,999,999 | F04 | F04 | E02 | — |
| BR-06 Empty refused | F04 | F04 | E02 | — |
| BR-07 Not a number refused | F04 | F04 | E02 | — |
| BR-08 Cleaned number shown | F03 | F03 | E02 | — |
| `OEN-4000` | F01, F05 | F01, F05 | E02 | — |
| `OEN-4001` | F01, F04 | F01, F04 | E02 | — |
| `OEN-4002` | F01, F04 | F01, F04 | E02 | — |
| `OEN-4003` | F01, F04 | F01, F04 | E02 | — |
| `OEN-4004` | F01, F04 | F01, F04 | E02 | — |
| `OEN-5000` | F01, F05 | F01, F05 | E02 | — |

All requirements built and proved ✓

## Change log

| Date | Change | By |
|---|---|---|
| 2026-12-03 | v1 — initial tasks | Architect |
