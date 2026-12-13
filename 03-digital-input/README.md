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
check