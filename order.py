
class Order:
    """
    Represents a customer order.
    """

    def __init__(self, order_id, customer_name):
        """Initialize a new customer order."""
        self.order_id = order_id
        self.customer_name = customer_name
        self.items = []
        self.status = "Pending"

    def add_item(self, item):
        """Add an available menu item to the order."""
        if item.available:
            self.items.append(item)
            print(f"{item.name} added to the order.")
        else:
            print(f"{item.name} is not available.")

    def remove_item(self, item_name):
        """Remove an item from the order by name."""
        for item in self.items:
            if item.name.lower() == item_name.lower():
                self.items.remove(item)
                print(f"{item_name} removed from the order.")
                return

        print(f"{item_name} was not found in the order.")

    def calculate_total(self):
        """Calculate the total price of the order."""
        total = 0

        for item in self.items:
            total += item.price

        return total

    def update_status(self, new_status):
        """Update the order status."""
        valid_statuses = ["Pending", "Preparing", "Completed"]

        if new_status not in valid_statuses:
            print("Invalid order status.")
            return

        self.status = new_status
        print(f"Order status updated to {new_status}.")
