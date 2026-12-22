import requests
import logging
from graph_client import get_all_pages

logging.basicConfig(level=logging.INFO)

url = "https://graph.microsoft.com/v1.0/deviceManagement/managedDevices"

try:
    devices = get_all_pages(url)

except requests.exceptions.HTTPError as error:
    print("HTTP Status:", error.response.status_code)
    print("API Error:", error.response.text)
    raise SystemExit(1)

compliant = []
noncompliant = []
other = []

for device in devices:

    status = device.get("complianceState")

    if status == "compliant":
        compliant.append(device)

    elif status == "noncompliant":
        noncompliant.append(device)

    else:
        other.append(device)

print("\n=== Intune Device Compliance Report ===")
print("Total devices:", len(devices))
print("Compliant devices:", len(compliant))
print("Noncompliant devices:", len(noncompliant))
print("Other compliance states:", len(other))

from intune_report import export_noncompliant

export_noncompliant(
    noncompliant,
    "reports/noncompliant-devices.csv"
)