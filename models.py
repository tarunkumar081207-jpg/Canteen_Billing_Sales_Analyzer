from datetime import datetime

def recursive_sum(values, index=0):
    """Recursively sum a list of numeric values."""
    if index == len(values):
        return 0
    return values[index] + recursive_sum(values, index + 1)

class MenuItem:
    def __init__(self, name, category, price):
        self.__name = name
        self.__category = category
        self.__price = float(price)

    @property
    def name(self):
        return self.__name

    @property
    def category(self):
        return self.__category

    @property
    def price(self):
        return self.__price

    def __str__(self):
        return f"{self.name} ({self.category}) - ₹{self.price:.2f}"


class Order:
    def __init__(self, order_id, order_type="Dine-in"):
        self.order_id = order_id
        self.order_type = order_type
        self.items = {}  # item name -> quantity
        self.created_at = datetime.now()

    def add_item(self, item_name, quantity):
        self.items[item_name] = self.items.get(item_name, 0) + quantity

    def service_fee(self, subtotal):
        return 0.0


class TakeawayOrder(Order):
    def service_fee(self, subtotal):
        # Polymorphism: overridden method
        return 0.0


class DineInOrder(Order):
    def service_fee(self, subtotal):
        # Polymorphism: overridden method
        return 0.0


class Bill:
    def __init__(self, order, menu):
        self.order = order
        self.menu = menu

    def calculate(self):
        line_totals = [self.menu[name].price * qty
                        for name, qty in self.order.items.items()]
        subtotal = recursive_sum(line_totals)
        fee = self.order.service_fee(subtotal)
        return subtotal, fee, subtotal + fee

    def print_bill(self):
        subtotal, fee, total = self.calculate()
        print("\n" + "=" * 36)
        print(f"       CANTEEN BILL #{self.order.order_id}")
        print("=" * 36)
        for name, qty in self.order.items.items():
            price = self.menu[name].price
            print(f"{name:15} x{qty:<3} ₹{price * qty:.2f}")
        print("-" * 36)
        print(f"Subtotal:       ₹{subtotal:.2f}")
        print(f"Service fee:    ₹{fee:.2f}")
        print(f"TOTAL:          ₹{total:.2f}")
        print("=" * 36)
        return total
