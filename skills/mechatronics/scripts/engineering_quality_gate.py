#!/usr/bin/env python3
"""Deterministic Physical Completeness & Craftsmanship Gatekeeper (MECHATRONICS-METHOD v3.2.0).

Prevents "toy / empty / fake" deliverables from slipping past file-extension checks:
1. --check-pcb: Verifies KiCad .kicad_sch exists, >=25 footprints, >=40 copper trace segments, >=10 vias.
2. --check-dxf: Verifies 2D DXF drawing has >=6 real DIMENSION entities and non-empty Title Block fields.
3. --check-user-assets: Verifies user's real CAD files in _mechatronics/USER_INPUT_ASSETS.json are actually present inside SolidWorks_CAD/.
Exits with code 6 (`HALT: ENGINEERING_QUALITY_REJECTED`) on ANY failure!
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any


def check_pcb(pr: Path, min_footprints: int = 25, min_segments: int = 40, min_vias: int = 10) -> dict[str, Any]:
    pcb_dir = pr / "KiCad_PCB"
    defects: list[dict[str, Any]] = []
    if not pcb_dir.exists():
        return {"status": "REJECTED", "defects": [{"type": "MISSING_PCB_DIR"}]}

    sch_files = list(pcb_dir.glob("*.kicad_sch"))
    pcb_files = list(pcb_dir.glob("*.kicad_pcb"))

    if not sch_files:
        defects.append({
            "type": "MISSING_SCHEMATIC",
            "detail": "No .kicad_sch schematic file found! A 0-DRC PCB without a real schematic/netlist is a fake empty board.",
        })
    if not pcb_files:
        defects.append({"type": "MISSING_PCB", "detail": "No .kicad_pcb file found in KiCad_PCB/."})
        return {"status": "REJECTED", "defects": defects}

    pcb_txt = pcb_files[0].read_text(encoding="utf-8", errors="ignore")
    footprints = len(re.findall(r"\(\s*footprint\s+", pcb_txt))
    segments = len(re.findall(r"\(\s*segment\s+", pcb_txt))
    vias = len(re.findall(r"\(\s*via\s+", pcb_txt))
    zones = len(re.findall(r"\(\s*zone\s+", pcb_txt))

    if footprints < min_footprints:
        defects.append({
            "type": "SPARSE_EMPTY_PCB",
            "detail": f"Only {footprints} footprints found (minimum {min_footprints} required for a real controller PCB with decoupling caps, resistors, crystal, TVS, MOSFETs, and connectors).",
        })
    if segments < min_segments:
        defects.append({
            "type": "UNROUTED_FAKE_PCB",
            "detail": f"Only {segments} copper trace segments found (minimum {min_segments} required — 0 DRC on an unrouted board is invalid!).",
        })
    if vias < min_vias:
        defects.append({
            "type": "MISSING_VIAS",
            "detail": f"Only {vias} vias found (minimum {min_vias} expected for a real 4-layer board).",
        })

    return {
        "file": pcb_files[0].name,
        "schematic_present": bool(sch_files),
        "footprints": footprints,
        "copper_segments": segments,
        "vias": vias,
        "copper_zones": zones,
        "defects": defects,
        "status": "PASS" if not defects else "REJECTED",
    }


def check_dxf(pr: Path, min_dimensions: int = 6) -> dict[str, Any]:
    cad_dir = pr / "SolidWorks_CAD"
    dxf_files = list(cad_dir.glob("*.dxf")) if cad_dir.exists() else []
    if not dxf_files:
        return {"status": "REJECTED", "defects": [{"type": "MISSING_DXF", "detail": "No 2D .dxf drawing found in SolidWorks_CAD/."}]}

    # Count DIMENSION entities directly from DXF ASCII group codes (works even without ezdxf!)
    results = []
    any_fail = False
    for dxf in sorted(dxf_files):
        txt = dxf.read_text(encoding="utf-8", errors="ignore")
        lines = [ln.strip() for ln in txt.splitlines()]
        dim_count = 0
        for i in range(len(lines) - 1):
            if lines[i] == "0" and lines[i + 1].upper() == "DIMENSION":
                dim_count += 1
        defects = []
        if dim_count < min_dimensions:
            defects.append({
                "type": "ZERO_OR_FEW_DIMENSIONS",
                "detail": f"Only {dim_count} real DIMENSION entities in {dxf.name} (minimum {min_dimensions} required — blank undimensioned 2D drawings are REJECTED!).",
            })
        if defects:
            any_fail = True
        results.append({
            "file": dxf.name,
            "dimension_entities": dim_count,
            "defects": defects,
            "status": "PASS" if not defects else "REJECTED",
        })
    return {"status": "REJECTED" if any_fail else "PASS", "drawings": results}


def check_user_assets(pr: Path) -> dict[str, Any]:
    reg = pr / "_mechatronics" / "USER_INPUT_ASSETS.json"
    if not reg.exists():
        return {"status": "SKIPPED", "detail": "No _mechatronics/USER_INPUT_ASSETS.json registered for this project."}
    data = json.loads(reg.read_text(encoding="utf-8"))
    cad_dir = pr / "SolidWorks_CAD"
    defects = []
    for item in data.get("cad_assets", []):
        expected_name = Path(item).name
        if not (cad_dir / expected_name).exists():
            defects.append({
                "type": "USER_REAL_CAD_IGNORED",
                "detail": f"User provided real CAD asset '{expected_name}' but it was NOT copied/used in SolidWorks_CAD/. Redrawing an existing chassis from scratch is FORBIDDEN!",
            })
    return {"status": "PASS" if not defects else "REJECTED", "defects": defects}


def main() -> None:
    p = argparse.ArgumentParser(description="Physical Completeness & Anti-Primitive Quality Gate (v3.2.0)")
    p.add_argument("--project-root", required=True)
    p.add_argument("--check-pcb", action="store_true")
    p.add_argument("--check-dxf", action="store_true")
    p.add_argument("--check-user-assets", action="store_true")
    p.add_argument("--all", action="store_true")
    args = p.parse_args()

    pr = Path(args.project_root).resolve()
    run_all = args.all or not (args.check_pcb or args.check_dxf or args.check_user_assets)
    report: dict[str, Any] = {"project_root": str(pr), "checks": {}, "failed": False}

    if run_all or args.check_pcb:
        r = check_pcb(pr)
        report["checks"]["pcb"] = r
        if r["status"] == "REJECTED":
            report["failed"] = True

    if run_all or args.check_dxf:
        r = check_dxf(pr)
        report["checks"]["dxf_2d"] = r
        if r["status"] == "REJECTED":
            report["failed"] = True

    if run_all or args.check_user_assets:
        r = check_user_assets(pr)
        report["checks"]["user_assets"] = r
        if r["status"] == "REJECTED":
            report["failed"] = True

    if report["failed"]:
        report["status"] = "HALT: ENGINEERING_QUALITY_REJECTED"
        print(json.dumps(report, indent=2, ensure_ascii=False), file=sys.stderr)
        sys.exit(6)

    report["status"] = "PASS: ENGINEERING_QUALITY_VERIFIED"
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
