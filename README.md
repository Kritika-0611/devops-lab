## Python Tenant Health Reporter

An automated Microsoft Entra ID health reporting tool
built using Python, MSAL and Microsoft Graph API.

### Features

- App-only authentication using MSAL
- Automatic API pagination
- HTTP 429 throttling handling
- Retry-After and exponential backoff
- Maximum retry limits
- MFA registration gap detection
- Admin MFA registration gap detection
- Guest inactivity reporting
- CSV report generation
- Mock-based API testing

### Setup

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

Configure an Entra application with admin-consented
User.Read.All and AuditLog.Read.All application
permissions and appropriate tenant licensing.

### Run

python run_report.py

### Test

python test_graph_client.py

Generated reports are stored locally in reports/.
Credentials and tenant reports must not be committed.