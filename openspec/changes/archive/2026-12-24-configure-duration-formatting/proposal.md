# Proposal

## Why

The formatter always writes 5,400 seconds as `1h30m`. Callers also need readable text such as `1 hour 30 minutes` and control over the largest unit, as in `90 minutes`.

## What Changes

- Add keyword-only options `style="compact"` and `largest_unit="week"` to `format_duration`. Preserve all existing calls.
- Allow callers to select long English names and limit the largest unit independently. Accept all parser unit aliases.
- Preserve every second and support exact round trips for all configurations.
- Raise `TypeError` for incorrect types and `DurationError` for invalid option values, including when formatting zero.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `duration` gains configurable output. The default output remains the normalized form.

## Impact

Update the formatter, shared unit definitions, parser lookup, exception documentation and tests. Keep parser behavior and Python 3.12 standard library dependencies unchanged.

When the user accepts the change, revise the specification purpose to remove the exclusion of configurable output. Keep approximation, fractional output, smallest unit limits, skipped intermediate units, padding, clock notation, custom separators, templates, localization and additional styles outside milestone 2.
