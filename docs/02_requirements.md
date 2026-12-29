# 02 · Acceptance contract

**Local evidence** — The [unit suite](09_testing_strategy.md) exercises M01 under nominal and zero-flow conditions, the local switching rules in M05, and the rejection and reset paths in N03. Model and policy tests run independently of networking (N04). Concurrent serialization, communication outcomes and independent observation remain unverified. All other gates are pending.

IDs are stable. M and N gate the 50-hour milestone. D covers later interoperability and defensive testing. Timing targets are local engineering budgets on an unloaded host, measured by monotonic elapsed time. They carry no industrial timing guarantee. See [test matrix](09_testing_strategy.md).

## Functional requirements

| ID | Behavior | Acceptance evidence |
|---|---|---|
| M01 | Simulate T1, B1, Q1 and F1 | Reset yields open, remote disabled, zero flow and 20 kV. Closed nominal matches [calculation](01_domain_fundamentals.md) within 0.1 A and 0.001 in other engineering units. |
| M02 | Exchange real IEC 104 | One master initiates TCP to one RTU. A reassembled capture shows STARTDT activation and confirmation and at least one ASDU in each direction. |
| M03 | General interrogation (GI) | Within 10 s of request, observe positive confirmation, all six unique monitoring IOAs at CA 1 with station interrogation cause and termination. No command object counted. |
| M04 | Send telemetry | In 10 steady connected seconds receive at least eight periodic updates per analog. Each accepted position change produces spontaneous feedback within 2 s. |
| M05 | Controlled switching | Approved close then open each causes exactly one transition. Record application outcome, actual indication and coherent measurements within 3 s of each request. Disabled, latched, duplicate and invalid cases cause zero additional transitions. |
| M06 | Recover from loss | Mark view stale on known disconnect or when any required analog reaches 5 s without refresh. No queued commands. Within 30 s of restored service, reconnect, complete GI and verify before allowing a new supervised command. |
| M07 | Preserve evidence | One bounded trace, decode notes, process and master JSON Lines logs, run manifest and machine-readable test outcome per acceptance run. Trace notes locate GI, update, command and feedback by stream and frame. |
| M08 | Automate reproduction | A local test harness runs the standard supervised fixture without manual packet interpretation for pass/fail, tears down and returns a failing result for a deliberately incorrect expectation. |

## Non-functional requirements

| ID | Constraint | Pass condition |
|---|---|---|
| N01 | Isolation | Preflight and teardown document zero published ports, external routes or unintended peers. Only [allowed paths](04_network_architecture.md) work. An internal deny fixture records zero deliveries. |
| N02 | Reproducibility | Three fresh runs on one declared host pass with identical normalized process transitions, point values within M01 tolerance and equivalent protocol outcomes. Versions, hashes, seed and clock origin recorded. |
| N03 | Safety | Every rejected operation leaves process state unchanged. A lost response yields unknown result until reconciled. A stop prevents further writes. Reset passes M01 before rearming. |
| N04 | Separation | Pure model and policy tests pass without networking or a protocol library. No model mutation outside the serialized owner. |
| N05 | Resource bounds | Over a 15-minute run the MVP workloads including capture and tests stay under 2 GiB aggregate resident budget excluding OS and desktop analysis. Trace rotation caps at 100 MiB per run. Record peak and drops. |
| N06 | Audit quality | Every attempted command has run, local operation ID, origin, times, decision, reason and outcome or explicit uncertainty. Missing audit sink blocks further commands. No secrets in artifacts. |

## Later gates

| ID | Phase | Acceptance evidence |
|---|---|---|
| D01 | P5 | A second implementation reads all six points and demonstrates a supervised command with feedback, or report partial interop and leave the gate open. |
| D02 | P6 | Distinct control and station segments. Positive and negative conduit checks pass. The passive observer accounts for every reference GI and transition. No path for it to initiate control. |
| D03 | P6 | Central local collection correlates all reference events. Three labeled anomalies alert, three matched clean windows remain quiet. Report latency, loss and false alarms. |
| D04 | P7 | Compare a baseline and one hardened control on identical fixtures, three runs each. Report protection benefit, breakage and visibility loss. |
