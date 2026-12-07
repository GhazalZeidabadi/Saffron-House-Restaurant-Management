
class MenuItem:
    """
    Represents one item on the restaurant menu.
    """

    def __init__(self, name, price, category):
        """Initialize a menu item."""
        self.name = name
        self.price = price
        self.category = category
        self.available = True

    def update_price(self, new_price):
        """Update the price of the menu item."""
        if new_price < 0:
            raise ValueError("Price cannot be negative.")

        self.price = new_price

    def check_availability(self):
        """Return whether the item is available."""
        return self.available

    def set_availability(self, status):
        """Change the availability of the menu item."""
        self.available = status

    def __str__(self):
        """Return a readable description of the menu item."""
        return (
            f"{self.name} - "
            f"{self.price} EUR - "
            f"{self.category}"
        )
