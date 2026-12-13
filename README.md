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

![Circuit schematic](diagrams/schematic.png)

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
![GPIO LED circuit](diagrams/gpio-led-schematic.png)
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

![Bench setup](media/bench-overview.jpg)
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

This proves debugging