"""Small shop utilities."""


def calculate_total(price, quantity):
    """Calculate the total cost.

    Args:
        price: Unit price.
        quantity: Number of items.

    Returns:
        Total cost.
    """
    return price * quantity


def apply_discount(total, percent):
    """Apply a discount.

    Args:
        total: Amount before discount.
        percent: Discount percentage.

    Returns:
        Discounted amount.
    """
    return total * (1 - percent / 100)


class Cart:
    """A shopping cart."""

    def add_item(self, name, price):
        """Add an item to the cart.

        Args:
            name: Item name.
            price: Item price.
        """
        self.items.append((name, price))
