"""Small shop utilities."""


def calculate_total(price, quantity, tax_rate=0.18):
    """Calculate the total cost.

    Args:
        price: Unit price.
        quantity: Number of items.

    Returns:
        Total cost.
    """
    return price * quantity * (1 + tax_rate)


def apply_coupon(total, percent, code):
    """Apply a discount.

    Args:
        total: Amount before discount.
        percent: Discount percentage.

    Returns:
        Discounted amount.
    """
    if not code:
        raise ValueError("coupon code required")
    return total * (1 - percent / 100)


class Cart:
    """A shopping cart."""

    def add_item(self, name, price, quantity=1):
        """Add an item to the cart.

        Args:
            name: Item name.
            price: Item price.
        """
        self.items.append((name, price, quantity))
