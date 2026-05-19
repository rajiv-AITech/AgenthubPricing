# ─────────────────────────────────────────────────────────────────────────────
# AgentHub Pricing — Windows build script (run in PowerShell)
# Produces: dist-electron\AgentHub Pricing Setup <version>.exe
# ─────────────────────────────────────────────────────────────────────────────
$ErrorActionPreference = "Stop"
$ProjectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $ProjectRoot

Write-Host "==> [1/4] Installing Python dependencies..."
pip install pyinstaller -r requirements.txt -q

Write-Host "==> [2/4] Bundling Python server with PyInstaller..."
pyinstaller agenthub.spec --distpath dist-server --workpath build-pyinstaller --noconfirm

Write-Host "==> [3/4] Installing Electron dependencies..."
Set-Location electron
npm install --silent
Set-Location ..

Write-Host "==> [4/4] Building Windows NSIS installer..."
Set-Location electron
npm run build:win
Set-Location ..

Write-Host ""
Write-Host "Build complete!"
Write-Host "Installer: dist-electron\AgentHub Pricing Setup *.exe"
