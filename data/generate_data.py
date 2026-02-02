import pandas as pd
import random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()
Faker.seed(42)  # For reproducibility

# Constants
NUM_ROWS = 1000
PRODUCTS = [
    {"name": "Laptop Pro", "category": "Electronics", "price": 1200},
    {"name": "Smartphone X", "category": "Electronics", "price": 800},
    {"name": "Wireless Earbuds", "category": "Accessories", "price": 150},
    {"name": "4K Monitor", "category": "Electronics", "price": 400},
    {"name": "Office Chair", "category": "Furniture", "price": 250},
    {"name": "Mechanical Keyboard", "category": "Accessories", "price": 100},
    {"name": "USB-C Hub", "category": "Accessories", "price": 50},
    {"name": "Desk Lamp", "category": "Furniture", "price": 45},
]

def generate_data():
    data = []
    start_date = datetime(2023, 1, 1)
    
    print(f"Generating {NUM_ROWS} records...")
    
    for i in range(1, NUM_ROWS + 1):
        product = random.choice(PRODUCTS)
        quantity = random.randint(1, 5)
        date = start_date + timedelta(days=random.randint(0, 365))
        
        row = {
            "order_id": 1000 + i,
            "date": date.strftime("%Y-%m-%d"),
            "product_name": product["name"],
            "category": product["category"],
            "quantity": quantity,
            "unit_price": product["price"],
            "total_revenue": quantity * product["price"],
            "customer_name": fake.name(),
            "customer_email": fake.email(),
            "region": random.choice(["North", "South", "East", "West"])
        }
        data.append(row)

    df = pd.DataFrame(data)
    output_file = "sales_data.csv"
    df.to_csv(output_file, index=False)
    print(f"Success! Data saved to {output_file}")

if __name__ == "__main__":
    generate_data()
