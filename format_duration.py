from decimal import Decimal

from _duration_units import UNITS, lookup_unit
from errors import DurationError


def format_duration(
    seconds: int, *, style: str = "compact", largest_unit: str = "week"
) -> str:
    """Format integer seconds in compact (1h30m) or long (1 hour 30 minutes) style.

    Use any parser unit name as the largest unit. Keep all smaller remainders.
    Raise TypeError for incorrect types and DurationError for invalid options.
    """
    if isinstance(seconds, bool) or not isinstance(seconds, int):
        raise TypeError("seconds must be an integer")
    if not isinstance(style, str) or not isinstance(largest_unit, str):
        raise TypeError("style and largest_unit must be strings")
    if style not in ("compact", "long"):
        raise DurationError("style must be 'compact' or 'long'")
    largest = lookup_unit(largest_unit)
    if largest is None:
        raise DurationError(f"Unknown largest unit {largest_unit!r}")

    if seconds == 0:
        return "0s" if style == "compact" else "0 seconds"

    remaining = abs(seconds)
    parts = []
    for unit in UNITS:
        if unit.seconds > largest.seconds:
            continue
        count, remaining = divmod(remaining, unit.seconds)
        if not count:
            continue
        # Decimal writes exact digits even above Python's int-to-string limit.
        digits = Decimal(count)
        if style == "compact":
            parts.append(f"{digits}{unit.abbreviation}")
        else:
            name = unit.singular if count == 1 else unit.plural
            parts.append(f"{digits} {name}")

    sign = "-" if seconds < 0 else ""
    separator = "" if style == "compact" else " "
    return sign + separator.join(parts)
