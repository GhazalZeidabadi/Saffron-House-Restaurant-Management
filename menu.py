
class Menu:
    """
    Manages the restaurant menu.
    """

    def __init__(self):
        """Initialize an empty menu."""
        self.items = []

    def add_item(self, item):
        """Add a new item to the menu."""
        if self.find_item(item.name):
            print(f"{item.name} already exists in the menu.")
            return

        self.items.append(item)
        print(f"{item.name} added to the menu.")

    def remove_item(self, item_name):
        """Remove an item from the menu."""
        for item in self.items:
            if item.name.lower() == item_name.lower():
                self.items.remove(item)
                print(f"{item_name} removed from the menu.")
                return

        print(f"{item_name} was not found.")

    def find_item(self, item_name):
        """Find a menu item by its name."""
        for item in self.items:
            if item.name.lower() == item_name.lower():
                return item

        return None

    def display_menu(self):
        """Display all available menu items."""
        print("\n===== SAFFRON HOUSE MENU =====")

        available_items = [
            item for item in self.items if item.available
        ]

        if not available_items:
            print("No available items on the menu.")
            return

        for item in available_items:
            print(item)
