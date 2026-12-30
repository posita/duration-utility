## Purpose

Run and inspect the complete duration service locally with Docker Compose.

## ADDED Requirements

### Requirement: Local access
Docker Compose SHALL run three containers with loopback ports 8000 for one stateless duration API process, 9090 for Prometheus and 3000 for Grafana. Only the container network SHALL expose api:8001/metrics. The API SHALL work independently of both monitoring tools.

#### Scenario: Start the environment
- **WHEN** a developer runs docker compose up --build from a clean checkout
- **THEN** all three sites become accessible locally without host Python packages
- **AND** the API port serves neither /metrics nor /health and Compose publishes no metrics port

#### Scenario: Stop monitoring
- **WHEN** the developer stops Prometheus and Grafana
- **THEN** both conversion operations still succeed

### Requirement: Local persistence
Separate named volumes SHALL persist Prometheus history and Grafana state. Prometheus SHALL apply seven-day and 512 MB retention thresholds, expiring old blocks when either threshold is reached. Grafana SHALL allow dashboard edits without modifying repository files.

#### Scenario: Recreate containers
- **WHEN** a developer saves a dashboard edit, records metrics and runs docker compose down followed by docker compose up with unchanged provisioning files
- **THEN** the edit and retained history remain available and dashboard files remain unchanged

#### Scenario: Reset local data
- **WHEN** the developer removes the volumes with docker compose down --volumes and starts the stack again
- **THEN** the provisioned dashboard returns to its repository version and prior metrics history is absent
