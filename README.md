# File Integrity Monitor

A Python-based File Integrity Monitoring (FIM) tool designed to detect and report file system changes on Windows systems. The project monitors selected directories and alerts users when files are created, modified, or deleted.

## Project Overview

File Integrity Monitoring is an important security control used to detect unauthorized changes to critical files and directories. Security teams use FIM solutions to identify suspicious activity, malware behavior, insider threats, and unauthorized system modifications.

This project was developed to gain practical experience with security monitoring, host-based detection, and Python automation.

## Features

* Detects newly created files
* Detects file modifications
* Detects deleted files
* Monitors selected directories in real time
* Generates security-related alerts
* Logs file activity for investigation purposes

## Technologies Used

* Python
* Windows Operating System
* File System Monitoring
* Git
* GitHub

## Security Use Cases

* Detect unauthorized file changes
* Monitor critical directories
* Identify suspicious file activity
* Support incident investigation
* Improve visibility into endpoint activity

## Project Structure

file-integrity-monitor/

├── file_integrity_monitor.py

├── README.md

├── requirements.txt

├── logs/

└── screenshots/

## Sample Output

[INFO] New file detected: report.docx

[WARNING] File modified: employee_data.xlsx

[ALERT] File deleted: confidential_file.pdf

## Future Improvements

* File hash verification
* Email alerting
* CSV report generation
* Real-time monitoring dashboard
* Suspicious activity detection
* Multiple directory monitoring

## Learning Objectives

This project was built to strengthen understanding of:

* Security Monitoring
* File Integrity Monitoring (FIM)
* Python Automation
* Incident Detection
* Host Based Security Controls
* Blue Team Operations

## Author

Mbam Gideon Nwachukwu (Paxvirs)
