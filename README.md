Robotics Engineering I-IV 

Junior Developer Training Guide | Raspberry Pi + Python + Visual Studio Code 

32 weeks | 4 courses x 8 weeks | 6-8 hours/week | Repository-first engineering portfolio 

Instructor-ready companion to the supplied Lab Manual and Curriculum & Progress Tracker. This guide expands every week into a teach -> build -> test -> document -> reflect learning cycle for developers who are new to software engineering, electronics, and robotics. 

How to Use This Guide 

Student: complete the pre-lab reading, prediction, build, test matrix, repo artifacts, knowledge check, and evidence commit each week. 

Instructor: teach the concepts in the listed order, conduct a wiring/safety gate before power-on, review the Git evidence, and use the exit ticket before advancing. 

Portfolio rule: every weekly folder must prove what was designed, what was built, how it was tested, what failed, how it was fixed, and what was learned. 

Safety rule: power off before rewiring; verify voltage rails before connecting GPIO; never use a GPIO pin as a motor power source; keep all Course I-IV motor bench work propeller-free. 

Program Learning Outcomes 

Build and diagnose DC electronic circuits safely. 

Write, run, debug, test, and document Python robotics software. 

Use Git and GitHub as engineering evidence, not merely file storage. 

Work with GPIO, I2C, SPI, ADCs, sensors, servos, PWM, IMUs, filtering, and feedback control. 

Develop, tune, and analyze closed-loop and PID systems. 

Use PX4 Software-in-the-Loop, Gazebo, QGroundControl, and MAVSDK for safe UAV software development. 

Produce a capstone repository that can be reproduced and reviewed by another junior developer. 

1. Developer Workstation & Raspberry Pi Setup 

1.1 Recommended Architecture 

Use Visual Studio Code on the developer workstation and connect to the Raspberry Pi over SSH. Code and hardware-facing execution live on the Pi, while VS Code provides the editor, terminal, source control, IntelliSense, and debugging experience. 

Step 

Action 

Done 

1 

Prepare Raspberry Pi OS - Apply OS updates, create the student account, set a unique hostname, connect to the lab network, and enable SSH. 

[ ] 

2 

Install local tools - Install Visual Studio Code, Git, and an OpenSSH-compatible SSH client on the developer workstation. 

[ ] 

3 

Install VS Code extensions - Install Remote - SSH and Python. Connect to the Pi, then install compatible extensions in the remote context when prompted. 

[ ] 

4 

Create the repository - Create robotics-engineering, initialize Git, add the standard folders/files, and make the first commit. 

[ ] 

5 

Create Python environment - Use an environment that can access the Raspberry Pi system GPIO packages; install only project-specific dependencies that the lab actually needs. 

[ ] 

6 

Verify hardware runtime - Run a hardware-free Python smoke test, then a single-LED smoke test after instructor wiring review. 

[ ] 

# On Raspberry Pi 
sudo apt update 
sudo apt full-upgrade -y 
sudo apt install -y git python3-venv python3-gpiozero 
 
# Project 
mkdir -p ~/projects && cd ~/projects 
git clone <YOUR-REPOSITORY-URL> robotics-engineering 
cd robotics-engineering 
python3 -m venv .venv --system-site-packages 
source .venv/bin/activate 
python --version 
git --version 

KNOWLEDGE CHECK: Why is Remote - SSH preferable to editing a copy locally and manually transferring files? 

Answer / coaching note: It keeps editing, execution, terminal commands, and compatible extensions in the same remote environment where the Raspberry Pi hardware and project files live, reducing environment drift. 

1.2 VS Code Daily Workflow 

Connect: Command Palette -> Remote-SSH: Connect to Host -> select the Pi. 

Open: ~/projects/robotics-engineering. Verify the lower-left remote indicator before running hardware code. 

Interpreter: select .venv/bin/python when using the project virtual environment. 

Terminal: verify pwd, python --version, and git status before each lab. 

Run: use the integrated terminal first. Add debugger launch configurations only after the script works normally. 

Commit: commit evidence after a meaningful verified milestone, not after every keystroke. 

git status 
git add 02-gpio/ 
git commit -m "feat(gpio): complete two-led status lab" 
git log --oneline -5 

2. Repository Engineering Standard 

The supplied curriculum requires 10 artifacts per weekly lab. Use the structure below so every submission is reviewable and reproducible. 

robotics-engineering/ 
├── README.md 
├── .gitignore 
├── requirements.txt 
├── docs/ 
│   ├── safety.md 
│   └── pin-conventions.md 
├── 01-electronics/ 
│   ├── README.md 
│   ├── src/ 
│   ├── tests/ 
│   ├── diagrams/ 
│   ├── media/ 
│   └── data/ 
├── ... 
└── capstone/ 

Artifact 

What the student creates 

Acceptance evidence 

README.md 

Objective, theory, setup, run instructions, analysis, conclusion 

Another developer can reproduce the work 

Schematic 

Electrical or system diagram with labels 

Pins/power/signals match the physical build 

Pin map 

BCM + physical pin/source/destination table 

Matches both code and schematic 

Source code 

Readable Python modules/scripts 

Runs without unhandled exceptions in nominal test 

Bench media 

Photo/video of actual setup 

Wiring and key outputs are visible 

Test procedure 

Numbered reproduction steps 

Independent tester can follow it 

Test results 

Expected vs actual plus measurements/logs 

Quantitative evidence retained 

Problems 

Observed failures and symptoms 

Specific, not vague 

Resolution 

Root cause, change, retest 

Fix is linked to evidence 

Lessons learned 

Engineering reflection and next improvement 

Connects theory to observed behavior 

2.1 Weekly README Template 

# Week NN - Lab Title 
## Objective 
## Safety Gate 
## Theory 
## Schematic 
## BOM 
## Wiring / Pin Map 
## Calculations / Predictions 
## Build Procedure 
## How to Run 
## Test Procedure 
## Expected Results 
## Actual Results 
## Analysis / Error & Tolerance 
## Problems Encountered 
## Root Cause & Resolution 
## Lessons Learned 
## Evidence / Commit 
## Sources 

2.2 Definition of Done 

Code runs from documented commands. 

Hardware wiring matches the pin map and schematic. 

Safety checks are recorded before power-on. 

Expected and actual results are both present. 

At least one negative/edge case is tested where safe. 

Failures are documented rather than hidden. 

README contains reproduction instructions. 

Git working tree is clean after the evidence commit. 

Week 1: Electronics Laboratory Fundamentals 

Course I | Repo: 01-electronics/ | Target: 7 hours 

Explain V=IR and P=VI, distinguish series/parallel paths, map breadboard connectivity. 

Concepts to Teach 

Voltage, current, resistance, power, ground, breadboard topology 

Lab Mission 

Continuity map; 3.3 V LED circuit; measurements and fault diagnosis 

Build Materials 

Multimeter, breadboard, 3.3 V supply, LED, 220 ohm resistor 

Instructor Demonstration + Student How-To 

Phase 

Student action 

Evidence 

1 Design 

Create/update schematic, pin map, interfaces, and safety boundary. 

diagram + pin table 

2 Predict 

Write expected outputs, calculations, signs, or states before building. 

prediction section 

3 Build 

Predict LED current, then compare calculated and measured values. 

bench/build evidence 

4 Measure 

Capture relevant voltages, raw values, timing, state, or simulator data. 

data/log file 

5 Test 

Execute nominal test, safe edge case, and recovery test. 

test matrix 

6 Diagnose 

If observed != expected, reduce to the smallest failing subsystem. 

problem/root-cause note 

7 Document 

README lab report, continuity map, schematic, BOM, measurement table, fault diagnosis. 

README + artifacts 

8 Improve 

Make one evidence-based improvement and rerun the affected test. 

before/after result 

Safety / Stop Conditions 

With power off, continuity-test the breadboard; verify 3.3 V supply with meter before LED connection. 

Suggested Source Files 

README.md, diagrams/system-or-circuit-diagram, data/measurements-or-log 

Knowledge Check & Exit Ticket 

KNOWLEDGE CHECK: Why does a series resistor protect an LED? 

Answer / coaching note: It limits current; the resistor drops the remaining voltage according to Ohm’s law. 

Exit ticket: In 3-5 sentences, state what you expected, what you observed, one discrepancy, how you verified the final result, and the Git commit that contains the evidence. 

Week 2: Raspberry Pi GPIO 

Course I | Repo: 02-gpio/ | Target: 7 hours 

Map BCM to physical pins and create digital outputs with gpiozero. 

Concepts to Teach 

BCM vs physical pins 

digital HIGH/LOW 

gpiozero 

Lab Mission 

Python LED; blink patterns; two-LED READY/ALERT system 

Build Materials 

Raspberry Pi, LEDs, 220-330 ohm resistors 

Instructor Demonstration + Student How-To 

Phase 

Student action 

Evidence 

1 Design 

Create/update schematic, pin map, interfaces, and safety boundary. 

diagram + pin table 

2 Predict 

Write expected outputs, calculations, signs, or states before building. 

prediction section 

3 Build 

Build one LED first, then refactor to two status outputs and named functions. 

bench/build evidence 

4 Measure 

Capture relevant voltages, raw values, timing, state, or simulator data. 

data/log file 

5 Test 

Execute nominal test, safe edge case, and recovery test. 

test matrix 

6 Diagnose 

If observed != expected, reduce to the smallest failing subsystem. 

problem/root-cause note 

7 Document 

src/led_smoke.py, src/status.py, pin map, tests, screenshots/log. 

README + artifacts 

8 Improve 

Make one evidence-based improvement and rerun the affected test. 

before/after result 

Safety / Stop Conditions 

Power down before rewiring; verify resistor and ground path before running. 

Suggested Source Files 

README.md, diagrams/system-or-circuit-diagram, data/measurements-or-log, src/main.py, tests/ or test procedure 

Knowledge Check & Exit Ticket 

KNOWLEDGE CHECK: What does LED(25) identify? 

Answer / coaching note: BCM GPIO 25, not physical header pin 25. 

Exit ticket: In 3-5 sentences, state what you expected, what you observed, one discrepancy, how you verified the final result, and the Git commit that contains the evidence. 

Week 3: Digital Inputs 

Course I | Repo: 03-digital-input/ | Target: 7 hours 

Explain why an un-biased input is unstable and apply internal pull-ups/debounce. 

Concepts to Teach 

Floating inputs 

pull-ups/pull-downs 

NO/NC 

bounce 

debouncing 

Lab Mission 

Button + tilt input; raw bounce comparison; timestamped READY/TILT log 

Build Materials 

Button, tilt switch, LEDs 

Instructor Demonstration + Student How-To 

Phase 

Student action 

Evidence 

1 Design 

Create/update schematic, pin map, interfaces, and safety boundary. 

diagram + pin table 

2 Predict 

Write expected outputs, calculations, signs, or states before building. 

prediction section 

3 Build 

Record raw transition counts, add debounce, compare evidence. 

bench/build evidence 

4 Measure 

Capture relevant voltages, raw values, timing, state, or simulator data. 

data/log file 

5 Test 

Execute nominal test, safe edge case, and recovery test. 

test matrix 

6 Diagnose 

If observed != expected, reduce to the smallest failing subsystem. 

problem/root-cause note 

7 Document 

src/input_probe.py, src/tilt_status.py, events.log, comparison table. 

README + artifacts 

8 Improve 

Make one evidence-based improvement and rerun the affected test. 

before/after result 

Safety / Stop Conditions 

Inputs connect to valid 3.3 V logic/GND only; no 5 V on GPIO. 

Suggested Source Files 

README.md, diagrams/system-or-circuit-diagram, data/measurements-or-log, src/main.py, tests/ or test procedure 

Knowledge Check & Exit Ticket 

KNOWLEDGE CHECK: Why can one physical press create multiple events? 

Answer / coaching note: Mechanical contacts can bounce, causing multiple electrical transitions until they settle. 

Exit ticket: In 3-5 sentences, state what you expected, what you observed, one discrepancy, how you verified the final result, and the Git commit that contains the evidence. 

Week 4: Transistors 

Course I | Repo: 04-transistors/ | Target: 7 hours 

Explain why the GPIO controls the transistor rather than powering the load. 

Concepts to Teach 

BJT base/collector/emitter 

low-side switching 

saturation 

Lab Mission 

PN2222A low-side LED switch controlled by GPIO18 

Build Materials 

PN2222A, 1k resistor, LED, 220 ohm resistor 

Instructor Demonstration + Student How-To 

Phase 

Student action 

Evidence 

1 Design 

Create/update schematic, pin map, interfaces, and safety boundary. 

diagram + pin table 

2 Predict 

Write expected outputs, calculations, signs, or states before building. 

prediction section 

3 Build 

Identify the actual part pinout from its datasheet, build, measure VBE/VCE, compare. 

bench/build evidence 

4 Measure 

Capture relevant voltages, raw values, timing, state, or simulator data. 

data/log file 

5 Test 

Execute nominal test, safe edge case, and recovery test. 

test matrix 

6 Diagnose 

If observed != expected, reduce to the smallest failing subsystem. 

problem/root-cause note 

7 Document 

Schematic, measured VBE/VCE table, src/bjt_switch.py, diagnosis notes. 

README + artifacts 

8 Improve 

Make one evidence-based improvement and rerun the affected test. 

before/after result 

Safety / Stop Conditions 

Part orientation must be verified from the manufacturer datasheet for the exact package before power-on. 

Suggested Source Files 

README.md, diagrams/system-or-circuit-diagram, data/measurements-or-log, src/main.py, tests/ or test procedure 

Knowledge Check & Exit Ticket 

KNOWLEDGE CHECK: What is the transistor doing in this lab? 

Answer / coaching note: Acting as an electronically controlled switch so the GPIO controls a load path. 

Exit ticket: In 3-5 sentences, state what you expected, what you observed, one discrepancy, how you verified the final result, and the Git commit that contains the evidence. 

Week 5: Inductive Loads 

Course I | Repo: 05-dc-motor/ | Target: 7 hours 

Explain flyback protection and separate load power. 

Concepts to Teach 

Inductance 

back EMF 

flyback protection 

common ground 

Lab Mission 

Protected DC motor low-side driver, no propeller/fan 

Build Materials 

DC motor, driver transistor, flyback diode, external supply 

Instructor Demonstration + Student How-To 

Phase 

Student action 

Evidence 

1 Design 

Create/update schematic, pin map, interfaces, and safety boundary. 

diagram + pin table 

2 Predict 

Write expected outputs, calculations, signs, or states before building. 

prediction section 

3 Build 

Instructor inspection -> common ground check -> diode orientation check -> controlled on/off test. 

bench/build evidence 

4 Measure 

Capture relevant voltages, raw values, timing, state, or simulator data. 

data/log file 

5 Test 

Execute nominal test, safe edge case, and recovery test. 

test matrix 

6 Diagnose 

If observed != expected, reduce to the smallest failing subsystem. 

problem/root-cause note 

7 Document 

Schematic, power-path explanation, motor test log, no-prop safety photo. 

README + artifacts 

8 Improve 

Make one evidence-based improvement and rerun the affected test. 

before/after result 

Safety / Stop Conditions 

Keep rotating attachments off; use a suitable driver for the measured motor current. Do not assume PN2222A is adequate for every motor. 

Suggested Source Files 

README.md, diagrams/system-or-circuit-diagram, data/measurements-or-log, src/main.py, tests/ or test procedure 

Knowledge Check & Exit Ticket 

KNOWLEDGE CHECK: Why place a flyback element across an inductive load? 

Answer / coaching note: To provide a safe path for inductive energy when current is interrupted, protecting the switching circuit. 

Exit ticket: In 3-5 sentences, state what you expected, what you observed, one discrepancy, how you verified the final result, and the Git commit that contains the evidence. 

Week 6: PWM 

Course I | Repo: 06-pwm/ | Target: 7 hours 

Relate duty cycle to commanded output and separate PWM frequency from duty cycle. 

Concepts to Teach 

Frequency 

duty cycle 

average power 

PWM outputs 

Lab Mission 

LED dimming; protected motor speed experiment; buzzer tone experiment 

Build Materials 

LED, protected motor circuit, passive buzzer 

Instructor Demonstration + Student How-To 

Phase 

Student action 

Evidence 

1 Design 

Create/update schematic, pin map, interfaces, and safety boundary. 

diagram + pin table 

2 Predict 

Write expected outputs, calculations, signs, or states before building. 

prediction section 

3 Build 

Test 25/50/75/100% commands and record observations/measurements. 

bench/build evidence 

4 Measure 

Capture relevant voltages, raw values, timing, state, or simulator data. 

data/log file 

5 Test 

Execute nominal test, safe edge case, and recovery test. 

test matrix 

6 Diagnose 

If observed != expected, reduce to the smallest failing subsystem. 

problem/root-cause note 

7 Document 

src/pwm_led.py, src/pwm_motor.py, data/pwm_results.csv, plots/notes. 

README + artifacts 

8 Improve 

Make one evidence-based improvement and rerun the affected test. 

before/after result 

Safety / Stop Conditions 

Reuse the protected motor stage; stop if driver/motor/supply overheats or resets occur. 

Suggested Source Files 

README.md, diagrams/system-or-circuit-diagram, data/measurements-or-log, src/main.py, tests/ or test procedure 

Knowledge Check & Exit Ticket 

KNOWLEDGE CHECK: What changes when duty cycle rises at fixed PWM frequency? 

Answer / coaching note: The fraction of each cycle spent in the active state increases. 

Exit ticket: In 3-5 sentences, state what you expected, what you observed, one discrepancy, how you verified the final result, and the Git commit that contains the evidence. 

Week 7: Servo Systems 

Course I | Repo: 07-servo/ | Target: 7 hours 

Explain command angle, calibration, endpoint clamping, and common ground. 

Concepts to Teach 

Positional servo control 

pulse timing 

calibration 

Lab Mission 

Servo + mechanical pointer/gauge 

Build Materials 

Micro servo, external 5 V supply, cardboard gauge 

Instructor Demonstration + Student How-To 

Phase 

Student action 

Evidence 

1 Design 

Create/update schematic, pin map, interfaces, and safety boundary. 

diagram + pin table 

2 Predict 

Write expected outputs, calculations, signs, or states before building. 

prediction section 

3 Build 

Start near center; expand endpoints gradually; stop before mechanical binding. 

bench/build evidence 

4 Measure 

Capture relevant voltages, raw values, timing, state, or simulator data. 

data/log file 

5 Test 

Execute nominal test, safe edge case, and recovery test. 

test matrix 

6 Diagnose 

If observed != expected, reduce to the smallest failing subsystem. 

problem/root-cause note 

7 Document 

src/servo_calibrate.py, calibration table, gauge photo, safe limits. 

README + artifacts 

8 Improve 

Make one evidence-based improvement and rerun the affected test. 

before/after result 

Safety / Stop Conditions 

External servo power with shared ground; never force or hold a binding endpoint. 

Suggested Source Files 

README.md, diagrams/system-or-circuit-diagram, data/measurements-or-log, src/main.py, tests/ or test procedure 

Knowledge Check & Exit Ticket 

KNOWLEDGE CHECK: Why calibrate endpoints instead of assuming -90/+90 is safe? 

Answer / coaching note: Individual servos and linkages differ; excessive pulses can cause binding, high current, and damage. 

Exit ticket: In 3-5 sentences, state what you expected, what you observed, one discrepancy, how you verified the final result, and the Git commit that contains the evidence. 

Week 8: Robotic Status Controller 

Course I | Repo: 08-state-machine/ | Target: 7 hours 

Model explicit states/events/transitions and integrate input/output devices safely. 

Concepts to Teach 

Finite state machines 

callbacks 

error handling 

integration 

Lab Mission 

BOOT -> READY -> MOVEMENT -> ALERT -> RESET controller 

Build Materials 

Course I components 

Instructor Demonstration + Student How-To 

Phase 

Student action 

Evidence 

1 Design 

Create/update schematic, pin map, interfaces, and safety boundary. 

diagram + pin table 

2 Predict 

Write expected outputs, calculations, signs, or states before building. 

prediction section 

3 Build 

Test each transition, invalid/repeated inputs, reset recovery, and power-on state. 

bench/build evidence 

4 Measure 

Capture relevant voltages, raw values, timing, state, or simulator data. 

data/log file 

5 Test 

Execute nominal test, safe edge case, and recovery test. 

test matrix 

6 Diagnose 

If observed != expected, reduce to the smallest failing subsystem. 

problem/root-cause note 

7 Document 

state diagram, src/controller.py, transition test matrix, demonstration evidence. 

README + artifacts 

8 Improve 

Make one evidence-based improvement and rerun the affected test. 

before/after result 

Safety / Stop Conditions 

System starts in a benign state; actuator output is bounded. 

Suggested Source Files 

README.md, diagrams/system-or-circuit-diagram, data/measurements-or-log, src/main.py, tests/ or test procedure 

Knowledge Check & Exit Ticket 

KNOWLEDGE CHECK: Why is an explicit state machine helpful? 

Answer / coaching note: It makes allowed states and transitions visible, testable, and easier to reason about than scattered conditionals. 

Exit ticket: In 3-5 sentences, state what you expected, what you observed, one discrepancy, how you verified the final result, and the Git commit that contains the evidence. 

Week 9: 74HC595 Shift Register 

Course II | Repo: 09-shift-register/ | Target: 7 hours 

Explain shift register stages and why latch separates shifting from visible output. 

Concepts to Teach 

Serial vs parallel 

DATA/CLOCK/LATCH 

bit order 

Lab Mission 

8-LED binary and scanner patterns 

Build Materials 

74HC595, LEDs, resistors 

Instructor Demonstration + Student How-To 

Phase 

Student action 

Evidence 

1 Design 

Create/update schematic, pin map, interfaces, and safety boundary. 

diagram + pin table 

2 Predict 

Write expected outputs, calculations, signs, or states before building. 

prediction section 

3 Build 

Wire power/control pins, test one bit, then pattern and byte output. 

bench/build evidence 

4 Measure 

Capture relevant voltages, raw values, timing, state, or simulator data. 

data/log file 

5 Test 

Execute nominal test, safe edge case, and recovery test. 

test matrix 

6 Diagnose 

If observed != expected, reduce to the smallest failing subsystem. 

problem/root-cause note 

7 Document 

pinout diagram, src/shift_register.py, pattern tests, logic notes. 

README + artifacts 

8 Improve 

Make one evidence-based improvement and rerun the affected test. 

before/after result 

Safety / Stop Conditions 

Verify IC orientation and supply; resistor-limit every LED. 

Suggested Source Files 

README.md, diagrams/system-or-circuit-diagram, data/measurements-or-log, src/main.py, tests/ or test procedure 

Knowledge Check & Exit Ticket 

KNOWLEDGE CHECK: What is the latch for? 

Answer / coaching note: It transfers the stored shifted data to output pins together rather than displaying every intermediate shift. 

Exit ticket: In 3-5 sentences, state what you expected, what you observed, one discrepancy, how you verified the final result, and the Git commit that contains the evidence. 

Week 10: I2C & 1602 LCD 

Course II | Repo: 10-i2c-lcd/ | Target: 7 hours 

Explain open-drain bus behavior, address discovery, and voltage compatibility. 

Concepts to Teach 

SDA/SCL 

addressing 

pull-ups 

3.3/5 V boundaries 

Lab Mission 

Bus scan + two-screen LCD status display 

Build Materials 

1602 I2C LCD, level shifting if electrical measurement requires it 

Instructor Demonstration + Student How-To 

Phase 

Student action 

Evidence 

1 Design 

Create/update schematic, pin map, interfaces, and safety boundary. 

diagram + pin table 

2 Predict 

Write expected outputs, calculations, signs, or states before building. 

prediction section 

3 Build 

Measure bus idle voltage before Pi connection; enable I2C; scan; then display text. 

bench/build evidence 

4 Measure 

Capture relevant voltages, raw values, timing, state, or simulator data. 

data/log file 

5 Test 

Execute nominal test, safe edge case, and recovery test. 

test matrix 

6 Diagnose 

If observed != expected, reduce to the smallest failing subsystem. 

problem/root-cause note 

7 Document 

bus scan evidence, voltage measurements, src/lcd_status.py, wiring diagram. 

README + artifacts 

8 Improve 

Make one evidence-based improvement and rerun the affected test. 

before/after result 

Safety / Stop Conditions 

Do not connect a 5 V-pulled I2C bus directly to Pi GPIO; verify electrically. 

Suggested Source Files 

README.md, diagrams/system-or-circuit-diagram, data/measurements-or-log, src/main.py, tests/ or test procedure 

Knowledge Check & Exit Ticket 

KNOWLEDGE CHECK: Why scan the bus instead of hard-coding an assumed address first? 

Answer / coaching note: A scan confirms that a device is responding and reveals its actual address on that bus. 

Exit ticket: In 3-5 sentences, state what you expected, what you observed, one discrepancy, how you verified the final result, and the Git commit that contains the evidence. 

Week 11: Analog Electronics 

Course II | Repo: 11-analog/ | Target: 7 hours 

Predict divider direction and distinguish analog measurement from digital GPIO. 

Concepts to Teach 

Voltage dividers 

variable resistance 

sensor transfer behavior 

Lab Mission 

LDR, thermistor, potentiometer, TMP36 multimeter experiments 

Build Materials 

Analog sensors, multimeter 

Instructor Demonstration + Student How-To 

Phase 

Student action 

Evidence 

1 Design 

Create/update schematic, pin map, interfaces, and safety boundary. 

diagram + pin table 

2 Predict 

Write expected outputs, calculations, signs, or states before building. 

prediction section 

3 Build 

Measure sensor outputs under controlled stimuli and graph/compare ranges. 

bench/build evidence 

4 Measure 

Capture relevant voltages, raw values, timing, state, or simulator data. 

data/log file 

5 Test 

Execute nominal test, safe edge case, and recovery test. 

test matrix 

6 Diagnose 

If observed != expected, reduce to the smallest failing subsystem. 

problem/root-cause note 

7 Document 

calculation worksheet, data/analog_measurements.csv, sensor notes. 

README + artifacts 

8 Improve 

Make one evidence-based improvement and rerun the affected test. 

before/after result 

Safety / Stop Conditions 

Keep all ADC-facing signals within permitted input range. 

Suggested Source Files 

README.md, diagrams/system-or-circuit-diagram, data/measurements-or-log, src/main.py, tests/ or test procedure 

Knowledge Check & Exit Ticket 

KNOWLEDGE CHECK: Why is an ADC needed for general analog measurement? 

Answer / coaching note: A digital GPIO input represents logic state; an ADC quantizes an analog voltage into a numeric sample. 

Exit ticket: In 3-5 sentences, state what you expected, what you observed, one discrepancy, how you verified the final result, and the Git commit that contains the evidence. 

Week 12: SPI + MCP3008 ADC 

Course II | Repo: 12-mcp3008/ | Target: 7 hours 

Identify MOSI/MISO/SCLK/CE and convert normalized values to voltage/percent. 

Concepts to Teach 

SPI 

chip select 

10-bit conversion 

normalized values 

Lab Mission 

Potentiometer -> MCP3008 -> Pi -> LCD instrument 

Build Materials 

MCP3008, potentiometer, LCD 

Instructor Demonstration + Student How-To 

Phase 

Student action 

Evidence 

1 Design 

Create/update schematic, pin map, interfaces, and safety boundary. 

diagram + pin table 

2 Predict 

Write expected outputs, calculations, signs, or states before building. 

prediction section 

3 Build 

Enable SPI; verify wiring; read endpoints/midpoint; compare ADC and multimeter. 

bench/build evidence 

4 Measure 

Capture relevant voltages, raw values, timing, state, or simulator data. 

data/log file 

5 Test 

Execute nominal test, safe edge case, and recovery test. 

test matrix 

6 Diagnose 

If observed != expected, reduce to the smallest failing subsystem. 

problem/root-cause note 

7 Document 

src/adc_read.py, src/pot_instrument.py, calibration results. 

README + artifacts 

8 Improve 

Make one evidence-based improvement and rerun the affected test. 

before/after result 

Safety / Stop Conditions 

VREF/VDD and analog input must remain within the chosen 3.3 V domain. 

Suggested Source Files 

README.md, diagrams/system-or-circuit-diagram, data/measurements-or-log, src/main.py, tests/ or test procedure 

Knowledge Check & Exit Ticket 

KNOWLEDGE CHECK: What does chip select do on SPI? 

Answer / coaching note: It selects which peripheral should respond during a transaction when devices share the bus. 

Exit ticket: In 3-5 sentences, state what you expected, what you observed, one discrepancy, how you verified the final result, and the Git commit that contains the evidence. 

Week 13: Human-Machine Interface 

Course II | Repo: 13-servo-controller/ | Target: 7 hours 

Implement pure mapping functions before connecting them to hardware. 

Concepts to Teach 

Scaling 

mapping 

deadband 

clamping 

calibration 

Lab Mission 

Pot -> ADC -> Python -> servo + LCD 

Build Materials 

MCP3008, pot, servo, LCD 

Instructor Demonstration + Student How-To 

Phase 

Student action 

Evidence 

1 Design 

Create/update schematic, pin map, interfaces, and safety boundary. 

diagram + pin table 

2 Predict 

Write expected outputs, calculations, signs, or states before building. 

prediction section 

3 Build 

Unit-test mapping/deadband/clamp, then integrate ADC, servo, and display. 

bench/build evidence 

4 Measure 

Capture relevant voltages, raw values, timing, state, or simulator data. 

data/log file 

5 Test 

Execute nominal test, safe edge case, and recovery test. 

test matrix 

6 Diagnose 

If observed != expected, reduce to the smallest failing subsystem. 

problem/root-cause note 

7 Document 

src/mapping.py, tests/test_mapping.py, calibration.json, demo evidence. 

README + artifacts 

8 Improve 

Make one evidence-based improvement and rerun the affected test. 

before/after result 

Safety / Stop Conditions 

Clamp servo output to tested mechanical limits. 

Suggested Source Files 

README.md, diagrams/system-or-circuit-diagram, data/measurements-or-log, src/main.py, tests/ or test procedure 

Knowledge Check & Exit Ticket 

KNOWLEDGE CHECK: What problem does a center deadband solve? 

Answer / coaching note: It suppresses small input variation around center that would otherwise cause output jitter. 

Exit ticket: In 3-5 sentences, state what you expected, what you observed, one discrepancy, how you verified the final result, and the Git commit that contains the evidence. 

Week 14: Environmental Sensors 

Course II | Repo: 14-sensors/ | Target: 7 hours 

Separate sensor acquisition, conversion, presentation, and logging responsibilities. 

Concepts to Teach 

Multi-channel acquisition 

unit conversion 

CSV logging 

Lab Mission 

Temperature/light telemetry station 

Build Materials 

TMP36, LDR, thermistor, MCP3008, LCD 

Instructor Demonstration + Student How-To 

Phase 

Student action 

Evidence 

1 Design 

Create/update schematic, pin map, interfaces, and safety boundary. 

diagram + pin table 

2 Predict 

Write expected outputs, calculations, signs, or states before building. 

prediction section 

3 Build 

Validate each sensor independently before combined logging. 

bench/build evidence 

4 Measure 

Capture relevant voltages, raw values, timing, state, or simulator data. 

data/log file 

5 Test 

Execute nominal test, safe edge case, and recovery test. 

test matrix 

6 Diagnose 

If observed != expected, reduce to the smallest failing subsystem. 

problem/root-cause note 

7 Document 

src/sensors.py, src/logger.py, telemetry.csv, validation table. 

README + artifacts 

8 Improve 

Make one evidence-based improvement and rerun the affected test. 

before/after result 

Safety / Stop Conditions 

Cross-check temperature/voltage against a meter or reference before trusting derived values. 

Suggested Source Files 

README.md, diagrams/system-or-circuit-diagram, data/measurements-or-log, src/main.py, tests/ or test procedure 

Knowledge Check & Exit Ticket 

KNOWLEDGE CHECK: Why keep raw samples in logs? 

Answer / coaching note: Raw values make recalculation, calibration review, and debugging possible after the experiment. 

Exit ticket: In 3-5 sentences, state what you expected, what you observed, one discrepancy, how you verified the final result, and the Git commit that contains the evidence. 

Week 15: Filtering 

Course II | Repo: 15-filtering/ | Target: 7 hours 

Explain noise-vs-lag tradeoffs and implement testable filter classes/functions. 

Concepts to Teach 

Sampling 

moving average 

EMA 

outlier handling 

Lab Mission 

Compare raw vs filtered streams 

Build Materials 

Sensors, MCP3008, Python 

Instructor Demonstration + Student How-To 

Phase 

Student action 

Evidence 

1 Design 

Create/update schematic, pin map, interfaces, and safety boundary. 

diagram + pin table 

2 Predict 

Write expected outputs, calculations, signs, or states before building. 

prediction section 

3 Build 

Capture raw data once; replay same dataset through multiple filters for fair comparison. 

bench/build evidence 

4 Measure 

Capture relevant voltages, raw values, timing, state, or simulator data. 

data/log file 

5 Test 

Execute nominal test, safe edge case, and recovery test. 

test matrix 

6 Diagnose 

If observed != expected, reduce to the smallest failing subsystem. 

problem/root-cause note 

7 Document 

src/filters.py, tests/test_filters.py, comparison CSV/plot, analysis. 

README + artifacts 

8 Improve 

Make one evidence-based improvement and rerun the affected test. 

before/after result 

Safety / Stop Conditions 

Do not let filtering hide safety-critical faults; retain raw data. 

Suggested Source Files 

README.md, diagrams/system-or-circuit-diagram, data/measurements-or-log, src/main.py, tests/ or test procedure 

Knowledge Check & Exit Ticket 

KNOWLEDGE CHECK: Why compare filters on identical input data? 

Answer / coaching note: It isolates algorithm differences from changes in the physical signal. 

Exit ticket: In 3-5 sentences, state what you expected, what you observed, one discrepancy, how you verified the final result, and the Git commit that contains the evidence. 

Week 16: Robotic Telemetry Console 

Course II | Repo: 16-telemetry-console/ | Target: 7 hours 

Modularize inputs, outputs, UI, alarms, and logging. 

Concepts to Teach 

Integrated UI 

thresholds 

alarm logic 

structured telemetry 

Lab Mission 

Multi-screen console with adjustable threshold and servo gauge 

Build Materials 

Course I-II hardware 

Instructor Demonstration + Student How-To 

Phase 

Student action 

Evidence 

1 Design 

Create/update schematic, pin map, interfaces, and safety boundary. 

diagram + pin table 

2 Predict 

Write expected outputs, calculations, signs, or states before building. 

prediction section 

3 Build 

Integrate one subsystem at a time; use a system test matrix before capstone demo. 

bench/build evidence 

4 Measure 

Capture relevant voltages, raw values, timing, state, or simulator data. 

data/log file 

5 Test 

Execute nominal test, safe edge case, and recovery test. 

test matrix 

6 Diagnose 

If observed != expected, reduce to the smallest failing subsystem. 

problem/root-cause note 

7 Document 

architecture diagram, src package, master telemetry CSV, test matrix. 

README + artifacts 

8 Improve 

Make one evidence-based improvement and rerun the affected test. 

before/after result 

Safety / Stop Conditions 

Define safe/default output states when a sensor or display fails. 

Suggested Source Files 

README.md, diagrams/system-or-circuit-diagram, data/measurements-or-log, src/main.py, tests/ or test procedure 

Knowledge Check & Exit Ticket 

KNOWLEDGE CHECK: What is the advantage of modular subsystem boundaries? 

Answer / coaching note: They reduce coupling and let developers test acquisition, logic, UI, and actuation independently. 

Exit ticket: In 3-5 sentences, state what you expected, what you observed, one discrepancy, how you verified the final result, and the Git commit that contains the evidence. 

Week 17: Coordinate Systems 

Course III | Repo: 16-imu/ | Target: 7 hours 

Use one coordinate/sign convention consistently in code, diagrams, logs, and tests. 

Concepts to Teach 

Cartesian axes 

roll/pitch/yaw 

sign conventions 

Lab Mission 

Body-frame diagrams and sign-convention reference 

Build Materials 

Reference materials 

Instructor Demonstration + Student How-To 

Phase 

Student action 

Evidence 

1 Design 

Create/update schematic, pin map, interfaces, and safety boundary. 

diagram + pin table 

2 Predict 

Write expected outputs, calculations, signs, or states before building. 

prediction section 

3 Build 

Draw axes, physically rotate a model, annotate expected sign changes. 

bench/build evidence 

4 Measure 

Capture relevant voltages, raw values, timing, state, or simulator data. 

data/log file 

5 Test 

Execute nominal test, safe edge case, and recovery test. 

test matrix 

6 Diagnose 

If observed != expected, reduce to the smallest failing subsystem. 

problem/root-cause note 

7 Document 

coordinate diagram, conventions.md, review questions. 

README + artifacts 

8 Improve 

Make one evidence-based improvement and rerun the affected test. 

before/after result 

Safety / Stop Conditions 

No powered actuation required. 

Suggested Source Files 

README.md, diagrams/system-or-circuit-diagram, data/measurements-or-log, src/main.py, tests/ or test procedure 

Knowledge Check & Exit Ticket 

KNOWLEDGE CHECK: Why document sign conventions before IMU coding? 

Answer / coaching note: A consistent frame prevents sign inversions and control actions that move opposite the intended direction. 

Exit ticket: In 3-5 sentences, state what you expected, what you observed, one discrepancy, how you verified the final result, and the Git commit that contains the evidence. 

Week 18: IMU 

Course III | Repo: 16-imu/ | Target: 7 hours 

Read device identity/configuration, timestamps, rates, and units explicitly. 

Concepts to Teach 

Accelerometer and gyroscope acquisition 

sample timing 

Lab Mission 

Read axes and display roll/pitch 

Build Materials 

Compatible IMU, LCD 

Instructor Demonstration + Student How-To 

Phase 

Student action 

Evidence 

1 Design 

Create/update schematic, pin map, interfaces, and safety boundary. 

diagram + pin table 

2 Predict 

Write expected outputs, calculations, signs, or states before building. 

prediction section 

3 Build 

Scan bus, verify static gravity response, rotate one axis at a time, record expected signs. 

bench/build evidence 

4 Measure 

Capture relevant voltages, raw values, timing, state, or simulator data. 

data/log file 

5 Test 

Execute nominal test, safe edge case, and recovery test. 

test matrix 

6 Diagnose 

If observed != expected, reduce to the smallest failing subsystem. 

problem/root-cause note 

7 Document 

src/imu_reader.py, data/imu_raw.csv, axis validation evidence. 

README + artifacts 

8 Improve 

Make one evidence-based improvement and rerun the affected test. 

before/after result 

Safety / Stop Conditions 

Use the sensor breakout voltage specified by its documentation; do not assume every IMU board is 5 V tolerant. 

Suggested Source Files 

README.md, diagrams/system-or-circuit-diagram, data/measurements-or-log, src/main.py, tests/ or test procedure 

Knowledge Check & Exit Ticket 

KNOWLEDGE CHECK: What different motion quantity does a gyro measure compared with an accelerometer? 

Answer / coaching note: A gyro measures angular rate; an accelerometer measures specific force/acceleration. 

Exit ticket: In 3-5 sentences, state what you expected, what you observed, one discrepancy, how you verified the final result, and the Git commit that contains the evidence. 

Week 19: Sensor Calibration 

Course III | Repo: 17-calibration/ | Target: 7 hours 

Compute and apply offsets without mixing calibration and acquisition code. 

Concepts to Teach 

Bias 

offset 

scale 

drift 

repeatable sampling 

Lab Mission 

Stationary bias calibration saved to JSON 

Build Materials 

IMU, LCD 

Instructor Demonstration + Student How-To 

Phase 

Student action 

Evidence 

1 Design 

Create/update schematic, pin map, interfaces, and safety boundary. 

diagram + pin table 

2 Predict 

Write expected outputs, calculations, signs, or states before building. 

prediction section 

3 Build 

Collect a stationary sample set, save calibration, reload, then run an independent verification dataset. 

bench/build evidence 

4 Measure 

Capture relevant voltages, raw values, timing, state, or simulator data. 

data/log file 

5 Test 

Execute nominal test, safe edge case, and recovery test. 

test matrix 

6 Diagnose 

If observed != expected, reduce to the smallest failing subsystem. 

problem/root-cause note 

7 Document 

src/calibrate.py, calibration.json, before_after.csv, results analysis. 

README + artifacts 

8 Improve 

Make one evidence-based improvement and rerun the affected test. 

before/after result 

Safety / Stop Conditions 

Calibration fixture must be stable and repeatable. 

Suggested Source Files 

README.md, diagrams/system-or-circuit-diagram, data/measurements-or-log, src/main.py, tests/ or test procedure 

Knowledge Check & Exit Ticket 

KNOWLEDGE CHECK: Why verify using a new dataset after calibration? 

Answer / coaching note: Testing on fresh data shows whether the correction generalizes rather than only fitting the calibration samples. 

Exit ticket: In 3-5 sentences, state what you expected, what you observed, one discrepancy, how you verified the final result, and the Git commit that contains the evidence. 

Week 20: Sensor Fusion Concepts 

Course III | Repo: 18-controls/ | Target: 7 hours 

Explain why sensors have complementary strengths and implement fixed-rate fusion. 

Concepts to Teach 

Accelerometer noise 

gyro drift 

complementary filtering 

Lab Mission 

Single-sensor benchmark vs complementary filter 

Build Materials 

IMU, Python 

Instructor Demonstration + Student How-To 

Phase 

Student action 

Evidence 

1 Design 

Create/update schematic, pin map, interfaces, and safety boundary. 

diagram + pin table 

2 Predict 

Write expected outputs, calculations, signs, or states before building. 

prediction section 

3 Build 

Replay logged motion through accel-only, gyro-only, and fused estimators. 

bench/build evidence 

4 Measure 

Capture relevant voltages, raw values, timing, state, or simulator data. 

data/log file 

5 Test 

Execute nominal test, safe edge case, and recovery test. 

test matrix 

6 Diagnose 

If observed != expected, reduce to the smallest failing subsystem. 

problem/root-cause note 

7 Document 

src/fusion.py, tests, comparison plot, parameter note. 

README + artifacts 

8 Improve 

Make one evidence-based improvement and rerun the affected test. 

before/after result 

Safety / Stop Conditions 

Treat fixed dt as measured/validated timing, not an assumption when analyzing real runs. 

Suggested Source Files 

README.md, diagrams/system-or-circuit-diagram, data/measurements-or-log, src/main.py, tests/ or test procedure 

Knowledge Check & Exit Ticket 

KNOWLEDGE CHECK: Why combine accelerometer and gyro information? 

Answer / coaching note: The accelerometer provides a long-term gravity reference while the gyro captures rapid rotational change but accumulates drift when integrated. 

Exit ticket: In 3-5 sentences, state what you expected, what you observed, one discrepancy, how you verified the final result, and the Git commit that contains the evidence. 

Week 21: Closed-Loop Control 

Course III | Repo: 18-controls/ | Target: 7 hours 

Trace every signal around the feedback loop and clamp actuator commands. 

Concepts to Teach 

Setpoint 

error 

controller 

actuator 

plant 

sensor 

Lab Mission 

Proportional-only servo feedback experiment 

Build Materials 

IMU, servo, Python 

Instructor Demonstration + Student How-To 

Phase 

Student action 

Evidence 

1 Design 

Create/update schematic, pin map, interfaces, and safety boundary. 

diagram + pin table 

2 Predict 

Write expected outputs, calculations, signs, or states before building. 

prediction section 

3 Build 

Start with low gain on a propeller-free rig; disturb gently and log response. 

bench/build evidence 

4 Measure 

Capture relevant voltages, raw values, timing, state, or simulator data. 

data/log file 

5 Test 

Execute nominal test, safe edge case, and recovery test. 

test matrix 

6 Diagnose 

If observed != expected, reduce to the smallest failing subsystem. 

problem/root-cause note 

7 Document 

control block diagram, src/p_controller.py, response.csv, analysis. 

README + artifacts 

8 Improve 

Make one evidence-based improvement and rerun the affected test. 

before/after result 

Safety / Stop Conditions 

Bench rig only; actuator limits and emergency disable must be available. 

Suggested Source Files 

README.md, diagrams/system-or-circuit-diagram, data/measurements-or-log, src/main.py, tests/ or test procedure 

Knowledge Check & Exit Ticket 

KNOWLEDGE CHECK: What is feedback error? 

Answer / coaching note: The difference between desired setpoint and measured response, using the documented sign convention. 

Exit ticket: In 3-5 sentences, state what you expected, what you observed, one discrepancy, how you verified the final result, and the Git commit that contains the evidence. 

Week 22: PID Control 

Course III | Repo: 19-pid/ | Target: 7 hours 

Write a testable PID class and recognize overshoot, settling, offset, and saturation. 

Concepts to Teach 

P/I/D terms 

anti-windup 

derivative 

tuning 

step response 

Lab Mission 

Discrete PID + controlled gain comparisons 

Build Materials 

IMU, servo, Python 

Instructor Demonstration + Student How-To 

Phase 

Student action 

Evidence 

1 Design 

Create/update schematic, pin map, interfaces, and safety boundary. 

diagram + pin table 

2 Predict 

Write expected outputs, calculations, signs, or states before building. 

prediction section 

3 Build 

Tune cautiously on the propeller-free servo rig; log gain sets and identical step commands. 

bench/build evidence 

4 Measure 

Capture relevant voltages, raw values, timing, state, or simulator data. 

data/log file 

5 Test 

Execute nominal test, safe edge case, and recovery test. 

test matrix 

6 Diagnose 

If observed != expected, reduce to the smallest failing subsystem. 

problem/root-cause note 

7 Document 

src/pid.py, tests/test_pid.py, pid_runs.csv, response plots. 

README + artifacts 

8 Improve 

Make one evidence-based improvement and rerun the affected test. 

before/after result 

Safety / Stop Conditions 

Bound integral and output; provide immediate disengage. 

Suggested Source Files 

README.md, diagrams/system-or-circuit-diagram, data/measurements-or-log, src/main.py, tests/ or test procedure 

Knowledge Check & Exit Ticket 

KNOWLEDGE CHECK: What is integral anti-windup for? 

Answer / coaching note: It prevents the integral term from growing without useful effect while the actuator is saturated. 

Exit ticket: In 3-5 sentences, state what you expected, what you observed, one discrepancy, how you verified the final result, and the Git commit that contains the evidence. 

Week 23: One-Axis Stabilization Rig 

Course III | Repo: 20-stabilizer/ | Target: 7 hours 

Integrate the control pipeline and distinguish sensor, control, actuator, and mechanics faults. 

Concepts to Teach 

Mechanics + IMU + fusion + PID + servo integration 

Lab Mission 

Propeller-free self-leveling trainer 

Build Materials 

IMU, servo, stand, LCD 

Instructor Demonstration + Student How-To 

Phase 

Student action 

Evidence 

1 Design 

Create/update schematic, pin map, interfaces, and safety boundary. 

diagram + pin table 

2 Predict 

Write expected outputs, calculations, signs, or states before building. 

prediction section 

3 Build 

Mechanical inspection -> sensor-only test -> actuator-only test -> closed loop at low authority. 

bench/build evidence 

4 Measure 

Capture relevant voltages, raw values, timing, state, or simulator data. 

data/log file 

5 Test 

Execute nominal test, safe edge case, and recovery test. 

test matrix 

6 Diagnose 

If observed != expected, reduce to the smallest failing subsystem. 

problem/root-cause note 

7 Document 

rig diagram, src/stabilizer.py, calibration, test videos/logs. 

README + artifacts 

8 Improve 

Make one evidence-based improvement and rerun the affected test. 

before/after result 

Safety / Stop Conditions 

One-axis low-energy servo rig only; no propellers. 

Suggested Source Files 

README.md, diagrams/system-or-circuit-diagram, data/measurements-or-log, src/main.py, tests/ or test procedure 

Knowledge Check & Exit Ticket 

KNOWLEDGE CHECK: Why test sensor and actuator paths separately first? 

Answer / coaching note: It prevents a closed-loop failure from hiding whether the root cause is sensing, control logic, or actuation. 

Exit ticket: In 3-5 sentences, state what you expected, what you observed, one discrepancy, how you verified the final result, and the Git commit that contains the evidence. 

Week 24: Self-Leveling Instrument Platform 

Course III | Repo: 20-stabilizer/ | Target: 7 hours 

Demonstrate safe control, logging, disturbance testing, and quantitative analysis. 

Concepts to Teach 

Adjustable setpoint 

emergency disengage 

telemetry analysis 

Lab Mission 

Complete PID platform + graphs 

Build Materials 

IMU, servo, pot, E-stop, LCD 

Instructor Demonstration + Student How-To 

Phase 

Student action 

Evidence 

1 Design 

Create/update schematic, pin map, interfaces, and safety boundary. 

diagram + pin table 

2 Predict 

Write expected outputs, calculations, signs, or states before building. 

prediction section 

3 Build 

Run defined disturbances at multiple gain sets and evaluate metrics consistently. 

bench/build evidence 

4 Measure 

Capture relevant voltages, raw values, timing, state, or simulator data. 

data/log file 

5 Test 

Execute nominal test, safe edge case, and recovery test. 

test matrix 

6 Diagnose 

If observed != expected, reduce to the smallest failing subsystem. 

problem/root-cause note 

7 Document 

pid_log.csv, plots, demo checklist, emergency-stop evidence. 

README + artifacts 

8 Improve 

Make one evidence-based improvement and rerun the affected test. 

before/after result 

Safety / Stop Conditions 

E-stop must disengage commanded servo output before dynamic tests. 

Suggested Source Files 

README.md, diagrams/system-or-circuit-diagram, data/measurements-or-log, src/main.py, tests/ or test procedure 

Knowledge Check & Exit Ticket 

KNOWLEDGE CHECK: What evidence makes a control demo engineering-grade? 

Answer / coaching note: Repeatable test inputs, logged setpoint/measurement/output/error, defined metrics, and safety behavior, not just a video that looks stable. 

Exit ticket: In 3-5 sentences, state what you expected, what you observed, one discrepancy, how you verified the final result, and the Git commit that contains the evidence. 

Week 25: Quadcopter Physics & Architecture 

Course IV | Repo: 21-px4/ | Target: 7 hours 

Explain qualitatively how differential rotor thrust creates body-axis moments. 

Concepts to Teach 

Frame geometry 

thrust 

torque 

roll/pitch/yaw mixing 

CG 

Lab Mission 

Paper/model architecture and mixer reasoning 

Build Materials 

Reference materials 

Instructor Demonstration + Student How-To 

Phase 

Student action 

Evidence 

1 Design 

Create/update schematic, pin map, interfaces, and safety boundary. 

diagram + pin table 

2 Predict 

Write expected outputs, calculations, signs, or states before building. 

prediction section 

3 Build 

Use simulation/model diagrams only; predict motions before observing SITL. 

bench/build evidence 

4 Measure 

Capture relevant voltages, raw values, timing, state, or simulator data. 

data/log file 

5 Test 

Execute nominal test, safe edge case, and recovery test. 

test matrix 

6 Diagnose 

If observed != expected, reduce to the smallest failing subsystem. 

problem/root-cause note 

7 Document 

frame diagram, mixer reasoning table, CG worksheet. 

README + artifacts 

8 Improve 

Make one evidence-based improvement and rerun the affected test. 

before/after result 

Safety / Stop Conditions 

No physical propeller work in this training lab. 

Suggested Source Files 

README.md, diagrams/system-or-circuit-diagram, data/measurements-or-log, src/main.py, tests/ or test procedure 

Knowledge Check & Exit Ticket 

KNOWLEDGE CHECK: Why must motor identity and rotation convention be explicit? 

Answer / coaching note: Control mixing depends on each actuator’s location and torque/thrust direction; ambiguity produces incorrect control behavior. 

Exit ticket: In 3-5 sentences, state what you expected, what you observed, one discrepancy, how you verified the final result, and the Git commit that contains the evidence. 

Week 26: Flight-Controller Architecture 

Course IV | Repo: 21-px4/ | Target: 7 hours 

Assign responsibilities to Linux companion software vs flight-control firmware. 

Concepts to Teach 

Companion computer vs real-time flight controller 

MAVLink 

Lab Mission 

System architecture diagram 

Build Materials 

Raspberry Pi, PX4 references 

Instructor Demonstration + Student How-To 

Phase 

Student action 

Evidence 

1 Design 

Create/update schematic, pin map, interfaces, and safety boundary. 

diagram + pin table 

2 Predict 

Write expected outputs, calculations, signs, or states before building. 

prediction section 

3 Build 

Trace telemetry, command, sensor, actuator, and failsafe paths in a block diagram. 

bench/build evidence 

4 Measure 

Capture relevant voltages, raw values, timing, state, or simulator data. 

data/log file 

5 Test 

Execute nominal test, safe edge case, and recovery test. 

test matrix 

6 Diagnose 

If observed != expected, reduce to the smallest failing subsystem. 

problem/root-cause note 

7 Document 

architecture.md, block diagram, interface contract table. 

README + artifacts 

8 Improve 

Make one evidence-based improvement and rerun the affected test. 

before/after result 

Safety / Stop Conditions 

Safety-critical stabilization remains the flight controller’s responsibility in the architecture exercise. 

Suggested Source Files 

README.md, diagrams/system-or-circuit-diagram, data/measurements-or-log, src/main.py, tests/ or test procedure 

Knowledge Check & Exit Ticket 

KNOWLEDGE CHECK: What is the companion computer for in this course? 

Answer / coaching note: Higher-level software such as telemetry/mission/application logic communicating with the flight controller, not direct replacement of the flight controller’s control loops. 

Exit ticket: In 3-5 sentences, state what you expected, what you observed, one discrepancy, how you verified the final result, and the Git commit that contains the evidence. 

Week 27: PX4 SITL 

Course IV | Repo: 21-px4/ | Target: 7 hours 

Reproduce an official SITL build, inspect simulated sensors, and record environment versions. 

Concepts to Teach 

PX4 source/build 

Gazebo simulation 

QGroundControl 

Lab Mission 

Build and run simulated x500; verify telemetry 

Build Materials 

Ubuntu/WSL2/VM as supported by current docs, PX4, Gazebo, QGC 

Instructor Demonstration + Student How-To 

Phase 

Student action 

Evidence 

1 Design 

Create/update schematic, pin map, interfaces, and safety boundary. 

diagram + pin table 

2 Predict 

Write expected outputs, calculations, signs, or states before building. 

prediction section 

3 Build 

Clone recursively, install supported toolchain per current PX4 docs, build px4_sitl gz_x500, connect QGC. 

bench/build evidence 

4 Measure 

Capture relevant voltages, raw values, timing, state, or simulator data. 

data/log file 

5 Test 

Execute nominal test, safe edge case, and recovery test. 

test matrix 

6 Diagnose 

If observed != expected, reduce to the smallest failing subsystem. 

problem/root-cause note 

7 Document 

environment.md, terminal build log, screenshots, troubleshooting notes. 

README + artifacts 

8 Improve 

Make one evidence-based improvement and rerun the affected test. 

before/after result 

Safety / Stop Conditions 

Simulation only; pin dependency versions/commit used for class reproducibility. 

Suggested Source Files 

README.md, diagrams/system-or-circuit-diagram, data/measurements-or-log, src/main.py, tests/ or test procedure 

Knowledge Check & Exit Ticket 

KNOWLEDGE CHECK: Why record the PX4 commit/version? 

Answer / coaching note: Simulation and dependency behavior changes over time; a commit/version makes the lab reproducible. 

Exit ticket: In 3-5 sentences, state what you expected, what you observed, one discrepancy, how you verified the final result, and the Git commit that contains the evidence. 

Week 28: Virtual Flight & Failsafe Lab 

Course IV | Repo: 21-px4/ | Target: 7 hours 

Observe state/mode changes and validate documented failsafe configuration in simulation. 

Concepts to Teach 

Flight modes 

arming checks 

simulated faults 

failsafe behavior 

Lab Mission 

Simulated flight profile and controlled fault tests 

Build Materials 

PX4 SITL, Gazebo, QGC, controller optional 

Instructor Demonstration + Student How-To 

Phase 

Student action 

Evidence 

1 Design 

Create/update schematic, pin map, interfaces, and safety boundary. 

diagram + pin table 

2 Predict 

Write expected outputs, calculations, signs, or states before building. 

prediction section 

3 Build 

Save baseline parameters/logs; execute one simulated fault at a time; restore baseline between cases. 

bench/build evidence 

4 Measure 

Capture relevant voltages, raw values, timing, state, or simulator data. 

data/log file 

5 Test 

Execute nominal test, safe edge case, and recovery test. 

test matrix 

6 Diagnose 

If observed != expected, reduce to the smallest failing subsystem. 

problem/root-cause note 

7 Document 

failsafe matrix, parameter snapshot, simulator logs, screenshots. 

README + artifacts 

8 Improve 

Make one evidence-based improvement and rerun the affected test. 

before/after result 

Safety / Stop Conditions 

SITL only; do not translate fault injection tests directly to real aircraft without formal safety planning. 

Suggested Source Files 

README.md, diagrams/system-or-circuit-diagram, data/measurements-or-log, src/main.py, tests/ or test procedure 

Knowledge Check & Exit Ticket 

KNOWLEDGE CHECK: Why reset to a baseline between fault cases? 

Answer / coaching note: It prevents one parameter/state change from contaminating the next test and makes results attributable. 

Exit ticket: In 3-5 sentences, state what you expected, what you observed, one discrepancy, how you verified the final result, and the Git commit that contains the evidence. 

Week 29: Telemetry Programming with MAVSDK 

Course IV | Repo: 22-mavsdk/ | Target: 7 hours 

Build connection, subscription, timeout, formatting, and logging layers separately. 

Concepts to Teach 

Async telemetry streams 

connection state 

data logging 

Lab Mission 

Python companion telemetry application 

Build Materials 

MAVSDK Python, PX4 SITL; LCD optional bridge 

Instructor Demonstration + Student How-To 

Phase 

Student action 

Evidence 

1 Design 

Create/update schematic, pin map, interfaces, and safety boundary. 

diagram + pin table 

2 Predict 

Write expected outputs, calculations, signs, or states before building. 

prediction section 

3 Build 

First log SITL telemetry on the development machine; then bridge selected fields to the Pi/LCD. 

bench/build evidence 

4 Measure 

Capture relevant voltages, raw values, timing, state, or simulator data. 

data/log file 

5 Test 

Execute nominal test, safe edge case, and recovery test. 

test matrix 

6 Diagnose 

If observed != expected, reduce to the smallest failing subsystem. 

problem/root-cause note 

7 Document 

src/telemetry_app.py, requirements.txt, telemetry.csv, disconnect test. 

README + artifacts 

8 Improve 

Make one evidence-based improvement and rerun the affected test. 

before/after result 

Safety / Stop Conditions 

Application must handle lost/late telemetry without pretending stale data is current. 

Suggested Source Files 

README.md, diagrams/system-or-circuit-diagram, data/measurements-or-log, src/main.py, tests/ or test procedure 

Knowledge Check & Exit Ticket 

KNOWLEDGE CHECK: Why implement communication timeout handling? 

Answer / coaching note: A robotics application must distinguish fresh telemetry from connection loss or stale data and transition safely. 

Exit ticket: In 3-5 sentences, state what you expected, what you observed, one discrepancy, how you verified the final result, and the Git commit that contains the evidence. 

Week 30: UAV Power Systems 

Course IV | Repo: 23-uav-design/ | Target: 7 hours 

Build conservative requirements and identify manufacturer data needed before selecting hardware. 

Concepts to Teach 

Battery terminology 

motor/ESC relationships 

power budget 

Lab Mission 

Paper power-system analysis + prop-free inspection checklist 

Build Materials 

References/bench-inspection material 

Instructor Demonstration + Student How-To 

Phase 

Student action 

Evidence 

1 Design 

Create/update schematic, pin map, interfaces, and safety boundary. 

diagram + pin table 

2 Predict 

Write expected outputs, calculations, signs, or states before building. 

prediction section 

3 Build 

Use datasheets/manufacturer data for calculations; peer-review units and assumptions. 

bench/build evidence 

4 Measure 

Capture relevant voltages, raw values, timing, state, or simulator data. 

data/log file 

5 Test 

Execute nominal test, safe edge case, and recovery test. 

test matrix 

6 Diagnose 

If observed != expected, reduce to the smallest failing subsystem. 

problem/root-cause note 

7 Document 

power_budget.xlsx/csv, assumptions.md, bench checklist. 

README + artifacts 

8 Improve 

Make one evidence-based improvement and rerun the affected test. 

before/after result 

Safety / Stop Conditions 

No powered propeller testing in this course resource. 

Suggested Source Files 

README.md, diagrams/system-or-circuit-diagram, data/measurements-or-log, src/main.py, tests/ or test procedure 

Knowledge Check & Exit Ticket 

KNOWLEDGE CHECK: Why document assumptions beside calculations? 

Answer / coaching note: A number without its source, units, operating point, and assumptions is not reproducible engineering evidence. 

Exit ticket: In 3-5 sentences, state what you expected, what you observed, one discrepancy, how you verified the final result, and the Git commit that contains the evidence. 

Week 31: Aircraft Design Project 

Course IV | Repo: 23-uav-design/ | Target: 7 hours 

Convert mission needs into testable requirements and verification evidence. 

Concepts to Teach 

Requirements 

architecture 

budgets 

FMEA 

verification planning 

Lab Mission 

Seven-part paper/CAD engineering package 

Build Materials 

CAD/diagram tools, official platform documentation 

Instructor Demonstration + Student How-To 

Phase 

Student action 

Evidence 

1 Design 

Create/update schematic, pin map, interfaces, and safety boundary. 

diagram + pin table 

2 Predict 

Write expected outputs, calculations, signs, or states before building. 

prediction section 

3 Build 

Requirements -> architecture -> budgets -> FMEA -> test plan; review traceability before procurement. 

bench/build evidence 

4 Measure 

Capture relevant voltages, raw values, timing, state, or simulator data. 

data/log file 

5 Test 

Execute nominal test, safe edge case, and recovery test. 

test matrix 

6 Diagnose 

If observed != expected, reduce to the smallest failing subsystem. 

problem/root-cause note 

7 Document 

requirements.md, block/wiring diagrams, mass/power budgets, FMEA, test_plan.md. 

README + artifacts 

8 Improve 

Make one evidence-based improvement and rerun the affected test. 

before/after result 

Safety / Stop Conditions 

Design/review only; purchasing/flight hardware follows the program’s qualification gates. 

Suggested Source Files 

README.md, diagrams/system-or-circuit-diagram, data/measurements-or-log, src/main.py, tests/ or test procedure 

Knowledge Check & Exit Ticket 

KNOWLEDGE CHECK: What makes a requirement testable? 

Answer / coaching note: It states an observable or measurable condition and a clear verification method/pass criterion. 

Exit ticket: In 3-5 sentences, state what you expected, what you observed, one discrepancy, how you verified the final result, and the Git commit that contains the evidence. 

Week 32: CAPSTONE: Autonomous UAV Systems Development Platform 

Course IV | Repo: capstone/ | Target: 7 hours 

Integrate repository structure, safe states, telemetry, testing, and oral system explanation. 

Concepts to Teach 

Physical trainer state machine + PX4 SITL + MAVSDK + evidence 

Lab Mission 

Pass T01-T12 with physical trainer and virtual bridge 

Build Materials 

Full lab trainer hardware + simulation stack 

Instructor Demonstration + Student How-To 

Phase 

Student action 

Evidence 

1 Design 

Create/update schematic, pin map, interfaces, and safety boundary. 

diagram + pin table 

2 Predict 

Write expected outputs, calculations, signs, or states before building. 

prediction section 

3 Build 

Freeze interfaces; run component tests; run integration tests; then execute T01-T12 as scripted acceptance tests. 

bench/build evidence 

4 Measure 

Capture relevant voltages, raw values, timing, state, or simulator data. 

data/log file 

5 Test 

Execute nominal test, safe edge case, and recovery test. 

test matrix 

6 Diagnose 

If observed != expected, reduce to the smallest failing subsystem. 

problem/root-cause note 

7 Document 

acceptance_tests/, data/, diagrams/, src/, final README, video, traceability matrix. 

README + artifacts 

8 Improve 

Make one evidence-based improvement and rerun the affected test. 

before/after result 

Safety / Stop Conditions 

Physical portion remains low-energy/propeller-free; UAV motion remains simulated until external regulatory/safety qualification. 

Suggested Source Files 

README.md, diagrams/system-or-circuit-diagram, data/measurements-or-log, src/main.py, tests/ or test procedure 

Knowledge Check & Exit Ticket 

KNOWLEDGE CHECK: What is the capstone’s strongest evidence of mastery? 

Answer / coaching note: Traceable acceptance-test evidence plus the ability to explain every signal, power, software, and state path without relying on the wiring diagram. 

Exit ticket: In 3-5 sentences, state what you expected, what you observed, one discrepancy, how you verified the final result, and the Git commit that contains the evidence. 

3. Software Engineering Practices Used Across All 32 Weeks 

Small functions 

Separate hardware acquisition, transformation/logic, actuation, display, and logging. Pure functions should be unit-tested without hardware. 

Configuration 

Keep pin numbers, thresholds, calibration values, and runtime settings in clearly named constants/config files rather than scattering literals. 

Errors and cleanup 

Validate configuration early; handle expected communication failures; close devices/files cleanly; never suppress exceptions without logging why. 

Logging 

Record timestamps, units, system state, raw measurement where useful, derived values, and faults. A log should help reconstruct what happened. 

Testing pyramid 

Use pure unit tests for math/state logic, hardware-in-the-loop smoke tests for GPIO/peripherals, then system acceptance tests for integrated behavior. 

Git hygiene 

Use small meaningful commits and readable messages. Never commit secrets, private keys, virtual environments, cache files, or huge generated datasets. 

# .gitignore 
.venv/ 
__pycache__/ 
*.pyc 
.pytest_cache/ 
.vscode/*.log 
.env 
*.key 
*.pem 
 

4. Lab Test Matrix Template 

ID 

Test 

Precondition 

Steps 

Expected 

Actual 

Pass? 

Evidence 

T01 

Power-on/default state 

Wiring inspected 

Power system / start software 

Documented safe default 

 

[ ] 

 

T02 

Nominal function 

Baseline ready 

Execute normal input/action 

Expected output/state 

 

[ ] 

 

T03 

Boundary/edge 

Safe bounded condition 

Apply boundary value 

Clamped/handled response 

 

[ ] 

 

T04 

Fault/recovery 

Safe fault selected 

Introduce fault, observe, restore 

Fault detected + deterministic recovery 

 

[ ] 

 

5. Assessment Rubric 

Category 

Weight 

Exceeds 

Meets 

Needs Rework 

Safety & engineering method 

20% 

All gates evidenced; anticipates hazards 

Required safety gates followed 

Missing/unsafe verification 

Software quality 

20% 

Modular, readable, tested 

Readable and functional 

Monolithic, fragile, or undocumented 

Hardware/integration correctness 

20% 

Accurate, clean, reproducible 

Functions as specified 

Pin/power/interface errors 

Testing & data 

20% 

Strong edge cases + quantitative evidence 

Nominal test + recorded results 

Claims without evidence 

Repository/documentation 

15% 

Professional reproduction package 

10 artifacts present 

Missing/inconsistent artifacts 

Knowledge & reflection 

5% 

Explains cause/effect and tradeoffs 

Explains core concept 

Cannot explain observed behavior 

6. Capstone Repository Checklist 

T01-T12 acceptance tests each have procedure, expected result, actual result, status, and evidence link. 

Physical trainer defaults to DISARMED/safe state and is propeller-free. 

Sensor/ADC/LCD self-test results are visible and logged. 

MAVSDK connection, telemetry ingestion, logging, and communication-loss behavior are tested. 

Final architecture diagram traces power, signal, software, and state-flow boundaries. 

README contains one-command/short-command setup where practical plus exact environment/version information. 

Final demonstration includes both success cases and at least one intentionally induced safe fault/recovery case. 

7. Current Online Reference Baseline (reviewed December 2026) 

Resource 

URL 

Use in course 

Raspberry Pi remote access / SSH 

https://www.raspberrypi.com/documentation/remote-access/ssh/getting-started.html 

Official Raspberry Pi guidance for SSH-based remote access. 

Visual Studio Code Remote - SSH 

https://code.visualstudio.com/docs/remote/ssh 

Remote folder development: editing, terminal, extensions, IntelliSense, and debugging on the remote host. 

GPIO Zero 2.0.1.post3 documentation 

https://gpiozero.readthedocs.io/en/latest/ 

Current GPIO Zero docs; use recipes and API docs, including mock pins and pin factories. 

GPIO Zero installation 

https://gpiozero.readthedocs.io/en/latest/installing.html 

Documents Raspberry Pi OS packages, virtual environments, and current lgpio guidance. 

PX4 main: building PX4 

https://docs.px4.io/main/en/dev_setup/building_px4 

Official source checkout/build path and the px4_sitl gz_x500 simulator build. 

PX4 simulation 

https://docs.px4.io/main/en/simulation/ 

Official simulation concepts and supported simulator guidance. 

Raspberry Pi hardware documentation 

https://www.raspberrypi.com/documentation/computers/raspberry-pi.html 

Use for GPIO/header/platform facts and model-specific hardware details. 

MAVSDK / PX4 robotics docs 

https://docs.px4.io/main/en/robotics/mavsdk 

Use current PX4 documentation before implementing course telemetry examples. 

Currency rule for instructors: at the start of each cohort, re-check official Raspberry Pi, VS Code, GPIO Zero, PX4, QGroundControl, Gazebo, MAVSDK, FAA, and component-manufacturer documentation. Record the software versions and source dates/commits used by the cohort; do not silently rely on an older screenshot or command when official setup procedures change. 

8. Instructor Notes: Known Corrections / Improvements to Apply 

Do not teach a transistor package pin order from memory. Require students to identify the exact PN2222A/P2N2222A device and package and verify pinout from that manufacturer’s datasheet before wiring. Different parts/packages may not share the same lead order. 

Do not treat GPIO current limits as a universal single fixed number without referencing the exact Raspberry Pi hardware documentation and electrical design. In beginner labs, design conservatively and use GPIO only for logic-level control. 

For motor labs, verify the motor’s stall/startup current and the driver/transistor ratings. The instructional topology is the learning objective; component suitability must be checked for the actual motor. 

Treat I2C address 0x27 as an expected example, not a guaranteed address. Measure logic levels and scan the bus. 

For IMU and analog-sensor formulas, calibrate against the actual part and supply/reference voltage; example nominal values are not acceptance evidence. 

For PX4/Gazebo/MAVSDK, use the current official main/release documentation for the cohort and pin course versions so all students reproduce the same environment. 

9. Sources 

This training guide is derived from the supplied Robotics Engineering I-IV Lab Manual & Training Guide and Curriculum & Progress Tracker, then updated with current official online documentation listed above. Online source content was reviewed for the December 2026 course baseline. 