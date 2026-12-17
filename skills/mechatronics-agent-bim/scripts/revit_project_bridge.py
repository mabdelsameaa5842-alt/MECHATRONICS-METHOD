#!/usr/bin/env python3
"""Official Revit 2025 Template & Snowdon Towers Learning Bridge (MECHATRONICS-METHOD v7.1.0)."""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
from pathlib import Path

DEFAULT_RTE = Path(r"D:\Templates\Default_M_ENU.rte")
SAMPLES_DIR = Path(r"D:\Revit 2025\Samples")


def setup_learning_templates(project_root: Path, project_code: str = "PROJECT") -> dict:
    pr = project_root.resolve()
    learn_dir = pr / "02_INTERNAL_TEAM_OFFICE" / "_Learning_Journey" / "Revit_BIM_Templates"
    learn_dir.mkdir(parents=True, exist_ok=True)

    copied_rte = None
    if DEFAULT_RTE.exists():
        dst = learn_dir / f"{project_code}_Start_From_Default_M_ENU.rte"
        if not dst.exists():
            shutil.copy2(DEFAULT_RTE, dst)
        copied_rte = str(dst)

    snowdon_files = []
    if SAMPLES_DIR.exists():
        for f in sorted(SAMPLES_DIR.glob("Snowdon Towers Sample *.rvt")):
            snowdon_files.append(str(f))
            lnk = learn_dir / f"{f.stem}.lnk"
            if not lnk.exists():
                ps = f"$w=New-Object -ComObject WScript.Shell;$s=$w.CreateShortcut('{str(lnk)}');$s.TargetPath='{str(f)}';$s.Save()"
                subprocess.run(["powershell", "-NoProfile", "-Command", ps], check=False, stdout=subprocess.DEVNULL)

    guide = learn_dir / "HOW_TO_OPEN_IN_REVIT_2025.md"
    guide.write_text(
        f"# Open Official Revit 2025 BIM Templates & Snowdon Towers Benchmark\n\n"
        f"1. **Start Clean Architectural/BIM Model from Default Metric Template:** Open `{copied_rte}` directly in Revit 2025 (`File -> New -> Project -> Browse -> Default_M_ENU.rte`).\n"
        f"2. **Study Official Multi-Discipline Separation (`Snowdon Towers` — 7 `.rvt` files):** Double-click any `.lnk` shortcut in this folder to inspect how Autodesk separates Architectural, Structural, Facades, Electrical, HVAC, Plumbing, and Site.\n"
        f"3. **Link Verified IFC:** Inside Revit 2025, use `Insert -> Link IFC` on the validated `LIL-EOA-T01-ZZ-M3-A-0001.ifc` (and copy/monitor Levels & Grids).\n",
        encoding="utf-8",
    )
    return {
        "status": "REVIT_BRIDGE_READY",
        "template_copied": copied_rte,
        "snowdon_shortcuts_created": len(snowdon_files),
        "learning_dir": str(learn_dir),
    }


def main() -> None:
    p = argparse.ArgumentParser(description="Revit 2025 Default Metric Template & Snowdon Benchmark Bridge")
    p.add_argument("--project-root", required=True)
    p.add_argument("--project-code", default="PROJECT")
    args = p.parse_args()
    print(json.dumps(setup_learning_templates(Path(args.project_root), args.project_code), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
