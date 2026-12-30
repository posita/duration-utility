## Purpose

Expose the accepted duration semantics to HTTP clients while bounding work per request.

## ADDED Requirements

### Requirement: Parse duration text
POST /parse SHALL accept a JSON object with a required string text and return HTTP 200 with seconds as a canonical decimal string. The service SHALL follow the duration specification, including exact summation and rounding once before checking the result range.

#### Scenario: Round a signed sum
- **WHEN** the client sends {"text":"-0.4s 0.1s"}
- **THEN** it receives {"seconds":"-1"}

### Requirement: Format seconds
POST /format SHALL accept a JSON object with required seconds matching an optional ASCII sign followed by 1 to 256 ASCII digits, all in a string. It SHALL accept optional string fields style and largest_unit with the duration specification's styles, aliases and validation, defaulting to compact and week. It SHALL return HTTP 200 with a JSON text field.

#### Scenario: Defaults and overrides
- **WHEN** the client formats "5400" with defaults and then with style "long" and largest_unit "MINS"
- **THEN** the respective text values are "1h30m" and "90 minutes"

#### Scenario: Preserve large values
- **WHEN** the client formats either sign of a number consisting of 256 nines with any valid options and parses the returned text
- **THEN** it recovers the exact signed value

### Requirement: Bound request bodies
Both operations SHALL reject bodies over 4096 bytes with HTTP 413 before decoding JSON, even without Content-Length.

#### Scenario: Stream across the limit
- **WHEN** valid JSON padded with spaces arrives in chunks totaling 4096 bytes or 4097 bytes
- **THEN** the first request passes body validation and the second receives 413

### Requirement: Validate fields and results
Both operations SHALL return HTTP 422 for malformed JSON within the size limit, missing required fields, wrong types, invalid durations or options, text over 1024 Unicode code points, or seconds outside the inclusive range ±(10^256 − 1). The service SHALL reject invalid seconds syntax with 422. Errors SHALL use JSON with a string detail field.

#### Scenario: Reject invalid fields
- **WHEN** the client submits 1025 characters of text, numeric seconds, a 257-digit seconds string or style "LONG"
- **THEN** each response has status 422 and a detail string

#### Scenario: Rounding crosses the boundary
- **WHEN** text contains 256 nines followed by ".4s" or ".5s"
- **THEN** the first returns the maximum and the second receives 422

### Requirement: Discover the API
The service SHALL publish interactive documentation at /docs and OpenAPI JSON at /openapi.json with stable operation IDs parse and format, named schemas, constraints, defaults, examples and error responses.

#### Scenario: Generate a client
- **WHEN** a developer generates an SDK from the published document and uses it to parse "90m" and format the returned seconds
- **THEN** the client obtains "5400" and "1h30m" without manual HTTP requests
