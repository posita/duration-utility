# Spec Delta

## MODIFIED Requirements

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

## ADDED Requirements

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
