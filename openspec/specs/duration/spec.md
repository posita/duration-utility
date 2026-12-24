# Duration Specification

## Purpose

Convert human-readable durations to integer seconds and format integer seconds in compact or long form.
Callers can select the largest unit without losing precision.
The library uses fixed units. Calendar arithmetic, months, years, localization,
command-line interfaces, packaging, and distribution are outside its scope.

## Requirements

### Requirement: Public interface

The library SHALL expose these signatures through the indicated modules.

- `parse_duration.py` provides `parse_duration(text: str) -> int`.
- `format_duration.py` provides `format_duration(seconds: int, *, style: str = "compact", largest_unit: str = "week") -> str`.
- `errors.py` provides `DurationError`, a subclass of `ValueError`.

#### Scenario: Import the public interface

- **WHEN** a caller runs the following imports
- **THEN** each import succeeds

```python
from errors import DurationError
from format_duration import format_duration
from parse_duration import parse_duration
```

### Requirement: Argument types

The parser SHALL raise `TypeError` for non-string arguments.
The formatter SHALL raise `TypeError` for non-integer or boolean seconds and for non-string options.
Exception messages are outside the public interface.

#### Scenario: Incorrect argument types

- **WHEN** a caller passes `None`, `True`, `False`, or `60.0` to either function, `60` to the parser, or `"60"` to the formatter
- **THEN** each call raises `TypeError`

### Requirement: Fixed units

The parser SHALL accept only the listed unit names. Each name SHALL contain only ASCII letters (`A`–`Z`, `a`–`z`).
The parser SHALL ignore ASCII letter case. Singular and plural forms are valid for any quantity.
Both functions SHALL use these values. The compact style SHALL use these abbreviations. The default formatter SHALL use weeks as its largest unit.

#### Scenario: Unit conversions

- **WHEN** a caller parses `1` followed by any listed name and formats the result
- **THEN** the parser returns the listed seconds and the formatter returns `1` followed by the listed abbreviation

| Unit | Seconds | Accepted input names | Output |
|---|---:|---|---|
| Week | 604800 | `w`, `wk`, `wks`, `week`, `weeks` | `w` |
| Day | 86400 | `d`, `day`, `days` | `d` |
| Hour | 3600 | `h`, `hr`, `hrs`, `hour`, `hours` | `h` |
| Minute | 60 | `m`, `min`, `mins`, `minute`, `minutes` | `m` |
| Second | 1 | `s`, `sec`, `secs`, `second`, `seconds` | `s` |

#### Scenario: Mixed ASCII case

- **WHEN** a caller parses `"1wEeK"`
- **THEN** the parser returns `604800`

#### Scenario: Non-ASCII letter in a unit name

- **WHEN** a caller parses `"1weeK"` with a Kelvin sign (U+212A) in place of `K`
- **THEN** the parser raises `DurationError`

#### Scenario: Fixed weeks and days

- **WHEN** a caller parses `"1week2days3hours"`
- **THEN** the parser returns `788400` because a week is seven days and a day is 24 hours

### Requirement: Duration syntax

The parser SHALL accept one or more terms in any order, including adjacent terms and repeated units.
Each term SHALL contain a quantity followed by an explicit unit.
Quantities may exceed conventional unit ranges.

#### Scenario: Repeated units

- **WHEN** a caller parses `"1h 1h"`
- **THEN** the parser returns `7200`

### Requirement: Decimal quantities

A quantity SHALL contain at least one ASCII digit (`0` through `9`) and at most one decimal point (`.`).
Digits may occur on either or both sides of the point. Leading zeros are valid.
No other characters are permitted in a quantity.
The parser SHALL accept a decimal point immediately after a unit only when it starts
a valid quantity in the next term. Otherwise, it SHALL raise `DurationError`.

#### Scenario: Adjacent term starts with a decimal point

- **WHEN** a caller parses `"1h.5m"`
- **THEN** the parser returns `3630`

#### Scenario: Period after a unit does not start a quantity

- **WHEN** a caller parses `"1h."`, `"1h.m"`, or `"1h. 5m"`
- **THEN** the parser raises `DurationError`

#### Scenario: Decimal point without a whole part

- **WHEN** a caller parses `".5h"`
- **THEN** the parser returns `1800`

### Requirement: Sign and whitespace

The parser SHALL accept one optional leading `+` or `-` for the entire duration.
It SHALL allow any amount of Python whitespace (characters for which `str.isspace()` is true)
around the duration, after the sign, between terms, and between a quantity and its unit.
It SHALL reject whitespace inside quantities or unit names.

#### Scenario: Valid terms and signs

- **WHEN** a caller parses any Python string literal in a row below
- **THEN** the parser returns the integer seconds in that row

| Inputs | Seconds |
|---|---:|
| `"0s"`, `"-0s"`, `"-0.1s"` | 0 |
| `"1s"` | 1 |
| `"1min"` | 60 |
| `"1hr"`, `"1 hours"`, `"1.h"`, `"1\u00a0h"` | 3600 |
| `"1day"` | 86400 |
| `"1wk"` | 604800 |
| `"1h 30m"`, `"1h30m"`, `"1H 30m"`, `"1 H30 M"` | 5400 |
| `"  1h 30m  "`, `"\t1h\n30m"` | 5400 |
| `"2hrs 30mins"` | 9000 |
| `"2 hour"`, `"1h60m"` | 7200 |
| `"90m"`, `"30m 1h"`, `"+1.5h"`, `"01.50h"` | 5400 |
| `"-1h30m"`, `"- 1h30m"` | -5400 |

### Requirement: Invalid durations

The parser SHALL consume the entire string and raise `DurationError` for any invalid string.
It SHALL reject missing terms, invalid quantities, unsupported units, misplaced signs,
punctuation used as a term separator, and all other text outside the syntax.
It SHALL never return a partial result.

#### Scenario: Reject malformed input

- **WHEN** a caller parses any Python string literal in a row below
- **THEN** the parser raises `DurationError` for the indicated reason

| Reason | Inputs |
|---|---|
| Missing duration | `""`, `"   "`, `"\t\n"` |
| Missing unit | `"90"`, `"0"`, `"1h 30"` |
| Missing quantity | `"h"`, `"hours"`, `"1h m"` |
| Invalid sign | `"+"`, `"-"`, `"--1h"`, `"+-1h"` |
| Embedded sign | `"1h-30m"`, `"1h+30m"`, `"-1h-30m"` |
| Invalid decimal | `".s"`, `"1.2.3h"`, `"1..h"` |
| Unsupported number syntax | `"1e3s"`, `"1_000s"`, `"1/2h"` |
| Non-ASCII digits | `"１２３s"`, `"١٢٣s"` |
| Unsupported unit | `"1month"`, `"1year"`, `"1ms"` |
| Invalid punctuation | `"2hrs."`, `"1h, 30m"`, `"1:30"` |
| Whitespace inside a number or name | `"1 0h"`, `"1 ho ur"` |
| Unrecognized text | `"1h garbage"`, `"garbage 1h"` |

### Requirement: Exact totals and rounding

The parser SHALL convert each term to seconds exactly, add all terms, apply the leading sign,
and round only the signed total to the nearest integer second.
It SHALL round halfway values away from zero. A negative total that rounds to zero SHALL return integer zero.

#### Scenario: Fractional terms and rounding boundaries

- **WHEN** a caller parses any input in a row below
- **THEN** the parser returns the integer seconds in that row

| Inputs | Seconds |
|---|---:|
| `"0.4s 0.4s"`, `"0.5s"` | 1 |
| `"2.5s"` | 3 |
| `"-0.5s"` | -1 |
| `"-2.5s"` | -3 |
| `"0.49999999999999999s"` | 0 |
| `"0.50000000000000001s"` | 1 |

### Requirement: Normalized output

By default, the formatter SHALL return `0s` for zero and one unique string per integer.
For the absolute value, it SHALL take as many whole weeks, days, hours, minutes, then seconds
as fit the remainder. It SHALL emit terms in this order, omit zero counts and use each lowercase abbreviation once at most.
Each decimal count SHALL precede its unit without leading zeros. Use no whitespace or separators.
Use one leading minus for negatives and no sign for positives.

#### Scenario: Format signed seconds and unit boundaries

- **WHEN** a caller formats the seconds in a row below
- **THEN** the formatter returns the exact text in that row

| Seconds | Output |
|---:|---|
| 0 | `0s` |
| 1 | `1s` |
| 59 | `59s` |
| 60 | `1m` |
| 61 | `1m1s` |
| 65 | `1m5s` |
| 3599 | `59m59s` |
| 3600 | `1h` |
| 3601 | `1h1s` |
| 5400 | `1h30m` |
| 86399 | `23h59m59s` |
| 86400 | `1d` |
| 86401 | `1d1s` |
| 604799 | `6d23h59m59s` |
| 604800 | `1w` |
| 604801 | `1w1s` |
| 691200 | `1w1d` |
| 788645 | `1w2d3h4m5s` |
| -1 | `-1s` |
| -5400 | `-1h30m` |
| -604800 | `-1w` |

### Requirement: Range and precision

For every formatting configuration, neither function SHALL impose a maximum duration. The parser SHALL impose no decimal precision limit.
Python and available system resources determine practical limits.

#### Scenario: Large week count

- **WHEN** a caller formats `10**5000 * 604800 + 61` seconds
- **THEN** the result is `1` followed by 5,000 zeros and `w1m1s`

### Requirement: Round trips and normalization

For every supported integer number of seconds `n` and every valid option combination, the functions SHALL satisfy
`parse_duration(format_duration(n, **options)) == n`.
For every accepted string `text`, `format_duration(parse_duration(text))` SHALL produce
the normalized representation of the rounded total. Repeating this operation SHALL preserve the normalized output exactly.

#### Scenario: Recover signed seconds

- **WHEN** a caller formats each of `0`, `2**64 + 1`, and `-(2**64 + 1)` and parses each result
- **THEN** each result gives the original integer

#### Scenario: Normalize equivalent durations

- **WHEN** a caller parses and then formats an input below
- **THEN** the result matches the indicated output
- **AND** parsing and formatting that output returns it unchanged

| Input | Normalized output |
|---|---|
| `90m` | `1h30m` |
| `30m 1h` | `1h30m` |
| `1h 1h` | `2h` |
| `1.5 hours` | `1h30m` |
| `7days` | `1w` |
| `1week 24hours` | `1w1d` |
| `- 1H 30mins` | `-1h30m` |
| `0.4s 0.4s` | `1s` |
| `-2.5s` | `-3s` |
| `-0.1s` | `0s` |

#### Scenario: Normalize configured output

- **WHEN** a caller formats 5400 seconds with style `long` and largest unit `minutes`
- **THEN** the result is `90 minutes`
- **AND** parsing the result gives 5400 seconds
- **AND** formatting that value with default options gives `1h30m`

### Requirement: Formatting options

The formatter SHALL validate both options even for zero. It SHALL accept only the exact styles `compact` and `long`. It SHALL accept exactly one parser unit name for `largest_unit`, with the same ASCII case rules. Neither option permits surrounding whitespace. Invalid strings SHALL raise `DurationError`.

#### Scenario: Reject invalid options for zero

- **WHEN** a caller formats zero with style `"LONG"`, `" long "` or `"verbose"`, or largest unit `""`, `" minute "`, `"1m"`, `"weeK"` or `"month"`
- **THEN** each call raises `DurationError`

#### Scenario: Reject incorrect types and positional options

- **WHEN** a caller supplies either option as a positional argument or passes `None`, `True` or `60` for either option
- **THEN** each call raises `TypeError`

### Requirement: Largest unit

For both styles the formatter SHALL decompose the absolute value in descending order from the selected unit through seconds. It SHALL take as many whole units as fit at each step and omit zero counts for nonzero durations. The selected alias SHALL have no effect on spelling. Compact output SHALL follow all normalized output rules except the starting unit.

#### Scenario: Limit the largest unit without forcing its presence

- **WHEN** a caller formats each row with the indicated options
- **THEN** the result matches the output exactly

| Seconds | Style | Largest unit | Output |
|---:|---|---|---|
| 90 | compact | hour | `1m30s` |
| 5400 | compact | min | `90m` |
| 5401 | long | MINS | `90 minutes 1 second` |
| 604800 | compact | day | `7d` |
| 172801 | long | HRS | `48 hours 1 second` |
| -60 | compact | second | `-60s` |
| 0 | compact | d | `0s` |

### Requirement: Long style

The formatter SHALL write each count in decimal without leading zeros, followed by the lowercase English unit name. It SHALL use the singular only for a count of one. It SHALL use one ASCII space between count and name and between terms. It SHALL add only one leading minus for negative durations and no sign otherwise. Zero SHALL produce `0 seconds` for every largest unit.

#### Scenario: Write long durations with the default largest unit

- **WHEN** a caller formats 0, 5400, 172801 and -788645 seconds with style `long`
- **THEN** the results are `0 seconds`, `1 hour 30 minutes`, `2 days 1 second` and `-1 week 2 days 3 hours 4 minutes 5 seconds`, respectively

## Implementation constraints

Milestone 1 requires Python 3.12 and the standard library.
The parser uses exact integer or rational arithmetic without floating-point conversion
or fixed precision that could change the result. The formatter uses integer arithmetic.
The choice of parsing technique and numeric classes is internal.
