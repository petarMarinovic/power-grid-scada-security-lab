# 00 · Scope and milestones

**Current scope** — The [local simulator](../README.md), policy and unit tests form an early portfolio milestone. The following demonstration describes the proposed integrated lab. Its 50-hour engineering budget includes learning and contingency and assumes an offline Linux environment. Phase 0 research is separate. All electrical and network parameters are synthetic.

## A demonstrable minimum

One student should be able to reproduce the following sequence from an offline bundle on a reset host.

1. Establish isolation and capture at the RTU boundary. Start one station in a known open state.
2. Connect one master, interrogate the station and identify each value in the trace. Observe periodic values before any switching.
3. Under a named supervised test, close the simulated breaker once. Show a positive application response, independent indication and load current. Open it again. Show the bus remains live while feeder power falls to zero.
4. Interrupt communication, identify stale data and reconcile by fresh interrogation. Demonstrate that reconnection alone causes no switching.
5. Link a passing test report to the trace, logs, point contract, configuration and environment. Explain one deliberately rejected simulated operation.

The minimum includes two communicating endpoints and one real protocol. The RTU process may host the model and policy in distinct modules. One contained network suffices. Command-line evidence is sufficient. Independent industrial client qualification belongs to P5.

## Scope boundaries

| Area | Later, with justification | Outside this project |
|---|---|---|
| Process | Multiple feeders and stations, load-flow if topology matters, simulated IED or PLC | Real power equipment, relay settings, field switching guidance, validated dynamic protection |
| Operations | Industrial master, single-line HMI, segmented conduits, logs, historian if needed | Production dispatch, public access, control over an enterprise LAN |
| Security | Passive detection, labeled synthetic faults, policy comparison and recovery, optional protected transport | External reconnaissance, exploit development, credential attacks, live industrial targets |
| Infrastructure | Isolated network segments and passive monitoring | Cloud dependencies, tunnels and Kubernetes in the initial deployment |

IEC 61850 studies require a separate scope and safety review.

**Integrated milestone** — All [M and N requirements](02_requirements.md) must pass together. If the timebox expires, withhold the integrated release, retain incomplete evidence locally and request a revised plan. The local simulator has a separate [evidence boundary](adr/0001_local_simulator.md). Publishing any release requires explicit authorization.
