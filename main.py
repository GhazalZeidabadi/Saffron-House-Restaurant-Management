
from menu_item import MenuItem
from menu import Menu
from order import Order
from restaurant import Restaurant
from file_manager import save_menu, load_menu, save_orders, load_orders


print("Welcome to Saffron House!")
print("Restaurant Management System")

# Create restaurant menu
restaurant_menu = Menu()

# Add default food items
restaurant_menu.add_item(
    MenuItem("Zereshk Polo ba Morgh", 14, "Main Course")
)

restaurant_menu.add_item(
    MenuItem("Kotlet", 10, "Main Course")
)

restaurant_menu.add_item(
    MenuItem("Saffron Sharbat", 5, "Drinks")
)

# Load menu from CSV file
load_menu(restaurant_menu)

# Create restaurant
my_restaurant = Restaurant(
    "Saffron House",
    restaurant_menu
)

# Load saved orders
load_orders(my_restaurant)

# Display menu and orders
my_restaurant.show_menu()
my_restaurant.view_orders()


# Main interactive menu
while True:
    print("\n===== SAFFRON HOUSE =====")
    print("1. Display Menu")
    print("2. View Orders")
    print("3. Create New Order")
    print("4. Update Order Status")
    print("5. Exit")

    try:
        choice = input("Enter your choice: ")

        if choice == "1":
            my_restaurant.show_menu()

        elif choice == "2":
            my_restaurant.view_orders()

        elif choice == "3":
            customer_name = input("Enter customer name: ").strip()

            if not customer_name:
                print("Customer name cannot be empty.")
                continue

            order_id = max(
                (order.order_id for order in my_restaurant.orders),
                default=0
            ) + 1

            new_order = Order(order_id, customer_name)

            my_restaurant.show_menu()
            item_name = input("Enter food name: ").strip()

            selected_item = my_restaurant.menu.find_item(item_name)

            if selected_item and selected_item.available:
                new_order.add_item(selected_item)
                my_restaurant.add_order(new_order)
                save_orders(my_restaurant)
                print("Order created successfully!")
            else:
                print("Food item not found or unavailable.")

        elif choice == "4":
            my_restaurant.view_orders()

            try:
                order_id = int(input("Enter order ID: "))
                selected_order = my_restaurant.find_order(order_id)

                if selected_order:
                    print("1. Pending")
                    print("2. Preparing")
                    print("3. Completed")

                    status_choice = input("Choose new status: ")

                    if status_choice == "1":
                        selected_order.update_status("Pending")

                    elif status_choice == "2":
                        selected_order.update_status("Preparing")

                    elif status_choice == "3":
                        selected_order.update_status("Completed")

                    else:
                        print("Invalid status choice.")
                        continue

                    save_orders(my_restaurant)

                else:
                    print("Order not found.")

            except ValueError:
                print("Please enter a valid order ID.")

        elif choice == "5":
            print("Thank you for visiting Saffron House!")
            break

        else:
            print("Invalid choice. Please try again.")

    except (ValueError, EOFError) as error:
        print(f"Input error: {error}")

