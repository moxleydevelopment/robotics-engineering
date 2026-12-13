# Week XX - [Lab Title]

> **Course:** Robotics Engineering [I / II / III / IV]  
> **Week:** XX  
> **Repository Folder:** `XX-lab-name/`  
> **Student:** [Name]  
> **Status:** ⬜ Not Started | 🟡 In Progress | ✅ Complete  
> **Started:** YYYY-MM-DD  
> **Completed:** YYYY-MM-DD  
> **Evidence Commit:** `[commit hash]`

---

## 📋 Lab Overview

### Objective

Describe what this lab is intended to accomplish.

Write the objective as a measurable engineering outcome.

**Example:**

> Build and verify a Raspberry Pi-controlled LED circuit using GPIO25 and demonstrate through measurement and testing that the software can reliably control the digital output.

### Learning Objectives

By completing this lab, I will be able to:

- [ ] [Learning objective 1]
- [ ] [Learning objective 2]
- [ ] [Learning objective 3]
- [ ] [Learning objective 4]

---

# 🧠 1. Theory

## 1.1 Concepts

Explain the engineering concepts used in this lab.

### [Concept 1]

Explain the concept in your own words.

### [Concept 2]

Explain the concept in your own words.

### [Concept 3]

Explain the concept in your own words.

---

## 1.2 Important Equations

Document equations used in this experiment.

### Equation 1

```text
[Equation]
```

Where:

```text
[variable] = [meaning and unit]
[variable] = [meaning and unit]
[variable] = [meaning and unit]
```

### Example Calculation

```text
Known:

V = _____
R = _____

Equation:

I = V / R

Calculation:

I = _____ / _____
I = _____

Predicted result: _____
```

If the lab does not require calculations:

> **Not applicable:** This lab does not require a quantitative prediction.

Do not delete this section. Explain why it is not applicable.

---

# 🛡️ 2. Safety Gate

> **DO NOT POWER THE CIRCUIT UNTIL THIS SECTION IS COMPLETE.**

## 2.1 Safety Checklist

- [ ] Power disconnected while wiring.
- [ ] Schematic reviewed.
- [ ] Component values verified.
- [ ] Component orientation verified.
- [ ] GPIO assignments verified.
- [ ] Supply voltage verified.
- [ ] Ground connection verified.
- [ ] No unintended short circuits identified.
- [ ] External load power requirements reviewed.
- [ ] GPIO is not being used to directly power an inappropriate load.
- [ ] Motor/actuator test is propeller-free where applicable.
- [ ] Instructor/peer inspection completed if required.

---

## 2.2 Power Verification

| Measurement | Expected | Measured | Status |
|---|---:|---:|---|
| Main supply | [ ] V | [ ] V | ⬜ |
| 3.3 V rail | 3.3 V | [ ] V | ⬜ |
| 5 V rail, if used | 5.0 V | [ ] V | ⬜ |
| Ground reference | 0 V | [ ] V | ⬜ |

### Safety Notes

Document any lab-specific hazard or important safety consideration.

```text
[Safety notes]
```

---

# 📦 3. Bill of Materials

## 3.1 Hardware

| Item | Quantity | Part / Value | Purpose | Verified |
|---|---:|---|---|---|
| [Component] | 1 | [Part/value] | [Purpose] | ⬜ |
| [Component] | 1 | [Part/value] | [Purpose] | ⬜ |
| [Component] | 1 | [Part/value] | [Purpose] | ⬜ |

---

## 3.2 Software

| Software | Version | Purpose |
|---|---|---|
| Raspberry Pi OS | `[version]` | Operating system |
| Python | `[version]` | Application runtime |
| GPIO Zero | `[version]` | GPIO interface |
| Visual Studio Code | `[version]` | Development environment |
| [Dependency] | `[version]` | [Purpose] |

Record versions using commands when possible.

```bash
python --version
git --version
```

Additional package versions may be recorded with:

```bash
python -m pip list
```

---

# 📐 4. Design

## 4.1 System Description

Describe how the system is supposed to operate.

```text
Input
  ↓
Processing
  ↓
Output
```

Explain the sequence in your own words:

> [System description]

---

## 4.2 Schematic / System Diagram

Store diagrams in:

```text
diagrams/
```

Primary diagram:

```text
diagrams/[diagram-name].png
```

Embed the exported diagram here:

```markdown
![Lab schematic](diagrams/[diagram-name].png)
```

### Diagram Verification

- [ ] Power connections shown.
- [ ] Ground shown.
- [ ] GPIO numbers shown.
- [ ] Component values shown.
- [ ] Signal direction shown where relevant.
- [ ] Diagram agrees with physical wiring.
- [ ] Diagram agrees with source code.

---

# 🔌 5. Wiring & Pin Map

## 5.1 Raspberry Pi Pin Mapping

| Device | Signal | BCM GPIO | Physical Pin | Direction | Voltage / Logic | Destination |
|---|---|---:|---:|---|---|---|
| [Device] | [Signal] | GPIOXX | XX | Input/Output | 3.3 V | [Connection] |
| [Device] | [Signal] | GPIOXX | XX | Input/Output | 3.3 V | [Connection] |

---

## 5.2 Non-GPIO Connections

| Source | Destination | Purpose | Notes |
|---|---|---|---|
| [Source] | [Destination] | [Purpose] | [Notes] |

---

## 5.3 Power Architecture

Document every power source.

| Supply | Voltage | Powers | Ground Reference |
|---|---:|---|---|
| Raspberry Pi | 3.3 V | [Devices] | Pi GND |
| External supply | [ ] V | [Devices] | [Ground arrangement] |

### Power Path Explanation

Explain how power moves through the system.

> [Explanation]

---

# 🔮 6. Predictions

Record predictions **before running the experiment**.

Do not replace predictions with measurements after the experiment.

## 6.1 Predicted Results

| ID | Condition / Input | Predicted Output | Reason |
|---|---|---|---|
| P01 | [Condition] | [Expected result] | [Why] |
| P02 | [Condition] | [Expected result] | [Why] |
| P03 | [Condition] | [Expected result] | [Why] |

---

## 6.2 Predicted Measurements

| Measurement | Predicted Value | Unit | Basis |
|---|---:|---|---|
| [Measurement] | [ ] | [unit] | Calculation/datasheet |
| [Measurement] | [ ] | [unit] | Calculation/datasheet |

---

# 🏗️ 7. Build Procedure

Document the procedure so another developer can reproduce the system.

## 7.1 Hardware Build

1. Disconnect power.
2. [Step]
3. [Step]
4. [Step]
5. Compare completed wiring against the schematic.
6. Verify supply voltage.
7. Perform a final safety inspection.
8. Apply power only after all checks pass.

---

## 7.2 Software Setup

From the repository root:

```bash
cd ~/Repo/robotics_engineering/robotics-engineering
```

Activate the virtual environment:

```bash
source .venv/bin/activate
```

Enter the lab:

```bash
cd XX-lab-name
```

Create source directories if required:

```bash
mkdir -p src tests data diagrams media
```

---

# 💻 8. Software Implementation

## 8.1 Source Files

| File | Purpose |
|---|---|
| `src/main.py` | Application entry point |
| `src/[module].py` | [Responsibility] |
| `tests/[test].py` | [Test responsibility] |

---

## 8.2 Software Architecture

```text
main.py
   │
   ├── input / sensor layer
   │
   ├── processing / logic layer
   │
   ├── controller layer
   │
   └── output / display layer
```

Modify the diagram to match the actual application.

---

## 8.3 Configuration

Document important configuration values.

| Configuration | Value | Purpose |
|---|---:|---|
| GPIO pin | [ ] | [Purpose] |
| Sample rate | [ ] Hz | [Purpose] |
| Threshold | [ ] | [Purpose] |
| Timeout | [ ] s | [Purpose] |

---

## 8.4 Run Instructions

From the lab directory:

```bash
python src/main.py
```

Expected startup output:

```text
[Expected terminal output]
```

### Stop the Program

Document the normal stop procedure.

```text
Ctrl+C
```

Document any additional shutdown requirement:

> [Shutdown procedure]

---

# 📏 9. Measurements

## 9.1 Measurement Procedure

Explain how each measurement was taken.

Example:

1. Set the multimeter to DC voltage.
2. Connect the black probe to circuit ground.
3. Place the red probe at the measurement node.
4. Record the value.
5. Repeat the measurement three times if appropriate.

---

## 9.2 Recorded Measurements

| Measurement | Expected | Actual | Difference | Unit | Status |
|---|---:|---:|---:|---|---|
| [Measurement] | [ ] | [ ] | [ ] | [unit] | ⬜ |
| [Measurement] | [ ] | [ ] | [ ] | [unit] | ⬜ |

Store larger datasets under:

```text
data/
```

Example:

```text
data/measurements.csv
```

---

# 🧪 10. Test Procedure

Testing must demonstrate more than "the device worked once."

## Test Status

```text
⬜ NOT RUN
✅ PASS
❌ FAIL
⚠️ BLOCKED
```

---

## T01 - Power-On / Initial State

### Purpose

Verify safe and predictable startup behavior.

### Preconditions

- [ ] Wiring inspected.
- [ ] Supply voltage verified.
- [ ] Required dependencies installed.

### Steps

1. [Step]
2. [Step]
3. [Step]

### Expected Result

> [Expected result]

### Actual Result

> [Actual result]

### Status

⬜ NOT RUN

### Evidence

```text
[Photo/log/data reference]
```

---

## T02 - Normal Operation

### Purpose

Verify primary functionality.

### Steps

1. [Step]
2. [Step]
3. [Step]

### Expected Result

> [Expected result]

### Actual Result

> [Actual result]

### Status

⬜ NOT RUN

### Evidence

```text
[Evidence]
```

---

## T03 - Boundary / Edge Case

### Purpose

Verify behavior near an operating boundary.

### Steps

1. [Step]
2. [Step]

### Expected Result

> [Expected result]

### Actual Result

> [Actual result]

### Status

⬜ NOT RUN

---

## T04 - Safe Fault Condition

### Purpose

Verify that an intentionally selected **safe** fault is handled correctly.

### Fault

> [Describe safe fault]

### Steps

1. Put the system in the documented test condition.
2. Introduce the safe fault.
3. Observe system behavior.
4. Restore the normal condition.
5. Verify recovery.

### Expected Result

> [Expected result]

### Actual Result

> [Actual result]

### Status

⬜ NOT RUN

---

## T05 - Recovery

### Purpose

Verify that the system returns to normal operation after the tested fault.

### Expected Result

> [Expected result]

### Actual Result

> [Actual result]

### Status

⬜ NOT RUN

---

# 📊 11. Test Summary

| Test | Description | Expected | Actual | Status | Evidence |
|---|---|---|---|---|---|
| T01 | Power-on | [ ] | [ ] | ⬜ | [ ] |
| T02 | Normal operation | [ ] | [ ] | ⬜ | [ ] |
| T03 | Boundary | [ ] | [ ] | ⬜ | [ ] |
| T04 | Safe fault | [ ] | [ ] | ⬜ | [ ] |
| T05 | Recovery | [ ] | [ ] | ⬜ | [ ] |

### Test Totals

```text
Passed:  __
Failed:  __
Blocked: __
Total:   __
```

---

# 📷 12. Bench / Build Evidence

Create:

```text
media/
```

Recommended files:

```text
media/bench-overview.jpg
media/wiring-closeup.jpg
media/test-result.jpg
```

## Bench Overview

```markdown
![Bench overview](media/bench-overview.jpg)
```

## Wiring Close-Up

```markdown
![Wiring close-up](media/wiring-closeup.jpg)
```

## Demonstration Evidence

```text
[Photo/video/log reference]
```

---

# 🐞 13. Problems Encountered

Failures are engineering evidence.

Do not remove this section when something fails.

---

## Problem 1 - [Short Description]

### Observed Behavior

> [What actually happened?]

### Expected Behavior

> [What should have happened?]

### Evidence

```text
[Measurement, log, error, photograph, etc.]
```

### Initial Hypotheses

1. [Hypothesis]
2. [Hypothesis]
3. [Hypothesis]

---

# 🔍 14. Root Cause Analysis

## Problem 1

### Hypothesis 1

> [Hypothesis]

### Test

> [How was the hypothesis tested?]

### Result

> [Evidence]

### Conclusion

```text
CONFIRMED / REJECTED
```

---

### Hypothesis 2

> [Hypothesis]

### Test

> [Test performed]

### Result

> [Evidence]

### Conclusion

```text
CONFIRMED / REJECTED
```

---

## Root Cause

> [Document the verified cause.]

---

# 🔧 15. Resolution

## Change Made

> [Describe exactly what changed.]

## Why the Change Works

> [Explain engineering reasoning.]

## Retest

Test repeated:

```text
T__
```

Result:

```text
✅ PASS
```

Evidence:

```text
[Evidence reference]
```

A problem is not considered resolved until the relevant failed test is rerun.

---

# 📈 16. Expected vs. Actual Analysis

Compare prediction with measurement.

| Parameter | Predicted | Measured | Difference | Percent Difference | Result |
|---|---:|---:|---:|---:|---|
| [Parameter] | [ ] | [ ] | [ ] | [ ]% | [ ] |

## Analysis

Explain:

- Why values differed
- Whether differences are significant
- Measurement uncertainty
- Component tolerance
- Calibration effects
- Timing effects
- Noise
- Other relevant variables

> [Analysis]

---

# 🚀 17. Improvement

Every significant lab should identify at least one possible improvement.

## Improvement Selected

> [Improvement]

## Reason

> [Why is this improvement valuable?]

## Before

```text
[Before measurement/behavior]
```

## After

```text
[After measurement/behavior]
```

## Verification

> [Which test proves the improvement worked?]

---

# 🎓 18. Lessons Learned

## Technical

> What engineering concept became clearer?

---

## Software Engineering

> What did this lab teach about program structure, testing, debugging, configuration, or maintainability?

---

## Hardware

> What did this lab teach about circuits, signals, sensors, actuators, power, or measurement?

---

## Debugging

> What debugging technique was most useful?

---

## Engineering Process

> What did this lab teach about designing, predicting, measuring, testing, or documenting a system?

---

## What I Would Do Differently

> [Reflection]

---

# 🧠 19. Knowledge Check

Answer without copying directly from documentation.

### Question 1

**[Question]**

**Answer:**

> [Answer]

---

### Question 2

**[Question]**

**Answer:**

> [Answer]

---

### Question 3

**[Question]**

**Answer:**

> [Answer]

---

### Explain It Like an Engineer

In your own words, explain the most important principle demonstrated in this lab:

> [3-5 sentence explanation]

---

# 🗂️ 20. Required Artifact Checklist

Before marking the lab complete:

## Artifact 01 - README

- [ ] Objective documented
- [ ] Theory documented
- [ ] Reproduction instructions complete

## Artifact 02 - Schematic / Diagram

- [ ] Diagram created
- [ ] Saved in `diagrams/`
- [ ] Matches actual system

## Artifact 03 - Wiring / Pin Map

- [ ] BCM numbering documented where applicable
- [ ] Physical pins documented where applicable
- [ ] Interfaces documented
- [ ] Matches code and schematic

## Artifact 04 - Source Code

- [ ] Code stored in `src/`
- [ ] Code runs using documented command
- [ ] Meaningful names used
- [ ] No unexpected exception during nominal operation

## Artifact 05 - Bench / Demonstration Media

- [ ] Evidence stored in `media/`
- [ ] Important wiring/output visible

## Artifact 06 - Test Procedure

- [ ] Reproducible test steps documented
- [ ] Preconditions documented
- [ ] Expected results documented

## Artifact 07 - Test Results / Data

- [ ] Actual results recorded
- [ ] Data stored under `data/` where appropriate
- [ ] Units documented

## Artifact 08 - Problems Encountered

- [ ] Problems documented
- [ ] Symptoms described specifically

## Artifact 09 - Root Cause & Resolution

- [ ] Hypotheses recorded
- [ ] Root cause verified
- [ ] Resolution documented
- [ ] Failed test rerun

## Artifact 10 - Lessons Learned

- [ ] Technical learning documented
- [ ] Debugging learning documented
- [ ] Improvement identified

---

# ✅ 21. Definition of Done

The lab may be marked **Complete** only when:

```text
[ ] Objective completed
[ ] Safety gate completed
[ ] BOM completed
[ ] Schematic completed
[ ] Pin map completed
[ ] Predictions recorded BEFORE testing
[ ] Hardware/software implementation completed
[ ] Measurements recorded
[ ] Test procedure completed
[ ] Tests executed
[ ] Actual results recorded
[ ] Expected vs actual analyzed
[ ] Problems documented
[ ] Root cause documented
[ ] Resolution verified
[ ] Improvement considered/implemented
[ ] Lessons learned completed
[ ] Knowledge check completed
[ ] Required evidence stored
[ ] README reviewed
[ ] Git changes reviewed
[ ] Commit created
[ ] Changes pushed
```

---

# 🌿 22. Git Evidence

Before committing:

```bash
git status
```

Review changes:

```bash
git diff
```

Stage this lab:

```bash
git add XX-lab-name/
```

Review staged changes:

```bash
git diff --cached
```

Commit:

```bash
git commit -m "feat([scope]): complete week XX [lab name]"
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

## Commit Information

**Commit:**

```text
[commit hash]
```

**Commit Message:**

```text
[type(scope): description]
```

**GitHub Evidence:**

```text
[commit or repository URL]
```

---

# 📚 23. Sources & References

Use authoritative sources whenever possible.

## Source 1

**Title:** [Documentation / Datasheet]

**Publisher:** [Organization / Manufacturer]

**URL:**

```text
https://...
```

**Used For:**

> [What information was obtained from this source?]

---

## Source 2

**Title:** [Documentation / Datasheet]

**Publisher:** [Organization / Manufacturer]

**URL:**

```text
https://...
```

**Used For:**

> [Purpose]

---

# 🏁 Lab Completion

**Final Status:**

```text
⬜ NOT STARTED
🟡 IN PROGRESS
✅ COMPLETE
⚠️ BLOCKED
```

**Completion Date:**

```text
YYYY-MM-DD
```

**Final Evidence Commit:**

```text
[commit hash]
```

---

## Exit Ticket

In 3-5 sentences answer:

1. What did I expect to happen?
2. What actually happened?
3. What was the most important discrepancy or challenge?
4. How did I verify the final system?
5. What engineering principle will I carry into the next lab?

> [Answer]