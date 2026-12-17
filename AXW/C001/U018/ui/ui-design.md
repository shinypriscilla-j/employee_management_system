# Date-of-Birth Age Eligibility Checker – UI Design Specification

| Field | Details |
|---|---|
| **Project** | AXW |
| **Feature** | Date-of-Birth Age Eligibility Checker (AXW-C001-U018) |
| **Epic / Ticket** | – |
| **Target Repo** | `ArunVijay-VS/voting_check_ui` |
| **Target Branch** | `AXW-C001-U018-ui` |
| **Version** | v1.1.0 |
| **Status** | In Review |
| **UI/UX Designer** | – |
| **Product Owner** | – |
| **Technical Lead** | @ArunVijay-VS |
| **Last Updated** | 2026-12-17 |

---

## 1. Overview

A new date-of-birth screen sits next to the existing age-entry screen, and each screen links to the other (DEC-10, Q-05). On the date-of-birth screen a member of the public enters or picks their date of birth, presses Check Eligibility, and sees their age, whether they meet the minimum age requirement of 18, and a message. The screen refuses an empty, unreadable, not-real, future or over-120 date of birth, tells the person when the check can't be done, and lets them clear everything and start again. The age-entry screen is unchanged except for the link to the date-of-birth screen. No sign-in, and nothing is stored.

**Requirements and goals:** [requirements.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U018/requirements.md)
**In scope:** Screen 1 – Age-entry screen (existing, gains only a link to Screen 2); Screen 2 – Date-of-birth screen (new), with its result, field-error, could-not-check and loading states and a link back to Screen 1.
**Out of scope:** Any other change to the age-entry check, including its valid range and wording (OUT-01, DEC-11, DEC-12); criteria other than age such as citizenship, registration or voter ID, and any claim of legal eligibility to vote (OUT-02); voting ages by country or region (OUT-03); saving or showing past checks (OUT-04); sign-in or accounts (OUT-05); polling station lookup and voting history (OUT-06); age entry and date-of-birth entry on one screen (OUT-08).

Existing codebase: [docs/codebase-analysis/voting_check_ui.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U018/docs/codebase-analysis/voting_check_ui.md) (feature-dev @ b8a3e81)

## 2. Design Reference

| Item | Details |
|---|---|
| **Screens** | [contracts/screens.html](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U018/contracts/screens.html) – one frame for the age-entry screen and one per state of the date-of-birth screen |
| **Design System / Version** | None – the same plain page style as the age-entry check, no company design system (D-005) |
| **API Documentation** | [api-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U018/api/api-design.md) |

---

## 3. User Flow

**Entry points:** The person opens the age-entry screen (`/`) or the date-of-birth screen (`/date-of-birth`) directly, or follows the link from the other screen; no sign-in.
**Exit points:** The person leaves after reading the result, presses Clear to start again, or follows the link to the other screen.

```mermaid
flowchart TD
    AgeScreen["Age-entry screen"] -->|"Follow date of birth link (AC-11)"| DobInitial["Date-of-birth screen, field empty, no result"]
    DobInitial -->|"Check with valid date (AC-01 to AC-03)"| Result["Age and result shown"]
    DobInitial -.->|"Check with not-valid date (AC-04)"| FieldError["Field error shown"]
    DobInitial -.->|"Check, API refuses (AC-06)"| FieldError
    DobInitial -.->|"Check, service unreachable (AC-07)"| CheckFailed["Could not check message shown"]
    Result -->|"Change the date (AC-09)"| DobInitial
    Result -->|"Clear (AC-08)"| DobInitial
    FieldError -->|"Clear (AC-08)"| DobInitial
    CheckFailed -->|"Clear (AC-08)"| DobInitial
    DobInitial -->|"Follow age link (AC-11)"| AgeScreen
    Result -->|"Follow age link (AC-11)"| AgeScreen
    Result --> Exit(["Leave the page"])
```

---

## 4. Screen Specifications

### Screen 1 – Age-entry screen

| Attribute | Details |
|---|---|
| **Purpose** | Extends SCR-01: adds one link, "Check using your date of birth instead", that opens Screen 2 (FR-07, Q-05). Everything else – heading, field, buttons, messages, validation and its API call – is unchanged (FR-06, AC-10) |
| **Entry Points** | Opening `/`; the link on Screen 2 |
| **Primary Action** | Check (unchanged) |
| **Mock-up** | [contracts/screens.html](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U018/contracts/screens.html) – frame Age-entry screen |
| **Linked Requirements** | FR-06, FR-07; AC-10, AC-11 |

#### Content and Components

| Element | Component | Data Source / Field | Behavior / Notes |
|---|---|---|---|
| Existing age-entry check | Existing card (SCR-01) | Existing `POST /age-eligibility-checks` | Unchanged (AC-10) |
| Link "Check using your date of birth instead" | Text link, below the card | Static, goes to `/date-of-birth` | Opens Screen 2 with the date of birth field empty and no result (AC-11 From age entry) |

#### User Actions

| Action | Trigger | Result | API Call |
|---|---|---|---|
| Existing age checks | As before | As before (AC-10) | `POST /age-eligibility-checks` (unchanged) |
| Go to the date-of-birth check | Follow the link | Screen 2 opens, field empty, no result (AC-11) | None |

#### Fields and Validation

Unchanged from the existing age-entry design (AC-10).

### Screen 2 – Date-of-birth screen

| Attribute | Details |
|---|---|
| **Purpose** | New: a separate screen at `/date-of-birth` where a member of the public enters their date of birth and reads their age and whether they meet the minimum age requirement, or is told why the date was refused (FR-01 to FR-05). Links back to Screen 1 (FR-07) |
| **Entry Points** | Opening `/date-of-birth`; the link on Screen 1 |
| **Primary Action** | Check Eligibility |
| **Mock-up** | [contracts/screens.html](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U018/contracts/screens.html) – frames Initial, Loading, Result – met, Result – not met, Error – empty, Error – not valid, Error – future, Error – could not check |
| **Linked Requirements** | FR-01, FR-02, FR-03, FR-04, FR-05, FR-07; AC-01, AC-02, AC-03, AC-04, AC-06, AC-07, AC-08, AC-09, AC-11 |

#### Content and Components

| Element | Component | Data Source / Field | Behavior / Notes |
|---|---|---|---|
| Screen heading "Check using your date of birth" | Heading (h1) | Static | Browser tab title "Check using your date of birth" |
| Date of birth field, label "Your date of birth" | Date input: a picker that also allows typing | Entered by the person → `dateOfBirth` (`YYYY-MM-DD`) | The browser shows the date in the person's own format; the value sent is `YYYY-MM-DD`. An incomplete or impossible typed date is detected as not readable, not as empty. Pressing Enter does the same as Check Eligibility |
| Field error message | Inline error text under the date of birth field | Screen validation, or `error.message` for `AEC-4003` / `AEC-4004` / `AEC-4005` | "Please enter your date of birth.", "Please enter a valid date of birth." or "Date of birth cannot be in the future." (AC-04, AC-06); linked to the field so screen readers read it |
| Check Eligibility button | Primary button | – | Disabled and labelled "Checking…" while a check is in progress |
| Clear button | Secondary button | – | Always enabled |
| Age shown | Text in the result (live region) | `calculatedAge` | "Your age: 25" (AC-01) |
| Result | Status label in the result (live region) | `ageRequirementStatus` | `MET` → "Requirement met"; `NOT_MET` → "Requirement not met" (AC-01). Shown with an icon and the text, never by color alone |
| Result message | Text in the result (live region) | `ageRequirementMessage` | "You meet the minimum age requirement of 18 years." or "You must be at least 18 years old to meet the minimum age requirement." (AC-01). Never says "eligible to vote" (BR-11) |
| Could-not-check message | Alert message (live region) | Static text, or `error.message` for `AEC-4006` / `AEC-5000` | "We couldn't check your eligibility right now. Please try again." (AC-07) |
| Link "Enter your age instead" | Text link, below the card | Static, goes to `/` | Opens Screen 1 with the age field empty and no outcome (AC-11 From date of birth) |

#### User Actions

| Action | Trigger | Result | API Call |
|---|---|---|---|
| Check a valid date of birth | Press Check Eligibility (or Enter) with a date that passes the field rule | The age, result and message from the response are shown; the date stays in the field; no error is shown (AC-01, AC-02, AC-03) | `POST /date-of-birth-eligibility-checks` with `dateOfBirth` and `localDate` = the device's local date |
| Check a not-valid date of birth | Press Check Eligibility (or Enter) with a date that fails the field rule | The field error message is shown, no age or result is shown, the entered value stays, focus moves to the field (AC-04). No API call (D-003) | None |
| API refuses the date | Press Check Eligibility with a date that passes the field rule; the API returns `AEC-4003`, `AEC-4004` or `AEC-4005` | The API's `error.message` is shown under the field, the date stays, no age or result is shown, focus moves to the field (AC-06) | `POST /date-of-birth-eligibility-checks` |
| Check when the service can't be reached | Press Check Eligibility with a valid date; no answer within 10 seconds, a network failure, `AEC-4006` or `AEC-5000` | "We couldn't check your eligibility right now. Please try again." is shown, the date stays, no age or result is shown (AC-07) | `POST /date-of-birth-eligibility-checks` |
| Change the date of birth | Type in, pick, or delete from the field while a result is shown | The age, result and message disappear; nothing new is shown until Check Eligibility is pressed again (AC-09) | None |
| Clear | Press Clear | The date of birth field is emptied and every age, result, field error and could-not-check message is removed; focus moves to the field (AC-08) | None |
| Go to the age-entry check | Follow the link | Screen 1 opens, age field empty, no outcome (AC-11) | None |

#### Fields and Validation

| Field | Type | Required | Validation Rule | Error Message |
|---|---|---|---|---|
| Your date of birth | date | Yes | Same rule as `dateOfBirth` in api-design.md § 3, checked against the device's local date: nothing entered → empty; incomplete or not a real calendar date (29 February only in a leap year) → not valid (BR-04); later than today → future (BR-06); age above 120 → not valid (BR-07) | Empty: "Please enter your date of birth." Not valid or age above 120: "Please enter a valid date of birth." Future: "Date of birth cannot be in the future." |

---

## 5. UI States and Behavior

| State | Trigger | What the User Sees | Applies to Screen(s) |
|---|---|---|---|
| **Initial** | Screen opened (directly or by link), Clear pressed, or date changed after a result | Empty or edited date field, Check Eligibility and Clear buttons, the link to Screen 1, no message | Screen 2 (Screen 1 unchanged) |
| **Loading** | Check Eligibility pressed with a valid date; request in progress | Check Eligibility disabled and labelled "Checking…"; the field, Clear and the link stay usable | Screen 2 |
| **Empty** | N/A – because a successful check always returns an age and a result | – | – |
| **Error – field** | Date fails the field rule on screen, or the API returns `AEC-4003`, `AEC-4004` or `AEC-4005` | The matching message under the date field; entered value kept; no age or result (AC-04, AC-06) | Screen 2 |
| **Error – could not check** | No answer within 10 seconds, network failure, `AEC-4006` or `AEC-5000` | "We couldn't check your eligibility right now. Please try again."; date kept; no age or result (AC-07) | Screen 2 |
| **Success** | API returns `200` | Age, "Requirement met" or "Requirement not met", and the matching message (AC-01, AC-02, AC-03) | Screen 2 |
| **Partial Data** | N/A – because the response is all or nothing | – | – |
| **No Permission** | N/A – because every member of the public may use both screens and no AC refuses an actor | – | – |
| **Offline / Timeout** | Network lost or no answer within 10 seconds | Same as Error – could not check (AC-07) | Screen 2 |

### Edge Cases

| Case | Expected Behavior |
|---|---|
| 18th birthday today or tomorrow (2008-12-15 / 2008-12-16 on 2026-12-15) | Age 18, requirement met / age 17, requirement not met (AC-01, BR-01) |
| Born today | Age 0, requirement not met (AC-01, BR-08) |
| Age exactly 120 / 121 (1905-12-16 / 1905-12-15 on 2026-12-15) | 120 is checked; 121 shows "Please enter a valid date of birth." (AC-01, AC-04, BR-07) |
| Born 29 February, checked 28 February or 1 March of a non-leap year | Birthday counts from 1 March (AC-02, BR-05) |
| Person's local date differs from the UTC date | The device's local date is sent and used (AC-03, BR-03) |
| Check pressed again while a check is in progress | Ignored: the button is disabled until the answer or the 10-second limit |
| Date changed while a check is in progress | The late answer is discarded, so a result is never shown beside a date it wasn't for (AC-09) |
| Clear pressed while a check is in progress | The late answer is discarded; the screen stays cleared (AC-08) |
| Date changed while a field error or could-not-check message is shown | The message stays until Check Eligibility or Clear is pressed (only the result is removed on change, AC-09) |
| Link followed while a check is in progress or a result is shown | The other screen opens fresh; the late answer is discarded; coming back shows the starting state, nothing is kept (AC-11, OUT-04) |

---

## 6. Responsive Behavior

| Breakpoint | Width | Layout Changes |
|---|---|---|
| Mobile | < 600px | Single column; full-width field; buttons stacked full width, primary first; the link to the other screen below the card |
| Tablet | 600–1023px | One centred card up to 480px wide; buttons side by side; link below the card |
| Desktop | ≥ 1024px | Same as tablet |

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

How: text and controls at 4.5:1 or better; Screen 2 focus order date field → Check Eligibility → Clear → link; each screen has its own h1 and tab title; link text names its destination; the date field has a visible label and its error is linked to it; the result (age, status, message) is a polite live region and the could-not-check message an assertive one; result icons are decorative because the text carries the meaning; buttons and links at least 44×44px target; no animations.

## 8. API Dependencies

| Method | Endpoint | Used by Screen | Purpose | UI Handling on Failure |
|---|---|---|---|---|
| `POST` | `/date-of-birth-eligibility-checks` | Screen 2 | Work out the age and the requirement result for a valid date of birth (FR-02) | `AEC-4003`: show "Please enter your date of birth." under the field. `AEC-4004`: show "Please enter a valid date of birth." under the field. `AEC-4005`: show "Date of birth cannot be in the future." under the field. For these three, focus moves to the date field. `AEC-4006`, `AEC-5000`, network failure or no answer within 10 seconds: show "We couldn't check your eligibility right now. Please try again.", focus stays on Check Eligibility. In every case the date is kept and no age or result is shown |
| `POST` | `/age-eligibility-checks` | Screen 1 | Existing age-entry check, unchanged (FR-06, AC-10) | Unchanged from the existing design |

---

## 9. Assumptions, Decisions and Open Questions

### Assumptions

None.

### Decisions

| ID | Decision | Rationale | Decided By | Date |
|---|---|---|---|---|
| D-001 | Screen 2 calls one operation, `POST /date-of-birth-eligibility-checks`, sending `dateOfBirth` and `localDate` (the device's local date) as `YYYY-MM-DD` text | Matches DD-01 to DD-03 in api-design.md; the age must use the person's local date (DEC-06) | @ArunVijay-VS | 2026-12-15 |
| D-002 | No sign-in or permission check on either screen | Members of the public (OUT-05) | @ArunVijay-VS | 2026-12-15 |
| D-003 | Screen 2 refuses a not-valid date of birth itself and calls the API only for a valid one | Both must refuse (IN-04 to IN-07); avoids a needless call; same as the age-entry screen | @ArunVijay-VS | 2026-12-15 |
| D-004 | Wait up to 10 seconds; no answer, network failure, `AEC-4006` or `AEC-5000` show the could-not-check message | One clear rule for AC-07; same as the age-entry screen | @ArunVijay-VS | 2026-12-15 |
| D-005 | WCAG 2.2 AA; the same plain page style, no company design system; mobile, tablet and desktop | Same as the age-entry screen | @ArunVijay-VS | 2026-12-15 |
| D-006 | Replaces the earlier one-page layout: the date-of-birth check is its own screen at `/date-of-birth`; the age-entry screen stays at `/`. The app picks the screen from the URL path, with no router library added; each screen has a plain link to the other ("Check using your date of birth instead" / "Enter your age instead") | Two screens linked both ways (DEC-10, OUT-08, FR-07, Q-05); a plain path keeps the existing no-router app and adds no new dependency | @ArunVijay-VS | 2026-12-17 |
| D-007 | Runs locally only, not deployed | Same as the age-entry check (DD-05) | @ArunVijay-VS | 2026-12-15 |
| D-008 | The screens are built in `ArunVijay-VS/voting_check_ui` @ `AXW-C001-U018-ui`; the API they call in `ArunVijay-VS/voting_check_api` @ `AXW-C001-U018-api`, as recorded on the unit | Both repos and branches recorded on the unit | @ArunVijay-VS | 2026-12-17 |

### Open Questions

None.

## Change Log

| Version | Date | Author | Change Summary |
|---|---|---|---|
| 1.0.0 | 2026-12-15 | @ArunVijay-VS | Initial version |
| 1.1.0 | 2026-12-17 | @ArunVijay-VS | Two separate screens linked both ways instead of one page (DEC-10, OUT-08, FR-07, AC-11, Q-05); Target Branch set to `AXW-C001-U018-ui` |
