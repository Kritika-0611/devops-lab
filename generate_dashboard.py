import csv
from pathlib import Path

REPORT_DIR = Path(__file__).resolve().parent / "reports"


def read_csv(filename):

    with open(REPORT_DIR / filename, "r", encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


mfa_gaps = read_csv("mfa-gaps.csv")
stale_guests = read_csv("stale-guests.csv")
noncompliant = read_csv("noncompliant-devices.csv")

print("Users without MFA registration:", len(mfa_gaps))
print("Guests requiring review:", len(stale_guests))
print("Noncompliant devices:", len(noncompliant))

from html import escape


def create_table(records):

    if not records:
        return "<p>No records found.</p>"

    columns = list(records[0].keys())

    table = "<table border='1' cellpadding='10'>"

    table += "<tr>"

    for column in columns:
        table += f"<th>{escape(column)}</th>"

    table += "</tr>"

    for record in records:

        table += "<tr>"

        for column in columns:
            value = escape(str(record.get(column) or ""))
            table += f"<td>{value}</td>"

        table += "</tr>"

    table += "</table>"

    return table

html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Tenant Health Dashboard</title>

    <style>
        body {{
            font-family: Arial, sans-serif;
            background-color: #f1f5f9;
            padding: 30px;
        }}

        h1 {{
            color: #1e3a8a;
        }}

        .card {{
            background-color: white;
            padding: 25px;
            border-radius: 10px;
            margin-bottom: 15px;
        }}

        .number {{
            font-size: 32px;
            font-weight: bold;
            color: #dc2626;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            background-color: white;
            margin-bottom: 25px;
        }}

        th {{
            background-color: #1e3a8a;
            color: white;
            text-align: left;
            padding: 12px;
        }}

        td {{
            padding: 12px;
            border-bottom: 1px solid #e2e8f0;
            overflow-wrap: anywhere;
        }}

        tr:nth-child(even) {{
            background-color: #f8fafc;
        }}

        tr:hover {{
            background-color: #dbeafe;
        }}
    </style>
</head>

<body>

    <h1>Tenant Health Dashboard</h1>
    <p>Microsoft Entra ID and Intune Security Report</p>

    <div class="card">
        <h2>Users without MFA registration</h2>
        <div class="number">{len(mfa_gaps)}</div>
    </div>

    <div class="card">
        <h2>Guests requiring review</h2>
        <div class="number">{len(stale_guests)}</div>
    </div>

    <div class="card">
        <h2>Noncompliant devices</h2>
        <div class="number">{len(noncompliant)}</div>
    </div>

    <p>Based on locally saved report data.</p>

    <h2>MFA Registration Gaps</h2>
    {create_table(mfa_gaps)}

    <h2>Guests Requiring Review</h2>
    {create_table(stale_guests)}

    <h2>Noncompliant Device Details</h2>
    {create_table(noncompliant)}

</body>
</html>
"""

output = REPORT_DIR / "tenant-health.html"

output.write_text(html, encoding="utf-8")

print("Dashboard generated:", output)