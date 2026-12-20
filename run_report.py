import csv
from pathlib import Path
from datetime import datetime, timedelta, timezone
import logging
from graph_client import get_all_pages
from tenant_health import get_mfa_gaps, get_admin_gaps

logging.basicConfig(level=logging.INFO)

url = (
    "https://graph.microsoft.com/v1.0/"
    "reports/authenticationMethods/userRegistrationDetails"
)

records = get_all_pages(url)

users = []

for record in records:
    users.append({
        "name": record["userDisplayName"],
        "mfa": record["isMfaRegistered"],
        "is_admin": record["isAdmin"]
    })

mfa_gaps = get_mfa_gaps(users)
admin_gaps = get_admin_gaps(users)

print("\n=== Tenant Health Report ===")
print("Users in registration report:", len(users))
print("Users without MFA registration:", len(mfa_gaps))
print("Admins without MFA registration:", len(admin_gaps))

for user in mfa_gaps:
    print(user["name"])
output_folder = Path("reports")
output_folder.mkdir(exist_ok=True)


def export_csv(filename, records, fields):
    with open(
        output_folder / filename,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(records)


export_csv(
    "mfa-gaps.csv",
    mfa_gaps,
    ["name", "mfa", "is_admin"]
)

guest_url = "https://graph.microsoft.com/v1.0/users"

params = {
    "$filter": "userType eq 'Guest'",
    "$select": "displayName,userPrincipalName,signInActivity"
}

guests = get_all_pages(guest_url, params)

cutoff = datetime.now(timezone.utc) - timedelta(days=90)

stale_guests = []

for guest in guests:

    activity = guest.get("signInActivity") or {}
    last_sign_in = activity.get("lastSuccessfulSignInDateTime")

    if not last_sign_in:
        reason = "No successful sign-in recorded"

    elif datetime.fromisoformat(
        last_sign_in.replace("Z", "+00:00")
    ) < cutoff:
        reason = "Inactive for more than 90 days"

    else:
        continue

    stale_guests.append({
        "name": guest["displayName"],
        "upn": guest["userPrincipalName"],
        "last_sign_in": last_sign_in,
        "reason": reason
    })

export_csv(
    "stale-guests.csv",
    stale_guests,
    ["name", "upn", "last_sign_in", "reason"]
)

print("Total guests:", len(guests))
print("Guests requiring review:", len(stale_guests))
print("CSV reports saved successfully")