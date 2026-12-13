# 🤖 Robotics Engineering I-IV

> **From Electronics Fundamentals to Autonomous UAV Systems**

This repository is a 32-week, project-based robotics engineering curriculum designed to take a junior developer from basic electronics and Python-controlled hardware through sensors, embedded interfaces, control systems, PID, PX4 simulation, MAVSDK telemetry, and an autonomous UAV systems capstone.

The program emphasizes both **software engineering** and **engineering documentation**.

You are not finished with a lab simply because the hardware works.

Every lab must demonstrate:

1. What you designed
2. What you predicted
3. What you built
4. What you measured
5. How you tested it
6. What failed
7. How you diagnosed it
8. How you improved it

---

# 📚 Program Overview

| Course | Weeks | Focus |
|---|---:|---|
| Course I | 1-8 | Electronics & Physical Computing Foundations |
| Course II | 9-16 | Sensors, Data & Embedded Interfaces |
| Course III | 17-24 | Robotics & Control Engineering |
| Course IV | 25-32 | UAV Systems Engineering & Capstone |

**Recommended pace:** 6-8 hours per week

**Target program duration:** 32 weeks

**Primary development environment:**

- Raspberry Pi
- Raspberry Pi OS
- Python 3
- GPIO Zero
- Visual Studio Code
- VS Code Remote - SSH
- Git
- GitHub
- PX4
- Gazebo
- QGroundControl
- MAVSDK

---

# 🎯 Program Learning Outcomes

By the end of the program, you should be able to:

- Build and diagnose basic electronic circuits.
- Work safely with Raspberry Pi GPIO.
- Develop Python applications that interact with physical hardware.
- Work with digital inputs and outputs.
- Control LEDs, buzzers, motors, and servos.
- Use PWM for output control.
- Communicate with devices using I2C and SPI.
- Acquire analog measurements with an ADC.
- Collect and log sensor telemetry.
- Filter noisy sensor measurements.
- Use accelerometers and gyroscopes.
- Calibrate sensors.
- Implement basic sensor fusion.
- Explain closed-loop feedback.
- Implement and tune a PID controller.
- Build a one-axis stabilization system.
- Use Git and GitHub for engineering traceability.
- Build software using professional repository practices.
- Run PX4 Software-in-the-Loop simulations.
- Interact with simulated vehicles using MAVSDK.
- Design and verify a robotics system using acceptance tests.

---

# 🧭 The 8-Step Engineering Method

Every lab in this repository follows the same engineering process.

## 1. DESIGN

Before wiring or coding:

- Read the lab requirements.
- Identify inputs and outputs.
- Identify required components.
- Create the schematic.
- Determine GPIO assignments.
- Determine power requirements.
- Identify safety limits.

### Deliverables

- Schematic
- Wiring/pin table
- Component list

---

## 2. PREDICT

Determine what should happen **before running the experiment**.

Examples:

- Expected voltage
- Expected LED current
- Expected sensor value
- Expected servo angle
- Expected state transition
- Expected controller response

Write calculations when applicable.

Example:

```text
V = I × R

I = V / R
```

Do not change the predicted value after seeing the measurement.

The difference between prediction and observation is part of the experiment.

---

## 3. BUILD

Construct the circuit or software system.

For physical labs:

1. Disconnect power.
2. Build the circuit.
3. Compare wiring with the schematic.
4. Verify component orientation.
5. Verify the ground path.
6. Verify supply voltage.
7. Have the circuit inspected if required.
8. Apply power.

For software-only labs:

1. Create the required folder.
2. Create the Python environment.
3. Create the source files.
4. Implement the smallest functional version.
5. Run a smoke test.

---

## 4. MEASURE

Collect actual data.

Depending on the experiment, measure:

- Voltage
- Current
- Resistance
- ADC values
- Temperature
- Sensor values
- PWM duty cycle
- Servo position
- Loop timing
- Control error
- State transitions
- Simulator telemetry

Never write:

```text
It worked.
```

when you can write:

```text
Expected voltage: 3.30 V
Measured voltage: 3.27 V
Difference: -0.03 V
```

---

## 5. TEST

Execute a documented test procedure.

At minimum, consider:

- Normal operation
- Boundary conditions
- Safe failure condition
- Recovery behavior

Record:

```text
Expected Result
Actual Result
PASS / FAIL
Evidence
```

---

## 6. DIAGNOSE

When something fails, do not immediately rebuild everything.

Reduce the problem to the smallest failing subsystem.

Example:

```text
Servo not moving
    ↓
Is Python running?
    ↓
Is GPIO changing?
    ↓
Is signal reaching servo?
    ↓
Does servo have 5 V power?
    ↓
Is common ground connected?
```

Document the investigation.

Failures are part of the engineering evidence.

---

## 7. DOCUMENT

Update the lab repository with:

- Code
- Diagrams
- Measurements
- Test procedures
- Test results
- Photos
- Problems
- Root cause
- Resolution
- Lessons learned

Then commit the lab evidence.

---

## 8. IMPROVE

Make at least one improvement when practical.

Examples:

- Refactor duplicated Python code.
- Improve variable names.
- Add input validation.
- Add a test.
- Improve wiring.
- Reduce sensor noise.
- Add error handling.
- Improve logging.
- Improve documentation.

Then rerun the affected tests.

---

# 💻 Development Environment

The recommended workflow uses **Visual Studio Code on the developer computer** connected to the Raspberry Pi through **Remote - SSH**.

The Raspberry Pi is the development target.

Code that interacts with GPIO should execute on the Raspberry Pi.

---

# 🛠 Initial Raspberry Pi Setup

Update packages:

```bash
sudo apt update
sudo apt full-upgrade -y
```

Install the core development tools:

```bash
sudo apt install -y \
    git \
    python3 \
    python3-venv \
    python3-gpiozero
```

Verify:

```bash
python3 --version
git --version
```

---

# 🖥 Visual Studio Code Setup

Install on the development computer:

- Visual Studio Code
- Remote - SSH extension
- Python extension
- Git support

Connect to the Raspberry Pi:

```text
Ctrl+Shift+P
```

Select:

```text
Remote-SSH: Connect to Host
```

Connect to the Raspberry Pi.

Open the repository:

```text
~/Repo/robotics_engineering/robotics-engineering
```

The repository root should be the folder opened in VS Code.

---

# 🐍 Python Virtual Environment

From the repository root:

```bash
cd ~/Repo/robotics_engineering/robotics-engineering
```

Create the environment:

```bash
python3 -m venv .venv --system-site-packages
```

Activate it:

```bash
source .venv/bin/activate
```

Verify:

```bash
which python
python --version
```

The terminal prompt should normally show:

```text
(.venv)
```

while the environment is active.

---

# 📁 Repository Structure

The final repository should evolve toward this structure:

```text
robotics-engineering/
│
├── README.md
├── .gitignore
├── requirements.txt
│
├── docs/
│   ├── safety.md
│   ├── pin-conventions.md
│   └── troubleshooting.md
│
├── 01-electronics/
├── 02-gpio/
├── 03-digital-input/
├── 04-transistors/
├── 05-dc-motor/
├── 06-pwm/
├── 07-servo/
├── 08-state-machine/
│
├── 09-shift-register/
├── 10-i2c-lcd/
├── 11-analog/
├── 12-mcp3008/
├── 13-servo-controller/
├── 14-sensors/
├── 15-filtering/
├── 16-telemetry-console/
│
├── 17-coordinate-systems/
├── 18-imu/
├── 19-calibration/
├── 20-sensor-fusion/
├── 21-controls/
├── 22-pid/
├── 23-stabilizer/
├── 24-self-leveling-platform/
│
├── 25-quadcopter-architecture/
├── 26-flight-controller-architecture/
├── 27-px4-sitl/
├── 28-failsafe-testing/
├── 29-mavsdk/
├── 30-uav-power/
├── 31-uav-design/
│
└── capstone/
```

> **Important:** If existing curriculum folder names already differ from this example, preserve the existing repository names rather than renaming completed work merely to match this diagram.

---

# 📦 Standard Lab Folder Structure

Each lab should normally contain:

```text
NN-lab-name/
│
├── README.md
│
├── src/
│   └── main.py
│
├── tests/
│
├── diagrams/
│
├── data/
│
└── media/
```

Some labs will not need every directory.

For example, Week 1 does not require Python source code.

Create directories only when they serve the lab.

---

# ✅ The 10 Required Engineering Artifacts

Every completed lab must contain or reference the following artifacts.

---

# Artifact 01: Lab README

## Purpose

The lab README is the primary engineering report.

Someone who did not participate in the experiment should be able to understand:

- What the lab tested
- How the system was built
- How to reproduce it
- What happened
- What was learned

## File

```text
README.md
```

## Create It

From the lab folder:

```bash
touch README.md
```

Open the file in VS Code.

Use this template:

```markdown
# Week NN - Lab Name

## Objective

Describe what the experiment is intended to demonstrate.

## Safety Gate

List the safety checks required before power-on.

## Theory

Explain the engineering concepts being tested.

## Schematic

diagrams/schematic.png

## Component List

| Component | Quantity | Value / Part | Purpose |
|---|---:|---|---|
| Example | 1 | Example | Example |

## Wiring / Pin Map

| Source | Pin | Destination | Purpose |
|---|---|---|---|
| Example | Example | Example | Example |

## Calculations / Predictions

Show expected values before running the experiment.

## Build Procedure

1. Step one
2. Step two
3. Step three

## How to Run

Explain exactly how the software or experiment is started.

## Test Procedure

Describe how functionality is verified.

## Expected Results

Record predicted results.

## Actual Results

Record measured results.

## Analysis

Compare expected and actual behavior.

## Problems Encountered

Document problems.

## Root Cause & Resolution

Explain the diagnostic process and solution.

## Lessons Learned

Explain the engineering lessons from the lab.

## Evidence

Include:

- photographs
- data files
- terminal output
- test results
- Git commit

## Sources

List documentation and datasheets used.
```

## Acceptance Criteria

The README is complete when another developer can reproduce the lab without asking the original developer how it was built.

---

# Artifact 02: Circuit or System Schematic

## Purpose

The schematic describes the electrical or logical architecture.

For an electronics lab, show:

- Power
- Ground
- Components
- Component values
- GPIO pins
- Signals
- Connections

For software/system labs, create a block or architecture diagram instead.

## Directory

```text
diagrams/
```

Create it:

```bash
mkdir -p diagrams
```

## Recommended File Names

```text
diagrams/schematic.png
diagrams/wiring-diagram.png
diagrams/system-architecture.png
diagrams/state-machine.png
diagrams/control-loop.png
```

## Creation Process

1. Read the component datasheets.
2. Identify power requirements.
3. Identify ground.
4. Identify signal connections.
5. Label every GPIO.
6. Include resistor/component values.
7. Show signal direction when helpful.
8. Export the diagram.
9. Save it under `diagrams/`.
10. Embed it in the README.

Example:

```markdown
diagrams/gpio-led-schematic.png
```

## Recommended Tools

Use an appropriate tool such as:

- KiCad
- Fritzing
- diagrams.net / draw.io
- Mermaid for software/system diagrams

## Acceptance Criteria

The schematic and the physical circuit must agree.

If the schematic says:

```text
GPIO25
```

but the circuit uses:

```text
GPIO17
```

the artifact fails review until one is corrected.

---

# Artifact 03: Wiring and Pin-Mapping Table

## Purpose

The pin table connects the schematic, software, and physical build.

Create the table inside the lab README.

Example:

```markdown
| Device | BCM GPIO | Physical Pin | Direction | Connection | Notes |
|---|---:|---:|---|---|---|
| Red LED | GPIO25 | 22 | Output | LED anode | Series resistor |
| Green LED | GPIO17 | 11 | Output | LED anode | Series resistor |
| Ground | GND | 6 | Ground | Breadboard ground rail | Common ground |
```

For buses:

```markdown
| Signal | Raspberry Pi GPIO | Physical Pin | Device |
|---|---|---:|---|
| SDA | GPIO2 | 3 | I2C device |
| SCL | GPIO3 | 5 | I2C device |
```

## Process

Before wiring:

1. Determine each signal.
2. Find the correct Raspberry Pi GPIO.
3. Record both BCM and physical pin number where applicable.
4. Record signal direction.
5. Record the destination.
6. Verify voltage compatibility.
7. Compare the completed table against the schematic.

## Acceptance Criteria

Three things must agree:

```text
Python code
    =
Pin table
    =
Physical wiring
```

---

# Artifact 04: Python Source Code

## Purpose

The `src/` directory contains the software implementation.

Create it:

```bash
mkdir -p src
```

Create the initial file:

```bash
touch src/main.py
```

Example structure:

```text
src/
├── main.py
├── sensors.py
├── controller.py
├── display.py
└── logger.py
```

Do not create multiple modules merely to make the repository appear complicated.

Split code when components have clear responsibilities.

## Basic Python Standard

Prefer:

```python
def read_sensor():
    pass


def update_display(value):
    pass


def main():
    value = read_sensor()
    update_display(value)


if __name__ == "__main__":
    main()
```

over putting the entire application at module scope.

## Naming

Prefer:

```python
temperature_c
servo_angle
alarm_active
target_angle
```

instead of:

```python
x
a
thing
data2
```

unless short names have a clear mathematical meaning.

## Run the Application

From the lab directory:

```bash
python src/main.py
```

Document the exact command in `README.md`.

## Acceptance Criteria

The source code should:

- Be readable
- Use meaningful names
- Avoid unnecessary duplication
- Separate major responsibilities
- Handle expected errors
- Avoid unexplained magic numbers
- Run using the documented command
- Avoid unhandled exceptions during nominal operation

---

# Artifact 05: Bench Photo or Demonstration Media

## Purpose

Media provides evidence that the physical system was actually assembled and tested.

Create:

```bash
mkdir -p media
```

Suggested names:

```text
media/bench-overview.jpg
media/wiring-closeup.jpg
media/test-result.jpg
media/demo.mp4
```

## Photograph Checklist

A useful photograph should show:

- Raspberry Pi
- Breadboard
- Relevant components
- Wiring
- Power source
- Observable output

Avoid photographs where the important wiring cannot be seen.

## Add to README

```markdown
## Bench Setup

media/bench-overview.jpg
```

## Acceptance Criteria

Another developer should be able to compare the photograph against the wiring table and schematic.

---

# Artifact 06: Test Procedure

## Purpose

The test procedure tells another engineer exactly how to reproduce the verification.

Create:

```text
tests/test-procedure.md
```

Create the directory and file:

```bash
mkdir -p tests
touch tests/test-procedure.md
```

Template:

```markdown
# Test Procedure

## Preconditions

- Wiring inspected
- Correct supply voltage verified
- Required software installed
- Virtual environment active

## Test T01 - Power-On State

### Steps

1. Disconnect actuator power.
2. Verify wiring.
3. Apply system power.
4. Start the application.
5. Observe initial state.

### Expected Result

System enters the documented safe/default state.

### Actual Result

Record observation.

### Result

PASS / FAIL

### Evidence

Reference photograph, log, measurement, or data file.
```

## Acceptance Criteria

A different developer can execute the test without needing additional instructions.

---

# Artifact 07: Test Results and Data

## Purpose

Test results provide quantitative evidence.

Create:

```bash
mkdir -p data
```

Possible files:

```text
data/measurements.csv
data/telemetry.csv
data/pid-log.csv
data/test-results.csv
```

Example:

```csv
test_id,expected,actual,result
T01,3.30,3.28,PASS
T02,LED ON,LED ON,PASS
T03,LED OFF,LED OFF,PASS
```

For measurements, always include units in either:

- column names,
- metadata,
- or README documentation.

Better:

```csv
sample,time_s,voltage_v
1,0.0,3.28
2,1.0,3.27
3,2.0,3.28
```

than:

```csv
1,0,3.28
2,1,3.27
```

## Acceptance Criteria

The recorded data should support the conclusion made in the README.

---

# Artifact 08: Problems Encountered

## Purpose

Engineering documentation includes failures.

Add this section to `README.md`:

```markdown
## Problems Encountered

### Problem 1 - LED Did Not Illuminate

**Observed behavior**

The application executed without an exception, but the LED remained off.

**Expected behavior**

The LED should illuminate when GPIO25 is HIGH.

**Evidence**

Measured voltage at the GPIO output:

```text
3.29 V
```

The output was therefore present even though the LED remained off.
```

Do not write:

```text
The circuit didn't work.
```

Describe the actual symptom.

## Acceptance Criteria

Each problem should identify:

- observed behavior
- expected behavior
- relevant evidence

---

# Artifact 09: Root Cause and Resolution

## Purpose

This proves debugging ability.

Continue the problem documentation with:

```markdown
## Root Cause & Resolution

### Problem 1

**Hypothesis 1**

Python did not drive the GPIO HIGH.

**Test**

Measured GPIO output.

**Result**

3.29 V measured.

**Conclusion**

Hypothesis rejected.

---

**Hypothesis 2**

LED polarity is incorrect.

**Test**

Power removed and LED orientation inspected.

**Result**

LED installed backwards.

**Root Cause**

LED polarity reversed.

**Resolution**

LED orientation corrected.

**Retest**

T01 repeated.

**Result**

PASS.
```

The important pattern is:

```text
Symptom
   ↓
Hypothesis
   ↓
Test
   ↓
Evidence
   ↓
Conclusion
   ↓
Correction
   ↓
Retest
```

## Acceptance Criteria

A resolution is not complete until the failed test has been rerun.

---

# Artifact 10: Lessons Learned

## Purpose

This connects the experiment to engineering knowledge.

Add to the README:

```markdown
## Lessons Learned

### Technical

I learned that GPIO numbering in the Python program must match the BCM number documented in the wiring table.

### Debugging

I learned to verify electrical output before changing software that is already executing correctly.

### Engineering

I learned that a working prototype alone is insufficient evidence. Measurements and repeatable tests are necessary to demonstrate that the design behaves as expected.

### Next Improvement

The next revision will move pin assignments into named configuration constants.
```

Avoid:

```text
I learned a lot.
```

Explain **what changed in your understanding**.

---

# 🧪 Standard Test Matrix

Use this pattern when appropriate:

| Test ID | Test | Expected Result | Actual Result | Status | Evidence |
|---|---|---|---|---|---|
| T01 | Power-on state | Safe default state | | ⬜ | |
| T02 | Normal operation | Correct output | | ⬜ | |
| T03 | Boundary condition | Bounded response | | ⬜ | |
| T04 | Fault condition | Fault detected | | ⬜ | |
| T05 | Recovery | Normal operation restored | | ⬜ | |

Status values:

```text
⬜ NOT RUN
✅ PASS
❌ FAIL
⚠️ BLOCKED
```

---

# 📊 Expected vs. Actual Analysis

When measurements are available, compare prediction and observation.

Example:

| Measurement | Expected | Actual | Difference | Result |
|---|---:|---:|---:|---|
| Supply Voltage | 3.30 V | 3.28 V | -0.02 V | PASS |
| LED Current | 5.9 mA | 5.7 mA | -0.2 mA | PASS |

Do not hide differences.

Explain them.

Possible contributors include:

- component tolerance
- measurement uncertainty
- supply variation
- contact resistance
- sensor noise
- calibration error
- timing variation

---

# 🌿 Git Workflow

Each lab should have traceable Git history.

Start by checking repository state:

```bash
git status
```

Update the local branch when appropriate:

```bash
git pull --rebase
```

Create or edit the lab files.

Then inspect:

```bash
git status
git diff
```

Stage only the relevant files:

```bash
git add 01-electronics/
```

Commit:

```bash
git commit -m "feat(electronics): complete week 1 LED lab"
```

Push:

```bash
git push
```

Verify:

```bash
git status
```

A clean result should report:

```text
nothing to commit, working tree clean
```

---

# 📝 Commit Message Convention

Use descriptive commits.

Recommended pattern:

```text
type(scope): description
```

Examples:

```text
feat(gpio): add two-led status controller
```

```text
test(inputs): document debounce comparison
```

```text
fix(servo): clamp calibrated endpoint range
```

```text
docs(electronics): add measured voltage results
```

```text
refactor(pid): separate controller from sensor acquisition
```

Useful types:

```text
feat
fix
test
docs
refactor
chore
```

Avoid messages such as:

```text
update
```

```text
stuff
```

```text
fixed it
```

```text
changes
```

The commit history is part of the engineering documentation.

---

# 🛡️ Hardware Safety Rules

## Power Off Before Wiring

Disconnect power before changing physical connections.

---

## Verify Rails Before Connecting GPIO

Measure the power rail with a multimeter before connecting sensitive components or Raspberry Pi GPIO.

---

## GPIO Is a Control Interface

Do not use GPIO as the power source for motors or other high-current loads.

Use an appropriate switching/driver stage.

---

## Common Ground

When an external supply provides power to a device controlled by the Raspberry Pi, verify whether the design requires a common signal reference.

---

## Inductive Loads

Motors, relays, and similar inductive loads require appropriate switching and transient protection.

Verify the switching device and protection components against the actual load requirements.

---

## Component Pinouts

Never assume a transistor, sensor, IC, or module has the same physical pinout as a visually similar component.

Verify:

```text
Manufacturer
Part number
Package
Datasheet
Pinout
```

before wiring.

---

## I2C Voltage Compatibility

Do not assume that an I2C module powered from 5 V presents 3.3 V-safe SDA/SCL levels.

Measure and verify the electrical interface first.

Use appropriate level translation when required by the actual module.

---

## Servo Power

Servos should use an appropriate external supply rather than relying on GPIO for power.

Verify common ground where required by the signal architecture.

---

## Motors

All instructional motor experiments in this curriculum are **propeller-free bench tests**.

Do not attach propellers or other flight hardware during these labs.

---

# 🐞 Debugging Workflow

When a system fails, work from fundamentals upward.

## Step 1 - Power

```text
Is the correct voltage present?
```

## Step 2 - Ground

```text
Is the required reference/common ground present?
```

## Step 3 - Wiring

```text
Does the physical circuit match the pin table?
```

## Step 4 - Component Orientation

```text
Are polarized or pin-specific components installed correctly?
```

## Step 5 - Interface

```text
Does the OS detect the I2C/SPI/etc. device?
```

## Step 6 - Minimal Software Test

Reduce the system.

Example:

```python
from gpiozero import LED
from time import sleep

led = LED(25)

led.on()
sleep(2)
led.off()
```

If the minimal test works, the hardware path is probably functional and attention can move up the software stack.

## Step 7 - Integration

Reintroduce one subsystem at a time.

Avoid changing multiple variables simultaneously during diagnosis.

---

# 🧪 Software Testing Strategy

The repository uses multiple levels of testing.

## Level 1 - Pure Unit Test

Test mathematics or logic without hardware.

Examples:

```text
mapping
clamping
filtering
PID calculations
state transitions
unit conversions
```

---

## Level 2 - Component Test

Test one physical subsystem.

Examples:

```text
LED
button
servo
ADC
LCD
IMU
```

---

## Level 3 - Integration Test

Combine several subsystems.

Example:

```text
Potentiometer
     ↓
MCP3008
     ↓
Python mapping
     ↓
Servo
     ↓
LCD
```

---

## Level 4 - System Test

Verify the complete system.

Example:

```text
Sensors
   ↓
State Machine
   ↓
Control Logic
   ↓
Actuators
   ↓
Telemetry
   ↓
Fault Handling
```

---

## Level 5 - Acceptance Test

The capstone uses explicit acceptance requirements.

Each test requires:

```text
Requirement
Procedure
Expected Result
Actual Result
PASS / FAIL
Evidence
```

---

# 📅 32-Week Learning Roadmap

## Course I - Electronics & Physical Computing

### Week 01 - Electronics Laboratory Fundamentals

Repository:

```text
01-electronics/
```

Topics:

- Voltage
- Current
- Resistance
- Power
- Breadboard topology
- Multimeter use
- LED circuits
- Measurements
- Fault diagnosis

Primary deliverable:

**Formal engineering lab report**

---

### Week 02 - Raspberry Pi GPIO

```text
02-gpio/
```

Build:

```text
Python
   ↓
GPIO
   ↓
LED
```

Learn:

- BCM numbering
- Physical pins
- HIGH/LOW
- GPIO Zero
- Output control

---

### Week 03 - Digital Inputs

```text
03-digital-input/
```

Learn:

- Pull-up/pull-down
- Floating inputs
- Buttons
- Tilt sensors
- Contact bounce
- Debouncing
- Event logging

---

### Week 04 - Transistors

```text
04-transistors/
```

Learn:

```text
GPIO
   ↓
Current-limited control
   ↓
Switching device
   ↓
Load
```

Focus:

- BJT switching concepts
- Base
- Collector
- Emitter
- Saturation
- Load isolation

---

### Week 05 - Inductive Loads

```text
05-dc-motor/
```

Learn:

- Inductance
- Back EMF
- Flyback protection
- External load power
- Common grounds
- Motor startup behavior

---

### Week 06 - PWM

```text
06-pwm/
```

Experiment with:

```text
25%
50%
75%
100%
```

using:

- LED
- Protected DC motor circuit
- Buzzer

---

### Week 07 - Servo Systems

```text
07-servo/
```

Build:

```text
Python
   ↓
Servo command
   ↓
Mechanical pointer
```

Learn calibration and safe mechanical limits.

---

### Week 08 - Course I Project

```text
08-state-machine/
```

Build:

```text
BOOT
 ↓
READY
 ↓
MOVEMENT
 ↓
ALERT
 ↓
RESET
```

Integrate:

- Button
- Tilt sensor
- LEDs
- Servo
- Buzzer

---

# Course II - Sensors, Data & Embedded Interfaces

## Week 09 - Shift Register

```text
09-shift-register/
```

Build:

```text
Raspberry Pi
     ↓
DATA / CLOCK / LATCH
     ↓
74HC595
     ↓
8 LEDs
```

---

## Week 10 - I2C LCD

```text
10-i2c-lcd/
```

Learn:

- SDA
- SCL
- Device addresses
- Bus scanning
- Voltage compatibility

Build a simple status display.

---

## Week 11 - Analog Electronics

```text
11-analog/
```

Experiment with:

- Potentiometer
- Photoresistor
- Thermistor
- Temperature sensor
- Voltage dividers

---

## Week 12 - SPI + MCP3008

```text
12-mcp3008/
```

Build:

```text
Potentiometer
      ↓
MCP3008 ADC
      ↓
SPI
      ↓
Raspberry Pi
      ↓
LCD
```

---

## Week 13 - Human-Machine Interface

```text
13-servo-controller/
```

Build:

```text
Potentiometer
      ↓
ADC
      ↓
Mapping
      ↓
Servo

        +
        
LCD Feedback
```

Learn:

- Scaling
- Deadband
- Clamping
- Calibration

---

## Week 14 - Environmental Sensors

```text
14-sensors/
```

Collect:

- Temperature
- Light
- Other analog measurements

Create:

```text
telemetry.csv
```

---

## Week 15 - Filtering

```text
15-filtering/
```

Compare:

```text
Raw
Moving Average
EMA
Outlier Handling
```

Analyze:

```text
Noise ↔ Responsiveness
```

---

## Week 16 - Robotic Telemetry Console

```text
16-telemetry-console/
```

Integrate Course I and II components into a multi-screen instrumentation system.

---

# Course III - Robotics & Control Engineering

## Week 17 - Coordinate Systems

Learn:

```text
X
Y
Z

Roll
Pitch
Yaw
```

Define and document one consistent coordinate convention.

---

## Week 18 - IMU

Acquire:

```text
Accel X
Accel Y
Accel Z

Gyro X
Gyro Y
Gyro Z
```

---

## Week 19 - Sensor Calibration

Measure:

```text
Bias
Offset
Drift
```

Create:

```text
calibration.json
```

---

## Week 20 - Sensor Fusion

Compare:

```text
Accelerometer
      +
Gyroscope
      ↓
Complementary Filter
      ↓
Attitude Estimate
```

---

## Week 21 - Closed-Loop Control

Implement:

```text
Setpoint
    ↓
Error
    ↓
Controller
    ↓
Actuator
    ↓
System
    ↓
Sensor
    └──────── Feedback
```

---

## Week 22 - PID

Implement:

```text
P = Kp × error
```

```text
I = accumulated error
```

```text
D = rate of error change
```

Then investigate:

- rise time
- overshoot
- settling
- steady-state error
- saturation

---

## Week 23 - One-Axis Stabilizer

Build a **propeller-free** stabilization trainer:

```text
IMU
 ↓
Filter
 ↓
PID
 ↓
Servo
 ↓
Platform
```

---

## Week 24 - Self-Leveling Instrument Platform

Add:

- Adjustable setpoint
- Emergency disengage
- Telemetry logging
- Step-response analysis

Record:

```text
timestamp
setpoint
measured_angle
control_output
error
```

---

# Course IV - UAV Systems Engineering

## Week 25 - Quadcopter Physics & Architecture

Study:

- Thrust
- Torque
- Roll
- Pitch
- Yaw
- Center of gravity
- Motor geometry

No physical propeller testing is required.

---

## Week 26 - Flight-Controller Architecture

Study:

```text
Raspberry Pi
Companion Computer
       ↓
     MAVLink
       ↓
Flight Controller
       ↓
      ESCs
       ↓
     Motors
```

Identify which responsibilities belong to:

```text
Linux companion computer
```

versus:

```text
real-time flight controller
```

---

## Week 27 - PX4 SITL

```text
27-px4-sitl/
```

Build and run a simulated PX4 vehicle.

Record:

- PX4 version/commit
- OS environment
- simulator environment
- build result
- telemetry connection
- troubleshooting evidence

---

## Week 28 - Virtual Flight & Failsafe Testing

```text
28-failsafe-testing/
```

Test controlled simulated scenarios.

Record for each test:

```text
Initial condition
Fault/event
Expected response
Observed response
Recovery
Evidence
```

---

## Week 29 - MAVSDK Telemetry

```text
29-mavsdk/
```

Build:

```text
PX4 SITL
   ↓
MAVLink
   ↓
MAVSDK Python
   ↓
Telemetry
   ↓
Logging / Display
```

Design explicit handling for communication loss and stale telemetry.

---

## Week 30 - UAV Power Systems

```text
30-uav-power/
```

Perform design analysis using manufacturer data.

Document:

- assumptions
- units
- component requirements
- source data
- calculations
- margins

This portion of the curriculum is analytical and propeller-free.

---

## Week 31 - Aircraft Design Project

```text
31-uav-design/
```

Produce:

1. Requirements
2. Block diagram
3. Power budget
4. Mass budget
5. Wiring diagram
6. FMEA
7. Test plan
8. Software architecture

---

# 🏁 Week 32 - CAPSTONE

```text
capstone/
```

# Autonomous UAV Systems Development Platform

The capstone combines two systems:

## Part A - Physical Robotics Trainer

A low-energy, propeller-free physical system demonstrating:

```text
Sensors
Controls
State Machine
Servo
Display
Indicators
Fault Handling
```

## Part B - Virtual UAV

```text
PX4 SITL
   ↓
Gazebo
   ↓
MAVSDK
   ↓
Python Application
   ↓
Telemetry
   ↓
Physical Trainer / Logs
```

---

# ✅ Capstone Acceptance Tests

## T01

System starts in a safe/disarmed state.

## T02

Required sensor/interface self-tests execute.

## T03

Display reports system state.

## T04

IMU reports orientation.

## T05

Servo responds to controlled commands.

## T06

A safe simulated sensor fault produces the expected FAULT behavior.

## T07

Emergency control returns the trainer to its safe state.

## T08

Python MAVSDK application connects to PX4 SITL.

## T09

Simulator telemetry reaches the Python application.

## T10

Telemetry is stored for analysis.

## T11

Loss of simulator communication is detected and produces the defined safe software state.

## T12

The developer can explain the system's:

```text
Power paths
Signal paths
Software paths
State transitions
Safety controls
```

without relying on the wiring diagram.

---

# 📋 Definition of Done for Every Lab

A lab is complete only when:

```text
[ ] Objective documented
[ ] Safety checks completed
[ ] Schematic created
[ ] BOM documented
[ ] Pin map documented
[ ] Predictions recorded
[ ] Hardware/software built
[ ] Measurements collected
[ ] Test procedure created
[ ] Tests executed
[ ] Actual results recorded
[ ] Expected vs actual analyzed
[ ] Problems documented
[ ] Root cause documented
[ ] Resolution documented
[ ] Failed test rerun
[ ] Lessons learned documented
[ ] Evidence stored
[ ] README updated
[ ] Git commit created
[ ] Changes pushed
```

---

# 🧑‍💻 Engineering Standard

The goal of this program is not:

```text
Make the robot work.
```

The goal is:

```text
Design it.
Predict it.
Build it.
Measure it.
Test it.
Break it safely.
Diagnose it.
Fix it.
Prove it.
Document it.
Improve it.
Explain it.
```

A successful engineer should be able to answer:

> **How do you know the system works?**

with evidence rather than:

> **Because I saw it work once.**

---

# 📖 Official Technical References

Use current official documentation when implementing labs.

## Raspberry Pi

- Raspberry Pi Documentation  
  https://www.raspberrypi.com/documentation/

## GPIO Zero

- GPIO Zero Documentation  
  https://gpiozero.readthedocs.io/

## Visual Studio Code

- VS Code Documentation  
  https://code.visualstudio.com/docs

- Remote - SSH  
  https://code.visualstudio.com/docs/remote/ssh

## Git

- Git Documentation  
  https://git-scm.com/docs

## PX4

- PX4 Documentation  
  https://docs.px4.io/

## MAVSDK

- MAVSDK Documentation  
  https://mavsdk.mavlink.io/

---

# 🚀 Start Here

Begin with:

```text
01-electronics/
```

Before touching the hardware:

1. Read the Week 1 README.
2. Review the schematic.
3. Review the component list.
4. Create the prediction table.
5. Complete the safety inspection.
6. Verify the power supply with a multimeter.

Then follow the engineering process:

```text
DESIGN
  ↓
PREDICT
  ↓
BUILD
  ↓
MEASURE
  ↓
TEST
  ↓
DIAGNOSE
  ↓
DOCUMENT
  ↓
IMPROVE
```

Welcome to **Robotics Engineering I-IV**