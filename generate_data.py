import csv
import random
from datetime import datetime, timedelta

random.seed(101)
menu = [
    ("Tea", "Beverage", 10), ("Coffee", "Beverage", 20),
    ("Sandwich", "Snack", 40), ("Burger", "Fast Food", 50),
    ("Pizza", "Fast Food", 80), ("Samosa", "Snack", 15),
    ("Juice", "Beverage", 30)
]
fields = ["order_id", "date", "time", "order_type", "item",
          "category", "quantity", "unit_price", "total"]
start = datetime.now() - timedelta(days=29)

with open("sales.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    for i in range(1, 101):  # 100 sample records
        item, category, price = random.choice(menu)
        dt = start + timedelta(days=random.randint(0, 29),
                               hours=random.randint(8, 19),
                               minutes=random.randint(0, 59))
        qty = random.randint(1, 5)
        writer.writerow({
            "order_id": f"S{i:03}",
            "date": dt.strftime("%Y-%m-%d"),
            "time": dt.strftime("%H:%M:%S"),
            "order_type": random.choice(["Dine-in", "Takeaway"]),
            "item": item,
            "category": category,
            "quantity": qty,
            "unit_price": price,
            "total": qty * price
        })
print("Created sales.csv with 100 sample records.")
