from database import engine
from sqlalchemy import text

def create_indexes():
    with engine.connect() as conn:
        conn.execute(text("""
            CREATE INDEX IF NOT EXISTS idx_products_created_at_id
            ON products (created_at DESC, id DESC);
        """))
        conn.execute(text("""
            CREATE INDEX IF NOT EXISTS idx_products_category_created_at_id
            ON products (category, created_at DESC, id DESC);
        """))
        conn.commit()
        print("Indexes created.")

if __name__ == "__main__":
    create_indexes()