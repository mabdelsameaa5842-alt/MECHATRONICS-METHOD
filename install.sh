#!/usr/bin/env bash
set -euo pipefail
TARGET_DIR="${1:-$HOME/.gemini/config/skills}"
REPO_URL="https://github.com/mabdelsameaa5842-alt/MECHATRONICS-METHOD.git"
TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

echo "Cloning MECHATRONICS-METHOD..."
git clone --depth 1 "$REPO_URL" "$TMP_DIR"
mkdir -p "$TARGET_DIR"
cp -R "$TMP_DIR"/skills/* "$TARGET_DIR"/
echo "Installed MECHATRONICS-METHOD into $TARGET_DIR"
echo "Type /mechatronics help in your AI coding assistant to view the full map."
