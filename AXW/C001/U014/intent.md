# Intent – Search for Products by Name

| Field | Details |
| --- | --- |
| **Unit** | `AXW-C001-U014 – product-search` |
| **Capability** | `AXW-C001` |
| **Lane** | `new-feature` |
| **Type** | `API + UI` |

## User Story

**As a** customer, **I want** to search for products by name, **so that** I can quickly find what I'm looking for.

## Scope

| ID | In Scope |
| --- | --- |
| IN-01 | Any customer, signed in or not, can type search text in a search box and start the search with a "Search" button. |
| IN-02 | The search finds every product in the product catalogue whose name contains the search text, ignoring upper and lower case. |
| IN-03 | The results show as a list, with each product's image, name and price. |
| IN-04 | The results are listed by product name from A to Z, and all matching products are shown. |
| IN-05 | When no product matches, the message "No products found" appears. |
| IN-06 | When the search text has fewer than 2 characters, the message "Enter at least 2 characters" appears and no search is made. |
| IN-07 | When the search can't be completed, the message "Something went wrong. Please try again." appears. |

| ID | Out of Scope |
| --- | --- |
| OUT-01 | Adding, changing or removing products in the product catalogue. |
| OUT-02 | Searching by anything other than the product name, such as description or category. |
| OUT-03 | Filtering the results or choosing a different order. |
| OUT-04 | Opening a product's details, or buying a product, from the results. |

## Business Rules

| ID | Rule | Example |
| --- | --- | --- |
| BR-01 | The search text needs at least 2 characters, counted after spaces at the start and end are removed. Those spaces are not used in the search. | `" a "` shows "Enter at least 2 characters", and no search is made. `"  sh  "` searches for "sh". |
| BR-02 | A product matches when its name contains the search text anywhere, ignoring upper and lower case. | "SHIRT" finds "Blue T-shirt" and "Shirt Hanger". |
| BR-03 | Results are listed by product name from A to Z, and every match is shown. | A search for "sh" that matches "Shoe Rack", "Brush" and "Blue T-shirt" lists "Blue T-shirt", "Brush", "Shoe Rack". |
| BR-04 | A product's price is shown in Indian rupees (₹), as held in the product catalogue. | A product held at 499 rupees shows "₹499". |
| BR-05 | A product with no image shows a placeholder image in its place. | "Shoe Rack" has no image, so a placeholder is shown beside its name and price. |
| BR-06 | Searching doesn't require signing in. | A visitor who isn't signed in searches "shirt" and sees the results. |
| BR-07 | There is no maximum length for the search text. | A 60-character search text is searched as given. |

## Dependencies

| Depends On | Why It Is Needed |
| --- | --- |
| Existing product catalogue | The search reads the product names, prices and images from it. This unit doesn't add or change products. |

## Decisions

| ID | Question | Decision | By | Date |
| --- | --- | --- | --- | --- |
| DEC-01 | Who can search? | Anyone, including visitors who aren't signed in. | @shinypriscilla-j | 2026-12-09 |
| DEC-02 | Where do the products come from, and which ones can be found? | The existing product catalogue. All of its products can be found. | @shinypriscilla-j | 2026-12-09 |
| DEC-03 | How are results ordered, and is there a limit? | By product name A–Z, with all matches shown. | @shinypriscilla-j | 2026-12-09 |
| DEC-04 | How do spaces count? | Spaces at the start and end are removed before the 2-character check and the search. | @shinypriscilla-j | 2026-12-09 |
| DEC-05 | How are price and image shown? | The price is shown as held in the catalogue, in Indian rupees (₹). A product with no image shows a placeholder. | @shinypriscilla-j | 2026-12-09 |
| DEC-06 | Is there a maximum search length? | No maximum. | @shinypriscilla-j | 2026-12-09 |
