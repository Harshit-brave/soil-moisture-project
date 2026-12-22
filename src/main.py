"""Calculate the average soil moisture from ESP32 sensor readings (CSV file)."""
import configparser
import csv
import os
import sys
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_readings(path, min_valid, max_valid):
    """Return (valid_readings, skipped_count) from a CSV file."""
    valid, skipped = [], 0
    with open(path) as f:
        for row in csv.DictReader(f):
            try:
                value = float(row["moisture_percent"])
            except (ValueError, TypeError):
                skipped += 1
                continue
            if min_valid <= value <= max_valid:
                valid.append(value)
            else:
                skipped += 1
    return valid, skipped


def average(values):
    """Sum of the values divided by how many there are."""
    return sum(values) / len(values)


def main():
    config_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(BASE_DIR, "config", "settings.conf")
    cfg = configparser.ConfigParser()
    cfg.read(config_path)
    s = cfg["settings"]
    log_path = os.path.join(BASE_DIR, s["log_file"])
    try:
        valid, skipped = load_readings(os.path.join(BASE_DIR, s["input_file"]),
                                       float(s["min_valid"]), float(s["max_valid"]))
        if not valid:
            raise ValueError("no valid readings found")
        avg = average(valid)
        message = f"Valid readings: {len(valid)}, skipped: {skipped}, average moisture: {avg:.2f}%"
        with open(os.path.join(BASE_DIR, s["output_file"]), "w") as out:
            out.write(message + "\n")
    except (FileNotFoundError, ValueError) as err:
        message = f"ERROR: {err}"
    print(message)
    with open(log_path, "a") as log:
        log.write(f"{datetime.now():%Y-%m-%d %H:%M:%S} {message}\n")


if __name__ == "__main__":
    main()
