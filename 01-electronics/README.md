# Week 01 - Electronics Laboratory Fundamentals

> **Course:** Robotics Engineering I  
> **Week:** 01  
> **Repository Folder:** `01-electronics/`  
> **Student:** [Student Name]  
> **Status:** 🟡 In Progress  
> **Started:** YYYY-MM-DD  
> **Completed:** Not Yet Completed  
> **Evidence Commit:** Not Yet Assigned

---

# 📋 Lab Overview

## Objective

The objective of this lab is to establish the fundamental electronics and engineering-laboratory skills required for the remainder of the Robotics Engineering I-IV program.

The lab will demonstrate:

1. Breadboard electrical continuity
2. Voltage, current, resistance, and power relationships
3. Correct LED polarity
4. Series current limiting
5. DC voltage measurement using a digital multimeter
6. Comparison of predicted and measured circuit behavior
7. Structured fault diagnosis
8. Formal engineering documentation

The student will construct and analyze a simple 3.3 V series LED circuit before beginning Raspberry Pi GPIO work in Week 2.

---

# 🎯 Learning Objectives

By completing this lab, I will be able to:

- [ ] Explain voltage, current, resistance, and electrical power.
- [ ] Apply Ohm's Law.
- [ ] Calculate power using voltage and current.
- [ ] Identify series and parallel electrical paths.
- [ ] Explain breadboard internal connectivity.
- [ ] Use continuity mode on a digital multimeter.
- [ ] Measure DC voltage.
- [ ] Identify LED anode and cathode.
- [ ] Explain why an LED requires current limiting.
- [ ] Calculate predicted LED circuit current.
- [ ] Compare theoretical and measured values.
- [ ] Diagnose a simple electrical fault.
- [ ] Document an engineering experiment.
- [ ] Store reproducible evidence in Git.

---

# 🧠 1. Theory

## 1.1 Voltage

Voltage is electrical potential difference between two points.

Voltage is measured in:

```text
volts (V)
```

A voltage measurement is made **between two nodes**.

For this experiment, the nominal source voltage is:

```text
3.3 V
```

---

## 1.2 Current

Current represents the rate of electric charge flow.

Current is measured in:

```text
amperes (A)
```

For small electronic circuits, current is commonly expressed in:

```text
milliamperes (mA)
```

where:

```text
1 A = 1000 mA
```

---

## 1.3 Resistance

Resistance opposes electrical current.

Resistance is measured in:

```text
ohms (Ω)
```

This lab uses a current-limiting resistor with nominal resistance:

```text
220 Ω
```

Before installing the resistor, its actual resistance should be measured.

---

# 📐 2. Important Equations

## 2.1 Ohm's Law

```text
V = I × R
```

The equation can also be rearranged:

```text
I = V / R
```

and:

```text
R = V / I
```

Where:

```text
V = voltage in volts
I = current in amperes
R = resistance in ohms
```

---

## 2.2 Electrical Power

```text
P = V × I
```

Where:

```text
P = power in watts
V = voltage in volts
I = current in amperes
```

---

## 2.3 Kirchhoff's Voltage Relationship

For this simple series circuit, the voltage supplied by the source should approximately equal the sum of the voltage drops across the resistor and LED.

```text
V_supply ≈ V_resistor + V_LED
```

This relationship will be tested experimentally.

---

# 💡 3. LED Theory

An LED is a light-emitting diode.

A diode primarily permits current flow in one direction.

## LED Polarity

Typical through-hole LEDs can often be identified using:

```text
Long lead  -> Anode
Short lead -> Cathode
Flat edge  -> Cathode
```

The component should still be visually inspected before installation.

For this experiment:

```text
3.3 V
  │
  │
Resistor
  │
  │
LED Anode
  ↓
LED Cathode
  │
  │
 GND
```

---

# ⚡ 4. Why the Resistor Is Required

An LED must not simply be placed directly across the supply.

The series resistor limits current through the LED.

The circuit is:

```text
3.3 V
  │
[220 Ω]
  │
  LED
  │
 GND
```

Raspberry Pi's official GPIO documentation likewise warns that LEDs connected to GPIO circuits require resistors to limit their current. 【1-46dae9】

Although the Raspberry Pi GPIO is **not being used during Week 1**, learning this rule now prepares the student for Week 2.

---

# 🔮 5. Predictions

Predictions must be recorded **before the circuit is energized**.

They must not be replaced after measurements are obtained.

---

## 5.1 Given Values

Nominal supply:

```text
V_supply = 3.3 V
```

Nominal resistor:

```text
R = 220 Ω
```

Assumed LED forward voltage for the preliminary calculation:

```text
V_LED ≈ 2.0 V
```

---

## 5.2 Predicted Resistor Voltage

The resistor should drop approximately:

```text
V_R = V_supply - V_LED
```

Substitute:

```text
V_R = 3.3 V - 2.0 V
```

Therefore:

```text
V_R ≈ 1.3 V
```

---

## 5.3 Predicted Current

Using Ohm's Law:

```text
I = V_R / R
```

Substitute:

```text
I = 1.3 V / 220 Ω
```

Therefore:

```text
I ≈ 0.00591 A
```

Convert to milliamperes:

```text
I ≈ 5.91 mA
```

### Predicted Current

```text
≈ 5.9 mA
```

---

## 5.4 Predicted Resistor Power

```text
P_R = V_R × I
```

```text
P_R = 1.3 V × 0.00591 A
```

```text
P_R ≈ 0.00768 W
```

Therefore:

```text
P_R ≈ 7.7 mW
```

---

## 5.5 Prediction Table

| Measurement | Predicted |
|---|---:|
| Supply voltage | 3.30 V |
| LED voltage | ≈ 2.00 V |
| Resistor voltage | ≈ 1.30 V |
| Circuit current | ≈ 5.91 mA |
| Resistor power | ≈ 7.7 mW |

> These are theoretical predictions based on nominal component values and the assumed LED forward voltage. Actual measurements are expected to differ somewhat.

---

# 🛡️ 6. Safety Gate

> **DO NOT ENERGIZE THE CIRCUIT UNTIL THIS SECTION IS COMPLETE.**

## Safety Checklist

- [ ] External power disconnected while wiring.
- [ ] Breadboard topology identified.
- [ ] Supply configured for 3.3 V.
- [ ] Supply voltage measured before connecting circuit.
- [ ] Resistor value verified.
- [ ] LED polarity verified.
- [ ] No direct short between power and ground.
- [ ] Multimeter leads connected to correct meter inputs.
- [ ] Multimeter configured for the intended measurement.
- [ ] Circuit compared against schematic.
- [ ] Power and ground rails clearly identified.
- [ ] Final visual inspection completed.

---

## Pre-Power Measurements

| Measurement | Expected | Actual | Status |
|---|---:|---:|---|
| Supply output | 3.30 V | `[measure]` | ⬜ |
| Resistor | 220 Ω nominal | `[measure]` | ⬜ |
| + rail to - rail continuity | Open | `[measure]` | ⬜ |

The circuit must **not** be powered if an unintended low-resistance path exists between the supply rails.

---

# 📦 7. Bill of Materials

| Item | Quantity | Nominal Value / Type | Purpose |
|---|---:|---|---|
| Solderless breadboard | 1 | 830-point or equivalent | Circuit construction |
| Breadboard power supply | 1 | 3.3 V output | DC source |
| Digital multimeter | 1 | DC V / resistance / continuity | Measurement |
| LED | 1 | Red preferred for initial lab | Load / visual indicator |
| Resistor | 1 | 220 Ω | LED current limiting |
| Jumper wires | Several | Male-to-male | Electrical connections |

---

# 🗺️ 8. Breadboard Continuity Mapping

Before building the LED circuit, the breadboard must be electrically characterized.

This prevents the student from assuming that holes are connected simply because they appear adjacent.

---

## 8.1 Continuity Procedure

### Power State

```text
POWER OFF
```

### Procedure

1. Disconnect all power from the breadboard.
2. Set the digital multimeter to continuity mode.
3. Place the first probe in one hole in a terminal strip.
4. Probe neighboring holes.
5. Record which holes are electrically connected.
6. Test across the breadboard center trench.
7. Test the positive power rail.
8. Test the negative power rail.
9. Test each power rail end-to-end.
10. Record unexpected discontinuities.

---

## 8.2 Continuity Results

| Test | Expected | Actual | Status |
|---|---|---|---|
| Row group A-E | Connected | `[record]` | ⬜ |
| Across center trench | Open | `[record]` | ⬜ |
| Row group F-J | Connected | `[record]` | ⬜ |
| Positive rail | Connected or segmented as observed | `[record]` | ⬜ |
| Negative rail | Connected or segmented as observed | `[record]` | ⬜ |

---

## 8.3 Breadboard Map

Create:

```text
diagrams/breadboard-continuity-map.png
```

Mark:

- connected row groups
- center isolation trench
- positive rail
- negative rail
- any split power rails discovered during measurement

---

# 📐 9. Circuit Design

## 9.1 Electrical Schematic

The intended electrical path is:

```text
+3.3 V
   │
   │
 [220 Ω]
   │
   │
 LED Anode
    ↓
 LED Cathode
   │
   │
  GND
```

Create the formal schematic as:

```text
diagrams/led-circuit-schematic.png
```

---

## 9.2 Circuit Nodes

Define the important nodes:

```text
Node A = +3.3 V supply
Node B = resistor / LED anode junction
Node C = ground
```

Therefore:

```text
Node A
  │
Resistor
  │
Node B
  │
 LED
  │
Node C
```

---

# 🔌 10. Wiring Table

Because the Raspberry Pi is not connected in Week 1, there are no BCM GPIO assignments.

| From | To | Component / Connection | Purpose |
|---|---|---|---|
| +3.3 V rail | Resistor lead 1 | 220 Ω resistor | Current-limited supply path |
| Resistor lead 2 | LED anode | Series connection | LED input |
| LED cathode | GND rail | LED return | Ground path |
| Power supply + | + breadboard rail | 3.3 V | Supply |
| Power supply GND | - breadboard rail | GND | Return |

### Verification

- [ ] Schematic matches wiring table.
- [ ] Wiring table matches breadboard.
- [ ] LED polarity verified.
- [ ] Resistor is in series with LED.
- [ ] No Raspberry Pi GPIO connected.

---

# 🏗️ 11. Build 