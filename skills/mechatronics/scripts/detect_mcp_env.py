#!/usr/bin/env python3
"""Read-only environment & engineering toolchain detector for MECHATRONICS-METHOD."""
from __future__ import annotations
import argparse
import json
import shutil
from pathlib import Path

TOOLS = [
    "python", "uv", "uvx", "git", "node", "npm", "npx", "pnpm", "ffmpeg",
    "kicad-cli", "freecadcmd", "matlab", "platformio", "pio", "stm32cubeide", "ccx", "gmsh"
]

def scan() -> dict:
    detected = {t: shutil.which(t) for t in TOOLS}
    return {
        "available_clis": {k: v for k, v in detected.items() if v},
        "missing_clis": [k for k, v in detected.items() if not v],
    }

def main() -> None:
    p = argparse.ArgumentParser(description="Detect local engineering CLIs & runtimes")
    p.add_argument("action", choices=["scan"], default="scan", nargs="?")
    p.add_argument("--project-root", type=str, default="")
    p.parse_args()
    print(json.dumps(scan(), indent=2))

if __name__ == "__main__":
    main()
