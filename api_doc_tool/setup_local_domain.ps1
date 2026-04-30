param(
    [string]$Domain = "api-sjh.local",
    [string]$Address = "127.0.0.1"
)

$hostsPath = "$env:SystemRoot\System32\drivers\etc\hosts"
$entry = "$Address`t$Domain"

if (-not (Test-Path -LiteralPath $hostsPath)) {
    throw "Hosts file not found: $hostsPath"
}

$currentContent = Get-Content -LiteralPath $hostsPath -ErrorAction Stop
$updatedContent = @()
$found = $false

foreach ($line in $currentContent) {
    if ($line -match "^\s*#") {
        $updatedContent += $line
        continue
    }

    if ($line -match "(^|\s)$([regex]::Escape($Domain))(\s|$)") {
        if (-not $found) {
            $updatedContent += $entry
            $found = $true
        }
        continue
    }

    $updatedContent += $line
}

if (-not $found) {
    if ($updatedContent.Count -gt 0 -and $updatedContent[-1] -ne "") {
        $updatedContent += ""
    }
    $updatedContent += $entry
}

Set-Content -LiteralPath $hostsPath -Value $updatedContent -Encoding ASCII -ErrorAction Stop
Write-Output "Hosts updated: $entry"
