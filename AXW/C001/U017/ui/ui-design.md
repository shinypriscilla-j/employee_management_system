# Age Eligibility Checker – UI Design Specification

| Field | Details |
|---|---|
| **Project** | AXW |
| **Feature** | Age Eligibility Checker (AXW-C001-U017) |
| **Epic / Ticket** | – |
| **Target Repo** | `arunvijay-vs/voting_check_ui` |
| **Target Branch** | `main` |
| **Version** | v1.0.0 |
| **Status** | In Review |
| **UI/UX Designer** | – |
| **Product Owner** | – |
| **Technical Lead** | @shinypriscilla-j |
| **Last Updated** | 2026-12-15 |

---

## 1. Overview

One page where a member of the public types their age, presses Check and is told whether they are eligible to vote. The page refuses a blank or not-valid age, tells the person when the check can't be done, and lets them clear everything and start again. No sign-in, and nothing is stored.

**Requirements and goals:** [requirements.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U017/requirements.md)
**In scope:** Screen 1 – Age Eligibility Checker, with its outcome, field-error, could-not-check and loading states.
**Out of scope:** Criteria other than age such as citizenship or registration (OUT-01); voting ages by country or region (OUT-02); saving or showing past checks (OUT-03); sign-in or accounts (OUT-04).

## 2. Design Reference

| Item | Details |
|---|---|
| **Screens** | [contracts/screens.html](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U017/contracts/screens.html) – one frame per state |
| **Design System / Version** | None – one plain page with no company design system (D-005) |
| **API Documentation** | [api-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U017/api/api-design.md) |

---

## 3. User Flow

**Entry points:** The person opens the Age Eligibility Checker page directly; no sign-in.
**Exit points:** The person leaves the page after reading the outcome, or presses Clear to start again.

```mermaid
flowchart TD
    Entry(["Open the checker page"]) --> Checker["Age checker, no outcome shown"]
    Checker -->|"Check with valid age (AC-01)"| Result["Outcome shown"]
    Checker -.->|"Check with blank or invalid age (AC-02)"| FieldError["Field error shown"]
    Checker -.->|"Check, service unreachable (AC-04)"| CheckFailed["Could not check message shown"]
    Result -->|"Change the age (AC-06)"| Checker
    Result -->|"Clear (AC-05)"| Checker
    FieldError -->|"Clear (AC-05)"| Checker
    CheckFailed -->|"Clear (AC-05)"| Checker
    Result --> Exit(["Leave the page"])
```

---

## 4. Screen Specifications

### Screen 1 – Age Eligibility Checker

| Attribute | Details |
|---|---|
| **Purpose** | New. Let a member of the public enter their age, check it and read whether they are eligible to vote, or be told why the age was refused (FR-01 to FR-06) |
| **Entry Points** | Opening the page |
| **Primary Action** | Check |
| **Mock-up** | [contracts/screens.html](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U017/contracts/screens.html) – frames Initial, Loading, Success – eligible, Success – not eligible, Error – field blank, Error – field not valid, Error – could not check |
| **Linked Requirements** | FR-01, FR-02, FR-03, FR-04, FR-05, FR-06; AC-01, AC-02, AC-04, AC-05, AC-06 |

#### Content and Components

| Element | Component | Data Source / Field | Behavior / Notes |
|---|---|---|---|
| Page heading "Check if you can vote" | Heading (h1) | Static | – |
| Age field, label "Your age" | Text input, numeric keypad on mobile | Entered by the person → `enteredAge` | A text box, not a number box, so values like "abc" or "17.5" reach validation and get the AC-02 message. No length limit. Pressing Enter does the same as Check |
| Field error message | Inline error text under the age field | Screen validation, or `error.message` for `AEC-4001` / `AEC-4002` | Shows "Please enter your age." or "Please enter a valid age between 1 and 120." (AC-02); linked to the field so screen readers read it |
| Check button | Primary button | – | Disabled and labelled "Checking…" while a check is in progress |
| Clear button | Secondary button | – | Always enabled |
| Outcome message | Status message (live region) | `eligibilityMessage` | "You are eligible to vote." or "You are not eligible to vote." (AC-01). Shown with an icon and the text, never by color alone |
| Could-not-check message | Alert message (live region) | Static text, or `error.message` for `AEC-5000` | "We couldn't check your eligibility right now. Please try again." (AC-04) |

#### User Actions

| Action | Trigger | Result | API Call |
|---|---|---|---|
| Check a valid age | Press Check (or Enter) with an age that passes the field rule | The outcome message from `eligibilityMessage` is shown; the age stays in the field; no error is shown (AC-01) | `POST /age-eligibility-checks` |
| Check a blank or not-valid age | Press Check (or Enter) with an age that fails the field rule | The field error message is shown, no outcome is shown, the entered value stays, focus moves to the age field (AC-02). No API call (D-003) | None |
| Check when the service can't be reached | Press Check with a valid age; no answer within 10 seconds, a network failure or `AEC-5000` | "We couldn't check your eligibility right now. Please try again." is shown, the age stays, no outcome is shown (AC-04) | `POST /age-eligibility-checks` |
| Change the age | Type in, or delete from, the age field while an outcome is shown | The outcome message disappears; nothing new is shown until Check is pressed again (AC-06) | None |
| Clear | Press Clear | The age field is emptied and every outcome, field error and could-not-check message is removed; focus moves to the age field (AC-05) | None |

#### Fields and Validation

| Field | Type | Required | Validation Rule | Error Message |
|---|---|---|---|---|
| Your age | text | Yes | Same rule as `enteredAge` in api-design.md § 3: ignore spaces before and after (BR-04); empty after that → blank (BR-03); otherwise digits only, leading zeros allowed, no sign or decimal point, value 1 to 120 inclusive (BR-02, BR-04) | Blank: "Please enter your age." Not valid: "Please enter a valid age between 1 and 120." |

---

## 5. UI States and Behavior

| State | Trigger | What the User Sees | Applies to Screen(s) |
|---|---|---|---|
| **Initial** | Page opened, or Clear pressed, or age changed after an outcome | Empty or edited age field, Check and Clear buttons, no message | Screen 1 |
| **Loading** | Check pressed with a valid age; request in progress | Check disabled and labelled "Checking…"; age field and Clear stay usable | Screen 1 |
| **Empty** | N/A – because a successful check always returns an outcome | – | – |
| **Error – field** | Age fails the field rule on screen, or the API returns `AEC-4001` / `AEC-4002` | The matching field error under the age field; entered value kept; no outcome (AC-02) | Screen 1 |
| **Error – could not check** | No answer within 10 seconds, network failure, or `AEC-5000` | "We couldn't check your eligibility right now. Please try again."; age kept; no outcome (AC-04) | Screen 1 |
| **Success** | API returns `200` | "You are eligible to vote." or "You are not eligible to vote." (AC-01) | Screen 1 |
| **Partial Data** | N/A – because the response is all or nothing | – | – |
| **No Permission** | N/A – because every member of the public may use the page and no AC refuses an actor | – | – |
| **Offline / Timeout** | Network lost or no answer within 10 seconds | Same as Error – could not check (AC-04) | Screen 1 |

### Edge Cases

| Case | Expected Behavior |
|---|---|
| Spaces around the age, e.g. " 18 " | Treated as 18 and checked (AC-01, BR-04) |
| Leading zero, e.g. "018" | Treated as 18 and checked (AC-01, BR-04) |
| Spaces only | Treated as blank: "Please enter your age." (AC-02, BR-04) |
| Boundaries 1, 17, 18, 120 | Valid; 1 and 17 not eligible, 18 and 120 eligible (AC-01, BR-01, BR-02) |
| 0, 121, -5, +18, 17.5, 18.0, abc | Not valid: "Please enter a valid age between 1 and 120." (AC-02, BR-02, BR-04) |
| Check pressed again while a check is in progress | Ignored: the Check button is disabled until the answer or the 10-second limit |
| Age changed while a check is in progress | The late answer is discarded, so an outcome is never shown beside an age it wasn't for (AC-06) |
| Clear pressed while a check is in progress | The late answer is discarded; the page stays cleared (AC-05) |
| Age changed while a field error or could-not-check message is shown | The message stays until Check or Clear is pressed (only the outcome is removed on change, AC-06) |

---

## 6. Responsive Behavior

| Breakpoint | Width | Layout Changes |
|---|---|---|
| Mobile | < 600px | Single column, full-width age field; Check and Clear stacked full width, Check first |
| Tablet | 600–1023px | Centred card up to 480px wide; Check and Clear side by side |
| Desktop | ≥ 1024px | Same as tablet: centred card up to 480px wide |

---

## 7. Accessibility

Target standard: WCAG 2.2 AA (D-005)

- [x] Color contrast meets the target ratio for text and controls
- [x] All actions are reachable and usable by keyboard alone
- [x] Focus order is logical and the focus indicator is visible
- [x] Interactive elements and status changes have screen-reader labels
- [x] Images and icons have alt text or are marked decorative
- [x] Status is never conveyed by color alone
- [x] Touch targets meet the minimum size
- [x] Animations respect reduced-motion settings

How: text and controls at 4.5:1 or better; focus order age field → Check → Clear; the age field has a visible label and its error is linked to it; the outcome is a polite live region and the could-not-check message an assertive one; outcome icons are decorative because the sentence carries the meaning; buttons at least 44×44px; no animations.

## 8. API Dependencies

| Method | Endpoint | Used by Screen | Purpose | UI Handling on Failure |
|---|---|---|---|---|
| `POST` | `/age-eligibility-checks` | Screen 1 | Check a valid age and get the outcome (FR-02) | `AEC-4001`: show "Please enter your age." under the field, focus to the age field. `AEC-4002`: show "Please enter a valid age between 1 and 120." under the field, focus to the age field. `AEC-5000`, network failure or no answer within 10 seconds: show "We couldn't check your eligibility right now. Please try again.", focus stays on Check. In every case the age is kept and no outcome is shown |

---

## 9. Assumptions, Decisions and Open Questions

### Assumptions

None.

### Decisions

| ID | Decision | Rationale | Decided By | Date |
|---|---|---|---|---|
| D-001 | The screen calls one operation, `POST /age-eligibility-checks`, sending the age as text in `enteredAge` | Matches DD-01 in api-design.md; lets both sides apply BR-04 the same way | @shinypriscilla-j | 2026-12-14 |
| D-002 | No sign-in or permission check on the page | Members of the public, OUT-04 | @shinypriscilla-j | 2026-12-14 |
| D-003 | The screen refuses a blank or not-valid age itself and calls the API only for a valid one | Both must refuse (IN-04, IN-05, DEC-04); avoids a needless call | @shinypriscilla-j | 2026-12-14 |
| D-004 | Wait up to 10 seconds; no answer, network failure or `AEC-5000` show the could-not-check message | One clear rule for AC-04 | @shinypriscilla-j | 2026-12-14 |
| D-005 | WCAG 2.2 AA; one plain page, no company design system; mobile, tablet and desktop | Public-facing page with a single task | @shinypriscilla-j | 2026-12-14 |
| D-006 | Runs locally only, not deployed | Not deployed for now (DD-03) | @shinypriscilla-j | 2026-12-14 |
| D-007 | The screen is built in its own repo, `arunvijay-vs/voting_check_ui` @ `main`, separate from the API repo `arunvijay-vs/voting_check_api` | Target repo for the UI given by @ArunVijay-VS | @ArunVijay-VS | 2026-12-15 |

### Open Questions

None.
