import re
import json
import argparse
import os
import sys

parser = argparse.ArgumentParser(description="Log Analyzer for failed login detection")

parser.add_argument("-f", "--file", required=True,
                    help="Path of your log file")

parser.add_argument("-t", "--threshold", type=int, default=3,
                    help="Number of failed attempts required to trigger alert")

args = parser.parse_args()

threshold = args.threshold

attempts = {}
alerts = []

try:
    with open(args.file, "r") as file:
        for line in file:

            if "Failed" in line:

                ip = re.search(r"\d+\.\d+\.\d+\.\d+", line)

                if ip:
                    ip = ip.group()

                    if ip in attempts:
                        attempts[ip] += 1
                    else:
                        attempts[ip] = 1

except FileNotFoundError:
    print(f"Error: File not found -> {args.file}")
    sys.exit(1)

except PermissionError:
    print(f"Error: Permission denied -> {args.file}")
    sys.exit(1)

except Exception as e:
    print(f"Unexpected error while reading file: {e}")
    sys.exit(1)

for ip, count in attempts.items():

    if count >= threshold:
        print(f"Alert: {ip} -> {count} failed attempts")

        alerts.append({
            "IP": ip,
            "Attempts": count
        })

total_failed_attempts = sum(attempts.values())
unique_ips = len(attempts)
suspicious_ips = len(alerts)

try:
    os.makedirs("reports", exist_ok=True)

    with open("reports/sample_report.json", "w") as file:
        json.dump(alerts, file, indent=4)

except PermissionError:
    print("Error: Permission denied while saving report")
    sys.exit(1)

except Exception as e:
    print("Error: Permission denied while saving report: {e}")
    sys.exit(1)

print("\nScan Summary:")
print(f"Total failed login attempts: {total_failed_attempts}")
print(f"Unique IPs found: {unique_ips}")
print(f"Suspicious IPs detected: {suspicious_ips}")
print("Report saved successfully")