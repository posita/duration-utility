from decimal import Decimal


_UNITS = ((604800, "w"), (86400, "d"), (3600, "h"), (60, "m"), (1, "s"))


def format_duration(seconds: int) -> str:
    """Format integer seconds as a compact duration such as -1h30m."""
    if isinstance(seconds, bool) or not isinstance(seconds, int):
        raise TypeError("seconds must be an integer")
    if seconds == 0:
        return "0s"

    remaining = abs(seconds)
    parts = []
    for size, suffix in _UNITS:
        count, remaining = divmod(remaining, size)
        if count:
            # Decimal writes exact digits even above Python's int-to-string limit.
            parts.append(f"{Decimal(count)}{suffix}")

    sign = "-" if seconds < 0 else ""
    return sign + "".join(parts)
