import csv
import os
import sys
from datetime import datetime, timedelta
from collections import defaultdict


def read_station_data(file_path):
    with open(file_path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)


def check_humidity(records, station_id):
    flags = []
    invalid_records = []

    for row in records:
        try:
            humidity = float(row["rh_pct"])

            if humidity < 0 or humidity > 100:
                invalid_records.append(row["timestamp_utc"])

        except (ValueError, KeyError):
            continue

    if invalid_records:
        flags.append({
            "station_id": station_id,
            "channel": "rh_pct",
            "start_utc": min(invalid_records),
            "end_utc": max(invalid_records),
            "issue": "Relative humidity outside valid range (0-100%)",
            "action": "exclude",
            "note": f"{len(invalid_records)} invalid humidity readings found."
        })

    return flags


def check_duplicates(records, station_id):
    """Detect identical and conflicting duplicate timestamps."""

    grouped = defaultdict(list)

    for row in records:
        grouped[row["timestamp_utc"]].append(row)

    identical = []
    conflicting = []

    for timestamp, rows in grouped.items():
        if len(rows) > 1:
            first = {
                key: value for key, value in rows[0].items()
                if key != "timestamp_utc"
            }

            if all(
                {
                    key: value for key, value in row.items()
                    if key != "timestamp_utc"
                } == first
                for row in rows[1:]
            ):
                identical.append(timestamp)
            else:
                conflicting.append(timestamp)

    flags = []

    if identical:
        flags.append({
            "station_id": station_id,
            "channel": "all",
            "start_utc": min(identical),
            "end_utc": max(identical),
            "issue": "Identical duplicate records",
            "action": "correct",
            "note": f"{len(identical)} timestamps have identical records. Retain one copy."
        })

    if conflicting:
        flags.append({
            "station_id": station_id,
            "channel": "all",
            "start_utc": min(conflicting),
            "end_utc": max(conflicting),
            "issue": "Conflicting duplicate records",
            "action": "exclude",
            "note": f"{len(conflicting)} timestamps have different measurements. Manual verification required."
        })

    return flags


def check_missing_timestamps(records, station_id):
    flags = []

    if not records:
        return flags

    timestamps = sorted(
        datetime.strptime(row["timestamp_utc"], "%Y-%m-%d %H:%M")
        for row in records
    )

    missing = []

    for previous, current in zip(timestamps, timestamps[1:]):
        expected = previous + timedelta(minutes=10)

        while expected < current:
            missing.append(expected.strftime("%Y-%m-%d %H:%M"))
            expected += timedelta(minutes=10)

    if missing:
        flags.append({
            "station_id": station_id,
            "channel": "all",
            "start_utc": min(missing),
            "end_utc": max(missing),
            "issue": "Missing timestamps",
            "action": "exclude",
            "note": f"{len(missing)} expected timestamps are missing."
        })

    return flags


def analyze_station(file_path, station_id):
    records = read_station_data(file_path)

    flags = []
    flags.extend(check_humidity(records, station_id))
    flags.extend(check_duplicates(records, station_id))
    flags.extend(check_missing_timestamps(records, station_id))

    return flags


def write_flags(flags, output_file="flags.csv"):
    columns = [
        "station_id",
        "channel",
        "start_utc",
        "end_utc",
        "issue",
        "action",
        "note"
    ]

    with open(output_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=columns)
        writer.writeheader()
        writer.writerows(flags)

    print(f"Flags saved successfully to {output_file}")
    print(f"Total issues detected: {len(flags)}")


def main():
    if len(sys.argv) < 2:
        print("Usage: python checker.py <dataset_folder>")
        return

    dataset_folder = sys.argv[1]
    data_folder = os.path.join(dataset_folder, "data")

    if not os.path.isdir(data_folder):
        print("Error: Data folder not found.")
        return

    all_flags = []

    for filename in sorted(os.listdir(data_folder)):
        if filename.startswith("S") and filename.endswith(".csv"):
            station_id = filename[:-4]
            file_path = os.path.join(data_folder, filename)

            print(f"Checking station: {station_id}")

            try:
                flags = analyze_station(file_path, station_id)
                all_flags.extend(flags)

            except Exception as error:
                print(f"Error checking {station_id}: {error}")

    write_flags(all_flags)


if __name__ == "__main__":
    main()