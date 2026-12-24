# Milestone 1

## Goal and exclusions

Build a Python 3.12 library that parses human-readable durations into integer seconds and formats integer seconds as compact text. Use only the standard library.

Read `AGENTS.md` before starting work. Keep all work local. Do not install packages, publish changes, or commit.

**Wait for explicit user authorization before implementation.** Stop for human review after milestone 1 or if an unresolved requirement blocks progress.

Exclude calendar arithmetic, months, years, localization, configurable output, command-line interfaces, packaging, and distribution.

## Function signatures and shared rules

### Public interface

| Module | Definition |
|---|---|
| `parse_duration.py` | `parse_duration(text: str) -> int` |
| `format_duration.py` | `format_duration(seconds: int) -> str` |
| `errors.py` | `DurationError(ValueError)` |

Callers must be able to use these imports.

```python
from errors import DurationError
from format_duration import format_duration
from parse_duration import parse_duration
```

Raise `TypeError` for incorrect argument types. Reject booleans, including as formatter arguments. Raise `DurationError` for invalid duration strings. Exception messages are outside the public interface.

### Units

| Unit | Seconds | Accepted input names | Output |
|---|---:|---|---|
| Week | 604800 | `w`, `wk`, `wks`, `week`, `weeks` | `w` |
| Day | 86400 | `d`, `day`, `days` | `d` |
| Hour | 3600 | `h`, `hr`, `hrs`, `hour`, `hours` | `h` |
| Minute | 60 | `m`, `min`, `mins`, `minute`, `minutes` | `m` |
| Second | 1 | `s`, `sec`, `secs`, `second`, `seconds` | `s` |

A week is exactly seven days. A day is exactly 24 hours.

### Parser

- Require one or more terms. Each term must contain a quantity followed by an explicit unit.
- Accept only the unit names in the table. Ignore letter case. Accept singular and plural names for any quantity.
- Accept repeated units, any term order, and quantities outside conventional unit ranges.
- Accept one optional leading `+` or `-` for the entire duration. Reject all other signs.
- Accept ASCII digits from `0` through `9` and leading zeros. Allow at most one decimal point per quantity. Require digits on at least one side of the point.
- Reject scientific notation, digit separators, and fractions such as `1/2h`.
- Allow any amount of Python whitespace (`str.isspace()`) around the duration, after the sign, between terms, and between a quantity and its unit. Allow adjacent terms.
- Reject whitespace inside a number or unit name. Reject punctuation between terms and periods after units.
- Consume the entire input. Reject empty strings, whitespace alone, and any unrecognized text. Never return a partial result.
- Convert each quantity to seconds with exact integer or rational arithmetic. Avoid floating-point conversions and fixed precision that could change the result.
- Add all terms, apply the sign, then round once to the nearest integer second. Round halfway values away from zero. Return integer zero when a negative total rounds to zero.

### Formatter

- Accept signed integer seconds, including zero. Use integer arithmetic throughout.
- Decompose the absolute value into weeks, days, hours, minutes, and seconds in descending order. Use as many whole units of each size as possible.
- Use each lowercase output abbreviation at most once. Omit zero terms, leading zeros, whitespace, and separators.
- Return `0s` for zero. Prefix negative durations with one minus sign. Omit the plus sign for positive durations.
- Produce one normalized representation per integer.

Neither function imposes a maximum duration. The parser imposes no decimal precision limit. Python and available system resources determine practical limits.

## Accepted and rejected examples

### Accepted parser inputs

Inputs are Python string literals. Each input in a row must give the indicated result.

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
| `"1week2days3hours"` | 788400 |
| `"2 hour"`, `"1h 1h"`, `"1h60m"` | 7200 |
| `"90m"`, `"30m 1h"`, `"+1.5h"`, `"01.50h"` | 5400 |
| `"-1h30m"`, `"- 1h30m"` | -5400 |
| `".5h"` | 1800 |
| `"0.4s 0.4s"`, `"0.5s"` | 1 |
| `"2.5s"` | 3 |
| `"-0.5s"` | -1 |
| `"-2.5s"` | -3 |
| `"0.49999999999999999s"` | 0 |
| `"0.50000000000000001s"` | 1 |

### Rejected parser inputs

Each input must raise `DurationError`.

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

### Formatter examples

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

## Assignments and dependencies

| Owner | Files |
|---|---|
| Coordinator (main session) | `PLAN.md`, `errors.py`, `test_integration.py` |
| Parser subagent | `parse_duration.py`, `test_parse_duration.py` |
| Formatter subagent | `format_duration.py`, `test_format_duration.py` |
| Independent reviewer | All project files, read-only |

All agents share one checkout. Each agent may edit only its assigned files.

1. After explicit implementation authorization, read `AGENTS.md` and this plan. Confirm Python 3.12 is available.
2. The coordinator creates the shared exception in `errors.py`.
3. Start both implementation subagents in parallel. Give each the agreed interface, requirements, examples, acceptance criteria, and file assignments.
4. Each implementation agent writes its function and runs its unit tests. Wait for both agents to finish.
5. The coordinator writes and runs the integration tests.
6. Ask a fresh subagent to review all files against this plan without editing.
7. Evaluate each finding. Ask the responsible agent to fix confirmed defects. Repeat independent review after fixes.
8. Run the full suite. Record results, findings, fixes, open questions, and remaining work in this plan.
9. Stop for human review. If a requirement blocks progress at any step, record it and ask the user for clarification.

## Acceptance tests and expected results

Use the standard library `unittest` framework. Test every accepted and rejected example above.

### Parser unit tests

- Cover every supported unit name, mixed case, and singular and plural forms with different quantities.
- Cover each permitted whitespace position, adjacent terms, repeated units, arbitrary order, and quantities outside conventional ranges.
- Verify signs, decimal forms, exact addition, and rounding on both sides of zero. Include values at and immediately above and below halfway points.
- Verify durations beyond the signed 64-bit integer range.
- Verify rejection of malformed input, including unconsumed text. Confirm that `DurationError` is a subclass of `ValueError`.
- Expect `TypeError` for non-string arguments, including `None`, integers, floats, and booleans.

### Formatter unit tests

- Test values immediately below, at, and above each unit boundary. Include the corresponding negative values.
- Verify descending unit order and omission of zero intermediate terms.
- Verify durations beyond the signed 64-bit integer range.
- Expect `TypeError` for strings, floats, `None`, `True`, and `False`.

### Integration tests

For every supported integer `n`, require `parse_duration(format_duration(n)) == n`. Test zero, representative positive and negative values, each unit boundary and its neighbors, and integers beyond the signed 64-bit range.

For every accepted input, `format_duration(parse_duration(text))` must give the normalized representation of the rounded duration. Parsing and formatting normalized text must preserve it exactly.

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

### Completion criteria

Run the full suite from the repository root with `python3 -m unittest -v`.

Both functions must meet this plan. The shared exception must be importable from `errors.py`. All unit and integration tests must pass. Complete independent review, fix all confirmed defects, and review the fixes again. Record the results and remaining work. Confirm that no packages were installed and no changes were committed or published.

## Decisions and reasons

| Decision | Reason |
|---|---|
| Fixed weeks and days | Avoid calendar and time-zone dependencies. |
| Multiple input names and one output format | Accept common usage and produce consistent results. |
| Any term order and repeated units | Treat a duration as a sum. |
| One leading sign | Give negative compound durations one meaning. |
| Optional Python whitespace | Accept common variations in human input. |
| ASCII digits and explicit units | Define the numeric vocabulary and prevent accidental unit omissions. |
| Exact arithmetic and one rounding step | Preserve the total near rounding boundaries. |
| Halfway values round away from zero | Treat positive and negative durations symmetrically. |
| Reject empty input | Distinguish missing input from explicit zero. |
| Reject booleans | Prevent accidental use of logical values as durations. |
| Separate exception module | Keep the exception independent of both functions. |
| No library-defined maximum | Preserve Python's arbitrary-precision integer capabilities. |
| Parallel work with separate file ownership | Allow independent development against one interface. |
| Independent review | Check the combined implementation against the agreed requirements. |

## Progress and remaining work

The user completed human review and accepted Milestone 1 without requiring changes. The user authorized implementation. The coordinator created the shared exception. Two agents implemented and tested the parser and formatter in parallel. The coordinator then wrote and ran the integration tests.

No open questions or implementation tasks remain for milestone 1. The user authorized one local commit of the completed milestone, including this plan.

## Review findings and fixes

A fresh agent reviewed all project files against this plan without editing. The reviewer found no defects or missing acceptance tests. No fixes or repeat review were necessary.

## Verification results

- Python 3.12.3. The coordinator ran `python3 -m unittest -v` from the repository root. All 12 tests passed (6 parser, 4 formatter, 2 integration). There were no failures, errors, or skips.
- The coordinator also checked all 101 examples directly from the tables in this plan. All passed (36 valid inputs, 34 invalid inputs, 21 formatter examples, 10 normalization examples).
- The independent reviewer also verified 1,000 random integer round trips and every Python whitespace character.
- Tests included quantities with more than 5,000 digits. Python and system resources still limit practical input sizes.
- All work stayed local. No packages were installed. No changes were committed before human review. Nothing was published.

## Retrospective

These observations do not affect acceptance.

- Use a separate test for each independent interface guarantee.
- Keep invalid input tests grouped by the reason for rejection.
- Consider adding comments to explain numerical test values when their purpose is unclear.
- Consider adding useful supplemental checks to the permanent test suite.
