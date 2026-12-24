"""Fixed units for duration parsing and formatting."""

from typing import NamedTuple


class Unit(NamedTuple):
    seconds: int
    abbreviation: str
    singular: str
    plural: str
    aliases: tuple[str, ...] = ()


UNITS = (
    Unit(604800, "w", "week", "weeks", ("wk", "wks")),
    Unit(86400, "d", "day", "days"),
    Unit(3600, "h", "hour", "hours", ("hr", "hrs")),
    Unit(60, "m", "minute", "minutes", ("min", "mins")),
    Unit(1, "s", "second", "seconds", ("sec", "secs")),
)

_BY_NAME = {
    name: unit
    for unit in UNITS
    for name in (unit.abbreviation, unit.singular, unit.plural, *unit.aliases)
}


def lookup_unit(name: str) -> Unit | None:
    """Match a unit name without regard to ASCII letter case."""
    if not name.isascii():
        return None
    return _BY_NAME.get(name.lower())
