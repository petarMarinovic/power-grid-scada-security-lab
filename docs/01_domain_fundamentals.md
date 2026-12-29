# 01 · From a one-line diagram to a software model

## Where the station sits

Generators convert other forms of energy to electrical power. A transmission grid moves bulk power between regions at high voltage. For a given power and power factor, raising voltage reduces current and therefore resistive losses, which grow with current squared. Substations connect, switch, protect and sometimes transform circuits. Distribution feeders deliver energy towards local loads. Real networks may have alternate supplies and embedded generation. Our radial feeder has exactly one source. See [E1–E4](references.md).

~~~mermaid
flowchart LR
  S["Ideal 110 kV source"] --> T["T1 · 110/20 kV"]
  T --> B["B1 · 20 kV bus"]
  B --> Q["Q1 · breaker"]
  Q --> F["F1 · outgoing feeder"]
  F --> L["Balanced synthetic load"]
~~~

A one-line diagram draws one path for three phases. T1 changes AC voltage by the winding ratio. B1 is a shared conducting node. Q1 can interrupt current. A feeder is the outgoing circuit, including conductors to consumers. A voltage transformer and current transformer normally provide scaled signals for instruments. Here their outputs are calculated values with units and quality.

Protection relays evaluate local measurements and may trip a breaker independently of SCADA. An intelligent electronic device (IED) can combine protection, measurement, control and communication. A programmable logic controller (PLC) runs local logic, often cyclically. A remote terminal unit (RTU) collects indications, maps addresses and conveys authorized commands. A gateway may translate between protocols. These roles overlap in products. The control center's master collects telemetry and issues supervisory requests. An HMI presents the operator's view. A remote operator cannot replace fast local protection.

## Model contract

Use a balanced sinusoidal steady state, ideal lossless transformer, stiff source, zero feeder impedance and one constant-power load. Quantities are RMS where applicable. No voltage drop, inertia, transient current, islanding, backfeed or generation response. A one-second tick is a simulation convenience. It cannot resolve protection dynamics.

| Quantity | Meaning in this lab | Closed nominal | Open nominal |
|---|---|---:|---:|
| Bus line-to-line voltage U | Electrical potential between phases upstream of Q1 | 20 kV | 20 kV |
| Feeder line current I | RMS charge flow per phase | 60.28 A | 0 A |
| Active power P | Average rate of energy use | 2 MW | 0 MW |
| Reactive power Q | Alternating energy exchange with inductive load, positive here | 0.6 MVAr | 0 MVAr |
| Frequency f | Source cycles per second | 50 Hz | 50 Hz |

Apparent power magnitude S = √(P² + Q²) ≈ 2.088 MVA. Power factor P/S ≈ 0.958. From S = √3 U I, current in A equals 1000 × S in MVA divided by (√3 × U in kV). Recalculate after each accepted change. Use unrounded values internally. Reject invalid or zero source voltage in this fixture. A later model needs an explicit de-energized state. [E3](references.md) gives the underlying power triangle.

**Example reasoning.** An open Q1 disconnects the only load. The source-side bus stays energized. A stale report of 60 A immediately after opening may be an older sample. Compare sample age, quality and sequence before raising an inconsistency. Persistent current after a settled open indication contradicts this model. In a real network alternate supplies, sensor placement and other paths would need investigation.

## Control and evidence

Start open, healthy, remote disabled. The supervisor can enable remote operation for the approved exercise only. A simulated trip sets a latched close inhibit and forces open. Only supervised reset clears the latch. A double indication can also represent intermediate or indeterminate feedback. Either blocks supervisory action until resolved. Never infer position from command intent. Loss of communication changes what the master knows while local process state persists.

The operator, RTU and independent observer can disagree for legitimate reasons. A stale HMI, a dropped capture and a failed operation call for different investigations. Preserve each observation with its own clock and provenance. [Protocol research](05_protocol_research.md) translates this distinction into wire evidence.
