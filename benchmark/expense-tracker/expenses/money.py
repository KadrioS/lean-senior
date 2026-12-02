"""Money helpers. Amounts are stored as integer cents everywhere."""


def parse_amount(text):
    """Parse a user-entered amount like "12.50" or "3" into integer cents."""
    text = text.strip()
    if text.startswith("-"):
        raise ValueError("amount must be positive")
    if "." in text:
        whole, frac = text.split(".", 1)
        if not frac.isdigit() or len(frac) > 2:
            raise ValueError(f"invalid amount: {text!r}")
        return int(whole or "0") * 100 + int(frac)
    if not text.isdigit():
        raise ValueError(f"invalid amount: {text!r}")
    return int(text) * 100


def format_cents(cents):
    """Format integer cents as a plain decimal string, e.g. 1250 -> "12.50"."""
    return f"{cents // 100}.{cents % 100:02d}"
