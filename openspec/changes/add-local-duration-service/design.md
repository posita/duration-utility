# Design

## Context

The Python 3.12 library computes exact totals and supports integers beyond common JSON client precision. Keep its public interface, dependency footprint and tests intact. See proposal.md for the milestone scope.

## Goals / Non-Goals

Keep each conversion independent. Keep the service usable during monitoring outages. Support local inspection without requiring a host Python environment. This design does not address public network exposure or sustained overload.

## Decisions

### HTTP contract

Use FastAPI and one Uvicorn worker. Generate OpenAPI from strict request and response models so documentation and SDKs share the same schemas. Serve documentation assets locally. Use POST JSON to avoid query encoding problems with signs and whitespace. Decimal strings preserve integers across clients. Canonical output omits plus signs and leading zeros and spells zero as "0".

Check Content-Length when present and count actual bytes while reading, stopping at the first excess byte. Accept uncompressed JSON only. Bound buffering before decoding. Validate field lengths before conversion and check the magnitude after exact rounding. Map validation errors to short JSON messages without echoing input. Catch invalid JSON nesting as a client error. Leave duration syntax and formatting to the library.

### Metrics collection

Use the official Prometheus Python client in the API process with a separate internal listener. A single registry avoids cross-process aggregation. Instrument both conversion paths around the body limit and validation checks. Decrement the in-flight gauge even on failure. Use fixed route names and status codes to bound label cardinality. Choose histogram buckets that distinguish submillisecond requests.

Prometheus scrapes api:8001/metrics every five seconds. Grafana queries http://prometheus:9090 over the Compose network. Use counter rates, histogram quantiles, process gauges and the target's up series. Scrape availability only measures the metrics listener.

### Storage and configuration

Use pinned Linux images and pinned service dependencies. Mount provisioning files read-only. Assign stable dashboard and data source UIDs, enable allowUiUpdates and persist the Grafana database. Preserve the provisioning file version across restarts with unchanged files. Export JSON manually before changing the provisioning source.

## Risks / Trade-offs

- Provisioning changes can overwrite UI edits. Document manual export and verify persistence after recreation.
- Prometheus deletes whole blocks asynchronously. Its write-ahead log and compaction can use additional space. The size threshold is not a disk quota.
- Per-request limits leave concurrency and slow clients unbounded by those limits. Publish only on loopback and defer production protections.

## Migration Plan

No library migration is needed. Start with docker compose up --build. Verify the proposed scenarios on a Docker host. Use docker compose down to stop while retaining data. Reserve docker compose down --volumes for an intentional reset.
