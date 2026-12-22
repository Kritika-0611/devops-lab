devices = [
    {"deviceName": "Laptop-01", "complianceState": "compliant"},
    {"deviceName": "Laptop-02", "complianceState": "noncompliant"},
    {"deviceName": "Laptop-03", "complianceState": "compliant"},
    {"deviceName": "Laptop-04", "complianceState": "unknown"},
    {"deviceName": "Laptop-05", "complianceState": "noncompliant"},
    {"deviceName": "Laptop-06", "complianceState": "inGracePeriod"}
]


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

print("Total devices:", len(devices))
print("Compliant devices:", len(compliant))
print("Noncompliant devices:", len(noncompliant))
print("Other compliance states:", len(other))

from intune_report import export_noncompliant

export_noncompliant(
    noncompliant,
    "reports/mock-noncompliant-devices.csv"
)