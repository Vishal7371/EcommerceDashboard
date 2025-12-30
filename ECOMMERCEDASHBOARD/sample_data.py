from datetime import date
import requests
import random

products = ["Laptop", "Phone", "Tablet", "Headphones"]
categories = ["Electronics", "Accessories"]

for _ in range(50):
    data = {
        "product_name": random.choice(products),
        "category": random.choice(categories),
        "price": random.randint(500, 50000),
        "quantity": random.randint(1, 5),
        "sale_date": str(date.today())
    }
    requests.post("http://127.0.0.1:8000/sales/", json=data)
