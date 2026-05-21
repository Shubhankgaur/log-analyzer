# Log Analyzer

A Python-based cybersecurity log analyzer that detects suspicious failed login attempts by parsing log files using regex and threshold-based alerting.

The tool extracts IP addresses from authentication logs, counts repeated failed attempts, generates alerts for suspicious activity, and exports reports in JSON format.

---

## Features

- Failed login detection
- Regex-based IP extraction
- Threshold-based alert generation
- JSON report export
- Command-line interface using argparse
- Summary reporting
- Error handling for missing or inaccessible files

---

## Technologies Used

- Python 3
- regex (`re`)
- argparse
- json
- os
- sys

---

## Project Structure

```bash
log-analyzer/
│
├── log_analyzer.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── sample_logs/
│   └── auth.log
│
├── reports/
│   └── sample_report.json
```

---

## Usage

### Basic Usage

```bash
python log_analyzer.py -f sample_logs/auth.log
```

### Custom Threshold

```bash
python log_analyzer.py -f sample_logs/auth.log -t 2
```

---

## Arguments

| Argument | Description |
|---|---|
| `-f` / `--file` | Path to the log file |
| `-t` / `--threshold` | Minimum failed attempts required to trigger alert |

---

## Example Log File

```text
Failed login from 192.168.1.10
Failed login from 192.168.1.10
Failed login from 192.168.1.10
Successful login from 192.168.1.15
Failed login from 10.0.0.5
```

---

## Example Output

```bash
Alert: 192.168.1.10 -> 3 failed attempts

Scan Summary:
Total failed login attempts: 4
Unique IPs found: 2
Suspicious IPs detected: 1
Report saved successfully
```

---

## Sample JSON Report

```json
[
    {
        "IP": "192.168.1.10",
        "Attempts": 3
    }
]
```

---

## What I Learned

Through this project I learned:

- Log parsing using Python
- Regex-based pattern matching
- Dictionary-based counting logic
- CLI argument handling with argparse
- JSON report generation
- Exception handling
- Basic SOC-style threat detection workflow

---

## Future Improvements

- CSV export support
- Timestamp extraction
- Colored terminal output
- Multiple log format support
- AI-powered threat analysis
- Threat severity classification
- Real-time log monitoring

---

## Disclaimer

This project is intended for educational and ethical purposes only.

---

## Author

Shubhank Gaur

- GitHub: https://github.com/Shubhankgaur
- LinkedIn: https://linkedin.com/in/shubhank-gaur-42079a315