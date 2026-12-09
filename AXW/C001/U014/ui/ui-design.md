# Product Search – UI Design Specification

| Field | Details |
|---|---|
| **Project** | `AXW` |
| **Feature** | `Search for Products by Name (AXW-C001-U014)` |
| **Epic / Ticket** | – |
| **Version** | `v1.0.1` |
| **Status** | `In Review` |
| **UI/UX Designer** | – |
| **Product Owner** | – |
| **Technical Lead** | – |
| **Last Updated** | `2026-12-09` |

---

## 1. Overview

Lets any customer, signed in or not, search the product catalogue by product name and see every match from A to Z with its image, name and price, so they can quickly find what they're looking for. The customer is told when nothing matches, when the search text is too short and when the search can't be completed.

**Requirements and goals:** [requirements.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U014/requirements.md)
**In scope:** The Product Search page: starting a search with the button or Enter (FR-01), the results list (FR-02), the no-match message (FR-03), the too-short message (FR-04) and the error message (FR-05).
**Out of scope:** Changing products (OUT-01), searching by anything other than the name (OUT-02), filtering or re-ordering the results (OUT-03), and opening a product or buying from the results (OUT-04).

## 2. Design Reference

| Item | Details |
|---|---|
| **Screens** | [contracts/screens.html](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U014/contracts/screens.html) |
| **Design System / Version** | – |
| **API Documentation** | [api-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U014/api/api-design.md) |

---

## 3. User Flow

**Entry points:** The customer opens `/products/search` (D-012), signed in or not (BR-06).
**Exit points:** The customer leaves the page.

```mermaid
flowchart TD
    Entry(["Open Product Search"]) --> Start["Product Search, nothing searched"]
    Start -->|"Search or Enter, 2 or more characters (AC-07)"| Searching["Product Search, searching"]
    Start -.->|"Fewer than 2 characters (AC-04)"| TooShort["Product Search with too short message"]
    Searching -->|"Matches found (AC-01, AC-02)"| Results["Product Search with results"]
    Searching -->|"No match (AC-03)"| NoMatch["Product Search with no products message"]
    Searching -.->|"Cannot be completed (AC-05)"| Failed["Product Search with error message"]
    Results -->|"New search (AC-06)"| Searching
    Results -.->|"Too short (AC-06)"| TooShort
    NoMatch -->|"New search"| Searching
    Failed -->|"New search"| Searching
    TooShort -->|"Search with 2 or more characters"| Searching
    Results --> Leave(["Leave the page"])
```

---

## 4. Screen Specifications

### Screen 1 – Product Search

| Attribute | Details |
|---|---|
| **Purpose** | Let any customer search products by name (FR-01) and see every match from A to Z with image, name and price (FR-02). Say when nothing matches (FR-03), when the search text is too short (FR-04) and when the search can't be completed (FR-05) |
| **Entry Points** | Opening `/products/search` |
| **Primary Action** | Search |
| **Mock-up** | [contracts/screens.html](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U014/contracts/screens.html) – Screen 1 – Product Search (the "Mockup controls" panel below it is not part of the screen) |
| **Linked Requirements** | FR-01, FR-02, FR-03, FR-04, FR-05, AC-01 to AC-07 |

#### Content and Components

| Element | Component | Data Source / Field | Behavior / Notes |
|---|---|---|---|
| Heading | Page title | – | "Search Products" |
| Search box | Text input with visible label "Search products" | Sent as `GET /api/products` → `searchText` | No character limit (BR-07). Keeps the typed text after every search (AC-04, AC-05, AC-06). Enter starts the search (Q-05, AC-07) |
| Search | Primary button | – | Starts the search (AC-07). Disabled, with the label "Searching…", while a search is in progress (D-007) |
| Search message | Inline message under the search box | Screen check, or the `message` of `PRD-4001`, `PRD-5000`, `PRD-5030` | "Enter at least 2 characters" (AC-04), "No products found" (AC-03) or "Something went wrong. Please try again." (AC-05). Replaced or removed by the next search |
| Results list | List, one row per product | `GET /api/products` → `products[]` | In the order returned, A to Z (BR-03, AC-01). Cleared at the start of every search (AC-06) |
| Product image | Image in each row | `products[].imageUrl` | Alt text is the product name. `null`, or an image that fails to load, shows the placeholder image that comes with the page (BR-05, AC-02, D-009) |
| Product name | Text in each row | `products[].productName` | Shown as held. Long names wrap (FR-02) |
| Product price | Text in each row | `products[].priceInRupees` | Shown as ₹ with Indian digit grouping and 2 decimals: "1299.50" → "₹1,299.50", "100000.00" → "₹1,00,000.00" (BR-04, Q-01, AC-02) |

#### User Actions

| Action | Trigger | Result | API Call |
|---|---|---|---|
| Search with matches | Type 2 or more characters (after trimming) and select Search or press Enter, signed in or not | Every match, A to Z, each with image, name and price (AC-01, AC-02, AC-07) | `GET /api/products?searchText=<trimmed text>` |
| Search with no match | As above, and `products` is empty | "No products found". No products listed (AC-03) | `GET /api/products` |
| Search with text too short | Select Search or press Enter with fewer than 2 characters after trimming | "Enter at least 2 characters". No call is made. No products listed. The text stays (AC-04, D-006) | None. `PRD-4001` from the API is shown the same way |
| Search can't be completed | As for a search with matches, and `PRD-5000` or `PRD-5030` comes back, there's no network, or there's no answer within 5 seconds | "Something went wrong. Please try again." No products listed. The text stays (AC-05, D-008) | `GET /api/products` |
| New search after results | Start any search while results are shown | The earlier results are removed first, then the new outcome shows (AC-06) | `GET /api/products`, or none if too short |

#### Fields and Validation

| Field | Type | Required | Validation Rule | Error Message |
|---|---|---|---|---|
| Search box | text | Yes | Remove spaces at the start and end, and then at least 2 characters (BR-01, DEC-04). No maximum (BR-07). The same rule as `searchText` | "Enter at least 2 characters" |

---

## 5. UI States and Behavior

| State | Trigger | What the User Sees | Applies to Screen(s) |
|---|---|---|---|
| **Loading** | `GET /api/products` in progress | The earlier results and message removed. Search disabled, with the label "Searching…". The text stays in the box (AC-06, D-007) | Screen 1 |
| **Empty** | Page just opened, nothing searched yet | The heading, the search box and Search. No list, no message | Screen 1 |
| **Error** | Too short (screen check or `PRD-4001`), or `PRD-5000`, `PRD-5030`, no network, or no answer within 5 seconds | Too short: "Enter at least 2 characters" (AC-04). Can't be completed: "Something went wrong. Please try again." (AC-05). No products listed. The text stays. Focus stays in the search box | Screen 1 |
| **Success** | `200` with products (AC-01, AC-02) | Every match, A to Z, with image, name and ₹ price | Screen 1 |
| **No results** | `200` with an empty `products` (AC-03) | "No products found". No products listed | Screen 1 |
| **Partial Data** | `200` with a product whose `imageUrl` is `null` or whose image fails to load (BR-05) | The placeholder image in that row | Screen 1 |
| **No Permission** | N/A – anyone may search, signed in or not (BR-06) | – | – |

### Edge Cases

| Case | Expected Behavior |
|---|---|
| Search started again while one is in progress | Not possible: Search and Enter are disabled until it finishes (D-007) |
| "50%" or other special characters | Sent URL-encoded and matched as typed (Q-04, AC-01) |
| Very long search text | Accepted and searched (BR-07, AC-03) |
| A very long product name | Wraps onto the next line and is never cut off |
| Many matches, up to a few thousand | All listed. The page scrolls (DEC-03, D-013) |

---

## 6. Responsive Behavior

| Breakpoint | Width | Layout Changes |
|---|---|---|
| Mobile | < 600px | Single column. Search sits under the search box at full width. Each row: image on the left, name and price stacked on the right |
| Tablet | 600–1023px | As desktop |
| Desktop | ≥ 1024px | Single column, centred, max width 720px. Search sits beside the search box. Each row: image, name, then price on the right |

---

## 7. Accessibility

N/A – because accessibility is set at project level, not per unit.

## 8. API Dependencies

| Method | Endpoint | Used by Screen | Purpose | UI Handling on Failure |
|---|---|---|---|---|
| `GET` | `/api/products` | Screen 1 | Search products by name (FR-01 to FR-05) | `PRD-4001` → "Enter at least 2 characters", no products, text kept, focus in the search box (AC-04). `PRD-5000`, `PRD-5030`, no network or no answer within 5 seconds → "Something went wrong. Please try again.", no products, text kept, focus in the search box (AC-05, AC-06) |

---

## 9. Assumptions, Decisions and Open Questions

### Assumptions

None.

### Decisions

| ID | Decision | Rationale | Decided By | Date |
|---|---|---|---|---|
| D-001 | REST, JSON over HTTPS, built in Python. No sign-in and no rate limit | Same stack as earlier units. BR-06 needs no sign-in. No limit is given | @shinypriscilla-j | 2026-12-09 |
| D-002 | One operation: `GET /api/products?searchText=…` | The path is from the original specification. The parameter is renamed from `search` so it says what it holds | @shinypriscilla-j | 2026-12-09 |
| D-003 | The response is `ProductSearchResponse` with `products[]` of `productId`, `productName`, `priceInRupees` (a 2-decimal string) and `imageUrl` (nullable). The screen formats the price | No precision is lost. The rupee format is display only (Q-01) | @shinypriscilla-j | 2026-12-09 |
| D-004 | Error codes use the prefix `PRD`: `PRD-4001`, `PRD-5000`, `PRD-5030` | Products. Kept apart from other units' codes, and permanent once stored | @shinypriscilla-j | 2026-12-09 |
| D-005 | Trim, then plain-text match with case ignored and no wildcards. Order by name with case ignored and digits first, then by `productId` | Meets BR-02, Q-03 and Q-04 with a stable order | @shinypriscilla-j | 2026-12-09 |
| D-006 | The screen checks the 2-character minimum before calling the API, and the API checks it again | AC-04 says no search is made | @shinypriscilla-j | 2026-12-09 |
| D-007 | Search and Enter are disabled while a search is in progress | Results from an older search can never replace newer ones (AC-06) | @shinypriscilla-j | 2026-12-09 |
| D-008 | The page waits up to 5 seconds, then shows the AC-05 message | The customer must not wait indefinitely. Same as U012 and U013 | @shinypriscilla-j | 2026-12-09 |
| D-009 | A placeholder image comes with the page, used when `imageUrl` is `null` or the image fails to load | Meets BR-05 | @shinypriscilla-j | 2026-12-09 |
| D-010 | The service reads the products table of the existing catalogue database directly. A failure is `PRD-5030` | Answer to the design question | @shinypriscilla-j | 2026-12-09 |
| D-011 | The catalogue holds an image address (URL) for each product, returned as `imageUrl` | Answer to the design question | @shinypriscilla-j | 2026-12-09 |
| D-012 | The page address is `/products/search` | Answer to the design question | @shinypriscilla-j | 2026-12-09 |
| D-013 | The catalogue holds up to a few thousand products, so every match is returned in one response with no paging | Answer to the design question. Keeps DEC-03 | @shinypriscilla-j | 2026-12-09 |
| D-014 | Screens and Mock-up link `contracts/screens.html`. Its "Mockup controls" panel is for trying states and is not part of the screen | The mock-up was stored on 2026-12-09 | @shinypriscilla-j | 2026-12-09 |

### Open Questions

None.
