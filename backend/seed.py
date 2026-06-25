from database import engine
from models import Base
from faker import Faker
import random
import csv
import io
from sqlalchemy import text

fake = Faker()

CATEGORIES = [
    "Electronics", "Clothing", "Books", "Furniture",
    "Sports", "Toys", "Beauty", "Automotive"
]

def seed():
    Base.metadata.create_all(bind=engine)
    print("Table created.")

    print("Generating 200,000 rows...")
    buffer = io.StringIO()
    writer = csv.writer(buffer)

    for _ in range(200000):
        writer.writerow([
            fake.catch_phrase(),
            random.choice(CATEGORIES),
            round(random.uniform(10, 5000), 2)
        ])

    buffer.seek(0)
    print("CSV generated. Uploading to Neon...")

    with engine.connect() as conn:
        raw = conn.connection
        cursor = raw.cursor()
        cursor.copy_expert(
            "COPY products (name, category, price) FROM STDIN WITH CSV",
            buffer
        )
        raw.commit()

    print("Done! 200,000 products seeded.")

if __name__ == "__main__":
    seed()