import sys
import re

def scan_log(file_path):
    errors = {}
    with open(file_path, "r") as f:
        for line in f:
            if "ERROR" in line:
                key = re.sub(r"\d+", "<num>", line.strip())
                errors[key] = errors.get(key, 0) + 1
    return errors

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python log_monitor.py <logfile>")
        sys.exit(1)

    results = scan_log(sys.argv[1])
    for err, count in results.items():
        print(f"{count}x {err}")
