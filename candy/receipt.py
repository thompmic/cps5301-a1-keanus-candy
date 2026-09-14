"""Build the text receipt printed at the counter."""

from typing import List, Tuple

from candy.catalog import Product
from candy.money import format_price
from candy.pricing import line_total, order_total

STORE_NAME = "Keanu's Candy"
OPENING_HOURS = "Open daily 10 AM to 6 PM"
THANK_YOU = "Thank you for visiting!"
WIDTH = 32


def build_receipt(lines: List[Tuple[Product, int]]) -> str:
    """Return the receipt text for a list of (product, quantity) pairs."""
    # I put the hours on line 2, above the separator, as issue #5 asks.
    rows = [STORE_NAME, OPENING_HOURS, "-" * WIDTH]
    for product, quantity in lines:
        label = f"{product.name} x{quantity}"
        rows.append(_row(label, format_price(line_total(product, quantity))))
    rows.append("-" * WIDTH)
    rows.append(_row("Total", format_price(order_total(lines))))
    # I add the thank-you last so nothing prints after it (issue #5).
    rows.append(THANK_YOU)
    return "\n".join(rows)


def _row(label: str, value: str) -> str:
    """Put the label on the left and the value on the right of one line."""
    return label.ljust(WIDTH - len(value) - 1) + " " + value
