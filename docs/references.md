# Evidence index

**Review date for all entries — 2026-12-17.** Public web research using project documentation, accessible text, publisher metadata and indexed excerpts. Links identify the source reviewed, not a dependency lock. Rolling pages and repository branches can change. Replace them with immutable release references when selecting artifacts. No software was installed or online demonstration contacted during the review.

IEC catalog abstracts describe normative publications. Full IEC texts were paywalled or otherwise unavailable for this review. No clause-level assertion or certification follows. The protocol profile uses technical literature and implementations for detail. Product claims have not been independently tested. Platform comparisons, safety limits, resource budgets and estimates are design judgments.

## Electrical foundations

- **E1 · Government education** — [US EIA, delivery to consumers](https://www.eia.gov/energyexplained/electricity/delivery-to-consumers.php). Generation, high-voltage transport, transformation and local delivery. US examples do not set Croatian voltage levels.
- **E2 · Government technical report** — [US DOE, Electricity Distribution System Baseline Report](https://www.energy.gov/sites/prod/files/2017/01/f34/Electricity%20Distribution%20System%20Baseline%20Report.pdf). Distribution infrastructure, substations and feeder context.
- **E3 · Secondary engineering explanation** — [Electrical Installation Guide, reactive power](https://www.electrical-installation.org/enwiki/Definition_of_reactive_power) and [apparent power](https://www.electrical-installation.org/enwiki/Installed_apparent_power_%28kVA%29). Power triangle and balanced load calculations.
- **E4 · Government guidance** — [DOE, Monitoring and Control Technologies](https://www.energy.gov/sites/default/files/2024-11/111524_Monitoring_and_Control_Technologies.pdf). Grid monitoring, protection and control equipment. The idealized single feeder is a lab assumption.

## Protocol interpretation

- **P1 · Normative IEC publications, catalog only** — [IEC 60870-5-104 consolidated edition](https://webstore.iec.ch/en/publication/25035) and [IEC 60870-5-101 consolidated edition](https://webstore.iec.ch/en/publication/23822). Network access and companion application context.
- **P2 · University technical report, secondary interpretation** — [Petr Matoušek, Description and analysis of IEC 104 Protocol, FIT-TR-2017-12](https://www.fit.vut.cz/research/publication-file/11570/TR-IEC104v2.pdf), updated February 2024. Frame diagrams, field layouts and exchanges. Useful alongside an actual trace.
- **P3 · Registry and vendor reference** — [IANA service registration](https://www.iana.org/assignments/service-names-port-numbers?search=2404) and [Beckhoff protocol parameters](https://infosys.beckhoff.com/content/1033/tf6500_tc3_iec60870_5_10x/983963275.html). Port and supervision vocabulary. Product defaults can differ.
- **P4 · Official decoder documentation** — [Wireshark 104 APCI](https://www.wireshark.org/docs/dfref/i/iec60870_104.html) and [101/104 ASDU](https://www.wireshark.org/docs/dfref/i/iec60870_asdu.html). Field and version checks for capture assertions.
- **P5 · Implementation documentation** — [MZ Automation lib60870 user guide](https://github.com/mz-automation/lib60870/blob/master/user_guide.adoc). Core stack behavior and interrogation examples. Distinguish library examples from binding guarantees.

## IEC implementation

- **L1 · Upstream project** — [Fraunhofer-FIT-DIEN/iec104-python](https://github.com/Fraunhofer-FIT-DIEN/iec104-python). Architecture, dependencies, source build range and GPL notice.
- **L2 · Distribution records** — [PyPI c104 and wheel files](https://pypi.org/project/c104/#files) and [upstream releases](https://github.com/Fraunhofer-FIT-DIEN/iec104-python/releases). Version, dates, wheel tags and hotfix scope. PyPI requirements, classifiers and repository range disagree.
- **L3 · Official rolling API** — [module index](https://iec104-python.readthedocs.io/latest/python/index.html), [Connection](https://iec104-python.readthedocs.io/latest/python/connection.html), [initialization](https://iec104-python.readthedocs.io/latest/python/enum/init.html), [Point](https://iec104-python.readthedocs.io/latest/python/point.html), [Type](https://iec104-python.readthedocs.io/latest/python/enum/type.html) and [Cot](https://iec104-python.readthedocs.io/latest/python/enum/cot.html). Roles, GI, callbacks, reporting and mapping identifiers.
- **L4 · Official rolling release notes** — [changelog](https://iec104-python.readthedocs.io/latest/changelog.html) and [TransportSecurity](https://iec104-python.readthedocs.io/latest/python/transportsecurity.html). Separate shipped behavior from later fixes and transport options. Recheck the exact selected tag.

## Industrial platforms

- **I1 · OpenMUC official** — [framework guide](https://www.openmuc.org/openmuc/user-guide/), [downloads](https://www.openmuc.org/openmuc/download/), [j60870](https://www.openmuc.org/iec-60870-5-104/) and [library guide](https://www.openmuc.org/j60870/user-guide/). Driver addressing, GI, writes, Java environment and distinction between framework and library roles.
- **I2 · JSON-SCADA upstream** — [driver table and license](https://github.com/riclolsen/json-scada) and [installation notes](https://github.com/riclolsen/json-scada/blob/master/docs/install.md). Both 104 and MMS roles, MongoDB, Docker and warning about preconfigured external demo traffic. Do not follow demo instructions.
- **I3 · FUXA upstream** — [repository](https://github.com/frangoteam/FUXA) and [devices and tags](https://frangoteam.github.io/FUXA/HowTo-Devices-and-Tags/). HMI scope, advertised protocols, Linux and Docker.
- **I4 · Rapid SCADA official** — [core repository](https://github.com/RapidScada/scada), [driver and module catalog](https://rapidscada.org/download-all-files/), [Linux packages](https://rapidscada.org/download-all-files/download-rapid-scada/) and [module licensing](https://rapidscada.org/download-all-files/purchase-module/). Core versus optional modules.
- **I5 · Inductive Automation manuals** — [8.3 drivers](https://www.docs.inductiveautomation.com/docs/8.3/getting-started/modules-overview/core-modules/opc-ua-module/driver-modules), [61850 driver](https://docs.inductiveautomation.com/docs/8.3/ignition-modules/opc-ua/opc-ua-drivers/iec-61850-driver), [Docker](https://docs.inductiveautomation.com/docs/8.3/platform/advanced-deployments/docker-image) and [licensing](https://docs.inductiveautomation.com/docs/8.3/platform/licensing-and-activation). MMS client scope, platform restrictions and deployment considerations.
- **I6 · OpenPLC publisher** — [Autonomy runtime](https://autonomylogic.com/products/runtime). Field-controller purpose, platforms, plugin support and licensing. A plugin interface alone establishes no particular IEC driver.

## Standards, guidance and law

- **S1 · Normative IEC publications, catalog only** — [IEC 61850-7-4](https://webstore.iec.ch/en/publication/6017) and [IEC 61850-8-1](https://webstore.iec.ch/en/publication/6021). Logical nodes and communication mappings. Check applicable amendments before any implementation.
- **S2 · Government guidance** — [NIST SP 800-82 Rev. 3, Guide to Operational Technology Security](https://csrc.nist.gov/pubs/sp/800/82/r3/final). OT architectures, safety, availability, segmentation and monitoring. Use this identified final revision as a teaching baseline.
- **S3 · Normative IEC publications, catalog only** — [IEC 62443-3-2:2020](https://webstore.iec.ch/en/publication/30727). System security risk assessment, zones and conduits.
- **S4 · Normative IEC publications, catalog only** — [IEC 62351-3:2023](https://webstore.iec.ch/en/publication/68410) and [IEC 62351-5:2023](https://webstore.iec.ch/en/publication/65511). TCP/IP security profiles and application security for 60870-derived protocols.
- **S5 · Maintained knowledge base** — [MITRE ATT&CK ICS techniques](https://attack.mitre.org/techniques/ics/) and [Loss of View](https://attack.mitre.org/techniques/T0829/). Threat vocabulary for defensive outcomes.
- **S6 · Primary law** — [NIS2 Directive (EU) 2022/2555](https://eur-lex.europa.eu/eli/dir/2022/2555/oj/eng), [Delegated Regulation (EU) 2024/1366, consolidation dated 2025-09-14](https://eur-lex.europa.eu/eli/reg_del/2024/1366/2025-09-14/eng) and [Croatian Cybersecurity Act, NN 14/2024](https://narodne-novine.nn.hr/clanci/sluzbeni/2024_02_14_254.html). Risk management, reporting, electricity-sector context and national transposition. Direct EUR-Lex pages presented a browser challenge, so this review used indexed official excerpts. ENISA access was restricted. Current consolidated obligations and applicability have not been determined.

## Networks and tools

- **N1 · Docker official** — [network creation and internal mode](https://docs.docker.com/reference/cli/docker/network/create/), [bridge behavior](https://docs.docker.com/engine/network/drivers/bridge/) and [Compose networks](https://docs.docker.com/reference/compose-file/networks/). Internal connectivity and host access caveats.
- **N2 · Docker official** — [packet filtering](https://docs.docker.com/engine/network/packet-filtering-firewalls/) and [nftables backend](https://docs.docker.com/engine/network/firewall-nftables/). Docker-managed rules and version-specific experimental status.
- **N3 · Project documentation** — [nftables bridge filtering](https://wiki.nftables.org/wiki-nftables/index.php/Bridge_filtering). Distinction between switched and routed policy hooks.
- **N4 · Project wiki and manual** — [Wireshark Ethernet capture](https://wiki.wireshark.org/CAPTURESETUP/Ethernet) and [tcpdump manual mirror](https://man7.org/linux/man-pages/man8/tcpdump.8.html). Unicast visibility and bounded local capture.
- **N5 · Vendor documentation** — [Microsoft WSL networking](https://learn.microsoft.com/en-us/windows/wsl/networking) and [configuration](https://learn.microsoft.com/en-us/windows/wsl/wsl-config). NAT, mirroring and host integration.
- **N6 · Project and vendor documentation** — [Suricata 8.0.4 rule protocols](https://docs.suricata.io/en/suricata-8.0.4/rules/intro.html) and [Docker resource constraints](https://docs.docker.com/engine/containers/resource_constraints/). Limits of protocol assumptions and explicit CPU and memory controls.
- **T1 · Runtime lifecycle** — [Python version status](https://devguide.python.org/versions/) and [Ubuntu support cycle](https://ubuntu.com/about/release-cycle). Maintenance windows. The Ubuntu package detail page was inaccessible. Confirm the exact interpreter package during provisioning.
- **T2 · Project and vendor documentation** — [pytest parametrization](https://docs.pytest.org/en/stable/how-to/parametrize.html) and [GitHub Actions security guidance](https://docs.github.com/en/actions/reference/security/secure-use). Repeatable fixtures and runner trust boundaries.
- **T3 · Project documentation** — [pandapower AC power flow](https://pandapower.readthedocs.io/en/stable/powerflow/ac.html). Later solver capabilities and convergence choices.
- **T4 · Official documentation** — [FastAPI](https://fastapi.tiangolo.com/), [React and TypeScript](https://react.dev/learn/typescript) and [Grafana](https://grafana.com/docs/grafana/latest/). Optional research APIs, review interfaces and visualization.
- **T5 · Upstream project** — [libiec61850](https://github.com/mz-automation/libiec61850). C implementation, GPL terms and future MMS/GOOSE research. Verify the current upstream release location before use.

## Research

- **R1 · Peer-reviewed conference research** — [Stateful Intrusion Detection for IEC 60870-5-104 SCADA Security](https://pure.qub.ac.uk/en/publications/stateful-intrusion-detection-for-iec-60870-5-104-scada-security/), IEEE PES General Meeting, 2014. Motivation for state-aware checks. Publication record reviewed, no replication or performance transfer.

## Supplementary bibliography

These public sources provide background only. The simulator has no dependency on these tools or models.

- Software documentation — [Pydantic strict validation](https://docs.pydantic.dev/latest/concepts/strict_mode/), [LangGraph interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts), [SQLite appropriate uses](https://sqlite.org/whentouse.html).
- Runtime documentation — [llama.cpp](https://github.com/ggml-org/llama.cpp), [server documentation](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md), [Ollama local FAQ](https://docs.ollama.com/faq), [structured outputs](https://docs.ollama.com/capabilities/structured-outputs), [Transformers GGUF](https://huggingface.co/docs/transformers/main/quantization/gguf).
- Publisher model cards — [Qwen2.5 3B Instruct](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct), [Qwen2.5 7B Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct), [Llama 3.2 3B Instruct](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct), [Mistral 7B Instruct v0.3](https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3), [DeepSeek R1 Distill Qwen 7B](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B).
- Research preprint — [Arditi et al., Refusal in Language Models Is Mediated by a Single Direction](https://arxiv.org/abs/2406.11717).
