"""Parse durations with fixed-length weeks and days."""

import re
from decimal import Decimal
from fractions import Fraction

from errors import DurationError


_SECONDS = {
    name: seconds
    for seconds, names in (
        (604800, "w wk wks week weeks"),
        (86400, "d day days"),
        (3600, "h hr hrs hour hours"),
        (60, "m min mins minute minutes"),
        (1, "s sec secs second seconds"),
    )
    for name in names.split()
}
_TERM = re.compile(r"([0-9]+(?:\.[0-9]*)?|\.[0-9]+)\s*([A-Za-z]+)\s*")


def parse_duration(text: str) -> int:
    """Sum the terms and round to seconds, with ties away from zero."""
    if not isinstance(text, str):
        raise TypeError("Expected a duration string")

    text = text.strip()
    sign = -1 if text.startswith("-") else 1
    if text.startswith(("+", "-")):
        text = text[1:].lstrip()
    if not text:
        raise DurationError("Expected at least one duration term")

    total = Fraction()
    position = 0
    while position < len(text):
        match = _TERM.match(text, position)
        if not match:
            raise DurationError("Expected a quantity and a duration unit")
        quantity, unit = match.groups()
        seconds = _SECONDS.get(unit.lower())
        if seconds is None:
            raise DurationError(f"Unknown duration unit {unit!r}")
        # Decimal reads the digits exactly. Fraction keeps the sum exact.
        total += Fraction(Decimal(quantity)) * seconds
        position = match.end()

    return sign * int(total + Fraction(1, 2))
