# Week 06 - PWM & Variable DC Motor Speed Control

> **Course:** Robotics Engineering I  
> **Week:** 06  
> **Repository Folder:** `06-pwm-motor-control/`  
> **Student:** [Student Name]  
> **Status:** 🟡 In Progress  
> **Started:** YYYY-MM-DD  
> **Completed:** Not Yet Completed  
> **Evidence Commit:** Not Yet Assigned

---

# 📋 Lab Overview

## Objective

The objective of this lab is to extend the protected DC motor-control system from Week 5 by replacing simple binary ON/OFF control with **Pulse Width Modulation (PWM)**.

Week 5 established:

```text
GPIO LOW  → Motor OFF
GPIO HIGH → Motor ON
```

Week 6 introduces:

```text
GPIO PWM
   │
   ▼
Variable Duty Cycle
   │
   ▼
Verified Driver
   │
   ▼
DC Motor
```

The student will:

1. Learn what PWM is.
2. Distinguish duty cycle from frequency.
3. Generate PWM in Python.
4. Command several duty-cycle levels.
5. Observe motor behavior.
6. Measure the motor power system.
7. Identify the practical lower operating limit of the particular motor system.
8. Create a controlled acceleration/deceleration ramp.
9. Collect experimental data.
10. Compare commanded PWM with observed motor behavior.

> **Important:** PWM controls the motor driver. GPIO still does **not** directly supply motor power.

---

# 🎯 Learning Objectives

By completing this lab, I will be able to:

- [ ] Define Pulse Width Modulation.
- [ ] Explain PWM duty cycle.
- [ ] Explain PWM frequency.
- [ ] Distinguish frequency from duty cycle.
- [ ] Explain why PWM is useful for actuator control.
- [ ] Explain the difference between commanded duty cycle and actual motor speed.
- [ ] Generate PWM using Python.
- [ ] Represent duty cycle using values from `0.0` through `1.0`.
- [ ] Safely control a DC motor using a verified driver.
- [ ] Perform a stepped PWM experiment.
- [ ] Determine an observed motor-start threshold.
- [ ] Implement a software ramp.
- [ ] Record experimental measurements.
- [ ] Analyze nonlinear motor behavior.
- [ ] Explain the limitations of open-loop motor control.
- [ ] Connect PWM concepts to future robotics and UAV control systems.

---

# 🔁 1. Week 5 Review

Week 5 used the following architecture:

```text
Raspberry Pi
     │
     │ GPIO CONTROL
     ▼
Verified Driver
     │
     │ MOTOR POWER
     ▼
DC Motor
```

The motor received power from:

```text
External Motor Supply
```

not:

```text
Raspberry Pi GPIO
```

The circuit also included:

```text
Flyback Protection
Common Reference
Safe OFF State
Verified Driver
```

Week 6 keeps these protections.

---

# 🚫 2. Do NOT Rebuild an Unsafe Circuit

Week 6 does **not** mean:

```text
GPIO18
   │
   ▼
 MOTOR
```

That is prohibited.

Instead:

```text
GPIO18 PWM Signal
        │
        ▼
 Verified Driver
        │
        ▼
       Motor
```

The GPIO controls the switching stage.

The external power source supplies the motor.

---

# 🧠 3. What Is PWM?

PWM means:

```text
Pulse Width Modulation
```

Instead of leaving the digital output continuously HIGH or continuously LOW, the signal switches between the two states.

Conceptually:

```text
HIGH ─────┐     ┌─────┐     ┌─────
          │     │     │     │
LOW       └─────┘     └─────┘

          <--- repeating --->
```

The amount of each cycle spent HIGH is the:

```text
DUTY CYCLE
```

---

# 📊 4. Duty Cycle

Duty cycle is commonly expressed as a percentage.

```text
0%    = always OFF

25%   = HIGH for 25% of each cycle

50%   = HIGH for 50% of each cycle

75%   = HIGH for 75% of each cycle

100%  = continuously ON
```

Conceptually:

## 0%

```text
_______________________________
```

## 25%

```text
───┐         ┌───┐         ┌───
   │         │   │         │
   └─────────┘   └─────────┘
```

## 50%

```text
──────┐      ┌──────┐
      │      │      │
      └──────┘      └──────
```

## 75%

```text
─────────┐   ┌─────────┐
         │   │         │
         └───┘         └───
```

## 100%

```text
───────────────────────────────
```

---

# 🧮 5. Duty-Cycle Equation

The basic relationship is:

```text
Duty Cycle (%) =
        ON Time
    ───────────── × 100
    Total Period
```

Example:

```text
ON time = 2 ms
Period  = 10 ms
```

Therefore:

```text
Duty Cycle = (2 / 10) × 100
           = 20%
```

---

# ⏱️ 6. PWM Frequency

PWM frequency describes how often the PWM cycle repeats.

```text
Frequency = 1 / Period
```

If:

```text
Period = 0.01 seconds
```

then:

```text
Frequency = 1 / 0.01
          = 100 Hz
```

---

# ⚠️ 7. Frequency Is NOT Duty Cycle

These concepts must not be confused.

## Frequency

Describes:

```text
HOW OFTEN
```

the cycle repeats.

Units:

```text
Hz
```

---

## Duty Cycle

Describes:

```text
HOW MUCH
```

of each cycle is HIGH.

Units:

```text
%
```

or, in many APIs:

```text
0.0 → 1.0
```

---

# 🧪 8. Knowledge Check - PWM Fundamentals

Before continuing, answer without running code.

### Question 1

A signal is HIGH for half of every cycle.

Duty cycle:

```text
________ %
```

---

### Question 2

A PWM output has:

```text
Period = 20 ms
```

Calculate:

```text
Frequency = __________ Hz
```

---

### Question 3

Does changing duty cycle necessarily mean changing frequency?

```text
YES / NO
```

Explain:

> [Student answer]

---

### Question 4

What does this value represent?

```python
motor_pwm.value = 0.25
```

> [Student answer]

---

# 📦 9. Build Materials

Reuse the verified Week 5 motor-control system.

| Component | Qty | Purpose |
|---|---:|---|
| Raspberry Pi | 1 | Controller |
| Solderless breadboard | 1 | Circuit assembly |
| Small brushed DC motor | 1 | Inductive load |
| Week 5 verified driver/switch | 1 | Motor power switching |
| Required driver-interface resistor(s) | As verified | Driver interface |
| Flyback diode | 1 | Inductive protection |
| External motor supply | 1 | Motor power |
| Jumper wires | Several | Connections |
| Digital multimeter | 1 | Measurements |
| Computer with VS Code | 1 | Development |

---

# 🚫 10. Prohibited Hardware

Do NOT attach:

```text
❌ Propeller
❌ Flight prop
❌ Fan blade
❌ Unapproved wheel
❌ Gear train
❌ High-energy rotating load
```

The Week 6 motor remains:

```text
UNLOADED
```

unless an instructor specifically approves another configuration.

---

# 🔍 11. Week 5 Configuration Verification

Before changing the software, record the Week 5 configuration.

## Motor

Part / marking:

```text
________________________________
```

Nominal voltage:

```text
________________________________
```

---

## Driver

Manufacturer:

```text
________________________________
```

Part number:

```text
________________________________
```

---

## Motor Supply

Voltage:

```text
________________________________ V
```

Current capability:

```text
________________________________
```

---

## Flyback Protection

Part:

```text
________________________________
```

Orientation verified:

```text
YES / NO
```

---

# 🛡️ 12. Driver PWM Suitability Gate

Do NOT assume:

```text
Driver valid for ON/OFF
        =
Driver valid for every PWM configuration
```

Review the driver's manufacturer documentation.

Record:

```text
PWM/switching information:
________________________________

Input requirements:
________________________________

Relevant limits:
________________________________

Chosen initial frequency:
________________________________ Hz
```

### Decision

```text
⬜ PWM CONFIGURATION APPROVED

⬜ MORE INFORMATION REQUIRED

⬜ CONFIGURATION NOT APPROVED
```

---

# 📐 13. System Architecture

Create:

```text
diagrams/week06-pwm-system-architecture.png
```

The diagram must include:

```text
                    CONTROL SYSTEM

Python
  │
  ▼
PWM Command
  │
  ▼
GPIO18
  │
  ▼
Verified Driver


                    MOTOR POWER SYSTEM

External Supply
       │
       ▼
      Motor
       │
       ▼
     Driver
       │
       ▼
      GND


                    PROTECTION

Motor
 ↕
Flyback Protection
```

---

# 📐 14. PWM Signal Diagram

Create:

```text
diagrams/week06-pwm-duty-cycle.png
```

Show:

```text
0%
25%
50%
75%
100%
```

Use the same period for the comparison.

Label:

```text
HIGH
LOW
Period
ON Time
OFF Time
Duty Cycle
```

---

# 📐 15. Wiring Diagram

Create:

```text
diagrams/week06-pwm-wiring.png
```

The Week 6 electrical topology should remain consistent with the **verified Week 5 circuit**.

Conceptually:

```text
                 +V MOTOR
                    │
                    │
                 MOTOR
                    │
                    ●──────────┐
                    │          │
                    │       Flyback
                    │       Protection
                    │          │
                    └──────────┘
                    │
              DRIVER/SWITCH
                    │
                    │
                   GND
                    │
          ┌─────────┴─────────┐
          │                   │
     PI GND              SUPPLY -
```

Control:

```text
GPIO18 PWM
     │
     ▼
Driver Interface
     │
     ▼
Driver Control
```

---

# 🔌 16. Wiring Verification

| Connection | Destination | Verified |
|---|---|---|
| GPIO18 | Driver control interface | ⬜ |
| Pi GND | Common reference | ⬜ |
| External supply + | Motor power path | ⬜ |
| Motor | Driver switched node | ⬜ |
| Driver return | Supply ground | ⬜ |
| Flyback protection | Across motor as verified | ⬜ |

---

# 🛡️ 17. Pre-Power Safety Gate

## Mechanical

- [ ] Motor secured.
- [ ] No propeller attached.
- [ ] No fan attached.
- [ ] Shaft clear.
- [ ] Wiring cannot contact shaft.

## Electrical

- [ ] Week 5 circuit previously passed.
- [ ] Driver identity verified.
- [ ] PWM suitability reviewed.
- [ ] Driver pinout verified.
- [ ] External supply voltage verified.
- [ ] GPIO does not directly power motor.
- [ ] Flyback protection installed.
- [ ] Common reference verified where required.
- [ ] Supply polarity verified.
- [ ] Power-off short check completed.
- [ ] GPIO18 verified.

## Software

- [ ] Default PWM value will be `0.0`.
- [ ] Application includes cleanup/shutdown handling.
- [ ] First experimental steps are limited.
- [ ] No automatic 100% startup command.

---

# 📁 18. Repository Structure

Create:

```text
06-pwm-motor-control/
│
├── README.md
│
├── src/
│   ├── pwm_basic.py
│   ├── pwm_steps.py
│   ├── motor_ramp.py
│   └── motor_controller.py
│
├── tests/
│   └── test-procedure.md
│
├── diagrams/
│   ├── week06-pwm-system-architecture.png
│   ├── week06-pwm-duty-cycle.png
│   └── week06-pwm-wiring.png
│
├── data/
│   ├── pwm-measurements.csv
│   └── ramp-observations.csv
│
├── datasheets/
│   └── driver-pwm-reference.md
│
└── media/
    ├── bench-overview.jpg
    ├── pwm-25.jpg
    ├── pwm-50.jpg
    ├── pwm-75.jpg
    └── pwm-ramp-demo.mp4
```

Create directories:

```bash
mkdir -p src tests diagrams data datasheets media
```

Create files:

```bash
touch src/pwm_basic.py
touch src/pwm_steps.py
touch src/motor_ramp.py
touch src/motor_controller.py
touch tests/test-procedure.md
touch data/pwm-measurements.csv
touch data/ramp-observations.csv
touch datasheets/driver-pwm-reference.md
```

---

# 🔮 19. Predictions

Record predictions **before running the experiment**.

| Duty Cycle | Motor Prediction |
|---:|---|
| 0% | `[predict]` |
| 10% | `[predict]` |
| 25% | `[predict]` |
| 50% | `[predict]` |
| 75% | `[predict]` |
| 100% | `[predict]` |

---

# 🧠 20. Important Prediction Question

Will the motor necessarily rotate at:

```text
10% PWM?
```

Prediction:

```text
YES / NO / UNSURE
```

Why?

> [Student answer]

---

# 💻 21. First PWM Program

File:

```text
src/pwm_basic.py
```

Example:

```python
from time import sleep

from gpiozero import PWMOutputDevice


MOTOR_PWM_PIN = 18
PWM_FREQUENCY = 100


motor_pwm = PWMOutputDevice(
    MOTOR_PWM_PIN,
    frequency=PWM_FREQUENCY,
    initial_value=0.0,
)


try:
    print("PWM: 0%")
    motor_pwm.value = 0.0
    sleep(2)

    print("PWM: 25%")
    motor_pwm.value = 0.25
    sleep(3)

    print("PWM: 0%")
    motor_pwm.value = 0.0

finally:
    motor_pwm.value = 0.0
    motor_pwm.close()
```

> The `100 Hz` value above is an **experimental starting configuration for the course**, not a universal motor-driver specification. The actual driver documentation must be checked first.

---

# 🔎 22. Understand the Code

Explain:

```python
PWMOutputDevice(...)
```

> [Student explanation]

Explain:

```python
frequency=PWM_FREQUENCY
```

> [Student explanation]

Explain:

```python
initial_value=0.0
```

> [Student explanation]

Explain:

```python
motor_pwm.value = 0.25
```

> [Student explanation]

Explain why this exists:

```python
finally:
    motor_pwm.value = 0.0
```

> [Student explanation]

---

# ▶️ 23. T01 - Safe PWM Startup

Run:

```bash
python src/pwm_basic.py
```

Before the 25% command occurs, verify:

```text
PWM command = 0%
Motor       = OFF
```

Result:

```text
________________________________
```

Status:

```text
⬜ NOT RUN
```

---

# 🧪 24. T02 - First PWM Command

Command:

```text
25%
```

Observe:

```text
Motor movement:
________________________________

Sound:
________________________________

Supply behavior:
________________________________

Unexpected behavior:
________________________________
```

Status:

```text
⬜ NOT RUN
```

---

# 💻 25. Stepped PWM Experiment

Create:

```text
src/pwm_steps.py
```

```python
from time import sleep

from gpiozero import PWMOutputDevice


MOTOR_PWM_PIN = 18
PWM_FREQUENCY = 100

DUTY_CYCLES = [
    0.00,
    0.10,
    0.25,
    0.50,
    0.75,
    1.00,
]


motor_pwm = PWMOutputDevice(
    MOTOR_PWM_PIN,
    frequency=PWM_FREQUENCY,
    initial_value=0.0,
)


try:
    for duty_cycle in DUTY_CYCLES:
        print(f"PWM: {duty_cycle:.0%}")
        motor_pwm.value = duty_cycle
        sleep(3)

finally:
    motor_pwm.value = 0.0
    motor_pwm.close()
```

---

# 🧪 26. T03 - Duty-Cycle Sweep

Run:

```bash
python src/pwm_steps.py
```

Record observations.

| Command | Motor Rotates? | Relative Behavior | Supply V | Notes |
|---:|---|---|---:|---|
| 0% | `[record]` | `[record]` | `[measure]` | |
| 10% | `[record]` | `[record]` | `[measure]` | |
| 25% | `[record]` | `[record]` | `[measure]` | |
| 50% | `[record]` | `[record]` | `[measure]` | |
| 75% | `[record]` | `[record]` | `[measure]` | |
| 100% | `[record]` | `[record]` | `[measure]` | |

Do **not** invent RPM values.

If RPM is not actually measured:

```text
RPM = NOT MEASURED
```

---

# 🔬 27. Commanded Value Is Not Measured Speed

This distinction is extremely important.

If:

```python
motor_pwm.value = 0.50
```

you have commanded:

```text
50% PWM duty cycle
```

You have **not proven**:

```text
50% maximum motor RPM
```

Those are different quantities.

Record:

```text
Commanded PWM ≠ Automatically Known RPM
```

---

# 🔎 28. Motor Start Threshold

The particular motor may not necessarily begin rotating at every nonzero PWM command.

Experimentally identify the lowest tested command at which reliable startup occurs.

Start with the motor stopped.

Test controlled increments according to the approved experimental procedure.

Record:

```text
Lowest tested reliable start:

__________ %
```

Repeat:

```text
Trial 1: __________
Trial 2: __________
Trial 3: __________
```

Conclusion:

> [Student analysis]

---

# ⚠️ 29. Do Not Prolong a Stalled Condition

If the motor:

```text
receives a PWM command
```

but:

```text
does not rotate
```

do not leave the motor energized indefinitely.

Return the command to:

```text
0%
```

and document the result.

---

# 📊 30. PWM Measurement Dataset

Create:

```text
data/pwm-measurements.csv
```

Template:

```csv
test_id,duty_cycle,pwm_frequency_hz,motor_rotating,motor_supply_v,pi_stable,observation
T03,0.00,100,,,,
T03,0.10,100,,,,
T03,0.25,100,,,,
T03,0.50,100,,,,
T03,0.75,100,,,,
T03,1.00,100,,,,
```

Only record experimentally observed values.

---

# 🧠 31. Analyze the Curve

Ask:

```text
Did motor behavior appear proportional
to the PWM command?
```

Answer:

> [Student observation]

Did:

```text
10% → 25%
```

produce the same apparent change as:

```text
50% → 75%
```

?

> [Student observation]

What does this suggest?

> [Student analysis]

---

# 📈 32. Motor Ramp

The next objective is to replace abrupt PWM changes with progressively changing commands.

Conceptually:

```text
0%
 │
 ▼
10%
 │
 ▼
20%
 │
 ▼
30%
 │
 ▼
...
 │
 ▼
100%
```

and then:

```text
100%
  │
  ▼
90%
  │
  ▼
...
  │
  ▼
0%
```

---

# 💻 33. Ramp Program

Create:

```text
src/motor_ramp.py
```

```python
from time import sleep

from gpiozero import PWMOutputDevice


MOTOR_PWM_PIN = 18
PWM_FREQUENCY = 100

STEP = 0.10
STEP_DELAY = 0.5


motor_pwm = PWMOutputDevice(
    MOTOR_PWM_PIN,
    frequency=PWM_FREQUENCY,
    initial_value=0.0,
)


def set_motor_power(value: float) -> None:
    if not 0.0 <= value <= 1.0:
        raise ValueError("Motor power must be between 0.0 and 1.0")

    motor_pwm.value = value
    print(f"PWM command: {value:.0%}")


try:
    for step in range(0, 11):
        set_motor_power(step * STEP)
        sleep(STEP_DELAY)

    for step in range(9, -1, -1):
        set_motor_power(step * STEP)
        sleep(STEP_DELAY)

finally:
    motor_pwm.value = 0.0
    motor_pwm.close()
```

---

# 🧪 34. T04 - Acceleration Ramp

Run:

```bash
python src/motor_ramp.py
```

Observe the transition from:

```text
0% → 100%
```

Record:

```text
Smooth:
YES / NO

Unexpected stop/start behavior:
________________________________

Unexpected sound:
________________________________

Supply instability:
________________________________
```

Status:

```text
⬜ NOT RUN
```

---

# 🧪 35. T05 - Deceleration Ramp

Observe:

```text
100% → 0%
```

Record:

```text
Did motor stop immediately at 0%?
________________________________

At what command did rotation appear to stop?
________________________________

Was this the same as the startup threshold?
________________________________
```

Status:

```text
⬜ NOT RUN
```

---

# 🧠 36. Startup Threshold vs. Running Threshold

Investigate whether:

```text
Minimum command needed to START
```

is identical to:

```text
Minimum command needed to KEEP RUNNING
```

Record experimentally.

```text
Reliable startup threshold:

__________ %

Lowest observed running command:

__________ %
```

Difference:

```text
__________ %
```

Explain the observed result:

> [Student analysis]

---

# 🧱 37. Software Engineering Refactor

So far, the main program manipulates the GPIO abstraction directly.

Week 6 should now introduce another software-engineering principle:

```text
Hardware abstraction
```

Instead of application code repeatedly doing:

```python
motor_pwm.value = 0.50
```

create:

```text
MotorController
```

---

# 💻 38. Motor Controller Class

Create:

```text
src/motor_controller.py
```

```python
from gpiozero import PWMOutputDevice


class MotorController:
    def __init__(
        self,
        pin: int,
        frequency: float,
    ) -> None:
        self._output = PWMOutputDevice(
            pin,
            frequency=frequency,
            initial_value=0.0,
        )

    def set_power(self, power: float) -> None:
        if not 0.0 <= power <= 1.0:
            raise ValueError(
                "power must be between 0.0 and 1.0"
            )

        self._output.value = power

    def stop(self) -> None:
        self._output.value = 0.0

    def close(self) -> None:
        self.stop()
        self._output.close()
```

---

# 🧠 39. Why Create a MotorController?

Application software can now say:

```python
motor.set_power(0.50)
```

instead of needing to know every implementation detail of:

```text
GPIO
PWM
Driver
```

Conceptually:

```text
APPLICATION
     │
     ▼
MotorController
     │
     ▼
GPIO Zero
     │
     ▼
GPIO
     │
     ▼
Hardware Driver
```

This begins the transition from:

```text
electronics experiment
```

to:

```text
robotics software architecture
```

---

# 🧪 40. T06 - Invalid Command Protection

Test the software without intentionally stressing the motor.

Attempt:

```python
motor.set_power(1.5)
```

Expected:

```text
ValueError
```

Attempt:

```python
motor.set_power(-0.2)
```

Expected:

```text
ValueError
```

Record:

```text
1.5 rejected: YES / NO

-0.2 rejected: YES / NO
```

Explain why input validation belongs in the controller:

> [Student answer]

---

# 🚨 41. Immediate Stop Conditions

Disable motor power if any of the following occur:

```text
Unexpected heating
Smoke
Burning odor
Driver discoloration
Supply shutdown
Raspberry Pi reset
Loose motor
Unexpected continuous operation
Mechanical instability
Wiring entering shaft area
```

Do not repeatedly retry a failing test without diagnosis.

---

# 🐞 42. Diagnostic Exercise

Introduce a **software configuration fault**, not a protection-circuit fault.

Example:

Change:

```python
MOTOR_PWM_PIN = 18
```

to an intentionally incorrect unused GPIO in the lab copy of the program.

Do not modify the physical protection system.

---

# 🔮 43. Fault Prediction

Before running:

### Software

What will the program report?

> [Student prediction]

### GPIO18

What signal do you expect?

> [Student prediction]

### Motor

What do you expect?

> [Student prediction]

---

# 🔎 44. Layered Diagnosis

Investigate from the software toward the load.

```text
Application
     │
     ▼
PWM Configuration
     │
     ▼
GPIO
     │
     ▼
Driver Input
     │
     ▼
Driver Output
     │
     ▼
Motor Power
     │
     ▼
Motor
```

Record the first layer where:

```text
Expected ≠ Actual
```

```text
________________________________
```

Root cause:

```text
________________________________
```

Correction:

```text
________________________________
```

---

# 🔧 45. T07 - Correct and Retest

Restore:

```python
MOTOR_PWM_PIN = 18
```

Repeat the failed test.

Result:

```text
________________________________
```

Status:

```text
⬜ NOT RUN
```

---

# ✈️ 46. Robotics Milestone - From PWM to Actuator Commands

The important architectural lesson is not merely:

```text
"PWM makes a motor slower."
```

The larger pattern is:

```text
Desired Behavior
       │
       ▼
Software Command
       │
       ▼
Control Signal
       │
       ▼
Power Electronics
       │
       ▼
Physical Actuator
       │
       ▼
Physical Motion
```

This pattern will appear repeatedly in robotics.

---

# 🧠 47. Open-Loop Control

Our current experiment commands:

```text
PWM duty cycle
```

but does not directly measure:

```text
Motor RPM
```

Therefore the system does not yet know whether the motor achieved a particular speed.

Conceptually:

```text
COMMAND
   │
   ▼
 MOTOR
```

There is currently no measured speed returning to the controller.

This is:

```text
OPEN-LOOP CONTROL
```

for our speed experiment.

---

# 🔄 48. Preview of Feedback

A future system might add:

```text
Desired Speed
      │
      ▼
 Controller
      │
      ▼
Motor Command
      │
      ▼
    Motor
      │
      ▼
Speed Sensor
      │
      └──────────────► Feedback
```

Then software could compare:

```text
Desired Speed
      vs.
Measured Speed
```

This leads toward:

```text
Closed-loop control
```

---

# 📷 49. Required Evidence

Capture:

```text
media/bench-overview.jpg
media/pwm-25.jpg
media/pwm-50.jpg
media/pwm-75.jpg
```

Optional:

```text
media/pwm-ramp-demo.mp4
```

Do not attempt to prove motor speed from a still photograph.

Use the photographs as evidence of:

```text
Bench configuration
Wiring
Safety
Test state
```

---

# 📊 50. Test Summary

| Test | Requirement | Status | Evidence |
|---|---|---|---|
| T01 | Safe PWM startup | ⬜ | Terminal + observation |
| T02 | Initial PWM command | ⬜ | Observation |
| T03 | Duty-cycle sweep | ⬜ | CSV |
| T04 | Acceleration ramp | ⬜ | Log/video |
| T05 | Deceleration ramp | ⬜ | Data |
| T06 | Invalid values rejected | ⬜ | Terminal |
| T07 | Fault corrected/retested | ⬜ | Diagnostic record |
| T08 | Pi remains stable | ⬜ | Observation |
| T09 | Safe shutdown returns 0% | ⬜ | Observation |

---

# 📈 51. Expected vs. Actual

| Parameter | Prediction | Actual | Analysis |
|---|---|---|---|
| 0% | `[predict]` | `[observe]` | `[analyze]` |
| 10% | `[predict]` | `[observe]` | `[analyze]` |
| 25% | `[predict]` | `[observe]` | `[analyze]` |
| 50% | `[predict]` | `[observe]` | `[analyze]` |
| 75% | `[predict]` | `[observe]` | `[analyze]` |
| 100% | `[predict]` | `[observe]` | `[analyze]` |
| Startup threshold | `[predict]` | `[measure]` | `[analyze]` |
| Running threshold | `[predict]` | `[measure]` | `[analyze]` |

---

# 🧠 52. Analysis Questions

## Question 1

Define PWM in your own words.

> [Student answer]

---

## Question 2

What is duty cycle?

> [Student answer]

---

## Question 3

What is PWM frequency?

> [Student answer]

---

## Question 4

Why are frequency and duty cycle different?

> [Student answer]

---

## Question 5

Does:

```text
50% PWM
```

prove:

```text
50% maximum RPM
```

?

Explain.

> [Student answer]

---

## Question 6

What was the minimum tested PWM command that reliably started your motor?

> [Student answer with evidence]

---

## Question 7

Was that identical to the lowest command at which the already-running motor continued rotating?

> [Student answer]

---

## Question 8

Why does the motor still need an external power source?

> [Student answer]

---

## Question 9

Why is flyback protection still required when PWM is used?

> [Student answer]

---

## Question 10

Why is `initial_value=0.0` desirable?

> [Student answer]

---

## Question 11

What does the `finally` block accomplish?

> [Student answer]

---

## Question 12

Why is an abstraction such as:

```python
MotorController
```

useful?

> [Student answer]

---

# 🚀 53. Improvement Challenge

Choose **one evidence-based improvement**.

Examples:

```text
Improve code organization
Improve command validation
Improve shutdown handling
Improve measurement logging
Improve wiring layout
Improve test automation
Improve configuration management
```

Selected improvement:

```text
________________________________
```

Evidence supporting it:

> [Student answer]

Implementation:

> [Student answer]

Verification test:

```text
________________________________
```

Result:

> [Student answer]

---

# 🎓 54. Lessons Learned

## PWM

> [Student reflection]

## Duty Cycle

> [Student reflection]

## Frequency

> [Student reflection]

## Motor Behavior

> [Student reflection]

## Measurement

> [Student reflection]

## Software Architecture

> [Student reflection]

## Safety

> [Student reflection]

## Robotics

> [Student reflection]

---

# 🧠 55. Knowledge Check

## Question 1

What does PWM stand for?

### Answer

```text
Pulse Width Modulation
```

---

## Question 2

What PWM value represents 25% duty cycle when the API range is `0.0` through `1.0`?

### Answer

```text
0.25
```

---

## Question 3

What does:

```python
motor_pwm.value = 0.0
```

command?

### Answer

```text
0% duty cycle / OFF command
```

---

## Question 4

What does:

```python
motor_pwm.value = 1.0
```

command?

### Answer

```text
100% duty cycle
```

---

## Question 5

What is the difference between PWM frequency and duty cycle?

### Answer

> Frequency describes how often the PWM cycle repeats. Duty cycle describes the fraction of each cycle spent active.

---

## Question 6

Does 50% PWM mean the motor is rotating at exactly 50% of maximum RPM?

### Answer

```text
NO
```

The command is duty cycle, not an RPM measurement.

---

## Question 7

Why do we experimentally determine a startup threshold?

### Answer

> Because the command at which the particular physical motor system begins rotating should be determined from observation rather than assumed.

---

## Question 8

Why does the Week 5 flyback protection remain in Week 6?

### Answer

> The load is still a DC motor and remains inductive. PWM changes how the driver is commanded; it does not turn the motor into a non-inductive load.

---

## Question 9

What type of speed-control system do we currently have if motor RPM is not measured and returned to the controller?

### Answer

```text
Open-loop control
```

---

## Question 10

What additional concept will eventually allow software to compare desired motion with measured motion?

### Answer

```text
Feedback
```

---

# 🗂️ 56. Required Artifact Checklist

## Artifact 01 - README

- [x] Objectives defined.
- [x] PWM theory documented.
- [ ] Experimental evidence completed.

## Artifact 02 - Diagrams

- [ ] `week06-pwm-system-architecture.png`
- [ ] `week06-pwm-duty-cycle.png`
- [ ] `week06-pwm-wiring.png`

## Artifact 03 - Wiring Documentation

- [ ] Week 5 topology verified.
- [ ] GPIO18 documented.
- [ ] Driver documented.
- [ ] External motor power documented.
- [ ] Protection documented.

## Artifact 04 - Software

- [ ] `pwm_basic.py`
- [ ] `pwm_steps.py`
- [ ] `motor_ramp.py`
- [ ] `motor_controller.py`

## Artifact 05 - Test Procedure

- [ ] T01-T09 documented.

## Artifact 06 - Measurements

- [ ] PWM commands recorded.
- [ ] Supply measurements recorded.
- [ ] Startup threshold investigated.
- [ ] Running threshold investigated.

## Artifact 07 - Data

- [ ] `pwm-measurements.csv`
- [ ] `ramp-observations.csv`

## Artifact 08 - Media

- [ ] Bench overview.
- [ ] PWM test states.
- [ ] Optional ramp video.

## Artifact 09 - Diagnostics

- [ ] Prediction documented.
- [ ] Fault introduced safely.
- [ ] Layered diagnosis performed.
- [ ] Root cause documented.
- [ ] Correction verified.

## Artifact 10 - Lessons Learned

- [ ] PWM.
- [ ] Motor behavior.
- [ ] Software architecture.
- [ ] Open-loop control.
- [ ] Robotics connection.

---

# ✅ 57. Definition of Done

Week 6 is complete only when:

```text
[ ] Week 5 motor circuit revalidated
[ ] Motor secured
[ ] Propeller-free condition verified

[ ] Driver identity documented
[ ] Driver PWM suitability reviewed
[ ] PWM frequency documented

[ ] PWM theory explained
[ ] Duty cycle explained
[ ] Frequency explained
[ ] Duty cycle vs. frequency understood

[ ] System diagram completed
[ ] PWM timing diagram completed
[ ] Wiring diagram completed

[ ] Safe initial state implemented
[ ] pwm_basic.py completed
[ ] pwm_steps.py completed
[ ] motor_ramp.py completed
[ ] motor_controller.py completed

[ ] 0% tested
[ ] 10% tested
[ ] 25% tested
[ ] 50% tested
[ ] 75% tested
[ ] 100% tested

[ ] Supply observations recorded
[ ] Raspberry Pi stability verified

[ ] Startup threshold investigated
[ ] Running threshold investigated
[ ] Threshold results compared

[ ] Acceleration ramp tested
[ ] Deceleration ramp tested

[ ] Invalid commands tested
[ ] Software fault diagnosed
[ ] Root cause documented
[ ] Correction verified

[ ] PWM CSV completed
[ ] Ramp observations completed

[ ] Commanded duty cycle distinguished from RPM
[ ] Open-loop control explained
[ ] Feedback concept explained

[ ] Knowledge check completed
[ ] Lessons learned completed

[ ] README reviewed
[ ] Git evidence committed
[ ] Changes pushed
```

---

# 🌿 58. Git Evidence

Check repository state:

```bash
git status
```

Review Week 6:

```bash
git diff -- 06-pwm-motor-control/
```

Stage:

```bash
git add 06-pwm-motor-control/
```

Review staged changes:

```bash
git diff --cached
```

Commit:

```bash
git commit -m "feat(pwm): complete week 6 variable motor control lab"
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

# 🧾 59. Evidence Commit

```text
Commit:

________________________________
```

---

# 📚 60. Sources

## Raspberry Pi Documentation

Used for:

```text
Raspberry Pi GPIO hardware
GPIO interface/reference
PWM hardware background
```

```text
https://www.raspberrypi.com/documentation/
```

---

## GPIO Zero Documentation

Used for:

```text
PWMOutputDevice
PWM output values
frequency
BCM numbering
GPIO output abstractions
```

```text
https://gpiozero.readthedocs.io/
```

---

## Motor Driver Datasheet

Manufacturer:

```text
________________________________
```

Part:

```text
________________________________
```

Datasheet:

```text
________________________________
```

Used to verify:

```text
Input requirements
PWM/switching behavior
Electrical limits
Thermal limits
```

---

## Motor Documentation

Motor:

```text
________________________________
```

Source:

```text
________________________________
```

Used for:

```text
Nominal voltage
Current requirements
Operating limits
```

---

# 🏁 61. Lab Completion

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

## 1. What is PWM?

> [Student answer]

## 2. What is duty cycle?

> [Student answer]

## 3. What is PWM frequency?

> [Student answer]

## 4. What happened as I increased PWM duty cycle?

> [Student answer using evidence.]

## 5. What was the lowest tested command that reliably started my motor?

> [Student answer.]

## 6. What was the lowest command at which the already-running motor continued rotating?

> [Student answer.]

## 7. Why aren't those values necessarily identical?

> [Student answer.]

## 8. Why doesn't 50% PWM prove 50% motor RPM?

> [Student answer.]

## 9. How did I guarantee the motor's default and shutdown command was OFF?

> [Student answer.]

## 10. What did the diagnostic exercise demonstrate?

> [Student answer.]

## 11. What makes the current motor-speed experiment open loop?

> [Student answer.]

## 12. What new information would be required for closed-loop speed control?

> [Student answer.]

## 13. How does Week 6 move us closer to robotics actuator control?

> [Student answer.]