# devops-lab

# DevOps Lab

A hands-on learning repository for Azure, Microsoft 365,
PowerShell, Python and DevOps automation.

## Tenant Health Reporter

A PowerShell-based reporting tool using Microsoft Graph
to identify:

- Users without registered MFA
- Administrators without registered MFA
- Guest accounts flagged by the inactivity rule

## PowerShell Module

TenantHealth.psm1 provides two reusable functions:

- Get-MfaGaps
- Get-StaleGuests

## Technologies

- PowerShell 7
- Microsoft Graph API
- Microsoft Entra ID
- Git and GitHub

## Security

Credentials, certificates and generated tenant reports
must not be committed to this repository.

All exercises use a dedicated test tenant.

## Project Status

Currently under active development.