# 04 · Network architecture

Use dedicated offline Linux. Addresses below are proposals in private IPv4 space. Check local conflicts before assignment. No physical uplink, external DNS, default internet route, NAT, port publication, shared LAN bridge or host networking. Apply equivalent IPv6 restrictions or disable it within the lab. Only necessary local neighbor discovery is implicit. Use static inventory. [Safety preflight](10_lab_safety.md) gates every run.

## P2–P4, one contained link

One internal user-defined bridge, 10.77.0.0/28. Master .2 may initiate TCP to RTU .3 port 2404. Return and spontaneous data use that connection. Reserve .1 for bridge infrastructure, deny endpoint access to host services. No other workload joins during operation. Run the internal deny fixture in a disposable preflight copy and verify identical policy on the operating pair. Separate namespaces and a bridge forwarding policy enforce the pair. This demonstrates a protocol boundary only. It does not demonstrate routed segmentation.

## P6 and later, replace the flat link

~~~mermaid
flowchart LR
  C["CC .10.2"] -->|TCP 2404| F["Firewall .10.1 and .20.1"]
  F --> R["SS1 .20.2"]
  F -.->|mirror| B["Passive sensor"]
  B -.->|future log export| D["Collector .30.2"]
~~~

All suffixes extend 10.77 and each prefix below uses /28. Router addresses require explicit IP allocation distinct from any Docker bridge address. Reserve .14 in each routed subnet for bridge infrastructure if needed. The monitoring segment has no route for initiating control.

| Segment | Initiator → listener | Policy |
|---|---|---|
| 10 control, 20 station | .10.2 → .20.2 TCP 2404 via dedicated firewall | Explicit peer routes through .1 on each side. Allow established return. No other cross-zone initiation. |
| 30 monitoring | Sensor .30.3 → collector .30.2 TCP 6514 reserved for future protected log transport | Only after mutual authentication is qualified. Initially import sealed logs offline. Passive input has no IP. |

Review the flow table and repeat isolation tests before adding a station, HMI or listener.

## Visibility and enforcement

1. Docker bridge switching normally sends learned unicast to the destination port. Merely adding a sniffer container on that subnet misses peer traffic. Capture the host-side RTU veth in both directions with a dedicated bounded collector. Map the current interface to the container identity after recreation. Avoid duplicate counts from capturing every interface. Later mirror one side of the firewall to a receive-only sensor and compare both sides when diagnosing drops.
2. Docker internal networks restrict external connectivity but may still allow host and gateway communication. A published port, second network, embedded DNS path or daemon socket can defeat assumptions. Check actual bindings, routes, resolver behavior and host input/output as well as forwarding. Keep the physical host disconnected.
3. Same-bridge frames may avoid routed firewall hooks. Review nftables bridge-family enforcement separately from routed filtering. Use a dedicated routing namespace or VM for the P6 firewall. Keep Docker-managed chains intact. Verify Engine version, firewall backend, hook priorities and counters after every rebuild. Docker documents an experimental nftables backend. No dependency on that backend is assumed.
4. Captures contain reassembled application meaning only after TCP decoding. Endpoint offload can distort apparent checksum or segmentation. Compare endpoint logs, sequence progress and capture drop counters. TLS would hide ASDUs from passive inspection, increasing reliance on authenticated endpoint logs.
5. On WSL2 or Docker Desktop the bridge may live inside a VM and host integration can add reachability. Native Linux is the reference. Never use an external probe to test containment. Use policy inspection, routed test doubles and an internal denied canary only.

Evidence base [N1–N6 and P4](references.md).
