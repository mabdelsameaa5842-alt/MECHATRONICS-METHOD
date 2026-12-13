#!/usr/bin/env python3
"""Permanent Disk-Space Hygiene Guard for MECHATRONICS-METHOD v2.0.0."""
from __future__ import annotations
import argparse
import json
import os
import shutil
from pathlib import Path

def disk_stats(path: str) -> dict | None:
    if not Path(path).exists():
        return None
    total, used, free = shutil.disk_usage(path)
    return {
        "mount": path,
        "total_gb": round(total / (1024**3), 2),
        "used_gb": round(used / (1024**3), 2),
        "free_gb": round(free / (1024**3), 2),
    }

def main() -> None:
    p = argparse.ArgumentParser(description="MECHATRONICS Storage Guard")
    p.add_argument("--project-root", default="")
    p.add_argument("--min-free-gb", type=float, default=20.0)
    args = p.parse_args()

    drives = []
    for m in ("C:\\", "D:\\", "/"):
        if os.name == "nt" and m == "/":
            continue
        if os.name != "nt" and m != "/":
            continue
        st = disk_stats(m)
        if st:
            st["health"] = "OK" if st["free_gb"] >= args.min_free_gb else "LOW_SPACE_WARNING"
            drives.append(st)

    warnings = []
    if args.project_root:
        pr = Path(args.project_root)
        if pr.exists():
            for f in pr.rglob("*"):
                if f.is_file() and f.suffix.lower() in {".exe", ".msi", ".iso"} and f.stat().st_size > 100 * 1024 * 1024:
                    warnings.append(f"Large installer inside project: {f} ({round(f.stat().st_size/(1024**2),1)} MB)")

    print(json.dumps({"drives": drives, "warnings": warnings, "system_cleanup_policy": "cleanmgr.exe ONLY on Windows"}, indent=2))

if __name__ == "__main__":
    main()
