print("Welcome to Restaurant Management System!")
print("Our restaurant system is ready.")
from menu_item import MenuItem

# Create our first menu item
pizza = MenuItem("Pizza", 12, "Main")

# Display pizza information
print(pizza)

# Display availability
print("Available:", pizza.check_availability())
# Update pizza price
pizza.update_price(15)

# Display updated price
print("New price:", pizza.price)
# Create restaurant menu
from menu import Menu

restaurant_menu = Menu()

# Add food items
restaurant_menu.add_item(
    MenuItem("Zereshk Polo ba Morgh", 14, "Main Course")
)

restaurant_menu.add_item(
    MenuItem("Kotlet", 10, "Main Course")
)

restaurant_menu.add_item(
    MenuItem("Saffron Sharbat", 5, "Drinks")
)

# Display the menu
restaurant_menu.display_menu()
from order import Order

# Create a customer order
order1 = Order(1, "Sara")

# Add items to the order
pizza = restaurant_menu.find_item("Pizza")
kotlet = restaurant_menu.find_item("Kotlet")

if pizza:
    order1.add_item(pizza)

if kotlet:
    order1.add_item(kotlet)

# Display order information
print("\n===== CUSTOMER ORDER =====")
print("Customer:", order1.customer_name)
print("Order ID:", order1.order_id)
print("Total:", order1.calculate_total(), "EUR")
from restaurant import Restaurant

# Create Saffron House restaurant
my_restaurant = Restaurant(
    "Saffron House",
    restaurant_menu
)

# Add customer order
my_restaurant.add_order(order1)

# Display restaurant menu and orders
my_restaurant.show_menu()
my_restaurant.view_orders()
# Import file management functions
from file_manager import save_menu, load_menu

# Save menu to CSV file
save_menu(restaurant_menu)

# Load menu from CSV file
loaded_menu = Menu()
load_menu(loaded_menu)

# Display loaded menu
print("\n===== MENU LOADED FROM CSV =====")
loaded_menu.display_menu()
from file_manager import save_orders
# Save all restaurant orders
save_orders(my_restaurant)