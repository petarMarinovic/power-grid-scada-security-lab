# 09 · Test strategy

## Verified local behavior

On 2026-12-29, all 141 cases passed on 64-bit Windows with Python 3.12.10 and pytest 9.2.0. The suite uses deterministic in-memory fixtures and no random inputs. See [setup and test commands](../README.md#setup-and-tests).

| Current evidence | Requirements | Tests |
|---|---|---|
| U1 · balanced load, voltage, zero flow, invalid inputs, deterministic ticks and failed transitions | M01, N04 | [Calculations](../tests/test_electrical_calculations.py), [models](../tests/test_process_models.py), [simulator](../tests/test_simulator.py) |
| U2 · local approvals, rejections, trip latch, failed operations and reset with injected invalid feedback | M05, N03, N04 (local subset) | [Policy](../tests/test_policy.py), [owner](../tests/test_owner.py) |

## Integrated acceptance plan

U2 still needs session, point mapping, quality, concurrency and timeout cases. U3 and all integration and extension suites remain planned. Test the electrical truth, protocol observation and master interpretation independently. Link an approval record to each bounded supervised switching fixture. The harness can automate checks while the supervisor retains authority over each change.

| Suite | Method and oracle | Requirements |
|---|---|---|
| U1 model | Table cases for open, nominal closed, invalid source, latched trip, repeated position and reset. Hand-computed values from the power triangle. Repeat identical tick inputs. | M01, N04 |
| U2 policy | Disabled, expired, wrong point, invalid quality, unknown position, local trip competing with close, duplicate and timeout before/after commit. Assert exact transition count. | M05, N03 |
| U3 adapter safety | With local doubles, simulate a callback exception, invalid response and teardown during handoff. Require explicit failure, no new process transition, retained validation or stopped service, and an audit record. Verify the chosen release's error contract before authorizing writes. | M05, N03, N06 |
| I1 isolation | Inspect inventory, namespaces, listeners, routes, forwarding and counters before startup and after recreation. Confirm permitted session and zero deliveries to a synthetic forbidden listener during a supervised negative fixture. No external traffic. | N01, D02 |
| I2 wire | Capture before connect. Assert transfer start, complete six-object GI for CA 1, correct causes and quality, 10 s of cyclic updates, one indication per accepted change, independent application confirmation. | M02–05 |
| I3 loss | Use harness-managed pause of reports, orderly endpoint stop and one uncertain-result fixture. Measure stale and restore deadlines. Hold present process state when only the link fails. Verify fresh GI, no duplicate transition and no automatic new operation. | M06, N03 |
| I4 evidence | Parse every log entry and compare local events to a separately decoded capture. Force a simulated audit failure in a unit fixture. Deliberately wrong expectation must fail the harness. | M07–08, N06 |
| I5 reproducibility | Three clean runs with fixed seed and hashes. Include a 15-minute resource observation. Normalize clock values, TCP ports, packet grouping and connection-specific counters, preserving ordering constraints. | N02, N05 |
| X1 independent peer | Replace only the client with qualified OpenMUC or reviewed equivalent. Repeat I2–I3 and compare semantics, value scaling, feedback and rejected operation. | D01 |
| B1 defensive | Three labeled windows for unexpected intent in recorded audit data, stale view and inconsistent current. Pair each with a healthy lookalike. Score alerts, delay, missing copies and benign false alarms. Repeat before/after a control change. | D02–04 |

## Reproduction packet

Assign run and scenario IDs. Store approved scope, artifact and configuration digests, OS and CPU description, endpoint versions, point list revision, seed, start and stop times, clock reference, resource peaks, loss counters, bounded PCAP, decoded worksheet, logs, test result and reset outcome. Preserve failure artifacts locally under the same retention policy. Record any time uncertainty across hosts. A trace alone cannot substantiate the simulated physical result.

Use bounded event waits and an independent clock. A callback return can precede physical feedback. An early indication can precede the master's confirmation callback. Require both outcomes for success without imposing an unverified order. Check GI objects by cause and address, tolerating split ASDUs and periodic interleaving. Inspect S and TESTFR when present. Do not force them to appear in busy traffic.

**Release rule.** Report passed, failed, blocked and skipped separately. Fail closed on isolation or authority uncertainty. A dropped capture invalidates coverage claims. A shared-stack round trip demonstrates integration. Independent interoperability waits for X1.
