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

# 🏗️ 11. Build Procedure

## Phase 1 - Power Off

Confirm:

```text
POWER OFF
```

---

## Phase 2 - Configure Supply

Configure the breadboard supply for:

```text
3.3 V
```

Do not connect the LED circuit yet.

Power the supply only long enough to measure the rail.

Measure:

```text
V_supply = __________ V
```

Confirm the voltage is appropriate before continuing.

Power off again.

---

## Phase 3 - Install Resistor

Install the 220 Ω resistor so its two leads occupy electrically different breadboard nodes.

Verify with the breadboard continuity map.

---

## Phase 4 - Install LED

Identify:

```text
Anode
Cathode
```

Connect:

```text
Resistor -> LED anode
```

and:

```text
LED cathode -> GND
```

---

## Phase 5 - Final Inspection

Trace the circuit physically:

```text
+3.3 V
  ↓
Resistor
  ↓
LED
  ↓
GND
```

Do this without looking at the diagram.

Then compare against the schematic.

---

# 📏 12. Measurement Procedure

After the final safety inspection, energize the circuit.

---

## 12.1 Measure Supply Voltage

Set the multimeter to DC voltage.

Measure across:

```text
+ rail
   ↕
GND rail
```

Record:

```text
V_supply = __________ V
```

---

## 12.2 Measure LED Voltage

Place the probes across the LED.

Record:

```text
V_LED = __________ V
```

---

## 12.3 Measure Resistor Voltage

Place the probes across the resistor.

Record:

```text
V_R = __________ V
```

---

## 12.4 Verify Voltage Relationship

Calculate:

```text
V_R + V_LED
```

Using measured values:

```text
__________ V + __________ V
```

Result:

```text
__________ V
```

Compare with:

```text
V_supply = __________ V
```

---

# 🧮 13. Calculate Actual Circuit Current

Use the measured resistor voltage and measured resistance.

Measured resistance:

```text
R_actual = __________ Ω
```

Measured resistor voltage:

```text
V_R_actual = __________ V
```

Use:

```text
I_actual = V_R_actual / R_actual
```

Substitute:

```text
I_actual = __________ / __________
```

Result:

```text
I_actual = __________ A
```

Convert to milliamperes:

```text
I_actual = __________ mA
```

---

# ⚡ 14. Calculate Actual Power

## Resistor

```text
P_R = V_R × I
```

```text
P_R = __________ × __________
```

```text
P_R = __________ W
```

---

## LED

```text
P_LED = V_LED × I
```

```text
P_LED = __________ × __________
```

```text
P_LED = __________ W
```

---

# 📊 15. Expected vs. Actual Results

Do not fill the **Actual** column until measurements have been taken.

| Parameter | Predicted | Actual | Difference | Status |
|---|---:|---:|---:|---|
| Supply voltage | 3.30 V | `[measure]` | `[calculate]` | ⬜ |
| LED voltage | ≈ 2.00 V | `[measure]` | `[calculate]` | ⬜ |
| Resistor voltage | ≈ 1.30 V | `[measure]` | `[calculate]` | ⬜ |
| Circuit current | ≈ 5.91 mA | `[calculate]` | `[calculate]` | ⬜ |
| Resistor power | ≈ 7.7 mW | `[calculate]` | `[calculate]` | ⬜ |

---

# 🧪 16. Test Procedure

## T01 - Breadboard Continuity

### Purpose

Verify that the student understands the electrical topology of the breadboard.

### Preconditions

- [ ] Power disconnected.
- [ ] Breadboard empty.

### Steps

1. Test multiple holes in the A-E group.
2. Test across the center trench.
3. Test multiple holes in the F-J group.
4. Test positive rail continuity.
5. Test negative rail continuity.

### Expected

Terminal strips show the expected internal grouping, and the center trench isolates opposite sides.

### Actual

```text
[Record observation]
```

### Status

```text
⬜ NOT RUN
```

---

## T02 - Supply Verification

### Purpose

Verify the supply before exposing the circuit to power.

### Expected

```text
Approximately 3.3 V
```

### Actual

```text
__________ V
```

### Status

```text
⬜ NOT RUN
```

---

## T03 - LED Operation

### Purpose

Verify basic series-circuit operation.

### Steps

1. Power off.
2. Verify circuit.
3. Verify LED polarity.
4. Power on.
5. Observe LED.

### Expected

LED illuminates continuously.

### Actual

```text
[Record observation]
```

### Status

```text
⬜ NOT RUN
```

---

## T04 - Voltage Relationship

### Purpose

Experimentally test:

```text
V_supply ≈ V_R + V_LED
```

### Expected

The sum of the measured component voltage drops should be close to the measured source voltage.

### Actual

```text
V_supply     = __________ V
V_R          = __________ V
V_LED        = __________ V
V_R + V_LED  = __________ V
```

### Status

```text
⬜ NOT RUN
```

---

# 🐞 17. Intentional Safe Fault Test

Week 1 includes one intentionally introduced **safe, low-energy fault**.

Perform the fault only with power removed while changing the circuit.

A suitable example is:

```text
Open jumper
```

or:

```text
Reversed LED
```

---

## T05 - Fault Detection

### Fault Selected

```text
[Open jumper / reversed LED]
```

### Prediction

Before applying power:

> I predict that ____________________________________________.

### Observed Behavior

```text
[Record observation]
```

### Initial Hypotheses

1. ______________________________________
2. ______________________________________
3. ______________________________________

---

# 🔍 18. Fault Diagnosis

## Diagnostic Step 1

### Hypothesis

```text
[Hypothesis]
```

### Test

```text
[Test]
```

### Measurement / Evidence

```text
[Evidence]
```

### Conclusion

```text
CONFIRMED / REJECTED
```

---

## Diagnostic Step 2

### Hypothesis

```text
[Hypothesis]
```

### Test

```text
[Test]
```

### Evidence

```text
[Evidence]
```

### Conclusion

```text
CONFIRMED / REJECTED
```

---

## Root Cause

```text
[Verified root cause]
```

---

# 🔧 19. Resolution and Retest

## Correction

```text
[Describe correction]
```

Power the circuit down before correcting wiring.

---

## Retest

Repeat:

```text
T03 - LED Operation
```

Result:

```text
⬜ NOT RUN
```

Then repeat:

```text
T04 - Voltage Relationship
```

Result:

```text
⬜ NOT RUN
```

The fault is not considered resolved until the appropriate test passes again.

---

# 📷 20. Bench Evidence

Create:

```text
media/
```

Store:

```text
media/bench-overview.jpg
media/led-powered.jpg
media/multimeter-supply-voltage.jpg
media/fault-test.jpg
```

---

## Bench Overview

```markdown
media/bench-overview.jpg
```

The photograph should clearly show:

- breadboard
- supply
- resistor
- LED
- jumper wiring

---

## Supply Measurement

```markdown
media/multimeter-supply-voltage.jpg
```

The meter display and probe placement should be visible when practical.

---

# 📁 21. Week 1 Repository Structure

At completion, the folder should resemble:

```text
01-electronics/
│
├── README.md
│
├── diagrams/
│   ├── breadboard-continuity-map.png
│   └── led-circuit-schematic.png
│
├── tests/
│   └── test-procedure.md
│
├── data/
│   └── measurements.csv
│
└── media/
    ├── bench-overview.jpg
    ├── led-powered.jpg
    ├── multimeter-supply-voltage.jpg
    └── fault-test.jpg
```

There is intentionally no required:

```text
src/
```

directory for Week 1.

Python-controlled GPIO begins in Week 2.

---

# 📄 22. Measurement Dataset

Create:

```text
data/measurements.csv
```

Example structure:

```csv
measurement,predicted_value,actual_value,unit
supply_voltage,3.30,,V
led_voltage,2.00,,V
resistor_voltage,1.30,,V
resistance,220,,ohm
circuit_current,5.91,,mA
resistor_power,7.7,,mW
```

Only the predictions should exist before testing.

Fill the `actual_value` column using experimental measurements and calculations.

---

# 🧾 23. Test Summary

| Test | Description | Status | Evidence |
|---|---|---|---|
| T01 | Breadboard continuity | ⬜ | `diagrams/breadboard-continuity-map.png` |
| T02 | Supply verification | ⬜ | `media/multimeter-supply-voltage.jpg` |
| T03 | LED operation | ⬜ | `media/led-powered.jpg` |
| T04 | Voltage relationship | ⬜ | `data/measurements.csv` |
| T05 | Intentional safe fault | ⬜ | `media/fault-test.jpg` |

Status values:

```text
⬜ NOT RUN
✅ PASS
❌ FAIL
⚠️ BLOCKED
```

---

# 📈 24. Analysis

Complete this section **after measurements are collected**.

## Voltage Analysis

Measured:

```text
V_supply = __________ V
```

Calculated sum:

```text
V_R + V_LED = __________ V
```

Difference:

```text
__________ V
```

Explain whether the measurements support the expected series-circuit voltage relationship:

> [Student analysis]

---

## Current Analysis

Predicted:

```text
5.91 mA
```

Calculated from experimental measurement:

```text
__________ mA
```

Difference:

```text
__________ mA
```

Explain likely causes:

> [Student analysis]

Possible factors to investigate include:

- actual resistor resistance
- actual LED forward voltage
- supply variation
- measurement uncertainty
- connection resistance

---

# 🚀 25. Improvement

## Improvement Selected

Example:

> Label the breadboard positive and ground rails and adopt consistent wire colors before beginning Week 2.

## Why

> Consistent wiring conventions make inspection and debugging easier when GPIO is introduced.

## Verification

Take an updated bench photograph:

```text
media/bench-overview-improved.jpg
```

---

# 🎓 26. Lessons Learned

## Electronics

> [Explain what the experiment demonstrated about voltage, current, resistance, or power.]

---

## Measurement

> [Explain what was learned about using the multimeter.]

---

## Debugging

> [Explain what the intentional fault demonstrated.]

---

## Documentation

> [Explain why predictions and measurements need to be recorded separately.]

---

## Engineering Process

> [Explain how design -> prediction -> build -> measurement -> testing changed the way you approached the circuit.]

---

# 🧠 27. Knowledge Check

## Question 1

Why is the resistor placed in series with the LED?

### Answer

> The resistor limits the current flowing through the LED. Without appropriate current limiting, the LED could draw excessive current and be damaged.

---

## Question 2

If the measured resistor voltage is 1.25 V and the resistor measures 219 Ω, calculate circuit current.

### Work

```text
I = V / R

I = 1.25 / 219

I = 0.00571 A

I = 5.71 mA
```

### Answer

```text
≈ 5.71 mA
```

---

## Question 3

Why should the supply voltage be measured before connecting sensitive electronics?

### Answer

> Measuring the supply verifies that the circuit is receiving the voltage expected by the design before components are exposed to the source.

---

## Question 4

Why was the expected LED forward voltage treated as approximately 2.0 V rather than assumed to be exactly 2.0 V?

### Answer

> Forward voltage is a device operating characteristic rather than an ideal fixed voltage. The experiment therefore uses the nominal value for prediction and the actual measurement for analysis.

---

## Question 5

Why is a failed prediction not necessarily a failed experiment?

### Answer

> A prediction establishes a theoretical expectation. A difference between prediction and measurement provides evidence to analyze and may reveal component characteristics, measurement uncertainty, incorrect assumptions, or a problem with the experiment.

---

# 🗂️ 28. Required Artifact Checklist

## Artifact 01 - README

- [x] Lab structure created.
- [x] Objective documented.
- [x] Theory documented.
- [ ] Actual experimental evidence completed.

## Artifact 02 - Circuit Schematic

- [ ] `diagrams/led-circuit-schematic.png`

## Artifact 03 - Wiring Table

- [x] Connections documented.
- [x] Week 1 correctly identifies that GPIO is not used.

## Artifact 04 - Source Code

```text
N/A - Week 1 is intentionally a bench-electronics laboratory.
```

Source code begins in Week 2.

## Artifact 05 - Bench Evidence

- [ ] `media/bench-overview.jpg`
- [ ] `media/led-powered.jpg`
- [ ] `media/multimeter-supply-voltage.jpg`

## Artifact 06 - Test Procedure

- [ ] T01-T05 executed.

## Artifact 07 - Test Results

- [ ] `data/measurements.csv` completed.

## Artifact 08 - Problems Encountered

- [ ] Intentional safe fault documented.

## Artifact 09 - Root Cause & Resolution

- [ ] Diagnostic trail completed.
- [ ] Failed condition corrected.
- [ ] Test rerun.

## Artifact 10 - Lessons Learned

- [ ] Reflection completed.

---

# ✅ 29. Definition of Done

Week 1 is complete only when:

```text
[ ] Breadboard connectivity mapped
[ ] Supply voltage independently verified
[ ] Resistor actual resistance measured
[ ] LED circuit schematic created
[ ] LED circuit successfully constructed
[ ] LED operates correctly
[ ] LED voltage measured
[ ] Resistor voltage measured
[ ] Series voltage relationship evaluated
[ ] Actual circuit current calculated
[ ] Actual power calculated
[ ] Prediction compared with measurement
[ ] Intentional safe fault performed
[ ] Fault correctly diagnosed
[ ] Circuit repaired
[ ] Failed test rerun successfully
[ ] Bench photographs captured
[ ] Measurement CSV completed
[ ] Analysis completed
[ ] Lessons learned completed
[ ] README reviewed
[ ] Evidence committed to Git
[ ] Repository pushed
```

---

# 🌿 30. Git Evidence

Check repository status:

```bash
git status
```

Review Week 1 changes:

```bash
git diff -- 01-electronics/
```

Stage only Week 1:

```bash
git add 01-electronics/
```

Review staged evidence:

```bash
git diff --cached
```

Commit:

```bash
git commit -m "feat(electronics): complete week 1 fundamentals lab"
```

Push:

```bash
git push
```

Verify:

```bash
git status
```

---

## Evidence Commit

```text
[commit hash after completion]
```

---

# 📚 31. Sources

## Raspberry Pi Hardware Documentation

**Publisher:** Raspberry Pi Ltd

**Use:** Electrical/GPIO safety reference used in preparation for later Raspberry Pi labs.

The official Raspberry Pi documentation states that GPIO outputs can be set HIGH at 3.3 V or LOW at 0 V, warns that LEDs should have current-limiting resistors, warns against using 5 V for 3.3 V components, and says motors should not be connected directly to GPIO. 【1-46dae9】

```text
https://www.raspberrypi.com/documentation/computers/raspberry-pi.html
```

---

## GPIO Zero Documentation

**Publisher:** GPIO Zero project

**Use:** Preparation for Week 2 GPIO development.

GPIO Zero's documentation uses BCM numbering by default. For example, a device physically connected to GPIO17 is represented as `LED(17)`, while physical pin 11 can alternatively be expressed explicitly as `BOARD11`. 【2-765866】【3-f84375】

```text
https://gpiozero.readthedocs.io/
```

---

# 🏁 32. Lab Completion

**Final Status:**

```text
🟡 IN PROGRESS
```

**Completion Date:**

```text
Not yet completed
```

**Final Evidence Commit:**

```text
Not yet assigned
```

---

# 🎫 Exit Ticket

After completing all measurements, answer in 3-5 sentences:

### What did I expect?

> [Student answer]

### What actually happened?

> [Student answer]

### What was the most important discrepancy or challenge?

> [Student answer]

### How did I prove the final circuit worked correctly?

> [Student answer]

### What principle will I carry into Week 2?

> [Student answer]