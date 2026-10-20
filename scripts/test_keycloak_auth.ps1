$previousErrorActionPreference = $ErrorActionPreference
$ErrorActionPreference = "Stop"

$securePassword = $null
$bstr = [IntPtr]::Zero

try {
    $keycloakBaseUrl = if ($env:KEYCLOAK_BASE_URL) {
        $env:KEYCLOAK_BASE_URL.TrimEnd("/")
    }
    else {
        "http://localhost:8180"
    }
    $gatewayBaseUrl = if ($env:GATEWAY_BASE_URL) {
        $env:GATEWAY_BASE_URL.TrimEnd("/")
    }
    else {
        "http://localhost:8080"
    }

    $username = Read-Host "Local analyst username"
    $securePassword = Read-Host "Local analyst password" -AsSecureString
    $bstr = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($securePassword)
    $password = [Runtime.InteropServices.Marshal]::PtrToStringBSTR($bstr)
    [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($bstr)
    $bstr = [IntPtr]::Zero

    $formBody = "grant_type=password&client_id=retedai-web&username=$([uri]::EscapeDataString($username))&password=$([uri]::EscapeDataString($password))"
    try {
        $tokenResponse = Invoke-RestMethod `
            -Method Post `
            -Uri "$keycloakBaseUrl/realms/retedai/protocol/openid-connect/token" `
            -ContentType "application/x-www-form-urlencoded" `
            -Body $formBody `
            -ErrorAction Stop
    }
    catch {
        throw "Keycloak token request failed; response details suppressed."
    }

    $accessToken = [string]$tokenResponse.access_token
    if ([string]::IsNullOrWhiteSpace($accessToken)) {
        throw "Keycloak returned no access token."
    }

    try {
        $me = Invoke-RestMethod `
            -Method Get `
            -Uri "$gatewayBaseUrl/api/auth/me" `
            -Headers @{ Authorization = "Bearer $accessToken" } `
            -ErrorAction Stop
    }
    catch {
        throw "Authenticated /auth/me request failed; response details suppressed."
    }

    if ($me.email -cne "analyst@retedai.local" -or
        $me.name -cne "Test Analyst" -or
        @($me.roles) -notcontains "analyst") {
        throw "Authenticated identity did not match the expected analyst account and role."
    }

    Write-Output "PASS: Keycloak analyst token authenticated through Kong."

    $anonymousSucceeded = $false
    $anonymousStatus = $null
    try {
        $null = Invoke-RestMethod `
            -Method Get `
            -Uri "$gatewayBaseUrl/api/auth/me" `
            -ErrorAction Stop
        $anonymousSucceeded = $true
    }
    catch {
        $response = $_.Exception.Response
        if ($null -eq $response) {
            throw "Unauthenticated request failed without an HTTP response; details suppressed."
        }

        try {
            $anonymousStatus = [int]$response.StatusCode
        }
        catch {
            throw "Could not determine the unauthenticated request status; details suppressed."
        }
    }

    if ($anonymousSucceeded) {
        throw "Unauthenticated /auth/me request unexpectedly succeeded."
    }
    if ($anonymousStatus -ne 401) {
        throw "Unauthenticated /auth/me request returned HTTP $anonymousStatus; expected 401."
    }

    Write-Output "PASS: Missing bearer token returned HTTP 401."
}
finally {
    if ($bstr -ne [IntPtr]::Zero) {
        [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($bstr)
    }
    if ($null -ne $securePassword) {
        $securePassword.Dispose()
    }

    Remove-Variable username, password, formBody, tokenResponse, accessToken, me,
        anonymousSucceeded, anonymousStatus, response -ErrorAction SilentlyContinue
    $ErrorActionPreference = $previousErrorActionPreference
    Remove-Variable previousErrorActionPreference -ErrorAction SilentlyContinue
}
