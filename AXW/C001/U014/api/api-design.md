# Product Search API – API Documentation

| Field | Details |
| --- | --- |
| **API Name** | `Product Search API` |
| **Version** | `v1.0.0` |
| **Status** | `In Review` |
| **Owner Team** | – |
| **Technical Contact** | – |
| **Last Updated** | `2026-12-09` |

## Overview

Finds every product in the product catalogue whose name contains the search text, ignoring upper and lower case (FR-01), and returns them by name from A to Z with each product's image, name and price (FR-02). It refuses search text with fewer than 2 characters (FR-04) and reports when the search can't be completed (FR-05). Anyone can call it without signing in (BR-06). Nothing is changed (OUT-01). Its only caller is this unit's Product Search page ([ui-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U014/ui/ui-design.md)). Requirements: [requirements.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U014/requirements.md).

---

## 1. API Type

| Attribute | Value |
| --- | --- |
| **API Style** | `REST` (D-001) |
| **Communication** | `Synchronous` |
| **Protocol** | `HTTPS` |
| **Data Format** | `application/json` |
| **Exposure** | `Public` – called by the Product Search page, open to visitors who aren't signed in (BR-06) |
| **Authentication** | None – searching doesn't require signing in (BR-06, DEC-01) |
| **Rate Limit** | – |
| **Idempotent** | `No key needed` – a read-only call (OUT-01). Repeating it returns the same products |

---

## 2. Endpoint

### Base URLs

| Environment | Base URL |
| --- | --- |
| Development | – |
| QA / Test | – |
| UAT / Staging | – |
| Production | – |

### Endpoint Summary

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/api/products` | Find every catalogue product whose name contains `searchText`, ignoring case (FR-01), listed by name from A to Z with image, name and price (FR-02). An empty list when nothing matches (FR-03). Refuses fewer than 2 characters (FR-04). Reports when the search can't be completed (FR-05) |

---

## 3. Request Body / Expected Parameters

### Endpoint: `GET /api/products`

#### Headers

| Header | Required | Example | Description |
| --- | --- | --- | --- |
| `X-Correlation-ID` | No | `3f2b6c1e-9a4d-4e2b-8c71-1d2e3f4a5b6c` | Traces the request. The service creates one if it is missing and returns it on every response |

No `Authorization` header: any customer may call it, signed in or not (BR-06, AC-07).

#### Path Parameters

N/A – because the operation searches the whole catalogue, not one product.

#### Query Parameters

| Name | Type | Required | Default | Description | Example |
| --- | --- | --- | --- | --- | --- |
| `searchText` | string | Yes | – | The text to find in product names. Spaces at the start and end are removed first, and then it must be at least 2 characters (BR-01, DEC-04). No maximum length (BR-07, DEC-06). Every character is matched as typed: `%` and `_` are never wildcards (Q-04). It must be URL-encoded, for example `50%` is sent as `50%25`. Missing, empty or fewer than 2 characters after trimming → `PRD-4001` | `sh` |

No filter, sort or paging parameters: the order is fixed and every match is returned (OUT-03, DEC-03, D-013).

#### Request Body Schema

N/A – because a `GET` has no body.

#### Example Request (AC-01, "sh")

```
GET /api/products?searchText=sh HTTP/1.1
X-Correlation-ID: 3f2b6c1e-9a4d-4e2b-8c71-1d2e3f4a5b6c
```

#### cURL Example

```bash
curl -X GET "<base URL>/api/products?searchText=sh"
```

---

## 4. Expected Response

| Attribute | Value |
| --- | --- |
| **Success Status Code** | `200 OK` |
| **Content-Type** | `application/json` |
| **Response Headers** | `X-Correlation-ID` |

#### Response Body Schema – `ProductSearchResponse`

| Field | Type | Description |
| --- | --- | --- |
| `products` | array of `ProductSummary` | Every matching product, by `productName` from A to Z with case ignored and digits before letters. Two products with the same name are ordered by `productId` (FR-02, BR-03, Q-03, D-005). An empty array when nothing matches (FR-03, AC-03) |
| `products[].productId` | string | The product's ID in the catalogue |
| `products[].productName` | string | The product's name, as held (FR-02) |
| `products[].priceInRupees` | string, decimal with exactly 2 places | The price in Indian rupees as held, for example `"1299.50"` and `"499.00"`. The screen adds ₹ and Indian digit grouping (BR-04, Q-01, D-003) |
| `products[].imageUrl` | string (URL), nullable | The address of the product's image, as held. `null` when the product has no image, and the screen then shows a placeholder (BR-05, D-009) |

`ProductSummary` is the object inside `products`. Nothing has a status, so none is returned.

#### Example Success Response – `200 OK` (AC-01, "sh")

```json
{
  "products": [
    { "productId": "P0001", "productName": "Blue T-shirt", "priceInRupees": "499.00", "imageUrl": "https://images.example.com/p0001.jpg" },
    { "productId": "P0004", "productName": "Brush", "priceInRupees": "45.00", "imageUrl": "https://images.example.com/p0004.jpg" },
    { "productId": "P0002", "productName": "Shirt Hanger", "priceInRupees": "1299.50", "imageUrl": "https://images.example.com/p0002.jpg" },
    { "productId": "P0003", "productName": "Shoe Rack", "priceInRupees": "2500.00", "imageUrl": null }
  ]
}
```

#### Example Success Response – `200 OK`, no match (AC-03)

```json
{
  "products": []
}
```

---

## 5. Error Codes

#### Standard Error Response Format – `ErrorResponse`

```json
{
  "error": {
    "errorCode": "PRD-4001",
    "message": "Enter at least 2 characters",
    "correlationId": "3f2b6c1e-9a4d-4e2b-8c71-1d2e3f4a5b6c",
    "timestamp": "2026-12-09T10:15:30Z"
  }
}
```

`error` is an `ErrorDetail`.

#### Error Code Reference

| HTTP Status | Error Code | Message | Cause | Consumer Action |
| --- | --- | --- | --- | --- |
| `400` | `PRD-4001` | Enter at least 2 characters | `searchText` missing, empty, or fewer than 2 characters after trimming – AC-04/Empty, Only spaces, One character, One character after removing end spaces; AC-06/Too short; BR-01 | Show the message. List no products. Keep the text in the search box |
| `500` | `PRD-5000` | Something went wrong. Please try again. | Unexpected failure – AC-05, AC-06/Can't be completed | Show the message. List no products. Keep the text in the search box |
| `503` | `PRD-5030` | Something went wrong. Please try again. | The product catalogue database can't be reached or the read fails – AC-05, AC-06/Can't be completed | Show the message. List no products. Keep the text in the search box |

---

## 6. OpenAPI Documentation

| Resource | Link |
| --- | --- |
| **OpenAPI Spec (YAML/JSON)** | [contracts/openapi.yaml](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U014/contracts/openapi.yaml) |
| **Source Repository** | – |
| **Postman Collection** | – |
| **Developer Portal** | – |

**OpenAPI Version:** `3.0.3`

> One OpenAPI specification covers every environment (Dev, QA, UAT, Prod). To target an environment, use its base URL from Section 2.

---

## 7. Consumers and Provider

### Provider

| Attribute | Details |
| --- | --- |
| **Providing System / Service** | Product search service, built in Python (D-001) |
| **Owning Team** | – |
| **Hosting / Platform** | – |
| **API Gateway** | None |
| **Downstream Dependencies** | The existing product catalogue (intent Dependencies), a products table in an existing database, read directly (D-010). It supplies each product's ID, name, price in rupees and image address (D-011). Read only, never changed (OUT-01) |
| **Support Contact / On-call** | – |

### Consumers

| Consumer System | Owning Team | Use Case | Endpoints Used | Expected Volume | Auth / Client ID |
| --- | --- | --- | --- | --- | --- |
| Product Search page ([ui-design.md](https://github.com/shinypriscilla-j/employee_management_system/blob/main/AXW/C001/U014/ui/ui-design.md)) | – | A customer searches for products by name (FR-01 to FR-05) | `GET /api/products` | – | None (BR-06) |

### Integration Flow

```mermaid
flowchart LR
    Consumer["Product Search page"] -->|"GET /api/products"| Service["Product search service"]
    Service -->|"read matching products"| Db["Product catalogue database, products table"]
    Service -->|"200 ProductSearchResponse"| Consumer
    Service -.->|"400 PRD-4001"| Consumer
    Service -.->|"500 PRD-5000 or 503 PRD-5030"| Consumer
```

### Service Levels

| Metric | Target |
| --- | --- |
| **Availability** | – |
| **Response Time (p95)** | – |
| **Support Hours** | – |

---

## 8. Logging

### Log Points

| # | Log Point | What to Log | Log Level | Destination |
| --- | --- | --- | --- | --- |
| 1 | **Service – Request In** | Correlation ID, method, path, timestamp | INFO | – |
| 2 | **Request Validation** | `PRD-4001` (search text too short), with the trimmed length | WARN | – |
| 3 | **Business Logic – Key Steps** | Search done, with the search text and the number of products found, including 0. Nothing is changed | INFO | – |
| 4 | **Database Operations** | `PRD-5030` when the product catalogue database can't be reached or the read fails, with the duration | ERROR | – |
| 5 | **Exception Handling** | `PRD-5000`, the exception type and stack trace (internal only) | ERROR | – |
| 6 | **Service – Response Out** | Correlation ID, status code, total latency | INFO | – |

Authentication, downstream API calls, events and the audit trail aren't used, because there's no sign-in, no other API is called, nothing is published and nothing is changed (BR-06, OUT-01).

### Mandatory Fields in Every Log Entry

| Field | Description |
| --- | --- |
| `timestamp` | ISO 8601, UTC |
| `level` | DEBUG / INFO / WARN / ERROR |
| `correlationId` | Same ID across all systems for one request |
| `service` | Name of the service writing the log |
| `environment` | dev / qa / uat / prod |
| `endpoint` | Method + path |
| `statusCode` | HTTP status returned |
| `durationMs` | Processing time |
| `message` | Human-readable description |

### Must NOT Be Logged

- Full response bodies in production
- The client's IP address in combination with the search text. No personal fields are in the request or response

### Tooling and Retention

| Item | Details |
| --- | --- |
| **Log Aggregation** | – |
| **Tracing / APM** | – |
| **Dashboards** | – |
| **Alerts** | – |
| **Retention Period** | – |

---

## Change Log

| Version | Date | Author | Change Summary |
| --- | --- | --- | --- |
| `1.0.0` | `2026-12-09` | `@shinypriscilla-j` | Initial version |

## Approvals

| Role | Name | Date | Status |
| --- | --- | --- | --- |
| API Architect | `@shinypriscilla-j` | 2026-12-09 | Approved |
| Security | – | – | Pending |
| Product Owner | – | – | Pending |
