"""Money helpers. Amounts are stored as whole cents, never as floats."""


def format_price(cents: int) -> str:
    """Format an amount in cents as dollars, for example 199 -> "$1.99"."""
    return f"${cents / 100:,.2f}"
