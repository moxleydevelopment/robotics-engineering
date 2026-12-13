# Week 05 - Inductive Loads & Protected DC Motor Control

> **Course:** Robotics Engineering I  
> **Week:** 05  
> **Repository Folder:** `05-dc-motor/`  
> **Student:** [Student Name]  
> **Status:** 🟡 In Progress  
> **Started:** YYYY-MM-DD  
> **Completed:** Not Yet Completed  
> **Evidence Commit:** Not Yet Assigned

---

# 📋 Lab Overview

## Objective

The objective of this lab is to safely control a small DC motor as an **inductive load** using a Raspberry Pi control signal, an appropriate switching/driver stage, a separate motor power path, and flyback protection.

This lab extends the control/load separation introduced in Week 4.

Week 4:

```text
GPIO
 ↓
Transistor
 ↓
LED
```

Week 5:

```text
                    MOTOR POWER PATH

External Supply
       ↓
     DC Motor
       ↓
 Switching Device
       ↓
      Ground


                    CONTROL PATH

Raspberry Pi
     ↓
   GPIO18
     ↓
Driver / Switching Stage


                  PROTECTION PATH

        Motor Terminal
             ↕
        Flyback Diode
```

The Raspberry Pi will **command** the motor circuit.

The Raspberry Pi GPIO will **not directly power the motor**.

---

# 🎯 Learning Objectives

By completing this lab, I will be able to:

- [ ] Explain why a motor is an inductive load.
- [ ] Explain inductance at an introductory level.
- [ ] Explain why turning an inductive load OFF can create a voltage transient.
- [ ] Explain the purpose of a flyback diode.
- [ ] Identify the cathode of a 1N4007.
- [ ] Explain why the flyback diode is reverse-biased during normal motor operation.
- [ ] Explain the difference between motor power and GPIO control.
- [ ] Explain why a motor should not be powered directly from GPIO.
- [ ] Explain the purpose of a common signal reference.
- [ ] Verify switching-device suitability before construction.
- [ ] Identify motor supply requirements.
- [ ] Explain startup/inrush behavior.
- [ ] Build a protected low-side motor-control circuit when the selected components are verified as suitable.
- [ ] Control the motor from Python.
- [ ] Measure motor-supply voltage during startup.
- [ ] Detect power instability.
- [ ] Shut the system down safely.
- [ ] Explain why real UAV brushless-motor systems use ESCs rather than Raspberry Pi GPIO for motor power.

---

# ⚠️ 1. Critical Lab Safety Rule

> **NO PROPELLER, FAN BLADE, WHEEL, GEAR, OR OTHER ROTATING ATTACHMENT IS USED DURING THIS LAB.**

The motor must remain:

```text
PROP-FREE
```

and:

```text
UNLOADED
```

unless an instructor-approved low-energy mechanical fixture is explicitly part of the lab.

Do not hold the motor or rotating shaft with fingers while it is energized.

Secure the motor so it cannot roll, twist, pull wiring loose, or leave the work surface.

---

# 🧠 2. Why a Motor Is Different From an LED

An LED behaves primarily as an electronic semiconductor load.

A DC motor contains windings.

Conceptually:

```text
Electrical Energy
       ↓
Magnetic Field
       ↓
Mechanical Rotation
```

The motor winding behaves as an **inductive load**.

That creates additional engineering considerations:

```text
Startup current
Inductive energy
Switching transients
Mechanical movement
Electrical noise
Power-supply stability
```

---

# 🌀 3. Inductance

When current flows through a motor winding, energy is stored in its magnetic field.

Conceptually:

```text
Current
   ↓
Motor Winding
   ↓
Magnetic Field
```

The important Week 5 principle is:

> Current through an inductive load cannot be treated as though its stored magnetic energy simply disappears when the switching device turns OFF.

That energy needs a controlled path.

---

# ⚡ 4. Switching an Inductive Load

Suppose the transistor/driver is ON:

```text
+Motor Supply
      │
      │
    Motor
      │
      │
   Switch
      │
     GND
```

Current flows through the motor winding.

Then the driver suddenly turns OFF.

The collapsing magnetic field can create a voltage transient.

That transient must not be allowed to stress the switching circuit unnecessarily.

---

# 🛡️ 5. Flyback Protection

A flyback diode provides a current path associated with the inductive energy when the switch turns OFF.

Conceptually:

```text
         +V MOTOR
            │
            ├────────────┐
            │            │
          MOTOR          │
            │            │
            │           |<|
            │         FLYBACK
            │          DIODE
            │            │
            └────────────┘
            │
         SWITCH
            │
           GND
```

The diode is installed so it is **reverse biased during normal powered operation**.

For the Week 5 topology:

```text
Diode cathode
      ↓
Motor + / Supply +
```

and:

```text
Diode anode
      ↓
Motor switched side / driver collector-drain side
```

---

# ➖ 6. Identifying the Diode Cathode

For the axial 1N4007 used in this curriculum:

```text
Band = Cathode
```

Before installation, identify:

```text
Cathode = __________________
Anode   = __________________
```

Do not install the diode until polarity has been verified.

---

# 🔌 7. Control Path vs. Motor Power Path

This distinction is mandatory.

## Control Path

```text
Raspberry Pi
     ↓
   GPIO18
     ↓
Driver Input
```

This is a **signal path**.

---

## Motor Power Path

```text
External Motor Supply
         ↓
       Motor
         ↓
 Switching Device
         ↓
       Ground
```

This is the **load-power path**.

The motor does not obtain operating power directly from GPIO18.

---

# 🌎 8. Common Ground / Common Reference

When the Raspberry Pi control signal and an externally powered transistor/driver circuit are not galvanically isolated, they normally require the same reference for the control voltage.

Conceptually:

```text
 Raspberry Pi GND
        │
        ├────────────── Common Reference
        │
 Motor Supply GND
        │
    Driver Return
```

Without the intended common reference, the driver input may not see the Raspberry Pi control signal relative to the expected voltage reference.

---

# 🚨 9. Component-Suitability Gate

> **THIS GATE MUST PASS BEFORE THE MOTOR IS CONNECTED TO A SWITCHING DEVICE.**

Do not assume:

```text
"It worked for the LED, so it will work for the motor."
```

The motor and switching device must be checked.

---

## 9.1 Motor Identification

Motor source/kit:

```text
________________________________
```

Motor marking:

```text
________________________________
```

Nominal voltage:

```text
________________________________ V
```

Motor documentation/source:

```text
________________________________
```

No-load current, if documented:

```text
________________________________ mA
```

Stall/startup current, if documented:

```text
________________________________ mA/A
```

If specifications cannot be obtained:

```text
[ ] STOP
[ ] Seek instructor review before selecting the driver
```

---

# 10. Switching Device Identification

Device type:

```text
NPN BJT / MOSFET / DRIVER MODULE
```

Manufacturer:

```text
________________________________
```

Part number:

```text
________________________________
```

Package:

```text
________________________________
```

Datasheet:

```text
________________________________
```

---

## Driver Ratings

From the actual datasheet:

```text
Maximum relevant voltage rating:
____________________

Maximum relevant current rating:
____________________

Power / thermal limits:
____________________

Test conditions:
____________________
```

---

# ⚠️ 11. Maximum Rating Is Not a Design Target

Do not write:

```text
Motor current < transistor absolute maximum rating
therefore circuit is safe.
```

That is insufficient engineering analysis.

Consider:

- startup/stall current
- transistor/driver operating region
- required drive current or gate voltage
- voltage drop
- power dissipation
- thermal conditions
- duration
- manufacturer test conditions
- margin

The lab may not proceed until the selected driver has been verified as appropriate for the actual motor.

---

# 📋 12. Driver Suitability Record

| Parameter | Motor Requirement | Driver Capability | Margin / Assessment |
|---|---:|---:|---|
| Supply voltage | `[record]` | `[record]` | `[analyze]` |
| No-load current | `[record]` | `[record]` | `[analyze]` |
| Startup/stall current | `[record]` | `[record]` | `[analyze]` |
| Driver voltage rating | N/A | `[record]` | `[analyze]` |
| Driver current rating | `[compare]` | `[record]` | `[analyze]` |
| Power/thermal | `[analyze]` | `[record]` | `[analyze]` |

### Decision

```text
⬜ DRIVER SUITABLE
⬜ DRIVER NOT SUITABLE
⬜ MORE INFORMATION REQUIRED
```

Approved driver:

```text
________________________________
```

---

# 📦 13. Bill of Materials

## Required Hardware

| Component | Qty | Purpose |
|---|---:|---|
| Raspberry Pi | 1 | Controller |
| Solderless breadboard | 1 | Circuit assembly |
| Small DC motor | 1 | Inductive load |
| Verified switching device/driver | 1 | Motor switching |
| Base/gate/input resistor if required | 1 | Driver interface |
| 1N4007 or verified protection diode | 1 | Flyback protection |
| External motor supply | 1 | Motor power |
| Jumper wires | Several | Connections |
| Digital multimeter | 1 | Electrical measurements |

---

## Prohibited in This Lab

```text
❌ Propeller
❌ Fan blade
❌ Flight prop
❌ High-energy rotating attachment
```

---

# 🔎 14. Diode Verification

Part number:

```text
________________________________
```

Marking:

```text
________________________________
```

Datasheet:

```text
________________________________
```

Band identified:

```text
YES / NO
```

Band represents:

```text
CATHODE
```

Draw the physical orientation here:

```text
Motor +                         Switched Motor -
   │                                  │
   │                                  │
   └──────── Cathode |<| Anode ───────┘
```

---

# 📐 15. System Architecture

Create:

```text
diagrams/week05-motor-system-architecture.png
```

The diagram should distinguish:

```text
SOFTWARE
   │
   ↓
GPIO CONTROL
   │
   ↓
DRIVER
   │
   ↓
MOTOR POWER PATH
```

and:

```text
FLYBACK PROTECTION PATH
```

---

# 📐 16. Circuit Schematic

Create:

```text
diagrams/week05-motor-driver-schematic.png
```

Generic topology:

```text
                 +V MOTOR
                    │
                    │
              ┌──── MOTOR ────┐
              │               │
              │             CATHODE
              │               │
              │            1N4007
              │               │
              │              ANODE
              │               │
              └──────●────────┘
                     │
               SWITCHING DEVICE
                     │
                     │
 MOTOR GND ──────────●
                     │
                     │
                PI GND
```

Control:

```text
GPIO18
   │
[interface resistor]
   │
Driver Control
```

Adapt the schematic to the **actual verified driver**.

---

# 🔌 17. Pin & Wiring Table

| Source | Destination | Purpose |
|---|---|---|
| GPIO18 | Driver control through required interface | Motor command |
| Pi GND | Common reference | Control reference |
| Motor supply + | Motor terminal 1 | Motor power |
| Motor terminal 2 | Driver switched node | Load switching |
| Driver return | Motor-supply GND | Load return |
| 1N4007 cathode | Motor supply + | Flyback diode |
| 1N4007 anode | Switched motor node | Flyback diode |

---

# 🛡️ 18. Pre-Power Safety Gate

> **DO NOT POWER THE MOTOR CIRCUIT UNTIL EVERY ITEM IS COMPLETE.**

## Mechanical

- [ ] No propeller attached.
- [ ] No fan blade attached.
- [ ] No wheel/gear attached unless specifically approved.
- [ ] Motor secured.
- [ ] Shaft has clearance.
- [ ] Loose wires cannot enter rotating shaft.

---

## Electrical

- [ ] Motor voltage verified.
- [ ] Motor-current requirement reviewed.
- [ ] Driver suitability verified.
- [ ] Driver exact pinout verified.
- [ ] Driver installed correctly.
- [ ] Motor uses external supply.
- [ ] GPIO does not directly power motor.
- [ ] Flyback diode installed.
- [ ] Diode cathode connected to motor positive.
- [ ] Diode anode connected to switched motor side.
- [ ] Common reference verified where required.
- [ ] Supply polarity verified.
- [ ] No short between supply and GND.
- [ ] GPIO18 correctly identified.
- [ ] Instructor/peer review complete if required.

---

# 📏 19. Power-Off Continuity Checks

With all power disconnected:

Check for an unintended direct short:

```text
Motor Supply + → Motor Supply GND
```

Result:

```text
________________________________
```

Check common reference:

```text
Pi GND → Driver/Motor GND
```

Result:

```text
________________________________
```

Check diode orientation:

```text
Cathode → +V MOTOR
Anode   → switched motor node
```

Result:

```text
________________________________
```

---

# 🔮 20. Predictions

Record these BEFORE energizing the motor.

## P01 - Startup

When the software starts:

```text
Motor = OFF
```

---

## P02 - GPIO LOW

```text
GPIO18 = LOW
Driver = OFF
Motor  = OFF
```

---

## P03 - GPIO HIGH

```text
GPIO18 = HIGH
Driver = ON
Motor  = RUN
```

---

## P04 - Return LOW

```text
GPIO18 = LOW
Driver = OFF
Motor  = STOP
```

---

## P05 - Supply Startup Behavior

Prediction:

> When the motor starts, I expect the motor supply voltage to ____________________________.

Reason:

> __________________________________________________________.

---

# 📊 21. Predicted Measurements

| Measurement | Prediction |
|---|---|
| GPIO18 OFF | ≈ 0 V |
| GPIO18 ON | ≈ 3.3 V |
| Motor supply OFF/no load | `[record]` |
| Motor supply during startup | `[predict]` |
| Motor supply while running | `[predict]` |
| Motor state at software start | OFF |

---

# 📁 22. Week 5 Repository Structure

Create:

```text
05-dc-motor/
│
├── README.md
│
├── src/
│   ├── motor_on_off.py
│   └── motor_cycle_test.py
│
├── tests/
│   └── test-procedure.md
│
├── diagrams/
│   ├── week05-motor-system-architecture.png
│   └── week05-motor-driver-schematic.png
│
├── datasheets/
│   ├── motor-reference.md
│   ├── driver-reference.md
│   └── diode-reference.md
│
├── data/
│   └── motor-measurements.csv
│
└── media/
    ├── bench-overview.jpg
    ├── flyback-diode-closeup.jpg
    ├── motor-off.jpg
    └── motor-running.jpg
```

Create:

```bash
mkdir -p src tests diagrams datasheets data media
```

Create files:

```bash
touch src/motor_on_off.py
touch src/motor_cycle_test.py
touch tests/test-procedure.md
touch datasheets/motor-reference.md
touch datasheets/driver-reference.md
touch datasheets/diode-reference.md
touch data/motor-measurements.csv
```

---

# 💻 23. Software Design

The program must default to:

```text
MOTOR OFF
```

The control program should not start with the motor energized.

Generic structure:

```text
Start
  ↓
Create driver output OFF
  ↓
Wait
  ↓
Motor ON
  ↓
Wait
  ↓
Motor OFF
  ↓
Cleanup
```

---

# 💻 24. Motor ON/OFF Application

File:

```text
src/motor_on_off.py
```

Adapt the software abstraction to the verified driver.

For a simple active-HIGH GPIO-controlled switch:

```python
from time import sleep

from gpiozero import OutputDevice


MOTOR_CONTROL_PIN = 18

motor_switch = OutputDevice(
    MOTOR_CONTROL_PIN,
    active_high=True,
    initial_value=False,
)


try:
    print("MOTOR: OFF")
    motor_switch.off()
    sleep(2)

    print("MOTOR: ON")
    motor_switch.on()
    sleep(2)

    print("MOTOR: OFF")
    motor_switch.off()

finally:
    motor_switch.off()
    motor_switch.close()
```

> This software snippet describes the GPIO control behavior. It does **not** establish that any particular transistor or driver is electrically suitable for the motor.

---

# ▶️ 25. First Powered Test

Before running:

```text
[ ] Safety Gate PASS
[ ] Driver Suitability PASS
[ ] No Propeller PASS
[ ] Diode Orientation PASS
```

Run:

```bash
python src/motor_on_off.py
```

Observe from a safe position.

Expected:

```text
MOTOR: OFF
     ↓
Motor stopped

MOTOR: ON
     ↓
Motor rotates

MOTOR: OFF
     ↓
Motor stops
```

---

# 🚨 26. Immediate Stop Conditions

Immediately disable motor power if any of the following occur:

```text
Unexpected heating
Smoke
Burning odor
Driver discoloration
Supply shutdown
Raspberry Pi reset
Unexpected continuous running
Loose motor
Loose wiring near shaft
Unexpected electrical noise causing instability
```

If any occur:

1. Disable motor power.
2. Do not repeatedly retry.
3. Document the symptom.
4. Diagnose before continuing.

---

# 🧪 27. T01 - Safe Startup

### Purpose

Verify that application initialization does not command motor motion.

### Expected

```text
Program starts
Motor remains OFF
```

### Actual

```text
________________________________
```

### Status

```text
⬜ NOT RUN
```

---

# 🧪 28. T02 - Motor ON

### Action

Command:

```python
motor_switch.on()
```

### Expected

```text
Motor begins rotating
```

### Actual

```text
________________________________
```

### Status

```text
⬜ NOT RUN
```

---

# 🧪 29. T03 - Motor OFF

### Action

Command:

```python
motor_switch.off()
```

### Expected

```text
Motor stops
```

### Actual

```text
________________________________
```

### Status

```text
⬜ NOT RUN
```

---

# 🔁 30. T04 - ON/OFF Cycle Test

Perform a limited controlled sequence:

```text
OFF
 ↓
ON
 ↓
OFF
```

Record each result.

| Cycle | ON Success? | OFF Success? | Unexpected Behavior |
|---:|---|---|---|
| 1 | `[record]` | `[record]` | `[record]` |
| 2 | `[record]` | `[record]` | `[record]` |
| 3 | `[record]` | `[record]` | `[record]` |

---

# 📏 31. Motor Supply Measurement

Measure the motor supply at:

```text
Supply + ↔ Supply GND
```

before startup:

```text
V_IDLE = __________ V
```

during motor startup:

```text
V_START = __________ V
```

while running:

```text
V_RUN = __________ V
```

after motor stops:

```text
V_STOP = __________ V
```

---

# 📉 32. Supply Voltage Dip

Calculate:

```text
ΔV_START = V_IDLE - V_START
```

Substitute:

```text
ΔV_START = __________ - __________
```

Result:

```text
ΔV_START = __________ V
```

Percentage change:

```text
% Dip = (ΔV_START / V_IDLE) × 100
```

```text
% Dip = __________ %
```

---

# 📊 33. Measurement Dataset

Create:

```text
data/motor-measurements.csv
```

Template:

```csv
test_id,state,gpio_v,motor_supply_v,motor_state,pi_stable,driver_temp_observation,notes
T01,STARTUP,,,OFF,,,
T02,ON,,,RUNNING,,,
T03,OFF,,,STOPPED,,,
T04,ON,,,RUNNING,,,
T04,OFF,,,STOPPED,,,
```

Only enter experimentally obtained observations.

---

# 🌡️ 34. Driver Observation

Do not touch a questionable component to determine whether it is overheating.

Record observations such as:

```text
No visible change
Unexpected odor
Supply shutdown
Thermal measurement if suitable instrument available
```

Driver observation:

```text
________________________________
```

---

# 🛡️ 35. Flyback Protection Inspection

After successful testing and with power removed:

Photograph:

```text
media/flyback-diode-closeup.jpg
```

The image should visibly document:

```text
Cathode band → motor supply +
Anode        → switched motor terminal
```

---

# 🐞 36. Diagnostic Exercise

Do **not** intentionally remove the flyback diode while repeatedly switching the real motor.

Instead, use a safe diagnostic fault that does not deliberately eliminate protective circuitry.

Recommended fault:

> With all power removed, disconnect the **GPIO18 control jumper** from the driver's input.

Then restore the normal wiring/power procedure and run the application.

---

# 🔮 37. Fault Prediction

Before performing the diagnostic fault:

### Software

I predict the terminal will:

> ________________________________________________

### Motor

I predict the motor will:

> ________________________________________________

### Why?

> ________________________________________________

---

# 🔍 38. Fault Diagnosis

## Layer 1 - Software

Does Python execute?

```text
YES / NO
```

Evidence:

```text
________________________________
```

---

## Layer 2 - GPIO

Measure GPIO18 relative to Pi GND.

```text
GPIO18 OFF = __________ V
GPIO18 ON  = __________ V
```

---

## Layer 3 - Driver Input

Is the GPIO signal physically connected to the driver's control input?

```text
YES / NO
```

---

## Layer 4 - Motor Power

Is the external motor supply present?

```text
YES / NO
```

Measured:

```text
__________ V
```

---

## Layer 5 - Protection

Is the flyback diode still installed correctly?

```text
YES / NO
```

---

## Root Cause

```text
________________________________
```

---

# 🔧 39. Resolution

Correct:

```text
________________________________
```

Repeat:

```text
T02 - Motor ON
```

Status:

```text
⬜ NOT RUN
```

Repeat:

```text
T03 - Motor OFF
```

Status:

```text
⬜ NOT RUN
```

---

# 🧠 40. Why We Did NOT Remove the Flyback Diode as a Fault

Engineering testing does not require deliberately defeating a known protection mechanism when the same diagnostic skill can be tested safely another way.

The flyback diode is:

```text
Protection
```

not:

```text
Optional behavior to disable for demonstration
```

This distinction will become increasingly important as the systems become more powerful.

---

# ✈️ 41. Robotics Milestone - Why a Flight Controller Does Not Power a Brushless Motor

Write an engineering note explaining the architecture:

```text
Flight Controller
      ↓
Command / Control
      ↓
ESC
      ↓
Motor Power Switching
      ↓
Brushless Motor
```

Answer:

### 1. What is the control system responsible for?

> [Student answer]

### 2. What is the motor-power stage responsible for?

> [Student answer]

### 3. Why should these responsibilities be separated?

> [Student answer]

This is a conceptual milestone.

Do not connect a flight motor or ESC during Week 5.

---

# 📷 42. Required Evidence

Store:

```text
media/bench-overview.jpg
media/flyback-diode-closeup.jpg
media/motor-off.jpg
media/motor-running.jpg
```

Optional:

```text
media/motor-cycle-demo.mp4
```

---

# 📊 43. Test Summary

| Test | Requirement | Status | Evidence |
|---|---|---|---|
| T01 | Safe startup OFF | ⬜ | Observation/log |
| T02 | Motor ON commanded | ⬜ | Photo/data |
| T03 | Motor OFF commanded | ⬜ | Photo/data |
| T04 | Repeatable cycles | ⬜ | Test table |
| T05 | Pi remains stable | ⬜ | Observation |
| T06 | Motor supply measured | ⬜ | CSV |
| T07 | Flyback orientation verified | ⬜ | Close-up photo |
| T08 | Safe fault diagnosed | ⬜ | Diagnostic record |
| T09 | Fault corrected and retested | ⬜ | Retest |

---

# 📈 44. Expected vs. Actual Analysis

| Parameter | Prediction | Actual | Difference / Observation |
|---|---:|---:|---|
| GPIO18 OFF | ≈ 0 V | `[measure]` | `[analyze]` |
| GPIO18 ON | ≈ 3.3 V | `[measure]` | `[analyze]` |
| Motor supply idle | `[predict]` | `[measure]` | `[analyze]` |
| Motor supply startup | `[predict]` | `[measure]` | `[analyze]` |
| Motor supply running | `[predict]` | `[measure]` | `[analyze]` |
| Startup voltage dip | `[predict]` | `[calculate]` | `[analyze]` |

---

# 🧠 45. Analysis Questions

## Question 1

Why is the DC motor not connected directly to GPIO18?

> [Student answer]

---

## Question 2

What makes the motor an inductive load?

> [Student answer]

---

## Question 3

What is the purpose of the flyback diode?

> [Student answer]

---

## Question 4

Why is the flyback diode reverse-biased during normal motor operation?

> [Student answer]

---

## Question 5

Which end of the 1N4007 is the cathode?

> [Student answer]

---

## Question 6

Why is a common electrical reference required for the selected non-isolated control topology?

> [Student answer]

---

## Question 7

What happened to the motor supply during startup?

```text
Idle:    __________ V
Startup: __________ V
Change:  __________ V
```

Explain:

> [Student answer]

---

## Question 8

Did the Raspberry Pi remain stable during every motor start?

```text
YES / NO
```

Evidence:

> [Student answer]

---

# 🚀 46. Improvement

Select at least one improvement supported by observed results.

Potential examples:

```text
Improve wire routing
Improve common-ground layout
Shorten motor-current paths
Improve driver selection margin
Improve power-supply capacity
Add named configuration constants
Improve shutdown handling
Add structured telemetry
```

Improvement:

```text
________________________________
```

Reason:

> [Student answer]

Verification:

```text
[Test ID]
```

---

# 🎓 47. Lessons Learned

## Inductance

> [What did you learn?]

---

## Power

> [What did the experiment demonstrate about load power?]

---

## Protection

> [Explain the flyback diode in your own words.]

---

## Driver Selection

> [Why must actual motor requirements be compared with the driver datasheet?]

---

## Measurement

> [What did the startup voltage measurement reveal?]

---

## Software

> [How did the program guarantee the desired default and shutdown state?]

---

## Debugging

> [What did the disconnected-control fault demonstrate?]

---

## Robotics

> [How does this architecture prepare you for larger actuator systems?]

---

# 🧠 48. Knowledge Check

## Question 1

Why must a motor not be connected directly to a Raspberry Pi GPIO?

### Answer

> GPIO is the control/signal interface, while a motor requires a suitable power/driver path.

---

## Question 2

What new electrical characteristic makes the motor different from the Week 4 LED load?

### Answer

> The motor contains windings and therefore behaves as an inductive load.

---

## Question 3

What is the purpose of a flyback diode?

### Answer

> It provides a controlled path associated with the inductive load's stored energy when the switching path is interrupted.

---

## Question 4

In this topology, where does the diode cathode connect?

### Answer

```text
Motor positive / motor supply positive
```

---

## Question 5

How can you visually identify the cathode of the axial 1N4007 used in this lab?

### Answer

> The band on the diode body identifies the cathode.

---

## Question 6

What does common ground accomplish?

### Answer

> It establishes the shared voltage reference required for the Raspberry Pi control signal and the non-isolated driver circuit to interpret the control voltage consistently.

---

## Question 7

Why isn't a transistor's maximum collector-current number alone enough to approve it for the motor?

### Answer

> Driver selection must consider the actual motor's startup/stall behavior, voltage, drive conditions, device operating characteristics, power dissipation, thermal conditions, and engineering margin rather than treating an absolute maximum stress rating as the operating target.

---

## Question 8

Why measure motor-supply voltage during startup?

### Answer

> The measurement provides evidence of how the power supply behaves when the motor initially demands current and can reveal voltage sag or inadequate power delivery.

---

## Question 9

Why was the flyback diode not intentionally removed during fault testing?

### Answer

> The diode is a protection mechanism. Diagnostic ability can be tested using safer faults without deliberately defeating known protection while switching an inductive load.

---

## Question 10

Why does a multirotor architecture use an ESC between a flight controller and brushless motor?

### Answer

> The control system provides commands while the ESC performs the motor-power switching required to operate the brushless motor.

---

# 🗂️ 49. Required Artifact Checklist

## Artifact 01 - README

- [x] Objectives defined.
- [x] Theory documented.
- [ ] Experimental evidence completed.

## Artifact 02 - Schematic / Architecture

- [ ] `diagrams/week05-motor-system-architecture.png`
- [ ] `diagrams/week05-motor-driver-schematic.png`

## Artifact 03 - Wiring & Interface Table

- [x] GPIO control documented.
- [x] Motor power path documented.
- [x] Protection path documented.
- [ ] Actual driver pinout documented.

## Artifact 04 - Source Code

- [ ] `src/motor_on_off.py`
- [ ] `src/motor_cycle_test.py`
- [ ] Safe OFF initialization verified.
- [ ] Safe cleanup verified.

## Artifact 05 - Bench Evidence

- [ ] `media/bench-overview.jpg`
- [ ] `media/flyback-diode-closeup.jpg`
- [ ] `media/motor-off.jpg`
- [ ] `media/motor-running.jpg`

## Artifact 06 - Test Procedure

- [ ] T01-T09 documented.

## Artifact 07 - Test Results / Data

- [ ] Tests executed.
- [ ] Supply voltage measured.
- [ ] Startup voltage measured.
- [ ] `data/motor-measurements.csv` completed.

## Artifact 08 - Problems Encountered

- [ ] Safe fault documented.
- [ ] Unexpected issues documented.

## Artifact 09 - Root Cause & Resolution

- [ ] Diagnostic trail documented.
- [ ] Root cause verified.
- [ ] Correction implemented.
- [ ] Failed test repeated.

## Artifact 10 - Lessons Learned

- [ ] Inductance lesson.
- [ ] Protection lesson.
- [ ] Power lesson.
- [ ] Driver-selection lesson.
- [ ] Robotics lesson.

---

# ✅ 50. Definition of Done

Week 5 is complete only when:

```text
[ ] Motor identified
[ ] Motor nominal voltage documented
[ ] Motor current requirements investigated
[ ] Driver exact part identified
[ ] Driver datasheet reviewed
[ ] Driver pinout verified
[ ] Driver suitability gate passed
[ ] 1N4007 identified
[ ] Diode cathode identified
[ ] Propeller-free condition verified
[ ] Motor mechanically secured
[ ] Circuit schematic completed
[ ] Control path documented
[ ] Motor power path documented
[ ] Protection path documented
[ ] Common reference verified
[ ] Power-off short check completed
[ ] GPIO18 verified
[ ] Safe startup logic completed
[ ] Motor ON tested
[ ] Motor OFF tested
[ ] Repeatability tested
[ ] Supply idle voltage measured
[ ] Supply startup voltage measured
[ ] Supply running voltage measured
[ ] Startup voltage dip calculated
[ ] Raspberry Pi stability verified
[ ] Driver behavior observed
[ ] Flyback orientation photographed
[ ] Safe diagnostic fault introduced
[ ] Fault correctly diagnosed
[ ] Fault corrected
[ ] Failed tests rerun
[ ] Motor measurements CSV completed
[ ] ESC architecture note completed
[ ] Analysis completed
[ ] Lessons learned completed
[ ] Knowledge check completed
[ ] README reviewed
[ ] Git evidence committed
[ ] Changes pushed
```

---

# 🌿 51. Git Evidence

Check:

```bash
git status
```

Review Week 5:

```bash
git diff -- 05-dc-motor/
```

Stage:

```bash
git add 05-dc-motor/
```

Review:

```bash
git diff --cached
```

Commit:

```bash
git commit -m "feat(motor): complete week 5 protected dc motor lab"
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

# 📚 52. Sources

## Raspberry Pi Hardware Documentation

Used for:

```text
GPIO electrical behavior
Motor/GPIO safety
External motor-driver requirement
```

```text
https://www.raspberrypi.com/documentation/computers/raspberry-pi.html
```

---

## 1N4001-1N4007 Manufacturer Datasheet

Manufacturer:

```text
Vishay General Semiconductor
```

Used for:

```text
Diode identification
Cathode-band identification
Electrical ratings
Freewheeling/flyback application reference
```

Datasheet:

```text
https://www.vishay.com/docs/88503/1n4001.pdf
```

---

## Switching Device Datasheet

Manufacturer:

```text
[record]
```

Exact Part:

```text
[record]
```

URL:

```text
[record]
```

Used for:

```text
Pinout
Voltage ratings
Current ratings
Operating characteristics
Thermal characteristics
```

---

## Motor Documentation

Manufacturer / Kit:

```text
[record]
```

Motor:

```text
[record]
```

URL / Reference:

```text
[record]
```

Used for:

```text
Nominal voltage
Current requirements
Operating limits
```

---

# 🏁 53. Lab Completion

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

After completing Week 5:

## 1. What did I predict?

> [Student answer]

## 2. What actually happened?

> [Student answer]

## 3. What happened to the supply voltage when the motor started?

> [Student answer with measurement.]

## 4. Why was the flyback diode required?

> [Student answer.]

## 5. How did I verify diode polarity?

> [Student answer with datasheet/evidence.]

## 6. How did I determine that the selected driver was appropriate for the actual motor?

> [Student answer with datasheet comparison.]

## 7. What was the most important failure or discrepancy?

> [Student answer.]

## 8. How did I prove the correction worked?

> [Student answer with Test ID.]

## 9. Why are control power and motor power separated?

> [Student answer.]

## 10. Why will a UAV use a flight controller + ESC instead of connecting a brushless motor directly to a Raspberry Pi GPIO?

> [Student answer.]

## 11. What principle will I carry into Week 6 PWM?

> [Student answer.]