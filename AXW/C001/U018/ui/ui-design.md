# Date-of-Birth Age Eligibility Checker – UI Design Specification

| Field | Details |
|---|---|
| **Project** | AXW |
| **Feature** | Date-of-Birth Age Eligibility Checker (AXW-C001-U018) |
| **Epic / Ticket** | – |
| **Target Repo** | `ArunVijay-VS/voting_check_ui` |
| **Target Branch** | `AXW-C001-U018-ui` |
| **Version** | v1.0.0 |
| **Status** | In Review |
| **UI/UX Designer** | – |
| **Product Owner** | – |
| **Technical Lead** | @ArunVijay-VS |
| **Last Updated** | 2026-12-17 |

---

## 1. Overview

The existing checker page gains a second section where a member of the public enters or picks their date of birth, presses Check Eligibility, and sees their age, whether they meet the minimum age requirement of 18, and a message. The section refuses an empty, unreadable, not-real, future or over-120 date of birth, tells the person when the check can't be done, and lets them clear everything and start again. The age-entry section above it is unchanged. No sign-in, and nothing is stored.

**Requirements and goals:** [requirements.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U018/requirements.md)
**In scope:** Screen 1 – Voter eligibility checker page, extended with the date-of-birth section and its result, field-error, could-not-check and loading states.
**Out of scope:** Any change to the age-entry section (OUT-01); criteria other than age such as citizenship, registration or voter ID, and any claim of legal eligibility to vote (OUT-02); voting ages by country or region (OUT-03); saving or showing past checks (OUT-04); sign-in or accounts (OUT-05); polling station lookup and voting history (OUT-06).

Existing codebase: docs/codebase-analysis/voting_check_ui.md (commit b8a3e81)

## 2. Design Reference

| Item | Details |
|---|---|
| **Screens** | [contracts/screens.html](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U018/contracts/screens.html) – one frame per state of the date-of-birth section |
| **Design System / Version** | None – the same plain page as the age-entry check, no company design system (D-005) |
| **API Documentation** | [api-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U018/api/api-design.md) |

---

## 3. User Flow

**Entry points:** The person opens the checker page directly and goes to the "Check using your date of birth" section; no sign-in.
**Exit points:** The person leaves the page after reading the result, or presses Clear to start again.

```mermaid
flowchart TD
    Entry(["Open the checker page"]) --> DobSection["Date of birth section, no result shown"]
    DobSection -->|"Check with valid date (AC-01 to AC-03)"| Result["Age and result shown"]
    DobSection -.->|"Check with not-valid date (AC-04)"| FieldError["Field error shown"]
    DobSection -.->|"Check, API refuses (AC-06)"| FieldError
    DobSection -.->|"Check, service unreachable (AC-07)"| CheckFailed["Could not check message shown"]
    Result -->|"Change the date (AC-09)"| DobSection
    Result -->|"Clear (AC-08)"| DobSection
    FieldError -->|"Clear (AC-08)"| DobSection
    CheckFailed -->|"Clear (AC-08)"| DobSection
    Result --> Exit(["Leave the page"])
```

---

## 4. Screen Specifications

### Screen 1 – Voter eligibility checker page

| Attribute | Details |
|---|---|
| **Purpose** | Extends SCR-01: adds a second section, "Check using your date of birth", below the unchanged age-entry section, where a member of the public enters their date of birth and reads their age and whether they meet the minimum age requirement, or is told why the date was refused (FR-01 to FR-05). The age-entry section is reused unchanged (FR-06) |
| **Entry Points** | Opening the page |
| **Primary Action** | Check Eligibility |
| **Mock-up** | [contracts/screens.html](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U018/contracts/screens.html) – frames Initial, Loading, Result – met, Result – not met, Error – empty, Error – not valid, Error – future, Error – could not check |
| **Linked Requirements** | FR-01, FR-02, FR-03, FR-04, FR-05, FR-06; AC-01, AC-02, AC-03, AC-04, AC-06, AC-07, AC-08, AC-09, AC-10 |

#### Content and Components

| Element | Component | Data Source / Field | Behavior / Notes |
|---|---|---|---|
| Age-entry section | Existing card (SCR-01) | Existing `POST /age-eligibility-checks` | Unchanged: same heading, field, buttons and messages (AC-10) |
| Section heading "Check using your date of birth" | Heading (h2) | Static | Below the age-entry section |
| Date of birth field, label "Your date of birth" | Date input: a picker that also allows typing | Entered by the person → `dateOfBirth` (`YYYY-MM-DD`) | The browser shows the date in the person's own format; the value sent is `YYYY-MM-DD`. An incomplete or impossible typed date is detected as not readable, not as empty. Pressing Enter does the same as Check Eligibility |
| Field error message | Inline error text under the date of birth field | Screen validation, or `error.message` for `AEC-4003` / `AEC-4004` / `AEC-4005` | "Please enter your date of birth.", "Please enter a valid date of birth." or "Date of birth cannot be in the future." (AC-04, AC-06); linked to the field so screen readers read it |
| Check Eligibility button | Primary button | – | Disabled and labelled "Checking…" while a check is in progress |
| Clear button | Secondary button | – | Always enabled |
| Age shown | Text in the result (live region) | `calculatedAge` | "Your age: 25" (AC-01) |
| Result | Status label in the result (live region) | `ageRequirementStatus` | `MET` → "Requirement met"; `NOT_MET` → "Requirement not met" (AC-01). Shown with an icon and the text, never by color alone |
| Result message | Text in the result (live region) | `ageRequirementMessage` | "You meet the minimum age requirement of 18 years." or "You must be at least 18 years old to meet the minimum age requirement." (AC-01). Never says "eligible to vote" (BR-11) |
| Could-not-check message | Alert message (live region) | Static text, or `error.message` for `AEC-4006` / `AEC-5000` | "We couldn't check your eligibility right now. Please try again." (AC-07) |

#### User Actions

| Action | Trigger | Result | API Call |
|---|---|---|---|
| Check a valid date of birth | Press Check Eligibility (or Enter) with a date that passes the field rule | The age, result and message from the response are shown; the date stays in the field; no error is shown (AC-01, AC-02, AC-03) | `POST /date-of-birth-eligibility-checks` with `dateOfBirth` and `localDate` = the device's local date |
| Check a not-valid date of birth | Press Check Eligibility (or Enter) with a date that fails the field rule | The field error message is shown, no age or result is shown, the entered value stays, focus moves to the field (AC-04). No API call (D-003) | None |
| API refuses the date | Press Check Eligibility with a date that passes the field rule; the API returns `AEC-4003`, `AEC-4004` or `AEC-4005` | The API's `error.message` is shown under the field, the date stays, no age or result is shown, focus moves to the field (AC-06) | `POST /date-of-birth-eligibility-checks` |
| Check when the service can't be reached | Press Check Eligibility with a valid date; no answer within 10 seconds, a network failure, `AEC-4006` or `AEC-5000` | "We couldn't check your eligibility right now. Please try again." is shown, the date stays, no age or result is shown (AC-07) | `POST /date-of-birth-eligibility-checks` |
| Change the date of birth | Type in, pick, or delete from the field while a result is shown | The age, result and message disappear; nothing new is shown until Check Eligibility is pressed again (AC-09) | None |
| Clear | Press Clear | The date of birth field is emptied and every age, result, field error and could-not-check message in this section is removed; focus moves to the field (AC-08) | None |

#### Fields and Validation

| Field | Type | Required | Validation Rule | Error Message |
|---|---|---|---|---|
| Your date of birth | date | Yes | Same rule as `dateOfBirth` in api-design.md § 3, checked against the device's local date: nothing entered → empty; incomplete or not a real calendar date (29 February only in a leap year) → not valid (BR-04); later than today → future (BR-06); age above 120 → not valid (BR-07) | Empty: "Please enter your date of birth." Not valid or age above 120: "Please enter a valid date of birth." Future: "Date of birth cannot be in the future." |

---

## 5. UI States and Behavior

| State | Trigger | What the User Sees | Applies to Screen(s) |
|---|---|---|---|
| **Initial** | Page opened, Clear pressed, or date changed after a result | Empty or edited date field, Check Eligibility and Clear buttons, no message | Screen 1 |
| **Loading** | Check Eligibility pressed with a valid date; request in progress | Check Eligibility disabled and labelled "Checking…"; the field and Clear stay usable | Screen 1 |
| **Empty** | N/A – because a successful check always returns an age and a result | – | – |
| **Error – field** | Date fails the field rule on screen, or the API returns `AEC-4003`, `AEC-4004` or `AEC-4005` | The matching message under the date field; entered value kept; no age or result (AC-04, AC-06) | Screen 1 |
| **Error – could not check** | No answer within 10 seconds, network failure, `AEC-4006` or `AEC-5000` | "We couldn't check your eligibility right now. Please try again."; date kept; no age or result (AC-07) | Screen 1 |
| **Success** | API returns `200` | Age, "Requirement met" or "Requirement not met", and the matching message (AC-01, AC-02, AC-03) | Screen 1 |
| **Partial Data** | N/A – because the response is all or nothing | – | – |
| **No Permission** | N/A – because every member of the public may use the page and no AC refuses an actor | – | – |
| **Offline / Timeout** | Network lost or no answer within 10 seconds | Same as Error – could not check (AC-07) | Screen 1 |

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
| Clear pressed while a check is in progress | The late answer is discarded; the section stays cleared (AC-08) |
| Date changed while a field error or could-not-check message is shown | The message stays until Check Eligibility or Clear is pressed (only the result is removed on change, AC-09) |
| Using one section while the other shows a result | The two sections are independent: checking, changing or clearing one never changes the other (FR-06) |

---

## 6. Responsive Behavior

| Breakpoint | Width | Layout Changes |
|---|---|---|
| Mobile | < 600px | Single column; the age-entry section, then the date-of-birth section; full-width date field; Check Eligibility and Clear stacked full width, Check Eligibility first |
| Tablet | 600–1023px | Both sections as centred cards up to 480px wide, one above the other; buttons side by side |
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

How: text and controls at 4.5:1 or better; focus order age-entry section, then date field → Check Eligibility → Clear; the date field has a visible label and its error is linked to it; the result (age, status, message) is a polite live region and the could-not-check message an assertive one; result icons are decorative because the text carries the meaning; buttons at least 44×44px; no animations.

## 8. API Dependencies

| Method | Endpoint | Used by Screen | Purpose | UI Handling on Failure |
|---|---|---|---|---|
| `POST` | `/date-of-birth-eligibility-checks` | Screen 1 | Work out the age and the requirement result for a valid date of birth (FR-02) | `AEC-4003`: show "Please enter your date of birth." under the field. `AEC-4004`: show "Please enter a valid date of birth." under the field. `AEC-4005`: show "Date of birth cannot be in the future." under the field. For these three, focus moves to the date field. `AEC-4006`, `AEC-5000`, network failure or no answer within 10 seconds: show "We couldn't check your eligibility right now. Please try again.", focus stays on Check Eligibility. In every case the date is kept and no age or result is shown |
| `POST` | `/age-eligibility-checks` | Screen 1 | Existing age-entry check, unchanged (FR-06, AC-10) | Unchanged from the existing design |

---

## 9. Assumptions, Decisions and Open Questions

### Assumptions

None.

### Decisions

| ID | Decision | Rationale | Decided By | Date |
|---|---|---|---|---|
| D-001 | The section calls one operation, `POST /date-of-birth-eligibility-checks`, sending `dateOfBirth` and `localDate` (the device's local date) as `YYYY-MM-DD` text | Matches DD-01 to DD-03 in api-design.md; the age must use the person's local date (DEC-06) | @ArunVijay-VS | 2026-12-15 |
| D-002 | No sign-in or permission check on the page | Members of the public (OUT-05) | @ArunVijay-VS | 2026-12-15 |
| D-003 | The section refuses a not-valid date of birth itself and calls the API only for a valid one | Both must refuse (IN-04 to IN-07); avoids a needless call; same as the age-entry section | @ArunVijay-VS | 2026-12-15 |
| D-004 | Wait up to 10 seconds; no answer, network failure, `AEC-4006` or `AEC-5000` show the could-not-check message | One clear rule for AC-07; same as the age-entry section | @ArunVijay-VS | 2026-12-15 |
| D-005 | WCAG 2.2 AA; the same plain page, no company design system; mobile, tablet and desktop | Same as the age-entry section | @ArunVijay-VS | 2026-12-15 |
| D-006 | A second card, "Check using your date of birth", below the unchanged age-entry card on the same page, with a date picker that also allows typing | The date-of-birth check sits alongside the age check (DEC-01) | @ArunVijay-VS | 2026-12-15 |
| D-007 | Runs locally only, not deployed | Same as the age-entry check (DD-05) | @ArunVijay-VS | 2026-12-15 |
| D-008 | The screen is built in `ArunVijay-VS/voting_check_ui` @ `AXW-C001-U018-ui`; the API it calls in `ArunVijay-VS/voting_check_api` @ `AXW-C001-U018-api`, as recorded on the unit | Both repos and branches recorded on the unit; branches changed from `main` on 2026-12-17 to match the unit | @ArunVijay-VS | 2026-12-17 |

### Open Questions

None.
