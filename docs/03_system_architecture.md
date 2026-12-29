# 03 · System architecture

**Implemented today** — A single Python caller invokes [ProcessOwner](../src/scada_lab/process/owner.py), which reads the simulator, evaluates the policy and applies permitted changes. Read the [decision record](adr/0001_local_simulator.md) for the failure contract. All network components, session controls and evidence pipelines in the diagrams below are proposed.

**Recommendation C, staged hybrid.** Keep the simulated plant and safety policy stable while replacing the master. An existing IEC 104 implementation would supply both initial endpoints. A headless test master makes the first budget realistic. A separately implemented industrial client will reveal assumptions shared by both endpoints. [Comparison and selection](06_technology_evaluation.md).

## Proposed minimum system, P1–P4

~~~mermaid
flowchart LR
  subgraph CC["Control center process"]
    H["Supervised test / operator"] --> M["Master adapter and point cache"]
  end
  subgraph SS["Station process"]
    R["RTU adapter"] -->|intent| G["Local command policy"]
    G -->|permitted change| P["Serialized process owner"]
    P -->|snapshot and actual changes| R
  end
  M <-->|IEC 104 over TCP| R
  M --> L["Run evidence"]
  P --> L
  R --> L
  V["Passive capture at RTU veth"] --> L
  L --> J["Offline assertions and trace review"]
~~~

The two processes use separate network namespaces in one isolated segment. Boxes indicate logical ownership. Logs leave through bounded local collection, never as a replacement transport. The capture tap observes the link, with no application session. The harness configures the fixture and checks evidence. It cannot alter an assertion by writing into the process during a run.

| Boundary | Contract and failure behavior |
|---|---|
| Model → adapter | Immutable snapshot with tick, source validity, position and five quantities in [defined units](05_protocol_research.md). Only one owner advances time or changes state. |
| Adapter → policy | Typed requested position, station, point, mode, current run authorization and deadline. Check eligibility at commit. A bounded handoff returns a decision. Reject saturation or expired work and invalidate late requests. |
| Policy → process | Serialize trip, operator and tick inputs. Trip takes priority. Emit actual transitions once. Never derive feedback by echoing a request. |
| Master → RTU | One TCP association. Master knows an allowlist of points. It tracks link readiness, GI completeness, indication freshness and outstanding intent separately. Only one operation in flight. |
| Components → evidence | Append run ID, host, component, monotonically increasing local event number, UTC, monotonic offset, point/quality, event class and decision. Pair by connection epoch, CA, IOA, direction and order. A local correlation ID is absent from ordinary 104 traffic. |

Use the library for session management, serialization and acknowledgments. Never block its callback on another network transaction. Confirm callback concurrency, decision deadlines, cancellation and ownership in P2. A timeout after possible commit leaves the outcome uncertain. Reconcile from process evidence and fresh GI.

**Local authority.** Before each operation the supervisor arms the station locally for one expected position, one connection epoch and a short deadline. The process owner consumes that permission once and clears it on denial, loss or expiry. Operator approval occurs before the master sends intent. This out-of-band fixture control is a simplification. It neither changes the IEC payload nor authenticates a wire-level sender. Log the grant separately from protocol events.

## Proposed segmented architecture

~~~mermaid
flowchart TB
  subgraph Target["Synthetic operations"]
    UI["Operator HMI"] --> C["Industrial master and alarm view"]
    C <-->|104| F["Conduit firewall"]
    F <-->|104| R["RTU / gateway per station"]
    R <--> S["Local policy and process / future IEDs"]
  end
  subgraph Blue["Passive observation"]
    T["Passive copy"] --> D["Protocol analysis and IDS"]
    D --> E["Local event collector"]
    E --> W["Defensive evaluation"]
  end
  F -.->|mirror| T
  R -.->|bounded log export| E
  C -.->|bounded log export| E
  W --> Z["Compare observations with process logs"]
~~~

Dotted edges represent one-way copies. The observer has no control path to the master, RTU or firewall. A future HMI would initially show position, quality, timestamps and alarms in read-only mode.

See the [network policy](04_network_architecture.md) and [threat model](07_threat_model.md).
