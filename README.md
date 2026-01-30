# Mini NOC Monitoring System

## 📌 Project Overview
The **Mini NOC Monitoring System** is a simulated Network Operations Center (NOC) project built using Python and Linux.  
It continuously monitors server availability and system logs to detect issues, generate alerts, and create tickets, similar to real-world NOC environments.

This project is a **proof of concept** designed for fresher-level roles to demonstrate proactive monitoring, log analysis, and incident tracking.

---

## 🎯 Objectives
- Monitor server availability using ping checks
- Analyze system logs for errors and warnings
- Generate alerts and simulate ticket creation
- Maintain timestamped logs for troubleshooting
- Demonstrate basic NOC workflows

---

## 🛠️ Tech Stack
- **Programming Language:** Python  
- **Operating System:** Linux  
- **Concepts Used:** File I/O, Log Parsing, Continuous Monitoring  
- **Tools:** Bash commands, Git, GitHub

---
## 📂 Project Structure
mini_noc/
├── ping_monitor.py     # Checks server availability using ping
├── log_monitor.py      # Parses system logs for ERROR and WARNING
├── mini_noc.py         # Main script that runs continuous monitoring
├── system.log          # Simulated system log file
├── monitor.log         # Central log file storing all events
---


## ⚙️ How It Works
1. **Server Monitoring**
   - Pings predefined IP addresses to check availability.
   - Marks servers as UP or generates alerts if unreachable.

2. **Log Monitoring**
   - Reads a simulated `system.log` file.
   - Detects `ERROR` and `WARNING` entries.

3. **Alerting & Ticket Simulation**
   - Alerts are generated when issues are detected.
   - Tickets are simulated and logged with timestamps.

4. **Continuous Monitoring**
   - Runs in a loop to simulate 24/7 NOC monitoring.
   - Stopped manually using `Ctrl + C`.

---

## ▶️ How to Run
```bash
cd mini_noc
python3 mini_noc.py

Stop execution using:
Ctrl + C
