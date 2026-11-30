import csv
import json
import os

class MenuFileError(Exception):
    """Raised when the menu file cannot be read."""


def load_menu(filename="menu.json"):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            rows = json.load(file)
        return rows
    except (OSError, json.JSONDecodeError) as error:
        raise MenuFileError("Menu file could not be opened.") from error


def save_sale(order, menu, filename="sales.csv"):
    fieldnames = ["order_id", "date", "time", "order_type",
                  "item", "category", "quantity", "unit_price", "total"]
    file_exists = os.path.exists(filename)
    with open(filename, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        if not file_exists or os.path.getsize(filename) == 0:
            writer.writeheader()
        for item_name, quantity in order.items.items():
            item = menu[item_name]
            writer.writerow({
                "order_id": order.order_id,
                "date": order.created_at.strftime("%Y-%m-%d"),
                "time": order.created_at.strftime("%H:%M:%S"),
                "order_type": order.order_type,
                "item": item.name,
                "category": item.category,
                "quantity": quantity,
                "unit_price": item.price,
                "total": item.price * quantity
            })
