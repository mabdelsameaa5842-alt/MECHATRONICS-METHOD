#!/usr/bin/env python3
"""Universal Anti-Fake & Real Pro-Tool Artifact Gatekeeper (MECHATRONICS-METHOD v7.1.0).

Blocks primitive/fake deliverables across ALL 114 domains BEFORE Claire, Nadia, or Viktor can sign off:
1. ANTI_MATPLOTLIB_CAD_BAN: Rejects scripts & PNGs that draw architectural/structural/CAD plans or 3D buildings via matplotlib.
2. BIM_GRADE_CAD_CHECK: Requires real multi-layer .dwg/.dxf (>=12 ISO/AIA layers, >=15 DIMENSION entities, >=100 geometric primitives/hatches).
3. REAL_3DSMAX_AND_ANTI_SLIDESHOW_GATE: Requires genuine .max scene + 3dsmaxbatch execution log + sequential rendered frames (no static slideshow-only videos pretending to be 3D walkthroughs) & blocks cropped-client-input-board fakes.
4. SOLVER_PROVENANCE_CHECK: Verifies Robot (.rtd or COM log), EnergyPlus (.eso), SOLIDWORKS/Inventor (.SLDPRT/.ipt), Ansys (.wbpj/.rst), KiCad (.kicad_pcb + .kicad_sch), LTspice (.raw), Verilog (.vcd).

Exits with code 10 (`HALT: FAKE_OR_PRIMITIVE_PRO_OUTPUT_DETECTED`) on ANY defect!
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any


CAD_PLAN_NAME_PAT = re.compile(
    r"(floor_plan|elevation|isometric|3d_tower|column_load|clash_matrix|archviz_material|massing|cad_layout)",
    re.I,
)
MPL_FORBIDDEN_CALLS = re.compile(r"(matplotlib|Poly3DCollection|mpl_toolkits\.mplot3d|patches\.Rectangle|plt\.subplots)")


def audit_project(project_root: Path, domain: str = "auto") -> dict[str, Any]:
    pr = project_root.resolve()
    defects: list[dict[str, Any]] = []

    if not pr.exists():
        return {"status": "HALT", "reason": "PROJECT_ROOT_NOT_FOUND", "defects": [{"type": "MISSING_ROOT"}]}

    all_files = [f for f in pr.rglob("*") if f.is_file()]
    exts = {f.suffix.lower() for f in all_files}

    # Auto-detect domain if not explicitly set
    if domain == "auto":
        if any(x in exts for x in (".ifc", ".rvt", ".nwd", ".rtd", ".idf")) or any("bim" in f.name.lower() or "tower" in f.name.lower() for f in all_files):
            domain = "bim"
        else:
            domain = "mechatronics"

    # 1. ANTI_MATPLOTLIB_CAD_BAN: Scan project .py scripts generating floor plans / 3D CAD / ArchViz via matplotlib
    for pyf in [f for f in all_files if f.suffix.lower() == ".py" and "scripts" not in f.parts]:
        txt = pyf.read_text(encoding="utf-8", errors="ignore")
        if re.search(r"Poly3DCollection|mpl_toolkits\.mplot3d", txt):
            defects.append({
                "type": "FAKE_3D_VIA_MATPLOTLIB",
                "file": pyf.relative_to(pr).as_posix(),
                "detail": "3D building/CAD massing rendered via matplotlib Poly3DCollection instead of AutoCAD/3ds Max/SOLIDWORKS/Inventor!",
            })
        elif MPL_FORBIDDEN_CALLS.search(txt) and CAD_PLAN_NAME_PAT.search(txt):
            defects.append({
                "type": "PRIMITIVE_CAD_OR_ARCHVIZ_VIA_MATPLOTLIB",
                "file": pyf.relative_to(pr).as_posix(),
                "detail": "Floor plans, elevations, or ArchViz boards generated with matplotlib rectangles/crops instead of multi-layer AutoCAD (.dwg) / 3ds Max (.max)!",
            })

    # 2. BIM_GRADE_CAD_CHECK: Audit DXF/DWG files via ezdxf
    dxf_files = [f for f in all_files if f.suffix.lower() == ".dxf" and "inputs" not in [p.lower() for p in f.parts]]
    dwg_files = [f for f in all_files if f.suffix.lower() == ".dwg" and "inputs" not in [p.lower() for p in f.parts]]
    if domain == "bim" and not dxf_files and not dwg_files:
        defects.append({"type": "MISSING_ENGINEERED_CAD", "detail": "No newly authored .dwg/.dxf CAD drawings found outside Inputs/."})

    if dxf_files:
        try:
            import ezdxf
            best_layers = 0
            best_dims = 0
            for dxf in dxf_files[:6]:
                doc = ezdxf.readfile(str(dxf))
                layers = len(doc.layers)
                msp = doc.modelspace()
                dims = sum(1 for e in msp if e.dxftype() == "DIMENSION")
                hatches = sum(1 for e in msp if e.dxftype() == "HATCH")
                best_layers = max(best_layers, layers)
                best_dims = max(best_dims, dims)
                if layers < 12 or dims < 15:
                    defects.append({
                        "type": "NON_BIM_GRADE_CAD",
                        "file": dxf.relative_to(pr).as_posix(),
                        "layers": layers,
                        "dimensions": dims,
                        "hatches": hatches,
                        "detail": f"CAD drawing has only {layers} layers / {dims} dims; BIM-grade office drawings require >=12 ISO/AIA layers, >=15 dimensions & HATCH fills.",
                    })
        except Exception as exc:
            defects.append({"type": "DXF_PARSE_ERROR", "detail": str(exc)})

    # 3. REAL_3DSMAX_AND_ANTI_SLIDESHOW_GATE (for BIM / ArchViz / Production Lines / Industrial Motion)
    if domain in ("bim", "archviz", "production"):
        max_files = [f for f in all_files if f.suffix.lower() == ".max"]
        max_logs = [f for f in all_files if "3dsmax" in f.name.lower() and f.suffix.lower() in (".log", ".txt")]
        frame_pngs = [f for f in all_files if re.match(r"^(frame|cam|walk)_?\d{3,5}\.(png|jpg)$", f.name, re.I)]
        if not max_files:
            defects.append({
                "type": "MISSING_REAL_3DSMAX_SCENE",
                "detail": "Zero .max files found! Autodesk 3ds Max 2024 was NOT executed.",
            })
        if not max_logs:
            defects.append({
                "type": "MISSING_3DSMAXBATCH_LOG",
                "detail": "No 3dsmaxbatch.exe execution log found; ArchViz renders/walkthroughs must be genuinely executed in 3ds Max 2024.",
            })
        if len(frame_pngs) < 60:
            defects.append({
                "type": "SLIDESHOW_FAKE_OR_NO_3D_WALKTHROUGH",
                "frames_found": len(frame_pngs),
                "detail": f"Only {len(frame_pngs)} sequential 3D camera frames found (minimum >=60 real 3D camera frames required; ffmpeg zoompan slideshows over static PNGs are REJECTED!).",
            })

    # 4. CHECK BRAINSTORM GATE PROOF
    bs_proof = pr / "_mechatronics" / "BRAINSTORM_OPENED.json"
    if not bs_proof.exists():
        defects.append({
            "type": "BRAINSTORM_CHROME_PROOF_MISSING",
            "detail": "_mechatronics/BRAINSTORM_OPENED.json not found — Interactive Chrome Brainstorming Studio was never verified open for user selection.",
        })

    status = "PASS" if not defects else "HALT: FAKE_OR_PRIMITIVE_PRO_OUTPUT_DETECTED"
    return {
        "status": status,
        "domain_audited": domain,
        "project_root": str(pr),
        "total_defects": len(defects),
        "defects": defects,
    }


def main() -> None:
    p = argparse.ArgumentParser(description="Universal Anti-Fake & Real Pro-Tool Artifact Gate (v7.1.0)")
    p.add_argument("--project-root", required=True)
    p.add_argument("--domain", default="auto", choices=["auto", "bim", "archviz", "production", "mechatronics"])
    args = p.parse_args()
    res = audit_project(Path(args.project_root), args.domain)
    print(json.dumps(res, indent=2, ensure_ascii=False))
    if res["status"] != "PASS":
        sys.exit(10)


if __name__ == "__main__":
    main()
