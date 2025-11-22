from faker import Faker
import sqlite3
import random

fake = Faker()
conn = sqlite3.connect("sales.db")
cur = conn.cursor()

# Add products
products = [
    ("Laptop", "Electronics", 55000),
    ("Mouse", "Electronics", 800),
    ("Notebook", "Stationery", 50),
    ("Water Bottle", "Kitchen", 150),
    ("Smartphone", "Electronics", 30000),
    ("Pen", "Stationery", 10),
    ("Table", "Furniture", 5000),
    ("Chair", "Furniture", 3000),
    ("Bag", "Accessories", 1200),
    ("Shoes", "Fashion", 2500)
]

for name, category, price in products:
    cur.execute("INSERT INTO Products (name, category, price, stock) VALUES (?, ?, ?, ?)",
                (name, category, price, random.randint(50, 200)))

# Generate 10,000 sales
for _ in range(10000):
    product_id = random.randint(1, len(products))
    quantity = random.randint(1, 5)
    sale_date = fake.date_between(start_date='-6M', end_date='today')
    cur.execute("INSERT INTO Sales (product_id, quantity, sale_date) VALUES (?, ?, ?)",
                (product_id, quantity, str(sale_date)))

conn.commit()
conn.close()