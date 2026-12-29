# 08 · Engineering roadmap

**P1 in progress.** The deterministic model, local control policy and [unit tests](09_testing_strategy.md) are implemented. The station profile remains a proposal. P2 and later work requires separate approval.

The first integrated milestone has a 50-hour budget, including four hours of contingency. These are estimates. The [requirements](02_requirements.md) and [test strategy](09_testing_strategy.md) define acceptance.

| Phase | Goal | Evidence |
|---|---|---|
| P0 · Design | Define the synthetic station, safety boundaries and protocol profile. | Reviewed scope and architecture |
| P1 · 8 h | Model the feeder and local command policy. | Unit tests for 60.28 A at nominal load, zero flow when open, and rejected commands |
| P2 · 12 h | Connect an isolated IEC 104 master and RTU. | Verified isolation and a trace of all six monitoring points during general interrogation |
| P3 · 12 h | Add telemetry and supervised switching. | Compare decisions, application responses and actual position feedback |
| P4 · 14 h | Test recovery and reproducibility. | M01–08 and N01–06 across three clean runs |

Before enabling simulated network commands, verify isolation, interrogation, callback failure handling and clean shutdown. Stop at the budget limit and document any unmet requirements.

## Later milestones

- **P5** — Evaluate an independent industrial client against the same RTU.
- **P6–P7** — Separate network zones, validate passive monitoring and measure the effects of individual security controls.
- **P8** — Consider additional stations, an HMI, power-flow analysis or IEC 61850 under separate review.
