import csv
import random

# Realistic product categories and names
product_types = [
    ("Laptop", 800, 2000),
    ("Mouse", 10, 50),
    ("Keyboard", 30, 150),
    ("Monitor", 200, 800),
    ("Webcam", 40, 200),
    ("Headset", 25, 150),
    ("USB Cable", 5, 25),
    ("Phone Case", 10, 40),
    ("Charger", 15, 60),
    ("Tablet", 300, 1200),
    ("Smartwatch", 150, 500),
    ("Speaker", 50, 300),
    ("Microphone", 60, 250),
    ("Router", 50, 200),
    ("Power Bank", 20, 80),
    ("SSD Drive", 60, 300),
    ("RAM Module", 40, 200),
    ("Graphics Card", 400, 1500),
    ("Processor", 200, 800),
    ("Motherboard", 150, 500),
]

brands = [
    "TechPro",
    "SmartGear",
    "ProMax",
    "EliteCore",
    "Digital+",
    "NexGen",
    "UltraLink",
]

# Generate product data
products = []
for product_id in range(0, 101):
    product_type, min_price, max_price = random.choice(product_types)
    brand = random.choice(brands)
    name = f"{brand} {product_type}"

    # Add model/variant for variety
    if random.random() > 0.5:
        variant = random.choice(["Pro", "Plus", "Lite", "X", "Max", "Mini", "Ultra"])
        name = f"{name} {variant}"

    cost_price = round(random.uniform(min_price, max_price), 2)

    # More realistic stock distribution (some products low/out of stock)
    stock_roll = random.random()
    if stock_roll < 0.1:  # 10% out of stock
        stock = 0
    elif stock_roll < 0.3:  # 20% low stock
        stock = random.randint(1, 20)
    else:  # 70% normal stock
        stock = random.randint(20, 500)

    products.append([product_id, name, cost_price, stock])

# Write to CSV
with open("airflow/data/products.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["product_id", "name", "cost_price", "stock"])
    writer.writerows(products)

print("Generated data/products.csv with 101 realistic products (ID 0-100)")
print(f"Sample: {products[0]}")
