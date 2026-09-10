"""Read an order typed at the counter, such as ``gummy_bears=2 lollipop=1``."""

from typing import Dict, List


def parse_order(args: List[str]) -> Dict[str, int]:
    """Turn ["gummy_bears=2", "lollipop=1"] into {"gummy_bears": 2, "lollipop": 1}."""
    order = {}
    for arg in args:
        code, quantity = arg.split("=")
        order[code] = int(quantity)
    return order
