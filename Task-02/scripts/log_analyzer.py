import csv
import sys
from collections import defaultdict, Counter

input_file = sys.argv[1] if len(sys.argv) > 1 else "input/practice-data.csv"

output_file = "output/log-analysis.csv"
report_file = "output/inconsistency-report.csv"

valid_assets = {"LAB-01", "LAB-02", "LAB-03"}
assets = defaultdict(list)

# Read and validate input
with open(input_file, "r", newline="") as file:
    reader = csv.DictReader(file)

    if not reader.fieldnames:
        raise ValueError("Input file is missing or empty!")

    for row in reader:
        if not row.get("asset"):
            raise ValueError("Missing asset!")

        if row["asset"] not in valid_assets:
            raise ValueError(f'Invalid asset found: {row["asset"]}')

        assets[row["asset"]].append(row)

if not assets:
    raise ValueError("Input file is missing or empty!")

# Asset-wise analysis
with open(output_file, "w", newline="") as file:
    fields = [
        "asset", "total_events",
        "high_severity", "medium_severity",
        "low_severity", "review_events",
        "allowed_events", "denied_events"
    ]

    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()

    for asset, events in sorted(assets.items()):
        severity = Counter(e["severity"] for e in events)
        decisions = Counter(e["decision"] for e in events)

        writer.writerow({
            "asset": asset,
            "total_events": len(events),
            "high_severity": severity["high"],
            "medium_severity": severity["medium"],
            "low_severity": severity["low"],
            "review_events": decisions["review"],
            "allowed_events": decisions["allow"],
            "denied_events": decisions["deny"]
        })

# Inconsistency report
with open(report_file, "w", newline="") as file:
    fields = [
        "event_id", "asset",
        "event_type", "decision", "analysis"
    ]

    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()

    for asset, events in sorted(assets.items()):
        for event in events:
            if (
                event["event_type"] == "access_denied"
                and event["decision"] == "allow"
            ):
                writer.writerow({
                    "event_id": event["event_id"],
                    "asset": asset,
                    "event_type": event["event_type"],
                    "decision": event["decision"],
                    "analysis": "Needs investigation"
                })

print("Log analysis completed successfully!")
print(f"Total assets analyzed: {len(assets)}")
print(f"Total events analyzed: {sum(map(len, assets.values()))}")
print("Inconsistency report created successfully!")
