# ADR-0001 · Single-threaded simulator and local control

Accepted for the local simulation on 2026-12-29. Covers [M01, M05, N03 and N04](../02_requirements.md).

## Context and decision

The first milestone needs repeatable electrical measurements and control decisions before introducing a protocol stack. Keep the simulator independent of the policy. One sequential caller uses the process owner to coordinate both. A callback queue would introduce scheduling and shutdown behavior that this in-memory fixture does not need.

## Consequences

- Approval binds one target. A request consumes it before reading state, even on failure. An invalid attempt to grant approval leaves an existing grant intact.
- A trip revokes approval and latches the close inhibit before attempting to open. An exception can leave the breaker closed. Propagate the failure and inspect a fresh snapshot before recovery. Never infer opening from the latch.
- Reset requires a valid source and an open breaker. It returns the validated process snapshot, clears approval and disables remote control. Reset changes no electrical quantities.

The [owner tests](../../tests/test_owner.py) verify these rules with synthetic failures. The local suite supplies no evidence of operator authentication, deadlines or safe concurrent execution.

## Review trigger

Before any network control, revisit owner serialization, trip priority, expiring session-bound approval and audit failure handling. Keep the [integrated milestone](../00_project_scope.md) and its original time budget separate from this local demonstration.
