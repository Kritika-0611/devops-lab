
# DevOps Automation Lab

A hands-on cloud engineering and DevOps project focused on automating Microsoft 365, Microsoft Entra ID, and Microsoft Intune administration using PowerShell, Python, and Microsoft Graph API.

This repository demonstrates practical experience in identity management, endpoint management, API integration, security reporting, automation, troubleshooting, and Git-based development workflows.

## Project Objectives

- Automate repetitive cloud administration tasks.
- Identify identity and device compliance gaps.
- Build reusable and modular automation scripts.
- Handle API errors and throttling.
- Generate actionable security reports.
- Follow industry-standard Git and DevOps practices.

## Technology Stack

| Technology | Purpose |
|---|---|
| PowerShell 7 | Microsoft 365 and Entra ID automation |
| Python 3.12 | Automation and API integration |
| Microsoft Graph API | Access Microsoft cloud resources |
| Microsoft Entra ID | Identity and access management |
| Microsoft Intune | Endpoint management and compliance |
| MSAL | Application authentication |
| Requests | HTTP requests and API communication |
| Git and GitHub | Version control and collaboration |
| CSV and JSON | Data processing and reporting |
| macOS / Unix CLI | Command-line operations |

## Implemented Projects

### 1. PowerShell Tenant Health Reporter

Automates identity-related reporting using PowerShell and Microsoft Graph.

Features:

- Microsoft Graph connectivity
- MFA-related gap identification
- Administrative account reporting
- Guest account review
- CSV report generation
- Reusable PowerShell functions and modules

Main files:

- `TenantHealth.ps1`
- `TenantHealth.psm1`
- `UserReports.ps1`
- `no-department.ps1`

### 2. Python Microsoft Graph Client

A reusable API client that provides common functionality for Microsoft Graph automation.

Features:

- MSAL-based authentication
- OAuth 2.0 client credentials flow
- Secure client secret input
- Automatic API pagination
- `@odata.nextLink` handling
- HTTP 429 throttling management
- Retry-After header handling
- Exponential backoff
- Maximum retry limits
- HTTP error handling
- Logging and request timeouts

Main file:

- `graph_client.py`

### 3. Microsoft Graph User Reporter

Retrieves users from Microsoft Entra ID and generates a user account summary.

Features:

- Automatic user pagination
- Configurable requested page size
- Command-line arguments using argparse
- Enabled and disabled user classification
- Configurable logging levels

Main file:

- `graph_users.py`

### 4. Python Tenant Health Reporter

Generates identity security reports using live Microsoft Graph data.

Features:

- MFA registration gap detection
- Administrative accounts without MFA registration
- Guest accounts requiring review
- Reusable Python functions
- CSV report generation

Main files:

- `tenant_health.py`
- `run_report.py`

Generated reports:

- `reports/mfa-gaps.csv`
- `reports/stale-guests.csv`

### 5. Intune Device Compliance Reporter

Retrieves managed devices from Microsoft Intune using Microsoft Graph API.

Features:

- Application-based authentication
- Reusable Graph client integration
- Compliant device classification
- Noncompliant device classification
- Identification of other compliance states
- Noncompliant device CSV export
- Empty dataset handling
- Mock device testing

Graph API endpoint:

```text
GET https://graph.microsoft.com/v1.0/deviceManagement/managedDevices
```

Main files:

- `intune_devices.py`
- `intune_report.py`
- `test_intune_devices.py`

Generated reports:

- `reports/noncompliant-devices.csv`
- `reports/mock-noncompliant-devices.csv`

## Key Repository Structure

```text
devops-lab/
├── TenantHealth.ps1
├── TenantHealth.psm1
├── UserReports.ps1
├── no-department.ps1
├── graph_client.py
├── graph_users.py
├── tenant_health.py
├── run_report.py
├── test_graph_client.py
├── intune_devices.py
├── intune_report.py
├── test_intune_devices.py
├── requirements.txt
├── .gitignore
└── README.md
```

The `reports/` directory is generated locally when report scripts are executed.

## Architecture

```mermaid
flowchart TD
    A[Python Report Scripts] --> B[Reusable Graph Client]
    B --> C[MSAL Authentication]
    C --> D[Microsoft Entra ID]
    D --> E[Access Token]
    E --> F[Microsoft Graph API]
    F --> G[Pagination and Retry Handling]
    G --> H[Data Classification]
    H --> I[Terminal Summary]
    H --> J[CSV Reports]
```

## Installation and Setup

### Prerequisites

- Python 3.12
- PowerShell 7
- Git
- Microsoft Entra ID lab tenant
- Microsoft Entra application registration
- Appropriate Microsoft Graph API permissions
- Active Intune subscription for device reporting

### Clone the Repository

```bash
git clone https://github.com/Kritika-0611/devops-lab.git
cd devops-lab
```

### Create a Python Virtual Environment

```bash
python3 -m venv .venv
```

### Activate the Virtual Environment on macOS or Linux

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## Microsoft Graph Authentication

The Python scripts use MSAL and the OAuth 2.0 client credentials flow for application authentication.

The following credentials are requested during execution:

- Directory (Tenant) ID
- Application (Client) ID
- Client secret value

Client secrets are entered securely and are not hardcoded in the source files.

### Application Permissions Used in the Lab

| Permission | Purpose |
|---|---|
| User.Read.All | Read Entra ID user information |
| AuditLog.Read.All | Access audit and supported identity reporting data |
| Reports.Read.All | Access Microsoft Graph usage reports |
| DeviceManagementManagedDevices.Read.All | Read Intune managed device information |

Configure and grant the permissions required for each reporting operation in an authorized lab tenant, following the principle of least privilege.

## Usage

### Run the Graph User Reporter

```bash
python graph_users.py
```

### Specify a Requested Page Size

```bash
python graph_users.py --top 5
```

### Enable Verbose Logging

```bash
python graph_users.py --top 5 --verbose
```

### Run the Tenant Health Reporter

```bash
python run_report.py
```

### Run the Intune Device Compliance Reporter

```bash
python intune_devices.py
```

### View Generated Reports

```bash
ls -l reports/
```

## Testing

### API Throttling and Retry Tests

```bash
python test_graph_client.py
```

Covered scenarios:

- HTTP 429 responses
- Retry-After handling
- Exponential backoff
- Maximum retry limits

### Mock Device Compliance Test

```bash
python test_intune_devices.py
```

Expected output:

```text
Total devices: 6
Compliant devices: 2
Noncompliant devices: 2
Other compliance states: 2
```

The mock test manually verifies classification results and CSV generation without requiring enrolled Intune devices.

Live API connectivity and empty dataset handling have also been verified against an Intune lab tenant.

## Troubleshooting Experience

| Error or Issue | Resolution |
|---|---|
| Invalid client secret | Verified the client secret value |
| Invalid tenant | Verified the Directory ID |
| HTTP 403 Forbidden | Investigated application permissions and admin consent |
| Missing access token permission | Inspected token roles and requested a fresh token |
| Permission propagation delay | Retested authorization after consent became effective |
| HTTP 429 Too Many Requests | Implemented retry handling and exponential backoff |
| Empty API response | Handled zero records without treating them as an error |

## Security Practices

- No hardcoded client secrets
- Read-only application permissions where possible
- Secure credential input
- Isolation of generated reports from source code
- Separate development and main branches
- Local testing before merging changes
- Use of dedicated lab environments

Generated reports, virtual environments, and Python cache files should not be committed to GitHub.

## Development Workflow

The repository follows a feature-branch Git workflow:

1. Synchronize the main branch.
2. Create a feature branch.
3. Implement changes.
4. Test functionality locally.
5. Review staged changes.
6. Commit and push.
7. Create a pull request.
8. Review and merge into main.

## Learning Roadmap

- [x] PowerShell fundamentals
- [x] Microsoft Graph authentication
- [x] Entra ID automation
- [x] Git and GitHub fundamentals
- [x] Python fundamentals
- [x] Python modules and functions
- [x] CSV and JSON handling
- [x] Python virtual environments
- [x] REST API integration
- [x] Command-line arguments and logging
- [x] API pagination
- [x] API throttling and retry handling
- [x] Mock API testing
- [x] Unix command-line fundamentals
- [x] Microsoft Intune API integration
- [x] Device compliance reporting
- [x] HTML Tenant Health Dashboard
- [x] YAML fundamentals
- [x] GitHub Actions
- [x] Continuous Integration pipeline
- [x] Automated Testing and CI Quality Gates
- [ ] Azure infrastructure automation
- [ ] Infrastructure as Code
- [ ] Monitoring and observability
- [ ] AI-assisted cloud operations

## Future Enhancements

- Consolidated HTML security dashboard
- Automated report generation
- CI/CD pipelines using GitHub Actions
- Azure infrastructure automation
- Automated security and compliance checks
- Expanded unit test coverage


### 6. HTML Tenant Health Dashboard

A Python-generated HTML dashboard that consolidates Microsoft Entra ID and Intune security reports.

Features:

- Automated CSV data processing
- Dynamic security summary cards
- MFA registration gap reporting
- Guest account review
- Noncompliant device reporting
- Reusable HTML table generation
- HTML escaping for safe data rendering
- Empty dataset handling
- CSS-based dashboard styling

Main file:

- `generate_dashboard.py`

Run the dashboard:

```bash
python generate_dashboard.py
```

The generated dashboard is saved locally at `reports/tenant-health.html`.

Generate the source CSV reports before running the dashboard.


## Author

**Kritika Singh**

Cloud Engineering | DevOps | Microsoft Azure | Automation

GitHub: [Kritika-0611](https://github.com/Kritika-0611)

---

This repository is an ongoing hands-on learning project designed to develop practical cloud engineering, automation, security, and DevOps skills.


## Continuous Integration

This repository uses GitHub Actions to automatically validate Python scripts.

### CI Pipeline Features

- Automated workflow execution on pushes and pull requests
- Ubuntu-based GitHub-hosted runner
- Python 3.12 environment configuration
- Automatic dependency installation
- Microsoft Graph API client testing
- Intune device compliance mock testing

Workflow: `.github/workflows/python-ci.yml`

The pipeline executes mock-based tests without requiring live tenant credentials.

### Automated Testing and CI Quality Gates

- Automated Python assertions for Intune compliance counts.
- Intentional CI failure testing.
- Successful CI recovery after correcting assertions.
- Branch protection for the main branch.
- Required CI status checks before merging pull requests.

Testing command:

    python test_intune_devices.py