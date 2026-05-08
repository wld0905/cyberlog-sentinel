# CyberLog Sentinel

## Overview
CyberLog Sentinel is a Python-based cybersecurity log analysis tool that detects suspicious login activity from system logs.

## Purpose
This project demonstrates cybersecurity fundamentals such as log parsing, threat detection, and automation.

## Features
- Reads system logs
- Detects repeated failed login attempts
- Flags suspicious IP addresses
- Generates security report

## How It Works
- Reads system log files line by line
- Identifies failed login attempts
- Extracts IP addresses from log entries
- Counts repeated failures per IP
- Flags IPs with 3 or more failed attempts as suspicious

## Example Output

- Suspicious IP: 192.168.1.10 (3 failed attempts)
- Suspicious IP: 10.0.0.5 (3 failed attempts)

## Technologies Used
- Python
- Collections (defaultdict)
- Pytest (automated testing)


## Run Tests

To run automated tests for this project, use the following command:

```bash
python -m pytest