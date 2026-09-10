"""Command-line entry point: ``python -m candy gummy_bears=2 lollipop=1``."""

import sys
from typing import List, Optional

from candy.catalog import get_product
from candy.order import parse_order
from candy.receipt import build_receipt

USAGE = "usage: python -m candy CODE=QUANTITY [CODE=QUANTITY ...]"


def main(argv: Optional[List[str]] = None) -> int:
    """Print a receipt for the order in ``argv`` and return the exit code."""
    args = sys.argv[1:] if argv is None else argv
    if not args:
        print(USAGE, file=sys.stderr)
        return 2
    try:
        order = parse_order(args)
        lines = [(get_product(code), quantity) for code, quantity in order.items()]
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(build_receipt(lines))
    return 0
