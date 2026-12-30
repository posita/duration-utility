## Purpose

Let developers inspect traffic, performance and process resource use during local development.

## ADDED Requirements

### Requirement: Measure conversion requests
The internal /metrics endpoint SHALL expose http_requests_total by endpoint and status, a histogram http_request_duration_seconds and a gauge http_requests_in_progress by endpoint. Endpoint labels SHALL use only /parse and /format. Labels SHALL exclude submitted values.

#### Scenario: Count failures and successes
- **WHEN** a developer submits one successful parse, one invalid parse and one oversized format request
- **THEN** the corresponding counters increase by one for parse 200, parse 422 and format 413
- **AND** histogram counts increase by two and one respectively and both gauges return to zero after requests finish

### Requirement: Collect process measurements
Prometheus SHALL scrape the API's internal listener for application metrics and process CPU time, resident memory, open file descriptors and start time.

#### Scenario: Inspect the target
- **WHEN** the first successful scrape completes
- **THEN** Prometheus reports the target up and returns all four process measurements

### Requirement: Provision a dashboard
Grafana SHALL start with a Prometheus data source and a dashboard showing throughput, 4xx and 5xx rates, median, p95 and p99 latency and in-flight requests per endpoint. It SHALL also show process CPU use, resident memory, open file descriptors, uptime and scrape availability.

#### Scenario: Observe traffic
- **WHEN** both operations receive repeated valid and invalid requests across several scrapes
- **THEN** the dashboard shows traffic, client errors and latency for each operation without manual setup

#### Scenario: Lose the scrape target
- **WHEN** the developer stops the API and the next scrape fails
- **THEN** the dashboard shows the target down after refresh
