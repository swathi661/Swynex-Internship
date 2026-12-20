import csv
import os
from collections import defaultdict

input_file = "working/practice-data.csv"
output_file = "output/asset-register.csv"

if not os.path.exists(input_file) or os.path.getsize(input_file) == 0:
    raise ValueError("Input file is missing or empty!")

valid_assets = {"LAB-01", "LAB-02", "LAB-03"}

assets = defaultdict(lambda: {
    "event_count": 0,
    "services": set()
})

with open(input_file, "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        asset = row["asset"]

        if asset not in valid_assets:
            raise ValueError(f"Invalid asset found: {asset}")

        assets[asset]["event_count"] += 1
        assets[asset]["services"].add(row["service"])

with open(output_file, "w", newline="") as file:
    fieldnames = ["asset", "event_count", "services", "owner"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()

    for asset, details in sorted(assets.items()):
        writer.writerow({
            "asset": asset,
            "event_count": details["event_count"],
            "services": "; ".join(sorted(details["services"])),
            "owner": "Not supplied"
        })

print("Asset Register created successfully!")
print("Total unique assets:", len(assets))
