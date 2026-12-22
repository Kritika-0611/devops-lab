import csv
from pathlib import Path


def export_noncompliant(devices, filename):

    path = Path(filename)
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=["deviceName", "complianceState"],
            extrasaction="ignore"
        )

        writer.writeheader()
        writer.writerows(devices)

    print("CSV report saved:", path)