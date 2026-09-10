"""Price calculations for an order."""

from typing import List, Tuple

from candy.catalog import Product


def line_total(product: Product, quantity: int) -> int:
    """Return the price in cents for ``quantity`` of ``product``."""
    return product.price_cents * quantity


def order_total(lines: List[Tuple[Product, int]]) -> int:
    """Return the total in cents for a list of (product, quantity) pairs."""
    return sum(line_total(product, quantity) for product, quantity in lines)
