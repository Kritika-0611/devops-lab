function Get-MfaGaps {
    <#
    .SYNOPSIS
    Returns users without registered MFA.

    .EXAMPLE
    Get-MfaGaps

    .EXAMPLE
    Get-MfaGaps -Verbose
    #>

    [CmdletBinding()]
    param()

    if (-not (Get-MgContext)) {
        throw "Not connected to Microsoft Graph."
    }

    Write-Verbose "Getting MFA registration details..."

    try {
        $mfa = Get-MgReportAuthenticationMethodUserRegistrationDetail -All -ErrorAction Stop
    } catch {
        throw "Could not get MFA details: $($_.Exception.Message)"
    }

    $mfa |
        Where-Object { -not $_.IsMfaRegistered } |
        Select-Object UserDisplayName, UserPrincipalName, IsAdmin,
            @{Name='Methods'; Expression={ $_.MethodsRegistered -join ', ' }} |
        Sort-Object IsAdmin -Descending
}


function Get-StaleGuests {
    <#
    .SYNOPSIS
    Returns guest accounts flagged by the inactivity rule.

    .EXAMPLE
    Get-StaleGuests

    .EXAMPLE
    Get-StaleGuests -StaleDays 30
    #>

    [CmdletBinding()]
    param(
        [ValidateRange(1, 3650)]
        [int]$StaleDays = 90
    )

    if (-not (Get-MgContext)) {
        throw "Not connected to Microsoft Graph."
    }

    Write-Verbose "Getting guest accounts..."

    try {
        $guests = Get-MgUser -All -Filter "userType eq 'Guest'" `
            -Property DisplayName,UserPrincipalName,CreatedDateTime,ExternalUserState,SignInActivity `
            -ErrorAction Stop
    } catch {
        throw "Could not get guests: $($_.Exception.Message)"
    }

    $cutoff = (Get-Date).AddDays(-$StaleDays)

    $guests |
        Where-Object {
            -not $_.SignInActivity.LastSignInDateTime -or
            $_.SignInActivity.LastSignInDateTime -lt $cutoff
        } |
        Select-Object DisplayName, UserPrincipalName,
            ExternalUserState, CreatedDateTime,
            @{Name='LastSignIn'; Expression={ $_.SignInActivity.LastSignInDateTime }}
}

Export-ModuleMember -Function Get-MfaGaps, Get-StaleGuests