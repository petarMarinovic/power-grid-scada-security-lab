# 10 · Safety contract

Applies to all phases. The project is for synthetic equipment only. Phase 0 permits documentation and public research only. No deployment, dependency installation, control or test execution is authorized by this document.

## Before any future run

1. Obtain scope for the phase and a run manifest naming owner, permitted component identities, image hashes, topology, test IDs, run duration, expected changes, stop authority and verified reset baseline.
2. Use an offline dedicated host or equivalently reviewed isolated environment. Disconnect physical and wireless uplinks. No VPN, public tunnels, host networking, port publication, shared corporate or home LAN, cloud service, external resolver, public SCADA demo, real device, external scan or remote service. Keep staging of reviewed software separate from runtime.
3. Inspect local interfaces, network policy including IPv6, routes, listeners, expected peers, static service configuration, mounts and credentials. Confirm no vendor example, telemetry service or automatic update can reach out. No privileged containers, shared runtime sockets or host directories exposed to untrusted workloads. Restrict capture privileges to a trusted collector.
4. Verify capacity, local clock, bounded storage, audit health, stop mechanism and a tested disposable reset. Verify deny behavior with synthetic fixtures only. Unknown state means no start.

## Invariants for simulated control

- Start Q1 open, remote disabled, no pending request, latch clear only on verified reset. Never model a trip as permission to reclose. Local protection has priority and can force open independently.
- Accept one explicit target position at a time, only for the mapped command, supervised scope, current session, fresh valid state and healthy audit. Check again at commit. A duplicate causes no transition. A latched trip inhibits closing.
- Require explicit operator consent for each supervised change. A fixed automated test may pause at the consent boundary. All active assessments, including read-only active tests, need separate single-use approval.
- Never infer success from a network acknowledgment. Loss of view inhibits new remote writes and does not change simulated position. No delayed replay. Reconcile from a fresh snapshot and independent process evidence.
- Keep topology, safety policy, point ownership, approvals, audit, clocks and reset authority independent of the test fixture.

## Stop, recover and document

Stop on unexpected connectivity, unauthorized request reaching execution, missing audit, unresolved process mismatch, resource breach or inability to enforce a limit. The human supervisor has independent local stop authority.

1. Revoke permissions and pending jobs, isolate the fixture and stop runners and control adapters. If enforcement is uncertain, disconnect the entire lab and stop workloads from the trusted console.
2. Record the last confirmed state and any uncertain action. Preserve local evidence and hashes before discarding writable state when safe. Never send a compensating live command.
3. Recreate disposable state from reviewed digests. Remove queued intent and cached approvals. Restore the initial open fixture with remote disabled. Start a new run identity.
4. Recheck containment, logs, zero feeder flow, live bus and fresh GI. Review the cause and document corrective action. Resume only after new approval. Treat an unverified base image or host as grounds to suspend testing.

These are controls for software experiments. They supply no operating procedure for real electrical installations.
