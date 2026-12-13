# Week 02 - Raspberry Pi GPIO

> **Course:** Robotics Engineering I  
> **Week:** 02  
> **Repository Folder:** `02-gpio/`  
> **Student:** [Student Name]  
> **Status:** 🟡 In Progress  
> **Started:** YYYY-MM-DD  
> **Completed:** Not Yet Completed  
> **Evidence Commit:** Not Yet Assigned

---

# 📋 Lab Overview

## Objective

The objective of this lab is to transition from passive bench electronics into software-controlled physical computing using Raspberry Pi GPIO.

The student will build progressively more capable digital-output systems:

1. A Python-controlled LED
2. Programmable LED blink patterns
3. A two-LED READY/ALERT status controller

The lab introduces the relationship between:

```text
Python Software
      ↓
GPIO Zero
      ↓
Raspberry Pi GPIO
      ↓
Physical Circuit
      ↓
Observable Output
```

The lab also establishes the software engineering workflow that will be reused throughout the remainder of the robotics curriculum.

---

# 🎯 Learning Objectives

By completing this lab, I will be able to:

- [ ] Explain the purpose of GPIO.
- [ ] Distinguish BCM numbering from physical header numbering.
- [ ] Identify GPIO25 on the Raspberry Pi header.
- [ ] Identify GPIO17 on the Raspberry Pi header.
- [ ] Identify Raspberry Pi ground pins.
- [ ] Explain digital HIGH and LOW.
- [ ] Explain why an LED requires current limiting.
- [ ] Build a GPIO-controlled LED circuit.
- [ ] Control an LED from Python.
- [ ] Use the GPIO Zero `LED` class.
- [ ] Use `on()`, `off()`, and `blink()`.
- [ ] Implement timed output sequences.
- [ ] Control multiple GPIO outputs.
- [ ] Refactor hardware control into functions.
- [ ] Use constants instead of unexplained pin-number literals.
- [ ] Run Python from the VS Code terminal.
- [ ] Diagnose basic GPIO/software/wiring faults.
- [ ] Document software and hardware evidence in Git.

---

# 🧠 1. Theory

## 1.1 What Is GPIO?

GPIO means:

```text
General-Purpose Input/Output
```

GPIO pins allow software running on the Raspberry Pi to interact with external electronic devices.

A GPIO can perform functions such as:

```text
Python
   ↓
GPIO Output
   ↓
LED
```

or later:

```text
Button
   ↓
GPIO Input
   ↓
Python
```

GPIO pins can also have specialized alternate functions such as I2C, SPI, and UART.

Those interfaces will be studied later in the curriculum.

---

# 2. Digital Logic

A digital output represents two primary states.

```text
LOW
```

and:

```text
HIGH
```

For Raspberry Pi GPIO:

```text
LOW  ≈ 0 V
HIGH ≈ 3.3 V
```

Therefore:

```text
GPIO HIGH
    ↓
Approximately 3.3 V
    ↓
LED circuit energized
    ↓
LED ON
```

and:

```text
GPIO LOW
    ↓
Approximately 0 V
    ↓
No meaningful LED current
    ↓
LED OFF
```

---

# 🔢 3. BCM vs. Physical Pin Numbering

This distinction is extremely important.

The Raspberry Pi 40-pin header has **physical pin positions**.

GPIO Zero normally identifies GPIO pins using **Broadcom GPIO numbers**, usually called BCM numbering.

These are not the same thing.

Example:

```text
BCM GPIO17
```

is physically located at:

```text
Physical Pin 11
```

Therefore:

```python
LED(17)
```

means:

```text
BCM GPIO17
```

not:

```text
Physical Pin 17
```

---

## 3.1 Week 2 Pin Mapping

| Function | BCM | Physical Pin |
|---|---:|---:|
| Red LED | GPIO25 | 22 |
| Green LED | GPIO17 | 11 |
| Ground | GND | 6 or another documented GND pin |

> Always verify the header pinout for the Raspberry Pi being used before wiring.

---

# ⚡ 4. Electrical Design

Each LED requires its **own current-limiting resistor**.

The conceptual circuit for the red LED is:

```text
GPIO25
   │
   │
  LED
   │
[330 Ω]
   │
  GND
```

The resistor may be placed on either side of the LED so long as it remains in series with the LED.

---

## 4.1 Red LED Path

```text
GPIO25
   ↓
Red LED
   ↓
330 Ω resistor
   ↓
GND
```

---

## 4.2 Green LED Path

```text
GPIO17
   ↓
Green LED
   ↓
330 Ω resistor
   ↓
GND
```

---

# 🛡️ 5. Safety Gate

> **POWER OFF THE RASPBERRY PI BEFORE CHANGING GPIO WIRING.**

Before connecting the Raspberry Pi:

- [ ] Raspberry Pi powered down.
- [ ] Power removed before changing circuit.
- [ ] GPIO25 positively identified.
- [ ] GPIO17 positively identified.
- [ ] Ground pin positively identified.
- [ ] BCM and physical pin numbers cross-checked.
- [ ] Red LED polarity identified.
- [ ] Green LED polarity identified.
- [ ] Red LED has its own series resistor.
- [ ] Green LED has its own series resistor.
- [ ] No LED directly connected from GPIO to GND without current limiting.
- [ ] No 5 V connection exists in the GPIO signal path.
- [ ] No external motor/servo load connected.
- [ ] Breadboard wiring compared against schematic.
- [ ] GPIO pins are not shorted together.
- [ ] GPIO is not shorted directly to ground.
- [ ] GPIO is not shorted directly to 3.3 V or 5 V.
- [ ] Instructor/peer inspection completed if required.

---

# 📦 6. Bill of Materials

## 6.1 Hardware

| Component | Qty | Value / Type | Purpose |
|---|---:|---|---|
| Raspberry Pi | 1 | Linux SBC | Host/controller |
| Breadboard | 1 | Solderless | Circuit construction |
| Red LED | 1 | Through-hole | ALERT indicator |
| Green LED | 1 | Through-hole | READY indicator |
| Resistor | 2 | 220-330 Ω | LED current limiting |
| Jumper wires | Several | Male-to-female / male-to-male as required | Connections |
| Digital multimeter | 1 | DC voltage | Verification |

---

## 6.2 Software

| Software | Version | Purpose |
|---|---|---|
| Raspberry Pi OS | `[record]` | Operating system |
| Python | `[record]` | Application runtime |
| GPIO Zero | `[record]` | GPIO abstraction |
| Git | `[record]` | Version control |
| Visual Studio Code | `[record]` | Development environment |
| Remote - SSH | `[record]` | Remote development |

---

# 💻 7. Development Environment Verification

From the VS Code terminal:

```bash
hostname
pwd
python --version
git --version
```

Expected repository:

```text
~/Repo/robotics_engineering/robotics-engineering
```

Enter Week 2:

```bash
cd ~/Repo/robotics_engineering/robotics-engineering/02-gpio
```

Verify:

```bash
pwd
git status
```

---

# 🐍 8. Python Environment

From the repository root:

```bash
cd ~/Repo/robotics_engineering/robotics-engineering
```

Activate the existing virtual environment:

```bash
source .venv/bin/activate
```

Verify:

```bash
which python
python --version
```

Verify GPIO Zero:

```bash
python -c "import gpiozero; print(gpiozero.__version__)"
```

Record:

```text
Python version:    __________________
GPIO Zero version: __________________
```

---

# 🗺️ 9. Verify Raspberry Pi Pinout

From the Raspberry Pi terminal:

```bash
pinout
```

Use the displayed reference to locate:

```text
GPIO25
GPIO17
GND
```

Record:

```text
GPIO25 = physical pin ______
GPIO17 = physical pin ______
GND    = physical pin ______
```

Cross-check against the Week 2 pin table before wiring.

---

# 📐 10. Schematic

Create:

```text
diagrams/week02-gpio-schematic.png
```

The completed schematic should show:

```text
                  Raspberry Pi

GPIO25 ─── Red LED ─── 330 Ω ─── GND

GPIO17 ── Green LED ── 330 Ω ─── GND
```

Alternatively, the resistor may appear before its corresponding LED.

---

## 10.1 Diagram Acceptance Checklist

- [ ] Raspberry Pi shown.
- [ ] GPIO25 labeled.
- [ ] GPIO17 labeled.
- [ ] Ground labeled.
- [ ] Red LED polarity shown.
- [ ] Green LED polarity shown.
- [ ] Red resistor shown.
- [ ] Green resistor shown.
- [ ] Resistor values documented.
- [ ] Diagram agrees with physical circuit.
- [ ] Diagram agrees with source code.

---

# 🔌 11. Wiring Table

| Device | Signal | BCM | Physical Pin | Direction | Connection |
|---|---|---:|---:|---|---|
| Red LED | RED_STATUS | GPIO25 | 22 | Output | Red LED series circuit |
| Green LED | GREEN_STATUS | GPIO17 | 11 | Output | Green LED series circuit |
| Ground | GND | N/A | 6 | Ground | Breadboard ground rail |

---

## 11.1 Circuit Verification

Before applying power:

```text
GPIO25
   ↓
Red LED
   ↓
Resistor
   ↓
GND
```

and:

```text
GPIO17
   ↓
Green LED
   ↓
Resistor
   ↓
GND
```

must both be traceable on the physical breadboard.

---

# 🔮 12. Predictions

Predictions must be recorded before executing the programs.

| Prediction ID | Condition | Expected Result |
|---|---|---|
| P01 | GPIO25 HIGH | Red LED ON |
| P02 | GPIO25 LOW | Red LED OFF |
| P03 | GPIO17 HIGH | Green LED ON |
| P04 | GPIO17 LOW | Green LED OFF |
| P05 | READY state | Green ON, Red OFF |
| P06 | ALERT state | Green OFF, Red ON |

---

## 12.1 Voltage Predictions

| Condition | Expected GPIO Voltage |
|---|---:|
| GPIO25 LOW | ≈ 0 V |
| GPIO25 HIGH | ≈ 3.3 V |
| GPIO17 LOW | ≈ 0 V |
| GPIO17 HIGH | ≈ 3.3 V |

Actual values will be measured during testing.

---

# 📁 13. Week 2 Repository Structure

Create:

```text
02-gpio/
│
├── README.md
│
├── src/
│   ├── led_control.py
│   ├── blink_patterns.py
│   └── status_controller.py
│
├── tests/
│   └── test-procedure.md
│
├── diagrams/
│   └── week02-gpio-schematic.png
│
├── data/
│   └── gpio-measurements.csv
│
└── media/
    ├── bench-overview.jpg
    ├── red-led-on.jpg
    ├── green-led-on.jpg
    └── status-demo.jpg
```

Create directories:

```bash
mkdir -p src tests diagrams data media
```

Create source files:

```bash
touch src/led_control.py
touch src/blink_patterns.py
touch src/status_controller.py
touch tests/test-procedure.md
touch data/gpio-measurements.csv
```

Check:

```bash
find . -maxdepth 2 -type f | sort
```

---

# 🚦 14. Project 2A - Python-Controlled LED

## Objective

Control a physical LED using Python and GPIO25.

---

## 14.1 Build

With Raspberry Pi power off:

1. Connect the red LED to the breadboard.
2. Confirm LED polarity.
3. Connect the LED circuit to GPIO25.
4. Install the series resistor.
5. Connect the circuit return to Raspberry Pi GND.
6. Compare against the schematic.
7. Perform the safety checklist.
8. Power the Raspberry Pi.

---

# 💻 15. Project 2A Software

File:

```text
src/led_control.py
```

Create:

```python
from time import sleep

from gpiozero import LED


RED_LED_PIN = 25

red_led = LED(RED_LED_PIN)

try:
    print("Red LED ON")
    red_led.on()
    sleep(2)

    print("Red LED OFF")
    red_led.off()
    sleep(2)

    print("Red LED ON")
    red_led.on()
    sleep(2)

    print("Red LED OFF")
    red_led.off()

finally:
    red_led.off()
    red_led.close()
```

---

## 15.1 Code Walkthrough

### Import `sleep`

```python
from time import sleep
```

This provides a simple delay.

---

### Import `LED`

```python
from gpiozero import LED
```

This imports GPIO Zero's LED abstraction.

---

### Named Pin Constant

```python
RED_LED_PIN = 25
```

This is preferable to scattering unexplained:

```python
25
```

throughout the application.

The name explains what that number represents.

---

### Create Device

```python
red_led = LED(RED_LED_PIN)
```

GPIO Zero interprets:

```text
25
```

as:

```text
BCM GPIO25
```

---

### Turn LED On

```python
red_led.on()
```

---

### Turn LED Off

```python
red_led.off()
```

---

### Cleanup

```python
red_led.close()
```

The application explicitly returns the LED to its safe OFF state before closing the GPIO device.

---

# ▶️ 16. Run Project 2A

From:

```text
02-gpio/
```

run:

```bash
python src/led_control.py
```

Expected terminal sequence:

```text
Red LED ON
Red LED OFF
Red LED ON
Red LED OFF
```

Expected physical behavior:

```text
ON
↓
OFF
↓
ON
↓
OFF
```

---

# 📏 17. Project 2A Measurements

Measure GPIO25 relative to ground.

## LED ON

Expected:

```text
≈ 3.3 V
```

Actual:

```text
__________ V
```

## LED OFF

Expected:

```text
≈ 0 V
```

Actual:

```text
__________ V
```

---

# 🧪 18. Project 2A Tests

## T01 - Initial State

### Expected

LED should not remain unintentionally energized before the intended command sequence.

### Actual

```text
[record]
```

### Status

```text
⬜ NOT RUN
```

---

## T02 - GPIO HIGH

### Action

Run:

```python
red_led.on()
```

### Expected

```text
Red LED ON
GPIO25 ≈ 3.3 V
```

### Actual

```text
LED: __________
Voltage: ______ V
```

### Status

```text
⬜ NOT RUN
```

---

## T03 - GPIO LOW

### Expected

```text
Red LED OFF
GPIO25 ≈ 0 V
```

### Actual

```text
LED: __________
Voltage: ______ V
```

### Status

```text
⬜ NOT RUN
```

---

# 💓 19. Project 2B - Blink Patterns

## Objective

Replace manually repeated `on()`, `sleep()`, and `off()` sequences with GPIO Zero's blink functionality.

---

# 💻 20. Project 2B Software

File:

```text
src/blink_patterns.py
```

Example:

```python
from signal import pause

from gpiozero import LED


RED_LED_PIN = 25

red_led = LED(RED_LED_PIN)

print("Starting blink pattern.")

red_led.blink(
    on_time=0.25,
    off_time=0.75,
)

try:
    pause()
except KeyboardInterrupt:
    print("\nStopping.")
finally:
    red_led.off()
    red_led.close()
```

Run:

```bash
python src/blink_patterns.py
```

Stop with:

```text
Ctrl+C
```

---

# 🧠 21. Understanding `blink()`

This call:

```python
red_led.blink(
    on_time=0.25,
    off_time=0.75,
)
```

describes:

```text
ON   = 0.25 seconds
OFF  = 0.75 seconds
```

Total period:

```text
T = 0.25 + 0.75
```

```text
T = 1.00 second
```

Therefore the expected blink frequency is:

```text
f = 1 / T
```

```text
f = 1 Hz
```

---

# 🔮 22. Blink Predictions

| Pattern | ON | OFF | Predicted Behavior |
|---|---:|---:|---|
| Equal | 1.0 s | 1.0 s | Slow equal blink |
| Fast | 0.1 s | 0.1 s | Rapid equal blink |
| Asymmetric | 0.25 s | 0.75 s | Short ON, longer OFF |

Record observations.

| Pattern | Prediction Correct? | Notes |
|---|---|---|
| Equal | ⬜ | |
| Fast | ⬜ | |
| Asymmetric | ⬜ | |

---

# 🧪 23. Project 2B Tests

## T04 - Equal Blink

Configure:

```text
ON  = 1.0 s
OFF = 1.0 s
```

### Expected

Consistent equal ON/OFF timing.

### Actual

```text
[record]
```

### Status

```text
⬜ NOT RUN
```

---

## T05 - Asymmetric Blink

Configure:

```text
ON  = 0.25 s
OFF = 0.75 s
```

### Expected

A short ON pulse followed by a longer OFF interval.

### Actual

```text
[record]
```

### Status

```text
⬜ NOT RUN
```

---

# 🚥 24. Project 2C - Two-LED Status System

## Objective

Create a small reusable status-indicator abstraction.

The system has two modes:

```text
READY
```

and:

```text
ALERT
```

---

## 24.1 State Definitions

### READY

```text
Green LED = ON
Red LED   = OFF
```

### ALERT

```text
Green LED = OFF
Red LED   = ON
```

---

# 💻 25. Project 2C Software

File:

```text
src/status_controller.py
```

Create:

```python
from time import sleep

from gpiozero import LED


RED_LED_PIN = 25
GREEN_LED_PIN = 17

red_led = LED(RED_LED_PIN)
green_led = LED(GREEN_LED_PIN)


def all_off():
    """Place both indicators in the OFF state."""
    red_led.off()
    green_led.off()


def ready():
    """Indicate normal/ready operation."""
    red_led.off()
    green_led.on()
    print("STATUS: READY")


def alert():
    """Indicate an alert condition."""
    green_led.off()
    red_led.on()
    print("STATUS: ALERT")


def main():
    try:
        all_off()
        sleep(1)

        ready()
        sleep(3)

        alert()
        sleep(3)

        ready()
        sleep(3)

    finally:
        all_off()
        red_led.close()
        green_led.close()


if __name__ == "__main__":
    main()
```

---

# 🧠 26. Why Use Functions?

The program could contain:

```python
red_led.off()
green_led.on()
```

every time READY is required.

Instead, the function:

```python
ready()
```

expresses the **meaning** of the state.

Similarly:

```python
alert()
```

expresses the desired system state rather than exposing implementation details everywhere.

This begins an important robotics software-engineering progression:

```text
GPIO manipulation
       ↓
Device abstraction
       ↓
Behavior functions
       ↓
State machine
       ↓
Robot controller
```

The formal state-machine work will expand later in Course I.

---

# ▶️ 27. Run Project 2C

Run:

```bash
python src/status_controller.py
```

Expected:

```text
OFF
 ↓
READY
 ↓
ALERT
 ↓
READY
 ↓
OFF
```

Expected terminal messages:

```text
STATUS: READY
STATUS: ALERT
STATUS: READY
```

---

# 🧪 28. Project 2C Test Procedure

## T06 - READY

### Action

Execute:

```python
ready()
```

### Expected

```text
Green = ON
Red   = OFF
```

### Actual

```text
Green = __________
Red   = __________
```

### Status

```text
⬜ NOT RUN
```

---

## T07 - ALERT

### Action

Execute:

```python
alert()
```

### Expected

```text
Green = OFF
Red   = ON
```

### Actual

```text
Green = __________
Red   = __________
```

### Status

```text
⬜ NOT RUN
```

---

## T08 - Shutdown

Stop the application normally or with:

```text
Ctrl+C
```

### Expected

Both LEDs should return to:

```text
OFF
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

# 📊 29. Measurement Dataset

Create:

```text
data/gpio-measurements.csv
```

Initial structure:

```csv
test_id,gpio,commanded_state,expected_voltage_v,actual_voltage_v,result
T02,GPIO25,HIGH,3.3,,
T03,GPIO25,LOW,0.0,,
T06,GPIO17,HIGH,3.3,,
T07,GPIO17,LOW,0.0,,
```

Do not fabricate measurements.

Populate:

```text
actual_voltage_v
```

from the multimeter results.

---

# 🧪 30. Test Summary

| Test | Requirement | Status | Evidence |
|---|---|---|---|
| T01 | Safe initial state | ⬜ | Terminal / observation |
| T02 | GPIO25 HIGH -> Red ON | ⬜ | Measurement + photo |
| T03 | GPIO25 LOW -> Red OFF | ⬜ | Measurement |
| T04 | Equal blink | ⬜ | Observation/video |
| T05 | Asymmetric blink | ⬜ | Observation/video |
| T06 | READY state | ⬜ | `media/green-led-on.jpg` |
| T07 | ALERT state | ⬜ | `media/red-led-on.jpg` |
| T08 | Safe shutdown | ⬜ | Observation |

Status values:

```text
⬜ NOT RUN
✅ PASS
❌ FAIL
⚠️ BLOCKED
```

---

# 🐞 31. Intentional Safe Fault Test

Week 2 should include a controlled software/hardware diagnosis exercise.

> **Power down before changing wiring.**

Select one safe fault.

Recommended:

```text
Remove the LED ground jumper while power is OFF.
```

Then restore power and execute the appropriate test.

---

## Fault Prediction

Before performing the fault:

> I predict ____________________________________________.

---

## Observed Behavior

```text
[record]
```

---

## Important Question

Did Python produce an exception?

```text
YES / NO
```

Did the LED behave correctly?

```text
YES / NO
```

This distinction is important.

A program can execute successfully while the physical system fails because of:

```text
Wiring
Power
Ground
Component orientation
Component failure
Wrong physical pin
```

Software success does not automatically prove hardware success.

---

# 🔍 32. Root Cause Analysis

## Symptom

```text
[record]
```

---

## Hypothesis 1 - Software Failure

### Test

Inspect terminal output.

```text
[record]
```

### Conclusion

```text
CONFIRMED / REJECTED
```

---

## Hypothesis 2 - GPIO Output Failure

### Test

Measure the GPIO output relative to GND.

```text
Measured voltage = __________ V
```

### Conclusion

```text
CONFIRMED / REJECTED
```

---

## Hypothesis 3 - Circuit Path Failure

### Test

Power down.

Inspect:

```text
GPIO
 ↓
LED
 ↓
Resistor
 ↓
GND
```

### Result

```text
[record]
```

### Conclusion

```text
CONFIRMED / REJECTED
```

---

## Verified Root Cause

```text
[record]
```

---

# 🔧 33. Resolution

## Correction

```text
[record]
```

---

## Retest

Repeat the previously failed test.

Test:

```text
T__
```

Result:

```text
⬜ NOT RUN
```

The fault is not closed until the failed requirement passes again.

---

# 📷 34. Bench Evidence

Store under:

```text
media/
```

Required evidence:

```text
media/bench-overview.jpg
media/red-led-on.jpg
media/green-led-on.jpg
media/status-demo.jpg
```

Optional:

```text
media/blink-demo.mp4
```

---

## Bench Overview

```markdown
media/bench-overview.jpg
```

The photograph should show:

- Raspberry Pi
- GPIO header connection
- Breadboard
- Both LEDs
- Both resistors
- Ground connection

---

## READY State

```markdown
media/green-led-on.jpg
```

Expected visible state:

```text
Green = ON
Red   = OFF
```

---

## ALERT State

```markdown
media/red-led-on.jpg
```

Expected:

```text
Green = OFF
Red   = ON
```

---

# 📈 35. Expected vs. Actual Analysis

Complete only after measurements have been collected.

| Parameter | Expected | Actual | Difference | Result |
|---|---:|---:|---:|---|
| GPIO25 HIGH | ≈ 3.3 V | `[measure]` | `[calculate]` | ⬜ |
| GPIO25 LOW | ≈ 0 V | `[measure]` | `[calculate]` | ⬜ |
| GPIO17 HIGH | ≈ 3.3 V | `[measure]` | `[calculate]` | ⬜ |
| GPIO17 LOW | ≈ 0 V | `[measure]` | `[calculate]` | ⬜ |

---

## Analysis Questions

### 1. Did a HIGH GPIO measurement exactly equal 3.300 V?

> [Answer]

### 2. If not, does the measurement still represent HIGH correctly?

> [Answer based on evidence and documentation.]

### 3. Did LOW measure exactly 0.000 V?

> [Answer]

### 4. Did the physical behavior always agree with the software command?

> [Answer]

### 5. If not, what layer failed?

```text
Software
GPIO configuration
Wiring
Power
Ground
Component
Unknown
```

Explain:

> [Analysis]

---

# 🚀 36. Improvement

Select at least one improvement.

Recommended options:

### Option A - Named Constants

Replace unexplained numbers with:

```python
RED_LED_PIN = 25
GREEN_LED_PIN = 17
```

### Option B - Reusable Behavior Functions

Implement:

```python
ready()
alert()
all_off()
```

### Option C - Startup Safety

Ensure both LEDs explicitly begin OFF before entering a status sequence.

### Option D - Cleanup

Ensure outputs return to the desired state when the application exits.

---

## Improvement Selected

```text
[record]
```

## Why

> [Explain]

## Verification Test

```text
T__
```

## Before

```text
[record]
```

## After

```text
[record]
```

---

# 🎓 37. Lessons Learned

## GPIO

> [What was learned about GPIO HIGH/LOW?]

---

## Pin Numbering

> [Explain BCM vs. physical numbering.]

---

## Electronics

> [How did Week 1 current limiting apply to Week 2?]

---

## Python

> [What was learned about controlling hardware with Python?]

---

## Software Engineering

> [What advantage did functions/constants provide?]

---

## Debugging

> [What did the intentional fault demonstrate about software vs. hardware failures?]

---

## Engineering Process

> [How did prediction, measurement, testing, and evidence affect the development process?]

---

# 🧠 38. Knowledge Check

## Question 1

What does GPIO mean?

### Answer

> General-Purpose Input/Output.

---

## Question 2

What does this represent?

```python
LED(25)
```

### Answer

> A GPIO Zero LED device associated with BCM GPIO25, not physical header pin 25.

---

## Question 3

What physical pin corresponds to BCM GPIO25 in the Week 2 design?

### Answer

```text
Physical Pin 22
```

---

## Question 4

What physical pin corresponds to BCM GPIO17?

### Answer

```text
Physical Pin 11
```

---

## Question 5

What approximately happens electrically when a GPIO output transitions HIGH?

### Answer

> The output is driven to approximately 3.3 V relative to ground.

---

## Question 6

Why does each LED require a resistor?

### Answer

> The series resistor limits current through the LED.

---

## Question 7

Why are these preferable:

```python
RED_LED_PIN = 25
GREEN_LED_PIN = 17
```

to repeatedly writing:

```python
25
17
```

throughout the program?

### Answer

> The named constants communicate the meaning of the values, create one obvious location for configuration, and reduce ambiguity when reading or modifying the program.

---

## Question 8

The terminal says:

```text
STATUS: READY
```

but the green LED is dark.

Does this prove the Python code is wrong?

### Answer

> No. Terminal output only proves that execution reached the print statement. The developer must investigate the complete path including software state, GPIO output, pin selection, wiring, ground, resistor, LED orientation, and the component itself.

---

## Question 9

Why is the physical pin number documented if GPIO Zero uses BCM numbering?

### Answer

> BCM numbering determines what the software means, while the physical number identifies where the connection is made on the Raspberry Pi header. Recording both helps connect source code to the physical system.

---

# 🗂️ 39. Required Artifact Checklist

## Artifact 01 - README

- [x] Lab structure created.
- [x] Objectives defined.
- [x] Theory documented.
- [ ] Experimental fields completed.

---

## Artifact 02 - Schematic

- [ ] `diagrams/week02-gpio-schematic.png`
- [ ] GPIO25 shown.
- [ ] GPIO17 shown.
- [ ] Ground shown.
- [ ] Both resistors shown.

---

## Artifact 03 - Pin Map

- [x] BCM numbers documented.
- [x] Physical pin numbers documented.
- [ ] Physical wiring independently verified.

---

## Artifact 04 - Python Source

- [ ] `src/led_control.py`
- [ ] `src/blink_patterns.py`
- [ ] `src/status_controller.py`
- [ ] All scripts execute using documented commands.

---

## Artifact 05 - Bench Evidence

- [ ] `media/bench-overview.jpg`
- [ ] `media/red-led-on.jpg`
- [ ] `media/green-led-on.jpg`
- [ ] `media/status-demo.jpg`

---

## Artifact 06 - Test Procedure

- [ ] Test procedure documented.
- [ ] T01-T08 defined.

---

## Artifact 07 - Test Results

- [ ] T01-T08 executed.
- [ ] `data/gpio-measurements.csv` populated.

---

## Artifact 08 - Problems Encountered

- [ ] Intentional safe fault recorded.
- [ ] Any unexpected failures documented.

---

## Artifact 09 - Root Cause & Resolution

- [ ] Diagnostic hypotheses recorded.
- [ ] Root cause verified.
- [ ] Resolution documented.
- [ ] Failed test rerun.

---

## Artifact 10 - Lessons Learned

- [ ] GPIO lesson documented.
- [ ] Python lesson documented.
- [ ] Debugging lesson documented.
- [ ] Engineering-process lesson documented.

---

# ✅ 40. Definition of Done

Week 2 is complete only when:

```text
[ ] GPIO25 identified
[ ] GPIO17 identified
[ ] Physical header pins verified
[ ] BCM vs physical numbering explained
[ ] Safety gate completed
[ ] Schematic completed
[ ] Pin map completed
[ ] Red LED circuit built
[ ] Green LED circuit built
[ ] led_control.py completed
[ ] Red LED controlled from Python
[ ] GPIO HIGH measured
[ ] GPIO LOW measured
[ ] blink_patterns.py completed
[ ] Equal blink tested
[ ] Asymmetric blink tested
[ ] status_controller.py completed
[ ] READY state verified
[ ] ALERT state verified
[ ] Shutdown state verified
[ ] Intentional safe fault executed
[ ] Fault diagnosed
[ ] Fault resolved
[ ] Failed test rerun
[ ] Measurement CSV completed
[ ] Bench photographs captured
[ ] Expected vs actual analysis completed
[ ] Lessons learned completed
[ ] Knowledge check completed
[ ] README reviewed
[ ] Git evidence committed
[ ] Changes pushed
```

---

# 🌿 41. Git Evidence

Before staging:

```bash
git status
```

Review changes:

```bash
git diff -- 02-gpio/
```

Stage only Week 2:

```bash
git add 02-gpio/
```

Review staged files:

```bash
git diff --cached
```

Commit:

```bash
git commit -m "feat(gpio): complete week 2 gpio lab"
```

Push:

```bash
git push
```

Verify:

```bash
git status
```

Expected final repository state:

```text
nothing to commit, working tree clean
```

---

## Evidence Commit

```text
[commit hash]
```

---

# 📚 42. Sources

## Raspberry Pi Hardware Documentation

**Publisher:** Raspberry Pi Ltd

**Used For:**

- GPIO header behavior
- digital HIGH/LOW
- electrical safety
- LED current limiting

```text
https://www.raspberrypi.com/documentation/computers/raspberry-pi.html
```

---

## GPIO Zero Documentation

**Used For:**

- `LED`
- BCM numbering
- `on()`
- `off()`
- `blink()`

```text
https://gpiozero.readthedocs.io/
```

---

# 🏁 43. Lab Completion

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

After completing all Week 2 work, answer in 3-5 sentences.

## 1. What did I expect?

> [Student answer]

## 2. What actually happened?

> [Student answer]

## 3. What was the most important problem or discrepancy?

> [Student answer]

## 4. How did I prove the final system worked?

> [Student answer]

## 5. What principle will I carry into Week 3?

> [Student answer]