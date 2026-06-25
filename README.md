# CodeVector Assignment — Product Browser

A backend API + frontend UI to browse 200,000 products with category filtering and stable cursor-based pagination.

## Live Demo

- **Frontend:** https://codevector-assignment-nu.vercel.app
- **Backend API:** https://codevector-assignment-3117.onrender.com

> Note: Backend is on Render free tier — first request may take ~30 seconds to wake up.

## Tech Stack

- **Backend:** Python, FastAPI, SQLAlchemy
- **Database:** PostgreSQL (Neon)
- **Frontend:** React + Vite

## Features

- Browse 200,000 products newest first
- Filter by category
- Cursor-based pagination — stable even when new data is added
- Composite indexes for fast queries on large data

## How Cursor Pagination Works

Normal offset pagination breaks when new rows are inserted — you get duplicates or missing products. Cursor pagination uses the last seen `(created_at, id)` as an anchor:

```sql
WHERE (created_at, id) < (cursor_created_at, cursor_id)
ORDER BY created_at DESC, id DESC
LIMIT 20
```

New inserts never shift existing pages.

## Project Structure

```
codevector-assignment/
├── backend/
│   ├── main.py           # FastAPI endpoints
│   ├── models.py         # Database table definition
│   ├── database.py       # DB connection setup
│   ├── seed.py           # Bulk inserts 200k products via Postgres COPY
│   └── create_indexes.py # Adds composite indexes for fast queries
└── frontend/
    └── src/
        └── App.jsx       # React UI
```

## Running Locally

### Backend

```bash
cd backend
uv venv
.venv\Scripts\activate
uv run uvicorn main:app --reload
```

Add a `.env` file inside the `backend` folder:

```
DATABASE_URL=your_neon_connection_string
```

### Seed the Database

```bash
uv run seed.py
```

### Create Indexes

```bash
uv run create_indexes.py
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

## API Endpoints

### GET /categories

Returns all unique product categories.

**Response:**
```json
{
  "categories": ["Automotive", "Beauty", "Books", "Clothing", "Electronics", "Furniture", "Sports", "Toys"]
}
```

### GET /products

Returns paginated products, newest first.

**Query Parameters:**
| Parameter | Type | Required | Description |
|---|---|---|---|
| category | string | No | Filter by category |
| cursor_created_at | string | No | Cursor timestamp from previous page |
| cursor_id | integer | No | Cursor ID from previous page |
| limit | integer | No | Products per page (default 20) |

**Response:**
```json
{
  "products": [
    {
      "id": 208218,
      "name": "Streamlined upward-trending GUI",
      "category": "Clothing",
      "price": 872.85,
      "created_at": "2026-06-25T11:28:53.295226+00:00",
      "updated_at": "2026-06-25T11:28:53.295226+00:00"
    }
  ],
  "next_cursor": {
    "created_at": "2026-06-25T11:28:53.295226+00:00",
    "id": 208199
  }
}
```

Pass `next_cursor` values as query params to fetch the next page. When `next_cursor` is `null`, there are no more products.

## How I Used AI

I used Claude throughout this assignment. It helped me set up the project structure, write the seed script, implement cursor pagination, and debug issues like a CORS error and a React StrictMode double-render bug.

I made sure to understand every part of the code as we built it — Claude explained each section line by line. I can confidently explain and modify any part of this codebase.