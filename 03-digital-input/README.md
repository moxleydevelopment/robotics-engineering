# Week 03 - Digital Inputs, Events & Debouncing

> **Course:** Robotics Engineering I  
> **Week:** 03  
> **Repository Folder:** `03-digital-input/`  
> **Student:** [Student Name]  
> **Status:** 🟡 In Progress  
> **Started:** YYYY-MM-DD  
> **Completed:** Not Yet Completed  
> **Evidence Commit:** Not Yet Assigned

---

# 📋 Lab Overview

## Objective

The objective of this lab is to introduce **digital inputs** and event-driven robotics programming.

During Week 2, Python generated physical outputs:

```text
Python
   ↓
GPIO Output
   ↓
LED
```

Week 3 reverses part of that information flow:

```text
Physical World
      ↓
Switch / Sensor
      ↓
GPIO Input
      ↓
Python
```

and then combines input and output:

```text
Physical Input
      ↓
GPIO
      ↓
Python Logic
      ↓
Decision
      ↓
GPIO Output
      ↓
Status LED / Log
```

The student will construct and program:

1. A pushbutton digital input
2. A tilt-switch digital input
3. Raw switch-state observation
4. Mechanical-bounce observation
5. Software debouncing
6. Event-driven callbacks
7. Timestamped event logging
8. A READY/TILT visual status system

---

# 🎯 Learning Objectives

By completing this lab, I will be able to:

- [ ] Explain digital input HIGH and LOW states.
- [ ] Explain why a GPIO input should not be allowed to float.
- [ ] Explain pull-up and pull-down resistors.
- [ ] Explain active-HIGH vs. active-LOW logic.
- [ ] Explain normally-open and normally-closed contacts.
- [ ] Explain mechanical switch bounce.
- [ ] Observe switch bounce experimentally.
- [ ] Apply software debouncing.
- [ ] Use GPIO Zero `Button`.
- [ ] Use `is_pressed`.
- [ ] Use `wait_for_press()`.
- [ ] Use `when_pressed`.
- [ ] Use `when_released`.
- [ ] Explain polling vs. blocking vs. callbacks.
- [ ] Respond to a tilt switch.
- [ ] Drive status LEDs based on input state.
- [ ] Generate timestamped event logs.
- [ ] Diagnose incorrect input behavior.
- [ ] Distinguish software, wiring, and physical-switch faults.

---

# 🧠 1. Digital Input Theory

## 1.1 Input vs. Output

An **output** allows software to command a physical state.

Example:

```text
Python
   ↓
GPIO25
   ↓
Red LED
```

An **input** allows software to observe a physical state.

Example:

```text
Pushbutton
    ↓
GPIO21
    ↓
Python
```

A robotics system commonly uses both.

```text
Sensor
  ↓
Input
  ↓
Software
  ↓
Decision
  ↓
Output
  ↓
Actuator / Indicator
```

---

# 2. Digital HIGH and LOW

A digital GPIO input interprets the electrical state as:

```text
HIGH
```

or:

```text
LOW
```

The Raspberry Pi uses 3.3 V GPIO logic.

Conceptually:

```text
HIGH ≈ 3.3 V
LOW  ≈ 0 V
```

---

# 3. The Floating-Input Problem

A GPIO input needs a defined electrical state.

Consider an input pin connected to a switch:

```text
GPIO21 ─── Switch ─── GND
```

When the switch closes:

```text
GPIO21 ─────────────── GND
```

The GPIO has a defined LOW state.

But when the switch opens:

```text
GPIO21 ─── X
```

the GPIO would have no intentional connection to HIGH or LOW unless a bias is provided.

This condition is called:

```text
FLOATING
```

A floating input can produce unreliable readings because the voltage is not deliberately held in a known logic state.

---

# ⬆️ 4. Pull-Up Resistors

A pull-up resistor gives an input a default HIGH state.

Conceptually:

```text
       3.3 V
         │
   Pull-Up Resistor
         │
         ├──── GPIO21
         │
       Switch
         │
        GND
```

When the switch is open:

```text
GPIO21 = HIGH
```

When the switch closes:

```text
GPIO21 = LOW
```

This is commonly described as:

```text
ACTIVE LOW
```

because the physical action causes the input to transition LOW.

---

# ⬇️ 5. Pull-Down Resistors

A pull-down configuration works in the opposite direction.

Conceptually:

```text
       3.3 V
         │
       Switch
         │
         ├──── GPIO
         │
   Pull-Down Resistor
         │
        GND
```

Open:

```text
GPIO = LOW
```

Closed:

```text
GPIO = HIGH
```

---

# 🔄 6. Active-LOW Logic

Week 3 will primarily use internal pull-ups.

Therefore:

```text
Switch OPEN
    ↓
GPIO HIGH
```

and:

```text
Switch CLOSED
    ↓
GPIO LOW
```

At first this may appear counterintuitive.

The physical event:

```text
BUTTON PRESSED
```

corresponds electrically to:

```text
GPIO LOW
```

However, GPIO Zero's device abstraction allows the program to reason in terms of:

```text
button.is_pressed
```

rather than manually asking whether the raw GPIO voltage is LOW.

---

# 🔘 7. Normally Open and Normally Closed

Switch contacts can be classified by their unactuated state.

## Normally Open - NO

Without physical action:

```text
OPEN CIRCUIT
```

When actuated:

```text
CLOSED CIRCUIT
```

---

## Normally Closed - NC

Without physical action:

```text
CLOSED CIRCUIT
```

When actuated:

```text
OPEN CIRCUIT
```

---

# ⚡ 8. Mechanical Switch Bounce

A mechanical switch does not necessarily transition once from:

```text
OPEN
```

to:

```text
CLOSED
```

The electrical transition may briefly resemble:

```text
HIGH
 LOW
HIGH
 LOW
HIGH
 LOW
 LOW
```

before stabilizing.

This effect is called:

```text
SWITCH BOUNCE
```

Therefore:

```text
One physical button press
```

can potentially produce:

```text
Multiple electrical transitions
```

Week 3 will observe this behavior before applying software debouncing.

---

# 🧹 9. Debouncing

Debouncing prevents rapid mechanical transitions from being interpreted as multiple intentional events.

GPIO Zero provides:

```python
bounce_time
```

Example:

```python
Button(
    21,
    bounce_time=0.05,
)
```

This represents:

```text
0.05 seconds
```

or:

```text
50 milliseconds
```

of software bounce suppression.

The correct debounce interval should be verified experimentally rather than assumed to be universally ideal.

---

# 🧑‍💻 10. Three Ways to Read Inputs

Week 3 introduces three programming models.

---

## 10.1 Polling

The program repeatedly asks:

```python
button.is_pressed
```

Conceptually:

```text
while running:
    ask for state
    process state
    ask again
```

---

## 10.2 Blocking

The program waits:

```python
button.wait_for_press()
```

Conceptually:

```text
PROGRAM
   ↓
WAIT
   ↓
BUTTON PRESS
   ↓
CONTINUE
```

---

## 10.3 Event-Driven Callback

The program registers a function:

```python
button.when_pressed = handle_press
```

Conceptually:

```text
Main Program Running
       │
       ├──── other work
       │
Button Press
       ↓
Callback
       ↓
handle_press()
```

This becomes increasingly important as the robot gains multiple sensors and outputs.

---

# 🛡️ 11. Safety Gate

> **POWER THE RASPBERRY PI OFF BEFORE MODIFYING WIRING.**

Before connecting digital inputs:

- [ ] Raspberry Pi powered down.
- [ ] GPIO21 positively identified.
- [ ] GPIO4 positively identified.
- [ ] Ground positively identified.
- [ ] BCM numbering cross-checked.
- [ ] Physical pin numbers cross-checked.
- [ ] Button terminal arrangement identified.
- [ ] Tilt-switch terminals identified.
- [ ] Inputs connect only to appropriate GPIO/GND paths.
- [ ] No 5 V signal connected to GPIO.
- [ ] No GPIO output pins tied directly together.
- [ ] Red LED has current-limiting resistor.
- [ ] Green LED has current-limiting resistor.
- [ ] Circuit matches schematic.
- [ ] Week 2 LED circuits inspected before reuse.
- [ ] Instructor/peer inspection completed if required.

---

# 📦 12. Bill of Materials

## Hardware

| Component | Qty | Purpose |
|---|---:|---|
| Raspberry Pi | 1 | Controller |
| Breadboard | 1 | Circuit construction |
| Pushbutton | 1 | Manual digital input |
| Tilt switch | 1 | Orientation/motion input |
| Red LED | 1 | TILT/ALERT indicator |
| Green LED | 1 | READY indicator |
| 220-330 Ω resistor | 2 | LED current limiting |
| Jumper wires | Several | Connections |
| Digital multimeter | 1 | Electrical verification |

---

## Software

| Software | Version | Purpose |
|---|---|---|
| Raspberry Pi OS | `[record]` | Operating system |
| Python | `[record]` | Application runtime |
| GPIO Zero | `[record]` | GPIO device abstraction |
| Visual Studio Code | `[record]` | Development |
| Git | `[record]` | Version control |

---

# 🔌 13. Pin Mapping

| Device | Signal | BCM | Physical Pin | Mode |
|---|---|---:|---:|---|
| Pushbutton | BUTTON | GPIO21 | 40 | Input / Pull-Up |
| Tilt switch | TILT | GPIO4 | 7 | Input / Pull-Up |
| Green LED | READY | GPIO25 | 22 | Output |
| Red LED | ALERT | GPIO17 | 11 | Output |
| Ground | GND | N/A | [record] | Common reference |

> The LED assignment deliberately reuses the Week 2 GPIO-controlled status outputs.

---

# 📐 14. System Architecture

Create:

```text
diagrams/week03-digital-input-system.png
```

Architecture:

```text
Pushbutton ──── GPIO21 ───┐
                          │
                          ↓
                       Python
                          │
Tilt Switch ─── GPIO4 ────┤
                          │
              ┌───────────┴───────────┐
              ↓                       ↓
            Logging                Status Logic
                                      │
                         ┌────────────┴────────────┐
                         ↓                         ↓
                     Green LED                  Red LED
                       READY                     TILT
```

---

# 15. Input Wiring

## Pushbutton

Conceptual wiring:

```text
GPIO21
   │
 Pushbutton
   │
  GND
```

GPIO Zero internal pull-up:

```text
OPEN
 ↓
HIGH
 ↓
NOT PRESSED
```

```text
CLOSED
 ↓
LOW
 ↓
PRESSED
```

---

## Tilt Switch

Conceptual wiring:

```text
GPIO4
  │
Tilt Switch
  │
 GND
```

The exact physical interpretation of:

```text
upright
```

and:

```text
tilted
```

must be verified experimentally for the actual switch.

Do not assume orientation from appearance alone.

---

# 🔮 16. Predictions

Record before executing code.

| ID | Condition | Predicted Logical State |
|---|---|---|
| P01 | Button open | Not pressed |
| P02 | Button closed | Pressed |
| P03 | Tilt contact open | Inactive |
| P04 | Tilt contact closed | Active |
| P05 | READY condition | Green ON / Red OFF |
| P06 | TILT condition | Green OFF / Red ON |

---

# 📁 17. Week 3 Repository Structure

Create:

```text
03-digital-input/
│
├── README.md
│
├── src/
│   ├── button_poll.py
│   ├── button_wait.py
│   ├── button_events.py
│   ├── bounce_counter.py
│   └── tilt_status.py
│
├── tests/
│   └── test-procedure.md
│
├── diagrams/
│   └── week03-digital-input-system.png
│
├── data/
│   ├── bounce-results.csv
│   └── events.log
│
└── media/
    ├── bench-overview.jpg
    ├── button-test.jpg
    ├── ready-state.jpg
    └── tilt-state.jpg
```

Create:

```bash
mkdir -p src tests diagrams data media
```

Create files:

```bash
touch src/button_poll.py
touch src/button_wait.py
touch src/button_events.py
touch src/bounce_counter.py
touch src/tilt_status.py
touch tests/test-procedure.md
touch data/bounce-results.csv
touch data/events.log
```

---

# 🔘 18. Project 3A - Poll a Pushbutton

## Objective

Observe the current logical state of a digital input.

File:

```text
src/button_poll.py
```

Suggested implementation:

```python
from time import sleep

from gpiozero import Button


BUTTON_PIN = 21

button = Button(
    BUTTON_PIN,
    pull_up=True,
)


try:
    while True:
        if button.is_pressed:
            print("PRESSED")
        else:
            print("RELEASED")

        sleep(0.1)

except KeyboardInterrupt:
    print("\nStopping.")

finally:
    button.close()
```

---

# 19. Understanding the Code

## Device Creation

```python
button = Button(
    BUTTON_PIN,
    pull_up=True,
)
```

This explicitly documents that the design uses an internal pull-up.

---

## Polling

```python
button.is_pressed
```

returns a logical representation of the device's state.

This allows the program to reason about:

```text
PRESSED
```

rather than manually interpreting raw electrical polarity throughout the application.

---

# ▶️ 20. Run Project 3A

Run:

```bash
python src/button_poll.py
```

Observe:

```text
RELEASED
RELEASED
PRESSED
PRESSED
RELEASED
```

Actual output:

```text
[record]
```

Stop:

```text
Ctrl+C
```

---

# 🧪 21. Project 3A Tests

## T01 - Released State

### Physical Condition

Button released.

### Expected

```text
button.is_pressed == False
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

## T02 - Pressed State

### Physical Condition

Button pressed.

### Expected

```text
button.is_pressed == True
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

# ⏸️ 22. Project 3B - Blocking Input

File:

```text
src/button_wait.py
```

Suggested implementation:

```python
from gpiozero import Button


BUTTON_PIN = 21

button = Button(
    BUTTON_PIN,
    pull_up=True,
)


try:
    print("Waiting for button...")

    button.wait_for_press()

    print("Button pressed.")

    button.wait_for_release()

    print("Button released.")

finally:
    button.close()
```

---

# 23. Observe Blocking Behavior

Run:

```bash
python src/button_wait.py
```

Before pressing the button:

```text
Waiting for button...
```

The program stops progressing until the event occurs.

After press:

```text
Button pressed.
```

After release:

```text
Button released.
```

---

# 🧪 24. Project 3B Test

## T03 - Blocking Wait

### Expected

The program should not execute the next instruction until the required button event occurs.

### Actual

```text
[record]
```

### Status

```text
⬜ NOT RUN
```

---

# ⚡ 25. Project 3C - Event-Driven Inputs

File:

```text
src/button_events.py
```

Suggested implementation:

```python
from datetime import datetime
from signal import pause

from gpiozero import Button


BUTTON_PIN = 21

button = Button(
    BUTTON_PIN,
    pull_up=True,
)


def timestamp():
    return datetime.now().isoformat(timespec="milliseconds")


def handle_pressed():
    print(f"{timestamp()} BUTTON PRESSED")


def handle_released():
    print(f"{timestamp()} BUTTON RELEASED")


button.when_pressed = handle_pressed
button.when_released = handle_released


try:
    print("Monitoring button events. Press Ctrl+C to stop.")
    pause()

except KeyboardInterrupt:
    print("\nStopping.")

finally:
    button.close()
```

---

# 26. Callback Architecture

Instead of continually polling:

```text
while True
 ↓
check button
 ↓
check again
 ↓
check again
```

the program registers event handlers:

```text
BUTTON PRESS
     ↓
handle_pressed()
```

and:

```text
BUTTON RELEASE
     ↓
handle_released()
```

This event-driven model becomes increasingly useful as the robotics systems become more complex.

---

# 🧪 27. Project 3C Tests

## T04 - Press Callback

Expected:

```text
One BUTTON PRESSED event
```

Actual:

```text
[record]
```

Status:

```text
⬜ NOT RUN
```

---

## T05 - Release Callback

Expected:

```text
One BUTTON RELEASED event
```

Actual:

```text
[record]
```

Status:

```text
⬜ NOT RUN
```

---

# 🌀 28. Project 3D - Observe Mechanical Bounce

This experiment intentionally begins with:

```text
No software debounce
```

File:

```text
src/bounce_counter.py
```

The goal is not to force a particular result.

The goal is to determine experimentally whether the actual switch produces repeated transitions and how often.

---

## Raw Test

Configure:

```python
button = Button(
    BUTTON_PIN,
    pull_up=True,
    bounce_time=None,
)
```

Count callbacks produced by a controlled set of physical actuations.

---

## Experimental Procedure

1. Start the program.
2. Confirm `bounce_time=None`.
3. Perform a documented number of deliberate button presses.
4. Count generated press events.
5. Repeat multiple trials.
6. Record results.
7. Stop the program.
8. Enable debounce.
9. Repeat the identical procedure.

---

# 📊 29. Bounce Dataset

Create:

```text
data/bounce-results.csv
```

Structure:

```csv
trial,debounce_s,physical_presses,press_events,extra_events
1,0.00,,,
2,0.00,,,
3,0.00,,,
4,0.05,,,
5,0.05,,,
6,0.05,,,
```

Do not fabricate the data.

---

# 🧹 30. Apply Debouncing

Modify to:

```python
button = Button(
    BUTTON_PIN,
    pull_up=True,
    bounce_time=0.05,
)
```

Repeat the same experiment.

Compare:

```text
Raw events
    vs.
Debounced events
```

---

# 📈 31. Bounce Analysis

| Configuration | Physical Presses | Recorded Press Events | Extra Events |
|---|---:|---:|---:|
| No debounce | `[measure]` | `[measure]` | `[calculate]` |
| Debounced | `[measure]` | `[measure]` | `[calculate]` |

### Questions

1. Did the actual switch exhibit observable bounce?
2. If yes, how many extra events occurred?
3. Did debounce reduce the extra events?
4. Did the chosen debounce interval introduce noticeable response delay?
5. Is 50 ms justified by this experiment?

### Analysis

> [Student analysis]

---

# 📐 32. Project 3E - Tilt Status System

## Objective

Build the first simple **sensor-to-decision-to-output** robotics subsystem.

Architecture:

```text
Tilt Switch
    ↓
GPIO4
    ↓
Python
    ↓
State Decision
    ↓
 ┌──┴──┐
 ↓     ↓
Green  Red
READY  TILT
```

---

# 💻 33. Tilt Status Software

File:

```text
src/tilt_status.py
```

Suggested structure:

```python
from datetime import datetime
from pathlib import Path
from signal import pause

from gpiozero import Button, LED


TILT_PIN = 4
GREEN_LED_PIN = 25
RED_LED_PIN = 17

LOG_FILE = Path("data/events.log")

tilt = Button(
    TILT_PIN,
    pull_up=True,
    bounce_time=0.05,
)

green_led = LED(GREEN_LED_PIN)
red_led = LED(RED_LED_PIN)


def timestamp():
    return datetime.now().isoformat(timespec="milliseconds")


def write_event(state):
    message = f"{timestamp()} {state}"

    print(message)

    with LOG_FILE.open("a", encoding="utf-8") as log_file:
        log_file.write(message + "\n")


def ready():
    red_led.off()
    green_led.on()
    write_event("READY")


def tilted():
    green_led.off()
    red_led.on()
    write_event("TILT")


def all_off():
    green_led.off()
    red_led.off()


tilt.when_pressed = tilted
tilt.when_released = ready


try:
    all_off()

    if tilt.is_pressed:
        tilted()
    else:
        ready()

    print("Monitoring tilt sensor. Press Ctrl+C to stop.")

    pause()

except KeyboardInterrupt:
    print("\nStopping.")

finally:
    all_off()
    tilt.close()
    green_led.close()
    red_led.close()
```

---

# ⚠️ 34. Verify Tilt Orientation

The software names:

```text
READY
```

and:

```text
TILT
```

must match the physical switch behavior.

Before accepting the implementation:

1. Hold the sensor in the intended READY orientation.
2. Read `tilt.is_pressed`.
3. Rotate the sensor.
4. Read the state again.
5. Document which physical orientation closes the switch.
6. Adjust the callback mapping if necessary.

Do not keep incorrect semantics merely because the initial code assumed a particular orientation.

---

# 📝 35. Event Logging

The application writes:

```text
data/events.log
```

Example **format**:

```text
YYYY-MM-DDTHH:MM:SS.mmm READY
YYYY-MM-DDTHH:MM:SS.mmm TILT
YYYY-MM-DDTHH:MM:SS.mmm READY
```

Your actual file must contain real experimental timestamps.

---

# 🧪 36. Tilt-System Tests

## T06 - Startup State

### Expected

The visual state matches the actual physical tilt-switch state at startup.

### Actual

```text
[record]
```

### Status

```text
⬜ NOT RUN
```

---

## T07 - READY State

### Physical Condition

Sensor in documented READY orientation.

### Expected

```text
Green LED = ON
Red LED   = OFF
Log       = READY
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

## T08 - TILT State

### Physical Condition

Sensor moved into documented TILT orientation.

### Expected

```text
Green LED = OFF
Red LED   = ON
Log       = TILT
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

## T09 - Repeated Transitions

Perform multiple:

```text
READY → TILT → READY
```

cycles.

Expected:

- one logical transition per physical change
- LED state matches sensor interpretation
- event sequence is logged
- no program crash

Actual:

```text
[record]
```

Status:

```text
⬜ NOT RUN
```

---

## T10 - Shutdown

Stop with:

```text
Ctrl+C
```

Expected:

```text
Green LED = OFF
Red LED   = OFF
```

Actual:

```text
[record]
```

Status:

```text
⬜ NOT RUN
```

---

# 🐞 37. Intentional Safe Fault

Select a safe fault with Raspberry Pi power removed before changing wiring.

Recommended diagnostic exercise:

```text
Disconnect the tilt-switch ground jumper.
```

Then restart the system and observe.

---

## Prediction

Before introducing the fault:

> [What do you predict the software will observe?]

---

## Observed Behavior

```text
[record]
```

---

# 🔍 38. Root Cause Analysis

Do not immediately assume:

```text
Python is broken.
```

Diagnose systematically.

---

## Layer 1 - Application

Question:

```text
Is Python still running?
```

Evidence:

```text
[record]
```

---

## Layer 2 - GPIO Interpretation

Question:

```text
Does tilt.is_pressed change?
```

Evidence:

```text
[record]
```

---

## Layer 3 - Wiring

Power down.

Inspect:

```text
GPIO4
 ↓
Tilt Switch
 ↓
GND
```

Evidence:

```text
[record]
```

---

## Layer 4 - Component

Use appropriate continuity testing with power removed.

Does the physical switch open and close when its orientation changes?

```text
[record]
```

---

## Verified Root Cause

```text
[record]
```

---

# 🔧 39. Resolution

Correction:

```text
[record]
```

Retest:

```text
T08
```

Result:

```text
⬜ NOT RUN
```

Then repeat:

```text
T09
```

Result:

```text
⬜ NOT RUN
```

The issue is not resolved until the relevant requirement passes again.

---

# 📷 40. Required Evidence

Store under:

```text
media/
```

Required:

```text
media/bench-overview.jpg
media/button-test.jpg
media/ready-state.jpg
media/tilt-state.jpg
```

Optional:

```text
media/tilt-demo.mp4
media/bounce-demo.mp4
```

---

# 📊 41. Test Summary

| Test | Requirement | Status | Evidence |
|---|---|---|---|
| T01 | Button released detected | ⬜ | Terminal |
| T02 | Button press detected | ⬜ | Terminal/photo |
| T03 | Blocking wait verified | ⬜ | Terminal |
| T04 | Press callback fires | ⬜ | Terminal |
| T05 | Release callback fires | ⬜ | Terminal |
| T06 | Correct startup state | ⬜ | Photo/log |
| T07 | READY state correct | ⬜ | `media/ready-state.jpg` |
| T08 | TILT state correct | ⬜ | `media/tilt-state.jpg` |
| T09 | Repeated transitions reliable | ⬜ | `data/events.log` |
| T10 | Safe shutdown | ⬜ | Observation |

---

# 📈 42. Expected vs. Actual Analysis

## Digital Input

| Condition | Expected | Actual | Result |
|---|---|---|---|
| Button released | Not pressed | `[observe]` | ⬜ |
| Button pressed | Pressed | `[observe]` | ⬜ |
| READY orientation | READY | `[observe]` | ⬜ |
| TILT orientation | TILT | `[observe]` | ⬜ |

---

## Bounce

| Test | Expected | Actual | Result |
|---|---|---|---|
| Raw input | May show repeated transitions | `[measure]` | ⬜ |
| Debounced input | More stable events | `[measure]` | ⬜ |

---

# 🚀 43. Improvement

Choose one improvement based on evidence.

Possible improvements:

```text
Tune bounce_time
Improve event log format
Extract logging into a function
Improve state naming
Improve wire organization
Add configuration constants
Add runtime error handling
```

---

## Improvement Selected

```text
[record]
```

## Reason

> [Explain based on evidence.]

## Before

```text
[measurement / behavior]
```

## After

```text
[measurement / behavior]
```

## Verification

```text
[Test ID]
```

---

# 🎓 44. Lessons Learned

## Digital Inputs

> [What did you learn about HIGH/LOW input state?]

---

## Pull Resistors

> [Why must inputs have a defined state?]

---

## Active-LOW Logic

> [Explain why a pressed button can correspond to GPIO LOW.]

---

## Mechanical Systems

> [What did you observe about switch bounce?]

---

## Python

> [Compare polling, blocking waits, and callbacks.]

---

## Debugging

> [How did you distinguish code behavior from physical wiring behavior?]

---

## Robotics

> [Explain why sensors fundamentally change a system compared with Week 2 outputs.]

---

# 🧠 45. Knowledge Check

## Question 1

What is a floating digital input?

### Answer

> An input whose electrical state has not been intentionally biased to a defined logic HIGH or LOW.

---

## Question 2

With the Week 3 pull-up configuration, what is the electrical state when the switch is open?

### Answer

```text
HIGH
```

---

## Question 3

What happens electrically when the switch closes to ground?

### Answer

```text
GPIO input transitions LOW.
```

---

## Question 4

Why can a button be logically "pressed" while the raw input is LOW?

### Answer

> The input is active-low. The physical switch closes the input to ground, while the device abstraction interprets that electrical state as the meaningful event "pressed."

---

## Question 5

What is switch bounce?

### Answer

> A mechanical contact can produce multiple rapid electrical transitions while settling instead of one instantaneous clean transition.

---

## Question 6

What does:

```python
bounce_time=0.05
```

represent?

### Answer

> GPIO Zero applies software bounce suppression for 0.05 seconds after a state change.

---

## Question 7

What is the difference between:

```python
button.is_pressed
```

and:

```python
button.wait_for_press()
```

### Answer

> `is_pressed` queries the current logical state. `wait_for_press()` blocks program progression until a press occurs.

---

## Question 8

What does:

```python
button.when_pressed = handle_pressed
```

do?

### Answer

> It associates the `handle_pressed` callback with the button's press event so the function is executed when that event occurs.

---

## Question 9

Why is this incorrect?

```python
button.when_pressed = handle_pressed()
```

### Answer

> The parentheses invoke the function immediately and assign its return value instead of assigning the function itself as the callback.

---

## Question 10

Why is event-driven programming valuable in robotics?

### Answer

> A robot commonly has multiple sensors and outputs that must react to events while the rest of the program continues operating. Event-driven callbacks allow responses to be associated with device events without structuring the entire application around one blocking input operation.

---

# 🗂️ 46. Required Artifact Checklist

## Artifact 01 - README

- [x] Objectives defined.
- [x] Theory documented.
- [ ] Experimental evidence completed.

## Artifact 02 - Diagram

- [ ] `diagrams/week03-digital-input-system.png`

## Artifact 03 - Pin Map

- [x] GPIO21 documented.
- [x] GPIO4 documented.
- [x] LED outputs documented.
- [ ] Physical wiring independently verified.

## Artifact 04 - Source Code

- [ ] `src/button_poll.py`
- [ ] `src/button_wait.py`
- [ ] `src/button_events.py`
- [ ] `src/bounce_counter.py`
- [ ] `src/tilt_status.py`

## Artifact 05 - Bench Evidence

- [ ] `media/bench-overview.jpg`
- [ ] `media/button-test.jpg`
- [ ] `media/ready-state.jpg`
- [ ] `media/tilt-state.jpg`

## Artifact 06 - Test Procedure

- [ ] T01-T10 documented.

## Artifact 07 - Results

- [ ] T01-T10 executed.
- [ ] `data/bounce-results.csv` completed.
- [ ] `data/events.log` captured.

## Artifact 08 - Problems Encountered

- [ ] Intentional safe fault recorded.
- [ ] Unexpected issues recorded.

## Artifact 09 - Root Cause & Resolution

- [ ] Hypotheses tested.
- [ ] Root cause identified.
- [ ] Correction implemented.
- [ ] Failed test repeated.

## Artifact 10 - Lessons Learned

- [ ] Electrical lesson.
- [ ] Software lesson.
- [ ] Debugging lesson.
- [ ] Robotics lesson.

---

# ✅ 47. Definition of Done

Week 3 is complete only when:

```text
[ ] GPIO21 identified
[ ] GPIO4 identified
[ ] Input wiring verified
[ ] Pull-up behavior explained
[ ] Active-LOW behavior explained
[ ] Pushbutton wired
[ ] Tilt switch wired
[ ] button_poll.py completed
[ ] Released state tested
[ ] Pressed state tested
[ ] button_wait.py completed
[ ] Blocking behavior demonstrated
[ ] button_events.py completed
[ ] Callbacks demonstrated
[ ] Raw bounce experiment completed
[ ] bounce-results.csv completed
[ ] Debounce enabled
[ ] Raw vs debounced results compared
[ ] tilt_status.py completed
[ ] READY orientation empirically identified
[ ] TILT orientation empirically identified
[ ] Green READY indication verified
[ ] Red TILT indication verified
[ ] events.log captured
[ ] Repeated transitions tested
[ ] Safe shutdown verified
[ ] Intentional safe fault introduced
[ ] Fault diagnosed
[ ] Fault corrected
[ ] Failed test rerun
[ ] Bench evidence captured
[ ] Analysis completed
[ ] Lessons learned completed
[ ] Knowledge check completed
[ ] README reviewed
[ ] Git evidence committed
[ ] Changes pushed
```

---

# 🌿 48. Git Evidence

Check:

```bash
git status
```

Review Week 3:

```bash
git diff -- 03-digital-input/
```

Stage:

```bash
git add 03-digital-input/
```

Review staged evidence:

```bash
git diff --cached
```

Commit:

```bash
git commit -m "feat(inputs): complete week 3 digital input lab"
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

# 📚 49. Sources

## GPIO Zero Input Devices

Used for:

```text
Button
pull_up
bounce_time
is_pressed
wait_for_press
when_pressed
when_released
```

```text
https://gpiozero.readthedocs.io/en/latest/api_input.html
```

---

## GPIO Zero FAQ

Used for:

```text
Polling
Blocking waits
Callbacks
Keeping callback-driven programs alive
```

```text
https://gpiozero.readthedocs.io/en/latest/faq.html
```

---

## Raspberry Pi Hardware Documentation

Used for:

```text
GPIO logic
3.3 V GPIO
Pull-up / pull-down concepts
GPIO safety
```

```text
https://www.raspberrypi.com/documentation/
```

---

# 🏁 50. Lab Completion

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

After completing Week 3, answer:

## 1. What did I expect?

> [Student answer]

## 2. What actually happened?

> [Student answer]

## 3. Did I observe mechanical bounce?

> [Student answer supported by `bounce-results.csv`]

## 4. How did debouncing affect the result?

> [Student answer supported by measurements]

## 5. What was the most important failure or discrepancy?

> [Student answer]

## 6. How did I prove the repaired system worked?

> [Student answer with Test ID and evidence]

## 7. What principle will I carry into Week 4?

> [Student answer]