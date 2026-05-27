ُ# 🐍 Python Learning Journey

Welcome to my personal repository dedicated to learning Python programming from scratch! Here, I document my progress, hands-on tasks, and industrial logic exercises.

## 🛠️ Current Projects

### 1. Server Room Environmental Monitor (`proj1.py`)
* **Description:** An automated monitoring system that tracks ambient room temperature and humidity independently.
* **Logic:** Utilizes independent conditional statements to trigger high/low safety alerts for hardware protection (cooling activation & short-circuit prevention).

### 2. Industrial Quality Control System (`proj2.py`)
* **Description:** An automated component sorting system for a manufacturing line.
* **Logic:** Employs nested conditional logic and logical operators (`and`) to evaluate part dimensions (Length & Weight) and instantly sort them into *Approved*, *Rework*, or *Scrap* status.

### 3. Sensor Voltage Calibration & Monitoring System (`proj3.py`)
* **Description:** An automated simulation of a 5-step voltage calibration loop for hardware diagnostics.
* **Logic:** Tracks absolute deviation from a reference voltage, logs realtime errors, and utilizes a control flag with `break` to trigger an immediate emergency shutdown if variance thresholds are breached.

### 4. Furnace Temperature Monitoring & Control System (`proj4.py`)
* **Description:** An automated monitoring system that logs furnace temperature inputs, evaluates thermal safety limits, and calculates operational averages upon completion.
* **Logic:** Integrates a main validation loop handling critical string escape commands (`exit`/`done`) alongside nested `while` conditional tracking to enforce exact binary control states (`0` for heating boost, `1` for cooling activation) during active temperature anomalies.
---
*Maintained by AmirAta.*
