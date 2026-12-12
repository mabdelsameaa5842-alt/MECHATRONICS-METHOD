# One-command Windows installer for MECHATRONICS-METHOD skills
param(
    [string]$TargetDir = "$env:USERPROFILE\.gemini\config\skills"
)
$ErrorActionPreference = "Stop"
$RepoUrl = "https://github.com/mabdelsameaa5842-alt/MECHATRONICS-METHOD.git"
$TempDir = Join-Path $env:TEMP "MECHATRONICS-METHOD-install"

if (Test-Path $TempDir) { Remove-Item -Recurse -Force $TempDir }
Write-Host "Cloning MECHATRONICS-METHOD..." -ForegroundColor Cyan
git clone --depth 1 $RepoUrl $TempDir

New-Item -ItemType Directory -Force -Path $TargetDir | Out-Null
Get-ChildItem -Path (Join-Path $TempDir "skills") -Directory | ForEach-Object {
    $dest = Join-Path $TargetDir $_.Name
    if (Test-Path $dest) { Remove-Item -Recurse -Force $dest }
    Copy-Item -Recurse -Force $_.FullName $dest
}
Remove-Item -Recurse -Force $TempDir
Write-Host "Installed MECHATRONICS-METHOD (Master Router + 24 Agents + 14 Workflows) into: $TargetDir" -ForegroundColor Green
Write-Host "Type /mechatronics help in your AI coding assistant to view the full map." -ForegroundColor Yellow
