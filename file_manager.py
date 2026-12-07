
import csv
from pathlib import Path
from menu_item import MenuItem
from order import Order


DATA_FOLDER = Path(__file__).parent / "data"
MENU_FILE = DATA_FOLDER / "menu.csv"
ORDERS_FILE = DATA_FOLDER / "orders.csv"


def save_menu(menu):
    try:
        DATA_FOLDER.mkdir(exist_ok=True)

        with open(MENU_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["name", "price", "category", "available"])

            for item in menu.items:
                writer.writerow([
                    item.name,
                    item.price,
                    item.category,
                    item.available
                ])

        print("Menu saved successfully!")

    except OSError as error:
        print(f"Error saving menu: {error}")


def load_menu(menu):
    if not MENU_FILE.exists():
        print("Menu file not found.")
        return

    try:
        loaded_items = []

        with open(MENU_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                item = MenuItem(
                    row["name"],
                    float(row["price"]),
                    row["category"]
                )

                item.set_availability(
                    (row["available"] or "").lower() == "true"
                )

                loaded_items.append(item)

        menu.items = loaded_items
        print("Menu loaded successfully!")

    except (OSError, ValueError, KeyError, csv.Error) as error:
        print(f"Error loading menu: {error}")


def save_orders(restaurant):
    try:
        DATA_FOLDER.mkdir(exist_ok=True)

        with open(ORDERS_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            writer.writerow([
                "order_id",
                "customer_name",
                "items",
                "total",
                "status"
            ])

            for order in restaurant.orders:
                item_names = ";".join(
                    item.name for item in order.items
                )

                writer.writerow([
                    order.order_id,
                    order.customer_name,
                    item_names,
                    order.calculate_total(),
                    order.status
                ])

        print("Orders saved successfully!")

    except OSError as error:
        print(f"Error saving orders: {error}")


def load_orders(restaurant):
    if not ORDERS_FILE.exists():
        print("Orders file not found.")
        return

    try:
        loaded_orders = []

        with open(ORDERS_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                order = Order(
                    int(row["order_id"]),
                    row["customer_name"]
                )

                item_names = row["items"].split(";")

                for item_name in item_names:
                    item = restaurant.menu.find_item(item_name)

                    if item:
                        order.items.append(item)

                order.status = row["status"]
                loaded_orders.append(order)

        restaurant.orders = loaded_orders
        print("Orders loaded successfully!")

    except (OSError, ValueError, KeyError, csv.Error) as error:
        print(f"Error loading orders: {error}")
