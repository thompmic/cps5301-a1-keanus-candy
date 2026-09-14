"""Build the text receipt printed at the counter."""

from typing import List, Tuple

from candy.catalog import Product
from candy.money import format_price
from candy.pricing import line_total, order_total

STORE_NAME = "Keanu's Candy"
# I added this because the owner wants every receipt to say when the store
# is open (issue #5, Part 1). I kept it up here next to STORE_NAME so if the
# hours ever change, it's a one-line fix instead of digging through the code.
OPENING_HOURS = "Open daily 10 AM to 6 PM"
WIDTH = 32


def build_receipt(lines: List[Tuple[Product, int]]) -> str:
    """Return the receipt text for a list of (product, quantity) pairs."""
    # I put OPENING_HOURS right after STORE_NAME because the issue says the
    # hours have to be the second line, so they go above the dashed line,
    # not below it with the items.
    rows = [STORE_NAME, OPENING_HOURS, "-" * WIDTH]
    for product, quantity in lines:
        label = f"{product.name} x{quantity}"
        rows.append(_row(label, format_price(line_total(product, quantity))))
    rows.append("-" * WIDTH)
    rows.append(_row("Total", format_price(order_total(lines))))
    return "\n".join(rows)


def _row(label: str, value: str) -> str:
    """Put the label on the left and the value on the right of one line."""
    return label.ljust(WIDTH - len(value) - 1) + " " + value
