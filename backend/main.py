from fastapi import FastAPI, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import text
from database import get_db
from models import Product
from datetime import datetime
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/categories")
def get_categories(db: Session = Depends(get_db)):
    results = db.execute(text("SELECT DISTINCT category FROM products ORDER BY category"))
    categories = [row[0] for row in results]
    return {"categories": categories}

@app.get("/products")
def get_products(
    category: str = Query(None),
    cursor_created_at: str = Query(None),
    cursor_id: int = Query(None),
    limit: int = Query(20),
    db: Session = Depends(get_db)
):
    filters = []
    params = {"limit": limit}

    if category:
        filters.append("category = :category")
        params["category"] = category

    if cursor_created_at and cursor_id:
        filters.append("(created_at, id) < (:cursor_created_at, :cursor_id)")
        params["cursor_created_at"] = cursor_created_at
        params["cursor_id"] = cursor_id

    where = ("WHERE " + " AND ".join(filters)) if filters else ""

    query = text(f"""
        SELECT id, name, category, price, created_at, updated_at
        FROM products
        {where}
        ORDER BY created_at DESC, id DESC
        LIMIT :limit
    """)

    results = db.execute(query, params).fetchall()

    products = [
        {
            "id": row[0],
            "name": row[1],
            "category": row[2],
            "price": row[3],
            "created_at": row[4].isoformat(),
            "updated_at": row[5].isoformat(),
        }
        for row in results
    ]

    next_cursor = None
    if len(products) == limit:
        last = products[-1]
        next_cursor = {
            "created_at": last["created_at"],
            "id": last["id"]
        }

    return {"products": products, "next_cursor": next_cursor}