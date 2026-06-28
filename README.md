# IT Support Automation Toolkit

A Python-based IT Support Automation Toolkit designed to simulate real-world helpdesk and system administration workflows.  
The project automates system diagnostics, network troubleshooting, log analysis, and ticket handling in a modular and scalable structure.

---

## Overview

This project mimics the tools and processes used in IT Support and Help Desk environments, including:

- System performance monitoring
- Network diagnostics
- Incident/ticket simulation
- Log analysis (Windows Event Logs)
- Disk usage analysis and cleanup suggestions
- Automated reporting and logging

The goal is to demonstrate practical IT support automation and troubleshooting skills using Python.

---

## Features

### System Information Module
- CPU, RAM, Disk usage monitoring
- Network and system details
- Automated report generation

### Network Diagnostics
- Local IP detection
- DNS resolution testing
- Internet connectivity check (ping test)

## Health Checker
- Detects system performance issues
- CPU / RAM / Disk threshold alerts
- Generates warnings for system stress

### Ticket Engine Simulation
- Simulates IT support ticket workflow
- Provides troubleshooting suggestions based on issue type
- Saves ticket history in CSV format

### Log Analyzer
- Reads Windows Event Logs
- Extracts and groups error sources
- Identifies recurring system issues

### Disk Cleanup Analyzer
- Detects large files
- Estimates recoverable temporary space
- Provides safe cleanup suggestions (no auto-deletion)

### Logging System
- Tracks system actions and events
- Saves activity logs for auditing and tracking

---

## Project Structure

IT-Support-Automation-Toolkit/

│── main.py
│── requirements.txt
│── README.md
│
├── modules/
│   ├── system_info.py
│   ├── network_tools.py
│   ├── health_checker.py
│   ├── report_generator.py
│   ├── ticket_engine.py
│   ├── log_analyzer.py
│   ├── disk_cleanup.py
│   ├── logger.py
│   └── ticket_storage.py
│
├── reports/
├── logs/
├── tickets/
├── sample_outputs/
├── screenshots/

---

## Installation

### 1. Clone the repository
git clone https://github.com/your-username/IT-Support-Automation-Toolkit.git
cd IT-Support-Automation-Toolkit

### 2. Install dependencies
pip install -r requirements.txt

### 3. Run the application
python main.py

---

## What This Project Demonstrates

This project demonstrates practical skills used in IT Support roles:

- System troubleshooting & diagnostics
- Network issue investigation
- Log analysis & root cause identification
- Incident/ticket handling workflows
- Automation using Python
- Modular software architecture

---

## Future Improvements

- GUI version (Tkinter or web dashboard)
- Real-time monitoring dashboard
- Active Directory integration (enterprise simulation)
- Email alert system for critical issues
- Database storage for tickets (SQLite/PostgreSQL)

---

## Screenshots

1. Main Menu:

    ![Main Menu](screenshots/main_menu.png)


2. System Information

    ![System Information](screenshots/system_information_report.png)


3. Network Diagnostics

![Network Diagnostics](screenshots/netowrk_diagnostics.png)


4. Health Checker

![Health Checker](screenshots/health_checker.png)


5. Ticket Engine

![Ticket Engine](screenshots/ticket_engine.png)


6. Log Analyzer

![Log Analyzer](screenshots/log_analyzer.png)


7. Disk Cleanup

![Disk Cleanup](screenshots/disk_cleanup_analyzer.png)


8. Ticket History

![Ticket History](screenshots/ticket_engine.png)

---

## Author

Built as part of a practical IT Support & Automation learning path focused on real-world system administration skills.
