# 07 · Threat model and defensive objectives

**System under study.** Synthetic station, supervisory endpoints, capture and logging, and a future industrial client. The isolated host, offline supervisor, approved base images and reset authority are trusted for the experiment. A compromised host invalidates results. Both endpoints sharing a library can share defects. The simulation makes no physical safety claim.

## What matters

IT and OT both need availability, integrity and confidentiality. OT adds a direct link between information and physical consequences. A missed alarm or stale position can make a technically available console unsafe to use. For this fixture prioritize containment, safe control, integrity and freshness, then continuity of view and confidentiality of logs and configuration. Never disable a local protective action to keep a remote console available.

The Purdue hierarchy is a useful teaching map. Level 0 is the process, 1 sensing and local control, 2 supervision, 3 site operations and 4 enterprise. An intermediate DMZ can broker exchanges. Distributed utilities, remote sites, virtualized hosts and engineering access do not fit neatly into one stack. Our master and RTU represent functions across sites. The initial link is flat. Use risk-based zones for assets with common needs and explicit conduits for each permitted crossing. See [S2–S5](references.md).

## Risk register

Priorities are qualitative for this design. Critical risks stop an experiment. High risks block acceptance of affected claims.

| Asset and crossing | Failure or threat | Priority | Prevention, detection and safe evaluation |
|---|---|---|---|
| Host ↔ lab | Published endpoint, unintended resolver or demo connection | Critical | Offline host, static inventory, fail preflight on extra interfaces or destinations. Internal denied fixture only. |
| Master ↔ RTU | Unapproved operation or misbound point | Critical | One approved peer, exact map, local gate, audit decision and compare intent to indication. Use policy fixtures. Plain TCP supplies no operator identity. |
| Sensor → cache | Stale, substituted, incorrect units or inconsistent readings | High | Validate quality and age. Compare settled electrical invariants against independent logs. Use labeled synthetic traces. |
| Session → control | Loss of view, ambiguous commit, repeated action | High | Single outstanding operation, no replay, fresh GI and operator reconciliation. Simulate link loss by fixture lifecycle. |
| RTU → process | Concurrent callbacks or stale permissions override trip | Critical | Single writer, priority trip, expiring authorization and local latch. Test event ordering without a network. |
| Tap → collector | Missing evidence, clock drift or capture loss | High | Count expected events, compare UTC and monotonic timelines, alert on gaps and invalidate incomplete evidence. |
| Distribution → runtime | Unsafe dependency, startup example or hidden external service | Critical | Pin and review provenance and licenses, empty initial configuration, no remote code or dynamic downloads. |
| Shared resources → station | CPU or memory pressure delays telemetry | High | Monitor resource use and deadlines. Repeat affected tests on a reset fixture. |

## Detection hypotheses, P6

- Correlate a new supervised command event with the allowed maintenance window and independent approval ledger. Unexpected intent warrants review even if the RTU rejected it.
- Track session state and GI completeness. After a declared healthy period, flag missing analog refresh at five seconds. Distinguish an observed disconnect from collector failure.
- After transition allowance, flag valid open position with absolute current above 0.1 A in two consecutive nominal fixture samples. Mask during initial GI, flagged quality or lost observation. Report those as separate data-quality conditions.

These rules use decoded events and process context. A port-based rule alone cannot distinguish them. Compare clean and labeled records before tuning. Stateful detection research [R1](references.md) motivates this design. No performance is inferred from that paper.

## Standards and jurisdiction

| Source type | Practical use and limit |
|---|---|
| NIST SP 800-82 Rev. 3, government guidance | Inventory assets, document flows, isolate, observe passively and rehearse recovery. Treat diagrams as examples. |
| MITRE ATT&CK for ICS, knowledge base | Organize outcomes such as Loss of View (T0829), loss of control and manipulation of view. A category supplies vocabulary, not likelihood or evidence of hostile intent. |
| IEC 62443-3-2, normative standard | Identify system under consideration, zones, conduits and risks. No security-level assignment based on a network drawing. |
| IEC 62351-3 and -5, normative standards | Study TCP/IP transport protection separately from security mechanisms for 60870-derived applications. Assess identity, key lifecycle and loss of visibility. No conformance inferred from TLS. |
| EU and Croatian legislation | NIS2 Annex I includes electricity activities. Study in-scope risk management and incident reporting (Articles 21 and 23). Regulation 2024/1366 addresses cybersecurity of cross-border electricity flows, including planning, monitoring and crisis handling. Croatia's Cybersecurity Act transposes NIS2. Use an evidence timeline and recovery record as learning exercises. |

Consult [standards and legal sources](references.md#standards-guidance-and-law) for access limits. Entity classification, current amendments, national implementing measures and actual obligations require separate legal analysis. No claim that this student simulator is a regulated operator.
