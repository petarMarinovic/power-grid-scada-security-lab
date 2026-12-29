# 05 · IEC 60870-5-104 research and proposed station profile

IEC 104 carries telecontrol application semantics derived from IEC 60870-5-101 over TCP/IP. The controlling station here initiates TCP to the controlled station on port 2404. A single association carries both monitoring and control. A reachable TCP socket alone says little about application readiness or identity. The public IEC abstract identifies scope. The following working interpretation uses [P1–P5 and L1–L4](references.md). The full standard was unavailable.

## Read the layers in order

| Layer | What to identify in a capture |
|---|---|
| Ethernet and IP | Interfaces, local next hop, endpoint addresses, direction and capture location. Routed traffic changes link addresses. |
| TCP | Connection epoch, endpoints, successful handshake, stream order, retransmissions and close. A segment can contain part of one or several application units. |
| APDU | Application protocol data unit. Start octet 0x68, one length octet counting the following control and payload octets, then a four-octet control field. These six header octets form the APCI (application protocol control information). |
| I format | Numbered information, send N(S) and receive N(R) sequence values plus an ASDU. N(R) identifies the next expected sequence in the opposite direction. Counters are 15-bit and wrap. |
| S format | Supervisory receive acknowledgment without user data, useful when no I frame carries the acknowledgment back. Do not expect one per report. |
| U format | Unnumbered STARTDT, STOPDT and TESTFR activation/confirmation for transfer state and idle supervision. No ASDU. |
| ASDU | Application service data unit. Type ID selects object encoding. Variable structure qualifier gives count and sequence addressing. Cause of transmission (COT) explains why, including test and negative flags in its field. Common address (CA) selects a logical station. Information object address (IOA) selects a point. |

Use the usual 104 profile with one-octet Type and VSQ, two-octet COT including originator, two-octet CA and three-octet IOA. With sequence addressing, successive objects may have implicit consecutive IOAs. Count decoded objects, not packets. An originator field is metadata, insufficient as authentication.

**Supervision.** Record the actual library settings per run. t0 bounds connection establishment, t1 waits for acknowledgment of sent information or test activation, t2 bounds delayed acknowledgment and should be below t1, t3 initiates testing on idle. k limits unacknowledged sends and w sets a receive acknowledgment threshold. A healthy busy stream can show neither idle tests nor separate S frames. The master has a separate local freshness budget.

## P2–P4 station contract

Station SS1, CA 1, separate addresses for position, analog measurements and commands. All labels, units and scale factor 1 are local configuration. Analog values are short floating point in engineering units. These types carry no source timestamp. Log simulation time and receive time separately.

| IOA | Point | Type ID | Unit or mapping | Producer and reporting |
|---:|---|---|---|---|
| 1001 | Q1 actual position | 3 M_DP_NA_1 | Double point 1 open, 2 closed, 0 intermediate, 3 indeterminate | RTU on change and GI |
| 1101 | B1 voltage | 13 M_ME_NC_1 | kV line-to-line | RTU every second and GI |
| 1102 | F1 current | 13 M_ME_NC_1 | A | RTU every second and GI |
| 1103 | F1 active power | 13 M_ME_NC_1 | MW import positive | RTU every second and GI |
| 1104 | F1 reactive power | 13 M_ME_NC_1 | MVAr inductive positive | RTU every second and GI |
| 1105 | B1 frequency | 13 M_ME_NC_1 | Hz | RTU every second and GI |
| 2001 | Q1 requested position | 46 C_DC_NA_1 | Direct double command 1 open, 2 close | Master only, no GI value, no toggle |

Reject nonfinite model inputs. Preserve invalid, not topical, substituted, blocked and where applicable overflow flags. For this fixture any suspect value inhibits supervisory action. A zero current with bad quality cannot prove disconnection. GI and spontaneous events refresh position. As position is change-driven, do not expire it every five seconds in a healthy session. Invalidate it on loss, ambiguous outcome or contradictory evidence and require GI before a new operation.

## Expected exchanges to verify

1. After TCP open, identify STARTDT activation and confirmation. Choose exactly one GI owner, either connection initialization or explicit application request. Avoid automatic clock synchronization. Verify CA 1 on wire.
2. Request station GI with C_IC_NA_1 (100), IOA 0, qualifier 20, COT 6 activation. Look for positive COT 7 confirmation, monitoring objects with COT 20 and COT 10 termination. The two uses of 20 are different fields. Interleaved updates with other causes do not complete GI. Hold switching until the initial snapshot is complete.
3. Identify periodic analog reports (COT 1) and spontaneous position changes (COT 3). P2 must prove the selected scheduling API emits the desired cause. If necessary use a supported explicit transmit operation after verification. Never relabel a capture to match the plan.
4. For a supervised command at 2001, expect activation and evaluate positive or negative application confirmation. Trace any termination and document the stack-specific sequence for accepted and rejected requests. Check actual position at 1001 independently and reconcile the next measurements. Record early feedback even if it precedes confirmation. A TCP ACK, an APCI acknowledgment and acceptance of a command answer three different questions.
5. On rejection explain the reason from RTU logs. On timeout freeze further intent, do not replay, and reconcile in a fresh session. Record loss of visibility even if the process has kept running.

**Trace worksheet.** For each exchange record stream, frame range, capture time, direction, format, sequence pair when present, type, CA, IOA, cause, flags, value, units and matching log event. Use the installed Wireshark version's field list, including iec60870_104 and iec60870_asdu where available. Distinguish inferred meaning from bytes visible on the wire.

## Extension questions

Select-before-operate adds a selection stage, timeout and ownership semantics. Validate separately before adoption. It does not authenticate the operator. Later investigate time-tagged events, clock quality, protected transport and multi-station addressing with one change per experiment.

IEC 61850 describes devices through logical devices, logical nodes, data objects and attributes. A breaker could be represented through XCBR position. MMS supports client/server access and reports. Conventional GOOSE publishes event data to Ethernet multicast subscribers with repeated transmissions. It needs a dedicated layer-2 test segment and different timing and visibility checks. A 104 gateway mapping must preserve quality, time and control meaning. A simple IOA translation loses model context. [S1 and T5](references.md).
