from models import MenuItem, Order, TakeawayOrder, DineInOrder, Bill
from storage import load_menu, save_sale, MenuFileError
from analysis import run_analysis

class InvalidQuantityError(Exception):
    """Raised when quantity is not a positive whole number."""


def positive_quantity(prompt):
    try:
        quantity = int(input(prompt))
        if quantity <= 0:
            raise InvalidQuantityError("Quantity must be greater than zero.")
        return quantity
    except ValueError:
        raise InvalidQuantityError("Please enter a whole number.")


def show_menu(menu):
    print("\n--- CANTEEN MENU ---")
    # List comprehension used to create a formatted menu
    menu_lines = [f"{i}. {item}" for i, item in enumerate(menu.values(), 1)]
    print("\n".join(menu_lines))
    # Tuple and set are used meaningfully
    first_item = next(iter(menu.values()))
    sample_item = (first_item.name, first_item.price)
    categories = {item.category for item in menu.values()}
    print(f"Example item tuple: {sample_item}")
    print("Categories:", ", ".join(sorted(categories)))


def take_order(menu, next_order_id):
    order_choice = input("Order type (1 Dine-in / 2 Takeaway): ").strip()
    if order_choice == "2":
        order = TakeawayOrder(next_order_id, "Takeaway")
    else:
        order = DineInOrder(next_order_id, "Dine-in")

    while True:
        show_menu(menu)
        item_name = input("Enter item name (or 'done'): ").strip().title()
        if item_name.lower() == "done":
            break
        if item_name not in menu:
            print("Item not found. Please choose from the menu.")
            continue
        try:
            qty = positive_quantity("Enter quantity: ")
            order.add_item(item_name, qty)
            print(f"Added {qty} x {item_name}")
        except InvalidQuantityError as error:
            print(error)

    if not order.items:
        print("Order cancelled: cart is empty.")
        return next_order_id

    bill = Bill(order, menu)
    bill.print_bill()
    save_sale(order, menu)
    print("Sale saved to sales.csv")
    return next_order_id + 1


def main():
    try:
        rows = load_menu()
    except MenuFileError as error:
        print(error)
        return

    menu = {row["name"]: MenuItem(row["name"], row["category"], row["price"])
            for row in rows}
    order_id = 1

    while True:
        print("\n===== CANTEEN BILLING SYSTEM =====")
        print("1. Show menu")
        print("2. Create new order")
        print("3. Sales analysis and charts")
        print("4. Exit")
        choice = input("Choose option (1-4): ").strip()

        if choice == "1":
            show_menu(menu)
        elif choice == "2":
            order_id = take_order(menu, order_id)
        elif choice == "3":
            run_analysis()
        elif choice == "4":
            print("Thank you! Goodbye.")
            break
        else:
            print("Invalid choice. Enter 1, 2, 3 or 4.")

if __name__ == "__main__":
    main()
