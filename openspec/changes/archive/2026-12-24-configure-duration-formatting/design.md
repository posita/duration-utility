# Design

## Context

The parser has an alias table. The formatter has a separate ordered list of unit sizes and returns early for zero. See proposal.md for the reason to change both modules.

## Goals / Non-Goals

Keep one source for unit names and sizes. Keep parser syntax and rounding separate from formatting. Expose no new public types.

## Decisions

- Use a private module, `_duration_units.py`, with units in descending order. Each entry gives seconds, abbreviation, singular name, plural name and aliases. Derive a lookup from this table. Separate tables could diverge when aliases change.
- Look up a single ASCII name after checking its characters and converting it to lowercase. Parsing a duration expression would also accept whitespace and quantities. Keep the parser's tokenization and arithmetic intact.
- Check types and option values before handling zero. Use the existing `DurationError` for invalid strings. Update its docstring to cover both operations.
- Start integer division at the selected unit. Render the resulting counts in either style. Separate decomposition loops could produce different totals. Apply the sign once to the joined text.

## Risks / Trade-offs

- Unicode case conversion can map the Kelvin sign to ASCII. Check ASCII before conversion and test both functions.
- Direct integer conversion to text can fail for large counts. Keep exact `Decimal` conversion and test a 5,001-digit count in both styles.
- Future parser aliases also become valid formatter arguments. Test aliases against the specification independently of the shared table.
