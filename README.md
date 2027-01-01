# Mini SOC – Intrusion Detection System

A lightweight Security Operations Center (SOC) monitoring project built with Python, Flask, and SQLite.

Mini SOC collects Windows failed-login events, detects suspicious login activity, stores security alerts, and displays them through a web-based dashboard.

## Features

- Windows Security Event Log monitoring.
- Failed login detection using Event ID 4625.
- Brute-force detection based on repeated failed login attempts.
- Port-scan detection using recorded connection events.
- SQLite database for storing security events and alerts.
- Flask-based security monitoring dashboard.
- Automatic dashboard refresh.
- Duplicate alert suppression.

## Architecture

```text
Windows Security Event Log
          |
          v
      collector.py
          |
          v
      detector.py
          |
          v
      database.py
          |
          v
       SQLite
          |
          v
      dashboard.py
          |
          v
   Web Dashboard
```

## Technologies Used

- Python
- Flask
- SQLite
- pywin32
- Windows Event Log API
- HTML and CSS

## Project Structure

```text
mini-soc-intrusion-detection-system/
│
├── logs/
├── tests/
│   ├── check_alerts.py
│   └── test_integration.py
│
├── collector.py
├── detector.py
├── database.py
├── dashboard.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/mini-soc-intrusion-detection-system.git
cd mini-soc-intrusion-detection-system
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Running the Project

The project uses two separate processes.

### Terminal 1 – Start the event collector

Run PowerShell or VS Code as Administrator, activate the virtual environment, and execute:

```bash
python collector.py
```

The collector monitors Windows Security events for failed login attempts.

### Terminal 2 – Start the dashboard

Activate the virtual environment and execute:

```bash
python dashboard.py
```

Open the dashboard:

```text
http://127.0.0.1:5000
```

## Dashboard Preview

![Mini SOC Dashboard](screenshots/mini-soc-dashboard.png)



## Detection Logic

### Brute-force detection

The detector counts failed login attempts from the same source IP within a 60-second window.

When five or more attempts are detected, it generates a brute-force alert.

### Port-scan detection

The detector counts distinct destination ports contacted by a source IP within a 60-second window.

Ten or more distinct ports trigger a possible port-scan alert.

Note: Port-scan detection is currently implemented through recorded port events and simulation. The Windows failed-login collector does not itself collect network connection events.


## System Architecture

```mermaid
flowchart TD
    A[Windows Security Event Log] --> B[collector.py]
    B --> C[detector.py]
    C --> D[database.py]
    D --> E[(SQLite Database)]
    E --> F[dashboard.py - Flask]
    F --> G[Web Browser Dashboard]

    H[Port Scan Event Input] --> C

```


## Security and Privacy

- Designed for local learning and monitoring.
- Does not store user passwords.
- The dashboard listens on localhost.
- Windows Security Log access may require administrator privileges.
- Use only on systems you own or are authorized to monitor.

## Limitations

This is an educational Mini SOC prototype, not a production SIEM solution.

It currently focuses on Windows failed-login monitoring and basic intrusion detection. It does not provide comprehensive endpoint monitoring, network packet inspection, or advanced threat intelligence.

## Author

Developed as a cybersecurity learning and portfolio project.