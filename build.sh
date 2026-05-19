#!/usr/bin/env bash
# ─────────────────────────────────────────────────────────────────────────────
# AgentHub Pricing — Mac build script
# Produces: dist-electron/AgentHub Pricing-<version>.dmg
# ─────────────────────────────────────────────────────────────────────────────
set -e

PROJECT_ROOT="$(cd "$(dirname "$0")" && pwd)"
cd "$PROJECT_ROOT"

echo "==> [1/4] Installing Python dependencies…"
pip3 install -q pyinstaller -r requirements.txt

echo "==> [2/4] Bundling Python server with PyInstaller…"
pyinstaller agenthub.spec --distpath dist-server --workpath build-pyinstaller --noconfirm

echo "==> [3/4] Installing Electron dependencies…"
cd electron
npm install --silent
cd ..

echo "==> [4/4] Building Mac DMG with electron-builder…"
cd electron
npm run build:mac
cd ..

echo ""
echo "✅  Build complete!"
echo "    Installer: dist-electron/AgentHub Pricing-*.dmg"
