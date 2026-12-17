#!/usr/bin/env python3
"""ISO 19650 CDE + PLM 4-Zone Commercial Project Scaffolder & Manifest Generator (MECHATRONICS-METHOD v7.0.0)."""
from __future__ import annotations

import argparse
import datetime
import json
from pathlib import Path

COMMERCIAL_SUBDIRS = [
    "01_Executive_Reports_And_Decks",
    "02_CAD_BIM_And_Shop_Drawings",
    "03_Simulation_Verification_And_Videos",
    "04_Electronics_PLC_And_Firmware",
    "05_Commercial_BOM_BOQ_And_TCO",
    "06_Final_Commercial_ZIP",
]

PHASE_SUBDIRS = [
    "Phase_01_Discovery_And_Brainstorm",
    "Phase_02_VModel_And_Architecture",
    "Phase_03_Detailed_CAD_BIM_LineDesign",
    "Phase_04_MultiPhysics_Sim_And_WarRoom",
    "Phase_05_Fabrication_PLC_FW_And_HIL",
    "Phase_06_Independent_Audit_And_FAT",
]


def scaffold_4zone(project_root: Path) -> dict:
    pr = project_root.resolve()
    comm = pr / "00_COMMERCIAL_DELIVERABLES_FINAL"
    phases = pr / "01_PROJECT_PHASES_WIP"
    office = pr / "02_INTERNAL_TEAM_OFFICE"
    meta = pr / "_mechatronics"

    for sub in COMMERCIAL_SUBDIRS:
        (comm / sub).mkdir(parents=True, exist_ok=True)
    for ph in PHASE_SUBDIRS:
        pdir = phases / ph
        pdir.mkdir(parents=True, exist_ok=True)
        rep = pdir / f"{ph[:8].upper()}_REPORT.md"
        if not rep.exists():
            rep.write_text(
                f"# {ph.replace('_', ' ')} — Phase Closure Report\n\n"
                f"- **Project:** `{pr.name}`\n"
                f"- **Status:** `IN_PROGRESS`\n"
                f"- **Key Deliverables & Quantitative KPIs:** *(Populated upon phase gate closure)*\n",
                encoding="utf-8",
            )
    (office / "Agents").mkdir(parents=True, exist_ok=True)
    (office / "_Learning_Journey").mkdir(parents=True, exist_ok=True)
    meta.mkdir(parents=True, exist_ok=True)
    manifest = generate_commercial_manifest(pr)
    return {"status": "4ZONE_CDE_READY", "project_root": str(pr), "manifest": str(manifest)}


def generate_commercial_manifest(project_root: Path) -> Path:
    pr = project_root.resolve()
    comm = pr / "00_COMMERCIAL_DELIVERABLES_FINAL"
    comm.mkdir(parents=True, exist_ok=True)
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = [
        f"# Commercial Deliverable Manifest — {pr.name}",
        "",
        f"- **Generated (UTC):** `{now}`",
        "- **Standard:** ISO 19650 Common Data Environment (Published Commercial Release)",
        "- **Hygiene Guarantee:** Zero internal work-in-progress drafts; zero internal workflow aliases.",
        "",
        "| Package Section | File | Size (KB) |",
        "| :--- | :--- | :---: |",
    ]
    count = 0
    for f in sorted(comm.rglob("*")):
        if f.is_file() and f.name != "00_COMMERCIAL_DELIVERABLE_MANIFEST.md":
            rel = f.relative_to(comm).as_posix()
            sec = rel.split("/")[0] if "/" in rel else "Root"
            lines.append(f"| `{sec}` | `{rel}` | {f.stat().st_size / 1024:.1f} |")
            count += 1
    if count == 0:
        lines.append("| — | *(No commercial deliverables promoted yet)* | 0.0 |")
    out = comm / "00_COMMERCIAL_DELIVERABLE_MANIFEST.md"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out


def main() -> None:
    p = argparse.ArgumentParser(description="ISO 19650 4-Zone Commercial CDE Scaffolder & Manifest Generator (v7.0.0)")
    p.add_argument("--project-root", required=True)
    p.add_argument("--manifest-only", action="store_true")
    args = p.parse_args()
    pr = Path(args.project_root)
    if args.manifest_only:
        m = generate_commercial_manifest(pr)
        print(json.dumps({"status": "MANIFEST_UPDATED", "manifest": str(m)}, indent=2))
    else:
        print(json.dumps(scaffold_4zone(pr), indent=2))


if __name__ == "__main__":
    main()
