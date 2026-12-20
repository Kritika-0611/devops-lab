import argparse
import logging
from graph_client import get_all_pages

parser = argparse.ArgumentParser(
    description="Microsoft Graph User Reporter"
)

parser.add_argument(
    "--top",
    type=int,
    default=5,
    help="Requested page size"
)

parser.add_argument(
    "--verbose",
    action="store_true",
    help="Enable detailed logging"
)

args = parser.parse_args()

if not 1 <= args.top <= 999:
    parser.error("--top must be between 1 and 999")

logging.basicConfig(
    level=logging.DEBUG if args.verbose else logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.getLogger("msal").setLevel(logging.WARNING)
logging.getLogger("urllib3").setLevel(logging.WARNING)

logging.info("Starting Graph User Reporter")

url = "https://graph.microsoft.com/v1.0/users"

params = {
    "$top": args.top,
    "$select": "displayName,accountEnabled"
}

users = get_all_pages(url, params)

logging.info("Total users retrieved: %s", len(users))

enabled_users = 0
disabled_users = 0

for user in users:
    if user["accountEnabled"]:
        enabled_users += 1
    else:
        disabled_users += 1

print("\n=== Tenant User Summary ===")
print("Total users:", len(users))
print("Enabled users:", enabled_users)
print("Disabled users:", disabled_users)

logging.info("Report completed successfully")