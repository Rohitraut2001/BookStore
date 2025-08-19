# Book Store API Documentation

## Overview

The Book Store API provides a comprehensive REST API for managing books, authors, categories, reviews, and orders. All endpoints return JSON responses and support standard HTTP methods.

## Base URL

```
http://localhost:8000/api/
```

## Authentication

Most endpoints require authentication. You can authenticate using:
- Session authentication (for web browsers)
- Basic authentication (username/password)
- Token authentication (for mobile/desktop apps)

## Endpoints

### 1. Categories

#### List Categories
```http
GET /api/categories/
```

**Response:**
```json
[
  {
    "id": 1,
    "name": "Fiction",
    "description": "Fictional literature and novels",
    "created_at": "2024-01-01T00:00:00Z"
  }
]
```

#### Create Category
```http
POST /api/categories/
Content-Type: application/json

{
  "name": "Science Fiction",
  "description": "Science fiction books"
}
```

#### Get Category Details
```http
GET /api/categories/{id}/
```

#### Update Category
```http
PUT /api/categories/{id}/
Content-Type: application/json

{
  "name": "Updated Category",
  "description": "Updated description"
}
```

#### Delete Category
```http
DELETE /api/categories/{id}/
```

### 2. Authors

#### List Authors
```http
GET /api/authors/
```

**Query Parameters:**
- `search`: Search in name, bio, nationality
- `ordering`: Sort by name, birth_date, created_at
- `nationality`: Filter by nationality

**Response:**
```json
[
  {
    "id": 1,
    "name": "J.K. Rowling",
    "bio": "British author best known for the Harry Potter series",
    "birth_date": "1965-07-31",
    "nationality": "British",
    "website": "",
    "created_at": "2024-01-01T00:00:00Z",
    "books_count": 7
  }
]
```

#### Get Author's Books
```http
GET /api/authors/{id}/books/
```

### 3. Books

#### List Books
```http
GET /api/books/
```

**Query Parameters:**
- `search`: Search in title, description, ISBN, publisher
- `category`: Filter by category ID
- `author`: Filter by author ID
- `condition`: Filter by book condition
- `language`: Filter by language
- `min_price`: Minimum price filter
- `max_price`: Maximum price filter
- `in_stock`: Filter by stock availability (true/false)
- `ordering`: Sort by title, price, created_at, stock_quantity

**Response:**
```json
{
  "count": 1,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "title": "Harry Potter and the Philosopher's Stone",
      "author": {
        "id": 1,
        "name": "J.K. Rowling",
        "bio": "British author...",
        "nationality": "British"
      },
      "category": {
        "id": 1,
        "name": "Fiction",
        "description": "Fictional literature"
      },
      "price": "29.99",
      "stock_quantity": 50,
      "condition": "new",
      "cover_image": null,
      "is_available": true,
      "reviews_count": 1,
      "average_rating": 5.0,
      "created_at": "2024-01-01T00:00:00Z"
    }
  ]
}
```

#### Create Book
```http
POST /api/books/
Content-Type: application/json

{
  "title": "New Book",
  "author_id": 1,
  "category_id": 1,
  "isbn": "9781234567890",
  "description": "A new book description",
  "price": "39.99",
  "stock_quantity": 10,
  "condition": "new",
  "publication_date": "2024-01-01",
  "publisher": "Test Publisher",
  "pages": 300,
  "language": "English"
}
```

#### Featured Books
```http
GET /api/books/featured/
```

#### New Releases
```http
GET /api/books/new_releases/
```

#### Books on Sale
```http
GET /api/books/on_sale/
```

### 4. Reviews

#### List Reviews
```http
GET /api/reviews/
```

**Query Parameters:**
- `book`: Filter by book ID
- `rating`: Filter by rating
- `ordering`: Sort by rating, created_at

**Response:**
```json
[
  {
    "id": 1,
    "book": 1,
    "book_title": "Harry Potter and the Philosopher's Stone",
    "user": {
      "id": 1,
      "username": "testuser",
      "email": "test@example.com",
      "first_name": "Test",
      "last_name": "User"
    },
    "rating": 5,
    "comment": "Excellent book for all ages!",
    "created_at": "2024-01-01T00:00:00Z",
    "updated_at": "2024-01-01T00:00:00Z"
  }
]
```

#### Create Review
```http
POST /api/reviews/
Content-Type: application/json

{
  "book": 1,
  "rating": 5,
  "comment": "Great book!"
}
```

#### My Reviews
```http
GET /api/reviews/my_reviews/
```

### 5. Orders

#### List User Orders
```http
GET /api/orders/
```

**Response:**
```json
[
  {
    "id": 1,
    "user": {
      "id": 1,
      "username": "testuser",
      "email": "test@example.com"
    },
    "total_amount": "64.98",
    "status": "pending",
    "shipping_address": "123 Test Street, Test City, TC 12345",
    "order_date": "2024-01-01T00:00:00Z",
    "updated_at": "2024-01-01T00:00:00Z",
    "order_items": [
      {
        "id": 1,
        "book": {
          "id": 1,
          "title": "Harry Potter and the Philosopher's Stone"
        },
        "quantity": 1,
        "price": "29.99"
      }
    ],
    "books_count": 1
  }
]
```

#### Create Order
```http
POST /api/orders/
Content-Type: application/json

{
  "shipping_address": "123 Main St, City, State 12345",
  "order_items": [
    {
      "book_id": 1,
      "quantity": 2
    },
    {
      "book_id": 2,
      "quantity": 1
    }
  ]
}
```

#### Order History
```http
GET /api/orders/order_history/
```

#### Update Order Status
```http
PATCH /api/orders/{id}/update_status/
Content-Type: application/json

{
  "status": "shipped"
}
```

## Error Responses

### Validation Error
```json
{
  "field_name": [
    "This field is required."
  ]
}
```

### Not Found
```json
{
  "detail": "Not found."
}
```

### Permission Denied
```json
{
  "detail": "You do not have permission to perform this action."
}
```

### Authentication Required
```json
{
  "detail": "Authentication credentials were not provided."
}
```

## Status Codes

- `200 OK`: Request successful
- `201 Created`: Resource created successfully
- `400 Bad Request`: Invalid request data
- `401 Unauthorized`: Authentication required
- `403 Forbidden`: Permission denied
- `404 Not Found`: Resource not found
- `405 Method Not Allowed`: HTTP method not allowed
- `500 Internal Server Error`: Server error

## Pagination

List endpoints support pagination with the following response format:

```json
{
  "count": 100,
  "next": "http://localhost:8000/api/books/?page=2",
  "previous": null,
  "results": [...]
}
```

## Filtering Examples

### Filter books by price range
```
GET /api/books/?min_price=20&max_price=50
```

### Filter books by category and in stock
```
GET /api/books/?category=1&in_stock=true
```

### Search books by title
```
GET /api/books/?search=harry potter
```

### Sort books by price (lowest first)
```
GET /api/books/?ordering=price
```

### Sort books by creation date (newest first)
```
GET /api/books/?ordering=-created_at
```

## Testing with curl

### Get all books
```bash
curl http://localhost:8000/api/books/
```

### Create a book (requires authentication)
```bash
curl -X POST http://localhost:8000/api/books/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Basic dGVzdHVzZXI6dGVzdHBhc3MxMjM=" \
  -d '{"title":"Sample Book","author_id":1,"category_id":1,"price":"29.99","description":"A sample book"}'
```

### Get books by category
```bash
curl "http://localhost:8000/api/books/?category=1"
```

## Rate Limiting

Currently, no rate limiting is implemented. In production, consider implementing rate limiting to prevent abuse.

## CORS

CORS is enabled for development. Configure properly for production use.

