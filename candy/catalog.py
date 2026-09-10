"""Products sold at the Keanu's Candy counter."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Product:
    code: str
    name: str
    price_cents: int
    bundle: bool = False  # True if the product qualifies for the bundle deal


CATALOG = {
    "gummy_bears": Product("gummy_bears", "Gummy Bears", 199, bundle=True),
    "sour_worms": Product("sour_worms", "Sour Worms", 249, bundle=True),
    "chocolate_bar": Product("chocolate_bar", "Chocolate Bar", 150),
    "lollipop": Product("lollipop", "Lollipop", 75),
}


def get_product(code: str) -> Product:
    """Return the product for ``code``.

    Raises ValueError if the counter does not sell that product.
    """
    if code not in CATALOG:
        raise ValueError(f"unknown product code: {code}")
    return CATALOG[code]
