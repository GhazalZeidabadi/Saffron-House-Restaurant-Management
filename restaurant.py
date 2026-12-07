
class Restaurant:
    """
    Manages the restaurant and its orders.
    """

    def __init__(self, name, menu):
        """Initialize the restaurant."""
        self.name = name
        self.menu = menu
        self.orders = []

    def show_menu(self):
        """Display the restaurant menu."""
        print(f"\nWelcome to {self.name}")
        self.menu.display_menu()

    def add_order(self, order):
        """Add a new order to the restaurant."""
        if self.find_order(order.order_id):
            print(f"Order {order.order_id} already exists.")
            return

        self.orders.append(order)
        print(f"Order {order.order_id} added.")

    def find_order(self, order_id):
        """Find an order by its ID."""
        for order in self.orders:
            if order.order_id == order_id:
                return order

        return None

    def view_orders(self):
        """Display all restaurant orders."""
        print("\n===== RESTAURANT ORDERS =====")

        if not self.orders:
            print("No orders have been placed yet.")
            return

        for order in self.orders:
            print(
                f"Order: {order.order_id} | "
                f"Customer: {order.customer_name} | "
                f"Total: {order.calculate_total()} EUR | "
                f"Status: {order.status}"
            )
