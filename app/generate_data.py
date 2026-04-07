import pandas as pd
from faker import Faker
import random
from pathlib import Path

fake = Faker("pt_BR")

Path("data/raw").mkdir(parents=True, exist_ok=True)

customers = []
for i in range(3000):
    customers.append({
        "customer_id": i + 1,
        "customer_name": fake.name(),
        "city": fake.city(),
        "state": fake.estado_sigla(),
        "signup_date": fake.date_between(start_date="-2y", end_date="today")
    })

pd.DataFrame(customers).to_csv("data/raw/customers.csv", index=False)

categories = ["electronics", "books", "fashion", "home", "sports"]

products = []
for i in range(300):
    products.append({
        "product_id": i + 1,
        "product_name": fake.word(),
        "category": random.choice(categories),
        "price": round(random.uniform(10, 5000), 2)
    })

pd.DataFrame(products).to_csv("data/raw/products.csv", index=False)

orders = []
for i in range(10000):
    orders.append({
        "order_id": i + 1,
        "customer_id": random.randint(1, 3000),
        "order_date": fake.date_between(start_date="-1y", end_date="today"),
        "status": random.choice(["delivered", "cancelled", "processing"])
    })

pd.DataFrame(orders).to_csv("data/raw/orders.csv", index=False)

order_items = []
for i in range(20000):
    order_items.append({
        "order_item_id": i + 1,
        "order_id": random.randint(1, 10000),
        "product_id": random.randint(1, 300),
        "quantity": random.randint(1, 5),
        "unit_price": round(random.uniform(10, 5000), 2)
    })

pd.DataFrame(order_items).to_csv("data/raw/order_items.csv", index=False)

print("Dados gerados com sucesso!")