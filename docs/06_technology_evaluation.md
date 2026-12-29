# 06 · Technology and industrial platform review

Reviewed 2026-12-17. This is documentary evidence. No installation, trial or interoperability test was performed. **Documented** means the supplier describes a role. **Unknown** means insufficient evidence in the cited material, including for possible add-ons. Memory bands below are planning allocations for small configurations, never measured minima.

## Architecture choice

| Option | Realism and research value | Risk within 50 hours | Verdict |
|---|---|---|---|
| A · custom applications on an existing protocol stack | Strong observability, deterministic fixtures. Weak evidence about real operator software. | Modest for headless endpoints, high for an HMI, historian or protocol implementation. | Keep the small reference harness. Avoid a bespoke SCADA suite. |
| B · existing platform plus process | Real configuration, alarms and driver constraints early. | Driver discovery, licensing, UI, database and reset automation can consume the budget. | Evaluate once the RTU has a known-good reference trace. |
| C · hybrid | Reusable synthetic station and independent security tooling. Replace the reference master with industrial software for comparative trials. | Fits by separating the initial protocol proof from industrial qualification. | **Recommend C.** The 50-hour deliverable is the headless reference stage. |

## Industrial candidates

Client means controlling 104 master, server means controlled endpoint. Native denotes a documented platform driver, distinguished from an underlying library or third-party bridge. Traffic visibility assumes the driver runs across a captured link. No product claim covers the proposed point list end to end.

| Product and evidence | 104 client / server | 61850 | License, Linux and containers | Budget and research fit |
|---|---|---|---|---|
| [OpenMUC](references.md#industrial-platforms) · Java/OSGi energy framework, j60870 driver | Client documented with GI and command writing. Framework server unknown. Separate j60870 library supports both. | Client driver and server mapping documented. GOOSE unknown. | GPL framework, j60870 GPLv3 or commercial. Linux script. Own pinned image likely needed, official image unverified. | 0.5–1.5 GiB. Moderate XML/channel setup, direct RTU mapping, visible wire, repeatable configuration. Best independent client trial. Limited operator experience compared with a full suite. |
| JSON-SCADA · utility platform centered on MongoDB | Both drivers listed by project | MMS client/server listed. GOOSE appears on roadmap. | GPLv3, commercial options. Linux and Docker documented. | 2–5 GiB. Better full operator context, direct RTU path. More services, database state and fixture cleanup. Second candidate for HMI. Installation material describes an online demo peer. Exclude all example connections and start from verified empty offline configuration. |
| FUXA · browser-based HMI | Unknown / unknown in reviewed device material | Unknown | MIT repository, Linux/Docker, check optional features separately. | 0.5–1.5 GiB. Quick visual configuration, require export/import test. A bridge could show tags but would mask 104 semantics at the HMI. Defer. |
| Rapid SCADA · modular acquisition, server and web applications | Unknown / unknown in official catalog reviewed | Unknown | Apache-2.0 core repository, paid modules exist. Linux package listed. Docker path unverified. | 1–3 GiB. Moderate configuration and database reset cost. Qualify an exact driver before mapping simulator channels or claiming visible 104 traffic. |
| Ignition 8.3 · commercial gateway and operator platform | Unknown / unknown in first-party driver list | Documented MMS client on x64 Linux, explicitly excludes GOOSE and SV for that driver. | Proprietary licensing and trial constraints. Official Docker documentation. | 2–5 GiB. Valuable industrial workflows. Project backup, modules, license continuity and possible gateway dependency complicate unattended repeats. Defer. |
| OpenPLC · IEC 61131-3 field runtime | Unknown / unknown for selected runtime | Unknown | GPLv3 runtime and commercial edition. Linux and Docker listed. | 0.25–1 GiB. Real local scan logic, additional I/O mapping and timing tests. Observe 104 at the RTU. Adds no verified master. |

Sources [I1–I6](references.md#industrial-platforms). Verify each exact release, container redistribution rights, offline activation, cold start, memory peak and reset behavior before adoption. No assumption that OPC UA support implies 104 interoperability.

**P5 bake-off.** Start with OpenMUC 0.20.1 as a review candidate (download list dated November 2024). The guide mentions both Java 11+ and older Java 8 material. Verify package-specific JVM, dependencies and maintenance before freezing. Require direct CA/type/IOA mapping, quality visibility, GI, periodic and spontaneous reception, double command and independent feedback. Replay the same supervised fixture on fresh state three times. If unsupported, document the failing feature. Consider j60870 for independent protocol tests or JSON-SCADA for a full platform trial. Neither an unverified bridge nor a screenshot closes D01.

## IEC implementation decision

[Fraunhofer repository, PyPI, releases and API](references.md#iec-implementation) describe c104, a Python extension using lib60870-C and pybind11. The review identified GPLv3 for c104 and its underlying stack. Upstream lists mbedTLS under Apache-2.0 and pybind11 under BSD. Review distribution and source obligations before licensing or sharing combined work. The current simulator uses the [MIT license](../LICENSE) and includes no protocol stack.

- **Candidate artifact** — PyPI shows 2.2.1 released 2025-04-11, including a CPython 3.12 x86-64 manylinux wheel tagged for glibc 2.27/2.28. Prefer a verified hash and matching glibc-based 64-bit Linux. Confirm host architecture and Python ABI. PyPI metadata says ≥3.7, description says ≥3.7 and <3.13, classifiers include 3.13, and the development README advertises 3.9 through 3.15 for source builds. These describe different artifacts. Choose ordinary CPython 3.12, still in security maintenance per [T1](references.md).
- **Maintenance risk** — 2.2.1 is the newest published release observed. It fixed GI response behavior and command timing issues. The [rolling v2.3.0 changelog](https://iec104-python.readthedocs.io/latest/changelog.html) describes later changes to callback failures, rollback of rejected values, memory handling and disconnects. A matching 2.3.0 release artifact could not be verified. Review advisories, embedded dependency versions and release delta before any install. Maintenance continuity is uncertain.
- **Control implication** — earlier callback errors could leave application validation inactive or produce a misleading confirmation. Treat the observed 2.2.1 wheel as a candidate for a read-only compatibility trial. Keep all simulated state in an independent fail-closed process owner. Qualify error handling using local test doubles before enabling writes. If the chosen build cannot reliably reject errors and retain validation, stop at P2 and reselect the build or stack.
- **Installation plan** — later use a project-local isolated environment or pinned image with offline wheels. Native source builds need the matching tag and submodules, C/C++ toolchain, build tooling including CMake and Python headers. Windows source instructions call for VS 2022 build tools. Avoid a source build in the first timebox. Resolve the exact build manifest separately if needed.
- **Documented surface** — Client, Connection, Server, Station and Point abstractions, connection interrogation, interval reporting, spontaneous transmit, receive callbacks, command modes, type and cause enums and TransportSecurity. The rolling API provides evidence of intended features. Confirm pinned behavior by trace. Never equate a TLS option with IEC 62351 conformance.
- **Blocking proof** — verify import, lifecycle, clean disconnect, client initialization without unsolicited clock writes, timer behavior, requested COT, CA filtering, rejection propagation and delayed feedback. Treat a reproducible native crash, unacceptable dependency risk or missing required feature as a blocker. Consider separately qualified j60870, with Java build overhead, before changing scope.

## Supporting stack

| Candidate | Decision and reason |
|---|---|
| Linux, Docker Engine and Compose | Prefer minimal native Linux and two pinned images for reproducibility. Compose needs host policy and capture setup. Separate Linux namespaces are a fallback if Compose complicates visibility. WSL2 for offline development only until host integration is tested. |
| tcpdump, Wireshark and TShark | Bounded headless capture, graphical study on an offline workstation and repeatable field extraction. Verify decoder versions and privileges. |
| pytest and GitHub Actions | [CI](../.github/workflows/ci.yml) installs the project on a GitHub-hosted runner and runs the synthetic Python suite. Keep lab networks, devices and credentials isolated from CI. |
| pandapower | Later balanced load-flow comparison if voltage drop, losses or topology become research variables. Additional scientific dependencies and convergence cases. Pin NumPy and solver compatibility separately. |
| nftables and Suricata | Enforce policy at the correct Linux hooks. Use Suricata for flows and network metadata in P6. Its reviewed 8.0.4 rule list supplies no evidence for native 104 fields. Use verified decoded events and process checks for semantic detection. |
| FastAPI, React with TypeScript | Optional local research APIs and review UI only after a stable workflow justifies extra services, build chains and authentication. No SCADA core role. |
| Grafana and storage | Start with JSON Lines. Consider Grafana when retention and comparison warrant a supported data source. SQLite for later experiment metadata, separate from target. |
| libiec61850 | GPLv3 C library listing MMS, GOOSE and SV. Later separate adapter, license review, Ethernet privileges and timing study. No dependency in the MVP. |

See [network and tooling evidence](references.md#networks-and-tools).
