# Downloads the FastText language-identification model (lid.176.bin, ~131 MB)
# into ./api/ so the API can use it for high-accuracy language detection.
#
# Usage:  .\scripts\download_models.ps1

$ErrorActionPreference = "Stop"

$ScriptDir   = Split-Path -Parent $MyInvocation.MyCommand.Path
$ProjectRoot = Split-Path -Parent $ScriptDir
$Target      = Join-Path $ProjectRoot "api\lid.176.bin"
$Url         = "https://dl.fbaipublicfiles.com/fasttext/supervised-models/lid.176.bin"

if (Test-Path $Target) {
    Write-Host "[ok] FastText model already present at $Target"
    exit 0
}

Write-Host "[..] Downloading FastText language-id model (~131 MB)"
Write-Host "     from $Url"
Write-Host "     to   $Target"

Invoke-WebRequest -Uri $Url -OutFile $Target

Write-Host "[ok] Saved to $Target"
