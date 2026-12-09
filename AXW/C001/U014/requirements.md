# Search for Products by Name – Requirements

| Field | Details |
|---|---|
| Unit ID | AXW-C001-U014 |
| Capability | AXW-C001 |
| Source Intent | AXW-C001-U014/intent.md (SoR artifact) |
| Status | success |

## 1. Story

**As a** customer, **I want** to search for products by name, **so that** I can quickly find what I'm looking for.

## 2. Scope

**In:** Searching the product catalogue by product name, signed in or not, with the Search button or Enter. Listing every match from A to Z with its image, name and price. Telling the customer when nothing matches, when the search text is too short and when the search can't be completed.

**Out:** Adding, changing or removing products. Searching by anything other than the product name. Filtering the results or choosing a different order. Opening a product's details or buying from the results.

## 3. Functional Requirements

| ID | Requirement | From |
|---|---|---|
| FR-01 | The system shall find every catalogue product whose name contains the search text, ignoring upper and lower case, when any customer starts a search. | IN-01, IN-02, BR-02, BR-06, DEC-01, DEC-02, Q-04, Q-05 |
| FR-02 | The system shall list every matching product by name from A to Z, with its image, name and price. | IN-03, IN-04, BR-03, BR-04, BR-05, DEC-03, DEC-05, Q-01, Q-03 |
| FR-03 | The system shall tell the customer when no product matches. | IN-05, Q-02 |
| FR-04 | The system shall refuse search text with fewer than 2 characters, tell the customer why, and make no search. | IN-06, BR-01, BR-07, DEC-04, DEC-06, Q-02 |
| FR-05 | The system shall tell the customer when the search can't be completed. | IN-07, Q-02 |

## 4. Acceptance Criteria

**Setup**
- The product catalogue holds exactly these products:

| Product name | Price held | Image held |
|---|---|---|
| Blue T-shirt | 499 | Yes |
| Shirt Hanger | 1299.50 | Yes |
| Shoe Rack | 2500 | No |
| Brush | 45 | Yes |
| Sofa Set | 100000 | Yes |
| 4K TV Stand | 45999 | Yes |
| apple iPad Stand | 299 | Yes |
| Banana Stand | 150 | Yes |
| Mug 50% Larger | 350 | Yes |
| Mug 500 ml | 250 | Yes |

- Unless an AC says otherwise, the customer is on the product search screen, isn't signed in, and starts the search with the Search button.

**AC-01 – Matching products are found and listed A to Z (FR-01, FR-02)**
- Given the product catalogue above
- When the customer searches for the text below
- Then the outcome for each case below

| Case | Search text | Outcome – products listed, in this order |
|---|---|---|
| Different case | "SHIRT" | Blue T-shirt, Shirt Hanger |
| Contained anywhere, exactly 2 characters | "sh" | Blue T-shirt, Brush, Shirt Hanger, Shoe Rack |
| Spaces at the ends | "  sh  " | Blue T-shirt, Brush, Shirt Hanger, Shoe Rack |
| Order ignores case, digits first | "stand" | 4K TV Stand, apple iPad Stand, Banana Stand |
| Special characters matched as typed | "50%" | Mug 50% Larger |
| One match | "sofa" | Sofa Set |

**AC-02 – Each result shows its image, name and price (FR-02)**
- Given the product catalogue above
- When the customer searches for the product named below
- Then the product is listed as below

| Case | Product | Price shown | Image shown |
|---|---|---|---|
| Whole rupees | Blue T-shirt | ₹499.00 | The product's image |
| Rupees and paise, thousands | Shirt Hanger | ₹1,299.50 | The product's image |
| Lakh grouping | Sofa Set | ₹1,00,000.00 | The product's image |
| No image held | Shoe Rack | ₹2,500.00 | A placeholder image |

**AC-03 – No product matches (FR-01, FR-03)**
- Given the product catalogue above
- When the customer searches for the text below
- Then the outcome for each case below

| Case | Search text | Outcome |
|---|---|---|
| No match | "xyz" | The message "No products found" appears. No products are listed. |
| Long text, no maximum | A 60-character text that no product name contains | The text is searched. The message "No products found" appears. No products are listed. |

**AC-04 – Search text too short (FR-04)**
- Given the product catalogue above
- When the customer searches for the text below
- Then the message "Enter at least 2 characters" appears, no search is made, no products are listed, and the text stays in the search box

| Case | Search text |
|---|---|
| Empty | "" (nothing) |
| Only spaces | "   " (3 spaces) |
| One character | "a" |
| One character after removing end spaces | " a " |

**AC-05 – Search can't be completed (FR-05)**
- Given the product catalogue can't be reached at the moment
- When the customer searches for "shirt"
- Then the message "Something went wrong. Please try again." appears, no products are listed, and "shirt" stays in the search box

**AC-06 – Earlier results are cleared by the next search (FR-03, FR-04, FR-05)**
- Given the customer has searched for "shirt", and Blue T-shirt and Shirt Hanger are listed
- When the customer starts the search below
- Then the outcome for each case below

| Case | Next search | Outcome |
|---|---|---|
| Too short | "a" | Blue T-shirt and Shirt Hanger are removed. "Enter at least 2 characters" appears. "a" stays in the search box. |
| No match | "xyz" | Blue T-shirt and Shirt Hanger are removed. "No products found" appears. "xyz" stays in the search box. |
| Can't be completed | "sofa", with the product catalogue unreachable | Blue T-shirt and Shirt Hanger are removed. "Something went wrong. Please try again." appears. "sofa" stays in the search box. |

**AC-07 – Anyone can start a search with the button or Enter (FR-01)**
- Given the product catalogue above
- When the customer types "sofa" and starts the search as below
- Then the outcome for each case below

| Case | How the search is started | Signed in | Outcome |
|---|---|---|---|
| Button, visitor | Selects Search | No | Sofa Set is listed |
| Enter key, visitor | Presses Enter in the search box | No | Sofa Set is listed |
| Button, signed-in customer | Selects Search | Yes, as Customer 1 | Sofa Set is listed |

## Business Rules

| ID | Rule | Used In |
|---|---|---|
| BR-01 | The search text needs at least 2 characters, counted after spaces at the start and end are removed. Those spaces are not used in the search. | AC-01, AC-04, AC-06 |

## Dependencies

| Depends On | Provides | Needed For |
|---|---|---|
| Existing product catalogue | Each product's name, price and image | FR-01, FR-02, FR-05 |

## Clarifications

| ID | Question | Decision and Reason | Affects | Status |
|---|---|---|---|---|
| Q-01 | What exactly does a price look like? | Always two decimals with Indian digit grouping, after ₹: ₹499.00, ₹1,299.50, ₹1,00,000.00 (@shinypriscilla-j). | FR-02, AC-02 | Answered |
| Q-02 | What happens to earlier results when the next search is refused or fails? | The earlier results are cleared, only the message shows, and the typed text stays in the search box (@shinypriscilla-j). | FR-03, FR-04, FR-05, AC-03, AC-04, AC-05, AC-06 | Answered |
| Q-03 | Does A to Z ignore case, and where do names starting with a digit go? | Case is ignored, and digits come before letters (@shinypriscilla-j). | FR-02, AC-01 | Answered |
| Q-04 | Are special characters searched as typed? | Yes, every character is matched exactly as typed, so "50%" finds only names containing "50%" (@shinypriscilla-j). | FR-01, AC-01 | Answered |
| Q-05 | Does Enter also start the search? | Yes, both Enter and the Search button start it (@shinypriscilla-j). | FR-01, AC-07 | Answered |
