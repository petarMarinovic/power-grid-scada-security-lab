# Power Grid SCADA Security Lab

A deterministic Python model of a distribution feeder for studying supervisory control and data acquisition (SCADA).

**Status** — The in-memory simulator, local control policy and unit tests are implemented. IEC 60870-5-104 communication and network observation are planned.

## Electrical model

```mermaid
flowchart LR
    S["110 kV source"] --> T["Transformer T1"]
    T --> B["20 kV bus B1"] --> Q["Breaker Q1"]
    Q --> F["Feeder F1"] --> L["Load 2 MW + 0.6 MVAr"]
```

At nominal load, opening Q1 drops feeder current from 60.28 A to zero. The bus stays at 20 kV because it sits upstream of the breaker. A protective trip also blocks reclosing until reset.

## Software architecture

```mermaid
flowchart LR
    C[Caller] -->|request or trip| O[ProcessOwner]
    O -->|evaluate request| P[LocalControlPolicy]
    P -->|decision| O
    O -->|apply transition| S[ProcessSimulator]
    S -->|snapshot| O
```

The [owner](src/scada_lab/process/owner.py) starts with remote control disabled. Each position request consumes any pending approval. The [policy](src/scada_lab/control/policy.py) evaluates the request against the current state. A trip opens the breaker independently. The [simulator](src/scada_lab/process/simulator.py) validates changes and returns immutable snapshots.

## Setup and tests

Use Python 3.12 from the repository root. The simulator uses only the standard library at runtime.

```sh
python -m venv .venv
```

Activate it with `.\.venv\Scripts\Activate.ps1` in PowerShell or `source .venv/bin/activate` in Bash. Install the project and pytest, then run the suite.

```sh
python -m pip install . -r requirements-dev.txt
python -m pytest -q
```

Reinstall after source changes. [GitHub Actions](.github/workflows/ci.yml) runs both commands on pushes to `main` and pull requests.

For offline installation, supply the build and test dependencies in `wheelhouse/` and add `--no-index --find-links=wheelhouse`. The [tests](docs/09_testing_strategy.md) require no services.

## Try a simulated trip

With the environment active, run `python` from the repository root and paste this example.

```python
from scada_lab.process.models import BreakerPosition
from scada_lab.process.owner import ProcessOwner

station = ProcessOwner()
station.set_remote_enabled(True)
station.approve_operation(BreakerPosition.CLOSED)
decision = station.request_position(BreakerPosition.CLOSED)
closed = station.get_snapshot()
print(decision.reason.value, round(closed.feeder_current_a, 2))  # allowed 60.28

after_trip = station.trip()
print(after_trip.bus_voltage_kv, after_trip.feeder_current_a)  # 20.0 0.0
station.approve_operation(BreakerPosition.CLOSED)
decision = station.request_position(BreakerPosition.CLOSED)
print(decision.reason.value)  # trip_latched
```

## Limits and roadmap

The [electrical model](docs/01_domain_fundamentals.md) assumes a balanced steady state, an ideal transformer and a healthy source. Ticks advance manually. Calls must be sequential. Approvals model local consent without authentication or expiry. Use synthetic equipment only. See the [safety contract](docs/10_lab_safety.md).

The [roadmap](docs/08_development_roadmap.md) starts network integration with an isolated IEC 104 master and remote terminal unit. Later tests will compare process snapshots, [protocol messages](docs/05_protocol_research.md) and the operator's view during switching and recovery.

[MIT license](LICENSE)
