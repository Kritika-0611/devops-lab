<#
.SYNOPSIS
Reports users without registered MFA and stale guest accounts.

.EXAMPLE
./TenantHealth.ps1

.EXAMPLE
./TenantHealth.ps1 -StaleDays 30 -Verbose
#>

[CmdletBinding()]
param(
    [int]$StaleDays = 90,
    [string]$OutputFolder = "."
)

# Check Graph connection
if (-not (Get-MgContext)) {
    throw "Not connected to Microsoft Graph."
}

# Report 1: MFA gaps
Write-Verbose "Getting MFA registration details..."

try {
    $mfa = Get-MgReportAuthenticationMethodUserRegistrationDetail -All -ErrorAction Stop
} catch {
    throw "Could not get MFA details: $($_.Exception.Message)"
}

$mfaGaps = $mfa |
    Where-Object { -not $_.IsMfaRegistered } |
    Select-Object UserDisplayName, UserPrincipalName, IsAdmin,
        @{Name='Methods'; Expression={ $_.MethodsRegistered -join ', ' }} |
    Sort-Object IsAdmin -Descending

$mfaPath = Join-Path $OutputFolder 'mfa-gaps.csv'
$mfaGaps | Export-Csv $mfaPath 

# Report 2: Stale guests
Write-Verbose "Getting guest accounts..."

try {
    $guests = Get-MgUser -All -Filter "userType eq 'Guest'" `
        -Property DisplayName,UserPrincipalName,CreatedDateTime,ExternalUserState,SignInActivity `
        -ErrorAction Stop
} catch {
    throw "Could not get guests: $($_.Exception.Message)"
}

$cutoff = (Get-Date).AddDays(-$StaleDays)

$staleGuests = $guests |
    Where-Object {
        -not $_.SignInActivity.LastSignInDateTime -or
        $_.SignInActivity.LastSignInDateTime -lt $cutoff
    } |
    Select-Object DisplayName, UserPrincipalName,
        ExternalUserState, CreatedDateTime,
        @{Name='LastSignIn'; Expression={ $_.SignInActivity.LastSignInDateTime }}

$guestPath = Join-Path $OutputFolder 'stale-guests.csv'
$staleGuests | Export-Csv $guestPath 

# Summary
$adminGaps = @($mfaGaps | Where-Object IsAdmin).Count

Write-Host ""
Write-Host "=== Tenant health summary ==="
Write-Host "Users without MFA: $(@($mfaGaps).Count)"
Write-Host "Admins without MFA: $adminGaps"
Write-Host "Stale guests: $(@($staleGuests).Count)"
Write-Host "Saved: $mfaPath and $guestPath"