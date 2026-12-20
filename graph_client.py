import requests
import logging
import time
import msal
from getpass import getpass
from functools import lru_cache


@lru_cache(maxsize=1)
def get_app():
    tenant_id = input("Tenant ID: ")
    client_id = input("Client ID: ")
    client_secret = getpass("Client Secret: ")

    return msal.ConfidentialClientApplication(
        client_id,
        authority=f"https://login.microsoftonline.com/{tenant_id}",
        client_credential=client_secret
    )


def get_access_token():
    app = get_app()

    result = app.acquire_token_for_client(
        scopes=["https://graph.microsoft.com/.default"]
    )

    if "access_token" not in result:
        raise RuntimeError(
            result.get("error_description", "Authentication failed")
        )

    return result["access_token"]


def get_all_pages(url, params=None):

    token = get_access_token()

    headers = {
        "Authorization": f"Bearer {token}"
    }

    all_records = []
    page = 1
    retry_count = 0
    max_retries = 5

    while url:

        response = requests.get(
            url,
            headers=headers,
            params=params,
            timeout=30
        )

        if response.status_code == 429:

            if retry_count >= max_retries:
                raise RuntimeError("Maximum retries exceeded")

            wait_time = int(
                response.headers.get(
                    "Retry-After", 2 ** retry_count
                )
            )

            logging.warning(
                "Throttled. Retrying in %s seconds",
                wait_time
            )

            time.sleep(wait_time)
            retry_count += 1
            continue

        response.raise_for_status()
        retry_count = 0

        data = response.json()
        records = data["value"]

        all_records.extend(records)

        logging.info(
            "Page %s: %s records retrieved",
            page,
            len(records)
        )

        url = data.get("@odata.nextLink")
        params = None
        page += 1

    return all_records