# Proposal
> **Suspended.** Implementation requires explicit human authorization to resume. See [status.md](status.md).

## Why

Developers currently need Python to call the duration library. A local HTTP service lets them try both operations from a browser or generated client and see how their requests affect performance and resource use.

## What Changes

- Run one stateless duration service, Prometheus and Grafana with Docker Compose.
- Expose parsing and formatting through JSON and publish an interactive OpenAPI contract.
- Bound HTTP inputs while preserving exact arithmetic and all library options.
- Collect request and process metrics through an internal listener. Provision an editable dashboard and persist local data.

## Capabilities

### New Capabilities

- `duration-http` covers conversion requests, errors, limits and discovery.
- `service-observability` covers measurements, scraping and dashboards.
- `local-environment` covers startup, network access and persistence.

### Modified Capabilities

None. The accepted `duration` contract remains unchanged.

## Impact

Add a Python 3.12 service with third-party dependencies isolated from the library, container definitions, monitoring configuration, tests and developer instructions. Reconcile the repository's package restriction for service work before implementation. No production deployment, reverse proxy, health endpoint, SDK distribution or dashboard export automation is included.

## Acceptance

The scenarios in the three proposed specifications are the acceptance criteria. Verify them on the combined stack, including a generated client round trip, rejected oversized requests, live dashboard data and persistence after recreation. Run the full existing suite under Python 3.12.
