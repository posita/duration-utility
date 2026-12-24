# Tasks

## 1. Coordination

- [x] 1.1 The coordinator explains the file assignments and dependencies below. Confirm explicit human approval before starting group 2.

## 2. Implementation and tests

Run the independent work in parallel. The formatter owner can write tests immediately. The formatter needs the shared lookup from 2.1. Run the integration tests after 2.1 and 2.2.

- [x] 2.1 The unit owner creates `_duration_units.py` and updates `parse_duration.py` to share unit definitions. Check all aliases and ASCII restrictions with `python3 -m unittest -v test_parse_duration`.
- [x] 2.2 The formatter owner updates `format_duration.py`, `errors.py` and their docstrings. In `test_format_duration.py`, check exact output, both defaults, all aliases, zero, signs, plural forms, large counts, keyword-only arguments and invalid options. Run `python3 -m unittest -v test_format_duration`.
- [x] 2.3 The integration owner extends `test_integration.py`. Check exact round trips for both styles and all five limits at signed unit boundaries, zero and very large values. Verify default normalization with `python3 -m unittest -v test_integration`.

## 3. Combined verification

- [x] 3.1 The coordinator compares combined behavior with the accepted specification and approved changes. Run `python3 -m unittest -v` with Python 3.12 and record results in this directory.
- [x] 3.2 Obtain a fresh independent review of correctness and maintainability, including tests. The reviewer reads both specifications and edits no files. Record findings in this directory.
- [x] 3.3 Have each owner fix confirmed defects in their files. Repeat the full suite and fresh independent review after fixes. Record results, open questions and remaining work here.

## Workflow follow-up

- Wait for human acceptance before updating the authoritative specification or archiving. At synchronization, update the purpose to include configurable formatting.
