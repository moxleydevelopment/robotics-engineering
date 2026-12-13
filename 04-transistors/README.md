# Week 04 - Transistors as Electronic Switches

> **Course:** Robotics Engineering I  
> **Week:** 04  
> **Repository Folder:** `04-transistors/`  
> **Student:** [Student Name]  
> **Status:** 🟡 In Progress  
> **Started:** YYYY-MM-DD  
> **Completed:** Not Yet Completed  
> **Evidence Commit:** Not Yet Assigned

---

# 📋 Lab Overview

## Objective

The objective of this lab is to understand how a transistor can allow a low-power Raspberry Pi GPIO signal to control a separate electrical load path.

The student will build a **low-side NPN transistor switch** controlling an LED.

The system introduces the architecture:

```text
CONTROL PATH
=============

Python
   ↓
GPIO18
   ↓
Base Resistor
   ↓
Transistor Base


LOAD PATH
=========

Supply
   ↓
LED Resistor
   ↓
LED
   ↓
Transistor Collector
   ↓
Transistor Emitter
   ↓
Ground
```

The core engineering concept is:

> **The control signal and load-current path have different responsibilities.**

The Raspberry Pi GPIO controls the transistor.

The transistor switches the load path.

---

# 🎯 Learning Objectives

By completing this lab, I will be able to:

- [ ] Explain what a transistor is.
- [ ] Identify an NPN bipolar junction transistor.
- [ ] Explain Base, Collector, and Emitter.
- [ ] Identify the pins of the **actual transistor being used** from its datasheet.
- [ ] Explain transistor switching.
- [ ] Explain cutoff.
- [ ] Explain saturation.
- [ ] Explain why a GPIO control signal should not be confused with load power.
- [ ] Calculate approximate base current.
- [ ] Explain the purpose of a base resistor.
- [ ] Construct a low-side transistor switch.
- [ ] Control a transistor from Python.
- [ ] Measure base-emitter voltage.
- [ ] Measure collector-emitter voltage.
- [ ] Compare transistor OFF and ON states.
- [ ] Diagnose incorrect transistor wiring.
- [ ] Document transistor package identification.
- [ ] Prepare for higher-current load control in Week 5.

---

# 🧠 1. Why Transistors Matter in Robotics

So far, the course has used GPIO to control small indicator LEDs directly.

Robots eventually need to control devices such as:

```text
Motors
Relays
Solenoids
Higher-current lighting
Other actuators
```

These are not generally treated like a simple low-current GPIO indicator.

Instead, the architecture becomes:

```text
Computer / Controller
        ↓
    Control Signal
        ↓
   Driver / Switch
        ↓
      Load
```

A transistor is one component that can provide this switching function.

---

# 🔬 2. Bipolar Junction Transistor

This lab uses an **NPN bipolar junction transistor**, abbreviated:

```text
NPN BJT
```

The transistor has three terminals:

```text
Base
Collector
Emitter
```

abbreviated:

```text
B
C
E
```

---

# 3. Simplified Switching Model

For this lab, we will initially think of the transistor as an electronically controlled switch.

## OFF State

```text
Base not sufficiently driven
        ↓
Transistor OFF
        ↓
Collector-to-emitter load path does not conduct normally
        ↓
LED OFF
```

---

## ON State

```text
Base driven
    ↓
Transistor ON
    ↓
Collector-to-emitter load path conducts
    ↓
LED ON
```

This is a simplified switching model.

A transistor is not literally a mechanical switch, but this model is useful for the current experiment.

---

# 🔌 4. Base, Collector & Emitter

## Base

The Base is the control terminal in this BJT switching experiment.

Conceptually:

```text
GPIO18
   ↓
Base Resistor
   ↓
Base
```

---

## Collector

The Collector is connected to the switched load path.

Conceptually:

```text
Load
 ↓
Collector
```

---

## Emitter

The Emitter provides the low-side return toward ground in this circuit.

```text
Emitter
   ↓
Ground
```

---

# ⚠️ 5. Critical Datasheet Rule

> **DO NOT ASSUME THE TRANSISTOR PINOUT FROM ITS SHAPE.**

Do not use rules such as:

```text
"flat face toward me means..."
```

unless that orientation has been explicitly verified against the datasheet for the exact component and package being used.

Before inserting the transistor into the breadboard, identify:

```text
Manufacturer:
________________________

Part Number:
________________________

Package:
________________________

Datasheet:
________________________
```

Then determine:

```text
Pin / Lead 1 = __________________

Pin / Lead 2 = __________________

Pin / Lead 3 = __________________
```

Record the source used to determine the pinout.

---

# 📄 6. Transistor Identification Record

## Physical Component

Marking printed on transistor:

```text
____________________________________
```

Manufacturer, if known:

```text
____________________________________
```

Exact part number:

```text
____________________________________
```

Package:

```text
____________________________________
```

Datasheet URL:

```text
____________________________________
```

---

## Verified Pin Assignment

| Physical Lead / Pin | Datasheet Function | Verified |
|---|---|---|
| 1 | `[record from exact datasheet]` | ⬜ |
| 2 | `[record from exact datasheet]` | ⬜ |
| 3 | `[record from exact datasheet]` | ⬜ |

---

# 🖼️ 7. Datasheet Evidence

Create:

```text
diagrams/transistor-pinout-reference.png
```

This artifact should identify:

- part number
- package
- pin number
- Base
- Collector
- Emitter

Do not substitute a generic internet pinout for the exact component documentation.

---

# 💡 8. What Is a Low-Side Switch?

In a low-side switch, the transistor is positioned between the load and ground.

Conceptually:

```text
Supply
  │
  │
 Load
  │
  │
Collector
   │
  BJT
   │
Emitter
   │
  GND
```

The control path is:

```text
GPIO
  │
Base Resistor
  │
Base
```

---

# 📐 9. Week 4 Circuit Architecture

The Week 4 load remains a low-current LED.

```text
             LOAD PATH

             +3.3 V
                │
                │
             [220 Ω]
                │
                │
               LED
                │
                │
            Collector
                │
               BJT
                │
             Emitter
                │
                │
               GND


            CONTROL PATH

GPIO18 ─── [1 kΩ] ─── Base
```

> The diagram communicates circuit topology. The actual Base, Collector, and Emitter physical leads must come from the verified datasheet for the transistor in hand.

---

# 🛡️ 10. Safety Gate

> **DO NOT APPLY POWER UNTIL THE TRANSISTOR PINOUT IS VERIFIED.**

## Component Verification

- [ ] Exact transistor part number identified.
- [ ] Manufacturer identified where possible.
- [ ] Package identified.
- [ ] Datasheet obtained.
- [ ] Base pin verified.
- [ ] Collector pin verified.
- [ ] Emitter pin verified.

---

## Circuit Verification

- [ ] Raspberry Pi powered off before wiring.
- [ ] GPIO18 correctly identified.
- [ ] Physical header pin cross-checked.
- [ ] 1 kΩ base resistor installed.
- [ ] LED current-limiting resistor installed.
- [ ] LED polarity verified.
- [ ] Collector correctly connected to load path.
- [ ] Emitter correctly connected to ground.
- [ ] Base is not connected directly to GPIO without the intended resistor.
- [ ] No 5 V connection reaches GPIO.
- [ ] No motor connected.
- [ ] No relay connected.
- [ ] No inductive load connected.
- [ ] Circuit compared against schematic.
- [ ] Instructor/peer inspection performed if required.

---

# 📦 11. Bill of Materials

| Component | Qty | Value / Part | Purpose |
|---|---:|---|---|
| Raspberry Pi | 1 | [model] | Controller |
| Breadboard | 1 | Solderless | Circuit construction |
| NPN transistor | 1 | Exact part: `[record]` | Electronic switch |
| Base resistor | 1 | 1 kΩ | Base-current limiting |
| LED resistor | 1 | 220-330 Ω | LED current limiting |
| LED | 1 | [color/type] | Switched load |
| Jumper wires | Several | N/A | Connections |
| Digital multimeter | 1 | DC voltage/resistance | Verification |

---

# 🗺️ 12. Pin Mapping

| Function | BCM | Physical Pin | Direction |
|---|---:|---:|---|
| Transistor control | GPIO18 | 12 | Output |
| GND | N/A | `[record]` | Reference |

---

# 🔌 13. Transistor Connection Table

Do not complete the physical-lead column until the actual datasheet is checked.

| Function | Physical Transistor Lead | Connection |
|---|---|---|
| Base | `[datasheet]` | 1 kΩ resistor to GPIO18 |
| Collector | `[datasheet]` | LED load return |
| Emitter | `[datasheet]` | GND |

---

# 📐 14. Schematic Artifact

Create:

```text
diagrams/week04-bjt-switch-schematic.png
```

The schematic must include:

- Raspberry Pi GPIO18
- 1 kΩ base resistor
- transistor symbol
- B, C, and E labels
- load resistor
- LED
- supply
- ground

---

# 🔮 15. Predictions

Record predictions **before powering the finished circuit**.

## P01 - GPIO LOW

Command:

```text
GPIO18 = LOW
```

Predicted:

```text
Transistor = OFF
LED        = OFF
```

---

## P02 - GPIO HIGH

Command:

```text
GPIO18 = HIGH
```

Predicted:

```text
Transistor = ON
LED        = ON
```

---

# 🧮 16. Base-Current Prediction

The base resistor is:

```text
R_B = 1 kΩ
```

The GPIO HIGH level is nominally:

```text
V_GPIO ≈ 3.3 V
```

For a preliminary engineering estimate, if the base-emitter junction is approximately:

```text
V_BE ≈ 0.7 V
```

then the base-resistor voltage is approximately:

```text
V_RB ≈ 3.3 V - 0.7 V
```

```text
V_RB ≈ 2.6 V
```

Using Ohm's Law:

```text
I_B = V_RB / R_B
```

```text
I_B ≈ 2.6 V / 1000 Ω
```

```text
I_B ≈ 0.0026 A
```

```text
I_B ≈ 2.6 mA
```

This is a **prediction**, not a measured result.

---

# 📊 17. Prediction Table

| Parameter | OFF Prediction | ON Prediction |
|---|---:|---:|
| GPIO18 | ≈ 0 V | ≈ 3.3 V |
| LED | OFF | ON |
| Base-emitter voltage | `[predict]` | ≈ 0.7 V initial estimate |
| Collector-emitter voltage | `[predict]` | Low when driven into switching saturation |
| Estimated base current | ≈ 0 mA | ≈ 2.6 mA |

Actual values must be measured.

---

# 📁 18. Week 4 Repository Structure

Create:

```text
04-transistors/
│
├── README.md
│
├── src/
│   ├── transistor_switch.py
│   └── transistor_test_sequence.py
│
├── tests/
│   └── test-procedure.md
│
├── diagrams/
│   ├── week04-bjt-switch-schematic.png
│   └── transistor-pinout-reference.png
│
├── data/
│   └── transistor-measurements.csv
│
└── media/
    ├── bench-overview.jpg
    ├── transistor-closeup.jpg
    ├── led-off.jpg
    └── led-on.jpg
```

Create:

```bash
mkdir -p src tests diagrams data media
```

Create files:

```bash
touch src/transistor_switch.py
touch src/transistor_test_sequence.py
touch tests/test-procedure.md
touch data/transistor-measurements.csv
```

---

# 🔬 19. Phase A - Identify the Transistor

Before wiring:

1. Remove transistor from the breadboard.
2. Read the printed marking.
3. Record the marking.
4. Identify the manufacturer if possible.
5. Find the manufacturer datasheet.
6. Identify the package.
7. Find its pin diagram.
8. Record Base, Collector, and Emitter.
9. Add the source to the README.
10. Create the pinout-reference artifact.

Do not continue until complete.

---

# 🏗️ 20. Phase B - Build the Load Path

With power OFF:

Build:

```text
+3.3 V
   ↓
LED resistor
   ↓
LED
   ↓
Collector
   ↓
Transistor
   ↓
Emitter
   ↓
GND
```

Verify each connection against the schematic.

---

# 🏗️ 21. Phase C - Build the Control Path

Connect:

```text
GPIO18
   ↓
1 kΩ resistor
   ↓
Base
```

Trace the complete system:

```text
                 +3.3 V
                    │
                  LOAD
                    │
                    C
GPIO18 ── 1 kΩ ── B   NPN
                    E
                    │
                   GND
```

---

# 💻 22. Software Implementation

File:

```text
src/transistor_switch.py
```

Suggested implementation:

```python
from time import sleep

from gpiozero import OutputDevice


TRANSISTOR_PIN = 18

transistor = OutputDevice(
    TRANSISTOR_PIN,
    active_high=True,
    initial_value=False,
)


try:
    print("TRANSISTOR: OFF")
    transistor.off()
    sleep(2)

    print("TRANSISTOR: ON")
    transistor.on()
    sleep(2)

    print("TRANSISTOR: OFF")
    transistor.off()

finally:
    transistor.off()
    transistor.close()
```

---

# 🧠 23. Why `OutputDevice`?

In Week 2, the software controlled an LED directly:

```python
LED(25)
```

In Week 4, GPIO18 is not logically "the LED."

GPIO18 controls:

```text
Transistor control input
```

Therefore:

```python
OutputDevice(18)
```

communicates the abstraction more accurately.

The program is commanding:

```text
CONTROL OUTPUT
```

not directly modeling the load itself.

---

# ▶️ 24. Run the Switch

From:

```text
04-transistors/
```

run:

```bash
python src/transistor_switch.py
```

Expected terminal output:

```text
TRANSISTOR: OFF
TRANSISTOR: ON
TRANSISTOR: OFF
```

Expected physical behavior:

```text
LED OFF
  ↓
LED ON
  ↓
LED OFF
```

Actual:

```text
[record]
```

---

# 📏 25. Measurement Procedure

Measurements are taken relative to the circuit ground where applicable.

Record meter settings and probe locations.

> Avoid moving wiring while the circuit is powered.

---

# 26. Measure GPIO18

## OFF State

```text
GPIO18 = __________ V
```

## ON State

```text
GPIO18 = __________ V
```

---

# 27. Measure Base-Emitter Voltage

Measure:

```text
V_BE
```

Conceptually:

```text
Base
  ↕ meter
Emitter
```

---

## OFF

```text
V_BE_OFF = __________ V
```

## ON

```text
V_BE_ON = __________ V
```

---

# 28. Measure Collector-Emitter Voltage

Measure:

```text
V_CE
```

Conceptually:

```text
Collector
    ↕ meter
Emitter
```

---

## OFF

```text
V_CE_OFF = __________ V
```

## ON

```text
V_CE_ON = __________ V
```

---

# 🧮 29. Calculate Actual Base Current

A safer practical calculation is based on the voltage measured across the base resistor.

Measure the voltage across the 1 kΩ resistor while ON:

```text
V_RB = __________ V
```

Measure the actual resistor value with power removed:

```text
R_B = __________ Ω
```

Calculate:

```text
I_B = V_RB / R_B
```

Substitute:

```text
I_B = __________ / __________
```

Result:

```text
I_B = __________ A
```

Convert:

```text
I_B = __________ mA
```

---

# 📊 30. Measurement Dataset

Create:

```text
data/transistor-measurements.csv
```

Template:

```csv
test_id,state,gpio_v,vbe_v,vce_v,base_resistor_v,base_current_ma,led_state
T01,OFF,,,,,,OFF
T02,ON,,,,,,ON
T03,OFF,,,,,,OFF
```

Populate only with measured or calculated experimental values.

---

# 🧪 31. Test Procedure

## T01 - Power-On Default

### Purpose

Verify that the load begins in a safe OFF state.

### Expected

```text
GPIO18     = LOW
Transistor = OFF
LED        = OFF
```

### Actual

```text
[record]
```

### Status

```text
⬜ NOT RUN
```

---

# 32. T02 - Transistor ON

Command:

```python
transistor.on()
```

Expected:

```text
GPIO18 = HIGH
LED    = ON
```

Measure:

```text
GPIO18 = ________ V
V_BE   = ________ V
V_CE   = ________ V
```

Status:

```text
⬜ NOT RUN
```

---

# 33. T03 - Transistor OFF

Command:

```python
transistor.off()
```

Expected:

```text
GPIO18 = LOW
LED    = OFF
```

Measure:

```text
GPIO18 = ________ V
V_BE   = ________ V
V_CE   = ________ V
```

Status:

```text
⬜ NOT RUN
```

---

# 34. T04 - Repeatability

Repeat:

```text
OFF → ON → OFF
```

multiple times.

Expected:

- repeatable LED behavior
- repeatable measured states
- no program crash
- no unexpected heating

Actual:

```text
[record]
```

Status:

```text
⬜ NOT RUN
```

---

# 🧪 35. Compare OFF vs. ON

| Measurement | OFF | ON | Interpretation |
|---|---:|---:|---|
| GPIO18 | `[measure]` | `[measure]` | Control state |
| V_BE | `[measure]` | `[measure]` | Base-emitter behavior |
| V_CE | `[measure]` | `[measure]` | Switch state |
| LED | `[observe]` | `[observe]` | Load state |

---

# 🔬 36. Saturation Investigation

The experiment is intended to investigate operation of the BJT as a switch.

When sufficiently driven ON in this circuit, the transistor should exhibit a relatively small collector-emitter voltage compared with its OFF state.

Do not simply write:

```text
"The transistor saturated."
```

because the LED illuminated.

Support the conclusion with:

```text
V_CE measurement
```

and compare the measured condition against the relevant device datasheet and the actual load/base-current conditions.

---

# 🐞 37. Intentional Safe Fault

Use a safe, low-energy diagnostic fault.

Recommended:

> With power removed, disconnect the **base resistor from GPIO18**.

Then restore power and run the switching program.

---

## Prediction

Before performing the fault:

> [What do you expect?]

---

## Terminal Behavior

Does the Python application still print:

```text
TRANSISTOR: ON
```

?

```text
YES / NO
```

---

## Physical Behavior

Does the LED turn on?

```text
YES / NO
```

---

# 🔍 38. Diagnostic Reasoning

This demonstrates an important principle:

```text
Software command
      ≠
Proof of physical actuation
```

The terminal can report:

```text
TRANSISTOR: ON
```

while the electrical control path is physically broken.

---

## Layer 1 - Software

Question:

```text
Did the application execute?
```

Evidence:

```text
[record]
```

---

## Layer 2 - GPIO

Measure:

```text
GPIO18 = __________ V
```

Conclusion:

```text
[record]
```

---

## Layer 3 - Base Path

Power off.

Inspect:

```text
GPIO18
   ↓
1 kΩ
   ↓
Base
```

Result:

```text
[record]
```

---

## Layer 4 - Load Path

Inspect:

```text
Supply
  ↓
LED resistor
  ↓
LED
  ↓
Collector
  ↓
Emitter
  ↓
Ground
```

Result:

```text
[record]
```

---

## Root Cause

```text
[verified root cause]
```

---

# 🔧 39. Resolution

Correction:

```text
[record]
```

Retest:

```text
T02 - Transistor ON
```

Result:

```text
⬜ NOT RUN
```

Then repeat:

```text
T03 - Transistor OFF
```

Result:

```text
⬜ NOT RUN
```

---

# 📷 40. Required Evidence

Store:

```text
media/bench-overview.jpg
media/transistor-closeup.jpg
media/led-off.jpg
media/led-on.jpg
```

---

## Transistor Close-Up

The image should make it possible to compare the component orientation against:

```text
diagrams/transistor-pinout-reference.png
```

---

## Bench Overview

The photograph should show:

- Raspberry Pi
- GPIO18 connection
- base resistor
- transistor
- load resistor
- LED
- common ground
- overall circuit layout

---

# 📊 41. Test Summary

| Test | Requirement | Status | Evidence |
|---|---|---|---|
| T01 | Safe OFF startup | ⬜ | Photo / measurement |
| T02 | GPIO-driven ON | ⬜ | CSV + LED photo |
| T03 | GPIO-driven OFF | ⬜ | CSV + LED photo |
| T04 | Repeatability | ⬜ | Test log |
| T05 | Safe fault detected | ⬜ | Diagnostic record |
| T06 | Fault recovered | ⬜ | Retest |

---

# 📈 42. Expected vs. Actual Analysis

| Parameter | Prediction | Actual | Difference / Observation |
|---|---:|---:|---|
| GPIO OFF | ≈ 0 V | `[measure]` | `[analyze]` |
| GPIO ON | ≈ 3.3 V | `[measure]` | `[analyze]` |
| V_BE ON | ≈ 0.7 V initial estimate | `[measure]` | `[analyze]` |
| Base current | ≈ 2.6 mA initial estimate | `[calculate]` | `[analyze]` |
| V_CE OFF | `[predict]` | `[measure]` | `[analyze]` |
| V_CE ON | Low relative to OFF | `[measure]` | `[analyze]` |

---

# 🧠 43. Analysis Questions

## 1. Why did the GPIO not directly power the load path in this design?

> [Student answer]

---

## 2. What happened to V_CE when the transistor transitioned ON?

> [Student answer supported by measurement.]

---

## 3. What happened to V_BE?

> [Student answer supported by measurement.]

---

## 4. How close was calculated base current to the pre-lab prediction?

```text
Predicted = __________ mA
Actual    = __________ mA
Difference = _________ mA
```

Explain:

> [Student analysis]

---

## 5. Which path carried the control signal?

> [Student answer]

---

## 6. Which path supplied the LED load current?

> [Student answer]

---

# 🚀 44. Improvement

Select at least one evidence-based improvement.

Possibilities:

```text
Improve wire color conventions
Improve transistor pin labeling
Refactor software configuration
Add measurement test points
Improve error/cleanup behavior
Improve diagram labels
```

---

## Improvement Selected

```text
[record]
```

## Why?

> [Student explanation]

## Before

```text
[record]
```

## After

```text
[record]
```

## Verification

```text
[Test ID]
```

---

# 🎓 45. Lessons Learned

## Electronics

> [What did this experiment teach about transistor switching?]

---

## Control vs. Power

> [Explain the distinction between the GPIO control path and the load-current path.]

---

## Datasheets

> [Why was the actual package pinout verified instead of assumed?]

---

## Measurement

> [What did V_BE and V_CE reveal that simply watching the LED could not?]

---

## Software

> [Why was `OutputDevice` a reasonable abstraction?]

---

## Debugging

> [What did the disconnected-base fault demonstrate?]

---

## Robotics

> [How does this architecture prepare the system to control larger loads later?]

---

# 🧠 46. Knowledge Check

## Question 1

What are the three terminals of a BJT?

### Answer

```text
Base
Collector
Emitter
```

---

## Question 2

What role does the Base play in this switching circuit?

### Answer

> The Base is the transistor control terminal. Current through the GPIO/base-resistor path controls the transistor's switching state.

---

## Question 3

Why is there a resistor between GPIO18 and the Base?

### Answer

> The resistor limits current in the GPIO-to-base control path.

---

## Question 4

What is a low-side switch?

### Answer

> A switching topology in which the switching device is located between the load and the circuit return/ground.

---

## Question 5

Why shouldn't the student determine the transistor pinout solely by looking at the flat face?

### Answer

> The physical lead assignment depends on the actual device and package. It must be verified against the datasheet for the exact component being used.

---

## Question 6

If Python prints:

```text
TRANSISTOR: ON
```

but the LED remains dark, has Python proven that the transistor is physically ON?

### Answer

> No. The terminal output proves that the software reached that command path. The GPIO voltage, base connection, transistor orientation, load path, and component behavior still need to be verified.

---

## Question 7

Why measure V_CE?

### Answer

> The collector-emitter voltage provides electrical evidence of how the transistor is behaving as a switch and allows ON and OFF conditions to be compared quantitatively.

---

## Question 8

Why measure V_BE?

### Answer

> Measuring the base-emitter voltage provides evidence about the electrical condition of the transistor's control junction when the device is being driven.

---

## Question 9

What happens between Week 4 and Week 5?

### Answer

> Week 4 establishes transistor switching using a low-current LED load. Week 5 applies the control/load separation concept to an inductive DC motor circuit with the additional protection and power considerations required by that load.

---

# 🗂️ 47. Required Artifact Checklist

## Artifact 01 - README

- [x] Objectives created.
- [x] Theory created.
- [ ] Experimental fields completed.

## Artifact 02 - Circuit Schematic

- [ ] `diagrams/week04-bjt-switch-schematic.png`

## Artifact 03 - Pin / Wiring Documentation

- [x] GPIO18 documented.
- [ ] Exact transistor pinout documented.
- [ ] Datasheet evidence stored.

## Artifact 04 - Python Source

- [ ] `src/transistor_switch.py`
- [ ] `src/transistor_test_sequence.py`
- [ ] Software executes successfully.

## Artifact 05 - Bench Evidence

- [ ] `media/bench-overview.jpg`
- [ ] `media/transistor-closeup.jpg`
- [ ] `media/led-off.jpg`
- [ ] `media/led-on.jpg`

## Artifact 06 - Test Procedure

- [ ] Test procedure completed.

## Artifact 07 - Test Results

- [ ] GPIO voltage recorded.
- [ ] V_BE recorded.
- [ ] V_CE recorded.
- [ ] Base-resistor voltage recorded.
- [ ] Base current calculated.
- [ ] `data/transistor-measurements.csv` completed.

## Artifact 08 - Problems Encountered

- [ ] Intentional safe fault recorded.
- [ ] Unexpected issues recorded.

## Artifact 09 - Root Cause & Resolution

- [ ] Diagnostic hypotheses documented.
- [ ] Root cause verified.
- [ ] Correction implemented.
- [ ] Failed test repeated.

## Artifact 10 - Lessons Learned

- [ ] Transistor lesson documented.
- [ ] Datasheet lesson documented.
- [ ] Debugging lesson documented.
- [ ] Robotics lesson documented.

---

# ✅ 48. Definition of Done

Week 4 is complete only when:

```text
[ ] Exact transistor identified
[ ] Manufacturer identified where possible
[ ] Package identified
[ ] Datasheet obtained
[ ] Base pin verified
[ ] Collector pin verified
[ ] Emitter pin verified
[ ] Pinout artifact created
[ ] GPIO18 identified
[ ] Base resistor installed
[ ] LED current-limiting resistor installed
[ ] Schematic completed
[ ] Control path explained
[ ] Load path explained
[ ] Base-current prediction completed
[ ] Circuit built
[ ] Python control completed
[ ] Safe startup OFF verified
[ ] Transistor ON tested
[ ] Transistor OFF tested
[ ] GPIO voltage measured
[ ] V_BE measured
[ ] V_CE measured
[ ] Base-resistor voltage measured
[ ] Actual base current calculated
[ ] ON vs OFF measurements compared
[ ] Intentional safe fault introduced
[ ] Fault diagnosed
[ ] Fault corrected
[ ] Failed test rerun
[ ] Measurement CSV completed
[ ] Bench evidence captured
[ ] Analysis completed
[ ] Lessons learned completed
[ ] Knowledge check completed
[ ] README reviewed
[ ] Git evidence committed
[ ] Changes pushed
```

---

# 🌿 49. Git Evidence

Check repository status:

```bash
git status
```

Review Week 4:

```bash
git diff -- 04-transistors/
```

Stage Week 4:

```bash
git add 04-transistors/
```

Review staged evidence:

```bash
git diff --cached
```

Commit:

```bash
git commit -m "feat(transistors): complete week 4 bjt switching lab"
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
[commit hash]
```

---

# 📚 50. Sources

## Exact Transistor Manufacturer Datasheet

**Part:** `[record exact part number]`

**Manufacturer:** `[record]`

**Package:** `[record]`

**URL:**

```text
[exact manufacturer datasheet URL]
```

Used for:

- Base pin
- Collector pin
- Emitter pin
- Device ratings
- Switching characteristics

---

## Raspberry Pi Hardware Documentation

Used for:

- GPIO HIGH/LOW behavior
- GPIO electrical safety
- GPIO vs. higher-current load distinction

```text
https://www.raspberrypi.com/documentation/computers/raspberry-pi.html
```

---

# 🏁 51. Lab Completion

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

After completing Week 4, answer:

## 1. What did I predict?

> [Student answer]

## 2. What actually happened?

> [Student answer]

## 3. What did V_BE tell me?

> [Student answer supported by measurement.]

## 4. What did V_CE tell me?

> [Student answer supported by measurement.]

## 5. How much base current did I calculate from the actual measurements?

> [Student calculation]

## 6. What was the most important failure or discrepancy?

> [Student answer]

## 7. How did I verify the correction?

> [Student answer with Test ID and evidence.]

## 8. Why should a robot use a driver/switch stage rather than treating every load like an LED attached directly to GPIO?

> [Student answer]

## 9. What principle will I carry into Week 5?

> [Student answer]