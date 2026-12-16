#!/usr/bin/env python3
"""Deterministic Sendable Release ZIP Packager for MECHATRONICS-METHOD v2.3.0.

Packages the Executive Report (with embedded high-res renders), standalone print-ready drawings,
and individual native engineering files (MATLAB/Simulink, SolidWorks/CAD, Ansys FEA/CFD,
KiCad PCB, LTspice Analog, STM32 Firmware, BOM/Safety) into a clean, sendable ZIP archive
inside <ProjectRoot>/_Final_Delivery_ZIP/<ProjectName>_Release_<version>.zip.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import subprocess
import sys
import zipfile
from pathlib import Path

EXCLUDED_DIRS = {
    "__pycache__", ".git", ".pio", "node_modules", ".vs", "bin", "obj",
    "debug", "release", ".venv", "venv", "backup", "_final_delivery_zip",
}
EXCLUDED_SUFFIXES = {".tmp", ".bak", ".log", ".lock", ".lck", ".pyc", ".pyo", ".o", ".d", ".elf"}
HEAVY_SOLVER_SUFFIXES = {".rst", ".rth", ".full", ".esav", ".emat", ".db", ".dbb", ".mode", ".sub"}


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _should_skip(path: Path, include_heavy: bool) -> bool:
    if path.name.startswith("~$") or path.name.startswith("."):
        return True
    for part in path.parts:
        if part.lower() in EXCLUDED_DIRS:
            return True
    suf = path.suffix.lower()
    if suf in EXCLUDED_SUFFIXES:
        return True
    if not include_heavy and suf in HEAVY_SOLVER_SUFFIXES:
        return True
    return False


def _collect_sources(pr: Path, include_lessons: bool) -> list[tuple[str, list[Path]]]:
    final_dir = pr / "00_FINAL_DELIVERABLES"
    internal_dir = pr / "_INTERNAL_TEAM_OFFICE"
    if final_dir.exists():
        # Clean Two-Zone v5.1.0 Layout: Package ONLY verified final deliverables (zero internal agent drafts/memories!)
        native = final_dir / "03_Native_Pro_Models"
        buckets: list[tuple[str, list[Path]]] = [
            ("01_Executive_Report", [final_dir / "01_Reports_EN_AR", pr / "_Assets_Rendered"]),
            ("02_Drawings_PrintReady", [final_dir / "02_Drawings_PrintReady"]),
            ("03_MATLAB_Simulink", [native / "MATLAB_Simulink"]),
            ("04_SolidWorks_CAD", [native / "SolidWorks_CAD"]),
            ("05_Ansys_FEA_CFD", [native / "Ansys_FEA_CFD"]),
            ("06_ECAD_PCB_SPICE_Proteus", [native / "KiCad_PCB", native / "LTspice_Analog", native / "Proteus_Sim"]),
            ("07_Firmware_RTL_OS", [native / "STM32_Firmware", native / "RTL_Verilog_Sim", native / "OS_QEMU_Sim"]),
            ("08_Measurements_DAQ_BOM_Safety", [native / "Measurements_DAQ", native / "BIM_Facility_IFC", native / "MEP_EnergyPlus_Cooling"]),
            ("09_Engineering_Videos_MP4", [final_dir / "05_Engineering_Videos_MP4"]),
        ]
        if include_lessons:
            buckets.append(("09_Learning_Journey", [internal_dir / "_Learning_Journey", pr / "_Learning_Journey"]))
        return buckets

    buckets = [
        ("01_Executive_Report", [pr / "24_Publications_Julian", pr / "_Assets_Rendered"]),
        ("02_Drawings_PrintReady", [pr / "16_Drafting_Arthur"]),
        ("03_MATLAB_Simulink", [pr / "MATLAB_Simulink", pr / "04_Dynamics_Henrik", pr / "05_Control_Clara"]),
        ("04_SolidWorks_CAD", [pr / "SolidWorks_CAD", pr / "13_CAD_Lukas", pr / "03_Chassis_Marco"]),
        ("05_Ansys_FEA_CFD", [pr / "Ansys_FEA_CFD", pr / "14_FEA_Dieter", pr / "15_CFD_Freya"]),
        ("06_ECAD_PCB_SPICE_Proteus", [pr / "KiCad_PCB", pr / "LTspice_Analog", pr / "Proteus_Sim", pr / "10_Power_Nikola", pr / "11_PCB_Maya", pr / "12_Harness_Celine"]),
        ("07_Firmware_RTL_OS", [pr / "STM32_Firmware", pr / "RTL_Verilog_Sim", pr / "OS_QEMU_Sim", pr / "17_Firmware_Kael", pr / "18_PLC_Bruno"]),
        ("08_Measurements_DAQ_BOM_Safety", [pr / "Measurements_DAQ", pr / "BIM_Facility_IFC", pr / "MEP_EnergyPlus_Cooling", pr / "_Brainstorming", pr / "00_Chief_Viktor", pr / "01_Research_Elena", pr / "02_Standards_Marcus", pr / "07_Estimation_Mateo", pr / "19_HIL_Owen", pr / "20_Safety_Iris", pr / "21_Commissioning_Toby", pr / "23_DFM_Gideon", pr / "28_BIM_Layla", pr / "29_MEP_HVAC_Omar", pr / "30_Facility_TCO_Rami"]),
        ("09_Engineering_Videos_MP4", [pr / "31_Video_Motion_Ziad"]),
    ]
    if include_lessons:
        buckets.append(("09_Learning_Journey", [pr / "_Learning_Journey"]))
    return buckets


def _build_readme(project_name: str, version: str, manifest_entries: list[dict]) -> str:
    by_bucket: dict[str, int] = {}
    for e in manifest_entries:
        b = e["zip_path"].split("/")[0]
        by_bucket[b] = by_bucket.get(b, 0) + 1

    lines = [
        f"# {project_name} — Final Engineering Release Package (`{version}`)",
        "",
        f"- **Packaged At (UTC):** {datetime.datetime.now(datetime.timezone.utc).isoformat()}",
        f"- **Total Files Bundled:** {len(manifest_entries)}",
        "- **Standard:** Full-System Digital-Twin Engineering Package (Native Multi-Tool Deliverables + Bilingual Self-Contained PDFs + Animated PPTXs)",
        "",
        "## Package Contents & How to Open Each Folder",
        "",
        "| Folder in ZIP | Files | Contents & Recommended Software |",
        "| :--- | :---: | :--- |",
        f"| `01_Executive_Report/` | {by_bucket.get('01_Executive_Report', 0)} | Comprehensive Self-Contained Engineering Report (`.pdf` <= 10 MB) + Native Animated PowerPoint (`.pptx`) + Interactive HTML Deck + 300-600 DPI renders |",
        f"| `02_Drawings_PrintReady/` | {by_bucket.get('02_Drawings_PrintReady', 0)} | Standalone 600 DPI Vector PDF + DXF production drawings + ISO Sheet Advisor Card |",
        f"| `03_MATLAB_Simulink/` | {by_bucket.get('03_MATLAB_Simulink', 0)} | Native `.m` / `.slx` / `.mlx` / `.mat` scripts & plots — open in **MATLAB / Simulink** (or MATLAB Online) |",
        f"| `04_SolidWorks_CAD/` | {by_bucket.get('04_SolidWorks_CAD', 0)} | Native `.SLDPRT` / `.SLDASM` / `.SLDDRW` + neutral `.STEP` / `.DXF` / `.STL` — open in **SOLIDWORKS** |",
        f"| `05_Ansys_FEA_CFD/` | {by_bucket.get('05_Ansys_FEA_CFD', 0)} | Native `.inp` / `.wbpj` / `.wbpz` / `.db` / `.rst` / `.rth` / contours — open in **Ansys Workbench / Mechanical APDL / Fluent** |",
        f"| `06_ECAD_PCB_SPICE_Proteus/` | {by_bucket.get('06_ECAD_PCB_SPICE_Proteus', 0)} | Native **KiCad** schematics/PCBs/Gerbers + **LTspice** `.asc`/`.cir`/`.raw` + **Proteus VSM** `.pdsprj` |",
        f"| `07_Firmware_RTL_OS/` | {by_bucket.get('07_Firmware_RTL_OS', 0)} | Clean embedded C/C++ firmware (`STM32CubeIDE` / `PlatformIO`), Verilog RTL (`Icarus Verilog` / `GTKWave`), and OS emulation (`QEMU RISC-V/ARM`) |",
        f"| `08_Measurements_DAQ_BOM_Safety/` | {by_bucket.get('08_Measurements_DAQ_BOM_Safety', 0)} | `Measurements_DAQ/` (`ISO 17025`/`GUM`), `_Brainstorming/` ideation logs, Architecture ICDs, Standards, HIL, DFMEA, RTM, and Master BOM |",
        f"| `09_Learning_Journey/` | {by_bucket.get('09_Learning_Journey', 0)} | Step-by-step course lessons (included when `--include-lessons` is enabled) |",
        "",
        "> Verify integrity anytime against `PACKAGING_MANIFEST.json` (SHA-256 checksums included for every file).",
    ]
    return "\n".join(lines) + "\n"


def package_project(
    pr: Path,
    version: str,
    include_lessons: bool,
    include_heavy: bool,
    register_rag: bool,
    clean_old: bool = False,
) -> dict:
    pr = pr.resolve()
    project_name = pr.name
    out_dir = pr / "_Final_Delivery_ZIP"
    out_dir.mkdir(parents=True, exist_ok=True)

    safe_ver = version.strip().replace(" ", "_")
    zip_name = f"{project_name}_Release_{safe_ver}.zip"
    zip_path = out_dir / zip_name
    manifest_path = out_dir / f"PACKAGING_MANIFEST_{safe_ver}.json"

    if clean_old:
        for old in list(out_dir.glob("*.zip")) + list(out_dir.glob("PACKAGING_MANIFEST_*.json")):
            if old.name not in (zip_name, manifest_path.name):
                try:
                    old.unlink()
                except Exception:
                    pass

    entries: list[dict] = []
    seen_zip_paths: set[str] = set()

    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for bucket_name, src_dirs in _collect_sources(pr, include_lessons):
            for sdir in src_dirs:
                if not sdir.exists() or not sdir.is_dir():
                    continue
                for f in sorted(sdir.rglob("*")):
                    if not f.is_file() or _should_skip(f, include_heavy):
                        continue
                    rel_from_sdir = f.relative_to(sdir).as_posix()
                    # Prefix with source folder name only when multiple source folders feed the same bucket
                    if len(src_dirs) > 1:
                        arc_path = f"{bucket_name}/{sdir.name}/{rel_from_sdir}"
                    else:
                        arc_path = f"{bucket_name}/{rel_from_sdir}"
                    if arc_path in seen_zip_paths:
                        continue
                    seen_zip_paths.add(arc_path)
                    zf.write(f, arcname=arc_path)
                    entries.append({
                        "zip_path": arc_path,
                        "source_rel": f.relative_to(pr).as_posix(),
                        "size_bytes": f.stat().st_size,
                        "sha256": _sha256(f),
                    })

        manifest_data = {
            "version": "4.1.0",
            "project_name": project_name,
            "release_version": safe_ver,
            "created_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
            "zip_file": zip_name,
            "file_count": len(entries),
            "include_lessons": include_lessons,
            "include_heavy_solver_files": include_heavy,
            "files": entries,
        }
        readme_text = _build_readme(project_name, safe_ver, entries)
        manifest_text = json.dumps(manifest_data, indent=2, ensure_ascii=False)

        zf.writestr("README_DELIVERY.md", readme_text.encode("utf-8"))
        zf.writestr("PACKAGING_MANIFEST.json", manifest_text.encode("utf-8"))

    manifest_path.write_text(manifest_text, encoding="utf-8")

    # Verify ZIP archive integrity immediately
    with zipfile.ZipFile(zip_path, "r") as zf_check:
        bad = zf_check.testzip()
        if bad is not None:
            raise RuntimeError(f"ZIP integrity check failed on member: {bad}")

    if register_rag:
        idx_script = Path(__file__).resolve().parent / "artifact_index.py"
        if idx_script.exists():
            subprocess.run(
                [
                    sys.executable, str(idx_script),
                    "--project-root", str(pr),
                    "--add", f"_Final_Delivery_ZIP/{zip_name}",
                    "--agent", "mechatronics-agent-publisher",
                    "--status", "final",
                    "--title", f"Final Sendable Release Package ({safe_ver})",
                    "--tags", f"release-zip,{safe_ver},matlab,solidworks,ansys,report",
                ],
                check=False,
                capture_output=True,
            )

    return {
        "status": "packaged_verified",
        "zip_path": str(zip_path),
        "manifest_path": str(manifest_path),
        "zip_size_kb": round(zip_path.stat().st_size / 1024, 2),
        "files_bundled": len(entries),
        "integrity_check": "PASS",
    }


def main() -> None:
    p = argparse.ArgumentParser(description="Build a clean sendable engineering ZIP package (MECHATRONICS v2.3.0)")
    p.add_argument("--project-root", required=True, help="Visible project root directory")
    p.add_argument("--version", default="v1.0", help="Release version tag (e.g., v1.0, v1.1)")
    p.add_argument("--include-lessons", action="store_true", help="Include _Learning_Journey lessons in the ZIP")
    p.add_argument("--include-heavy", action="store_true", help="Include heavy solver result binaries (.rst/.rth/.db)")
    p.add_argument("--no-register", action="store_true", help="Skip registering the ZIP in artifact_index.json")
    p.add_argument("--clean-old", action="store_true", help="Delete older superseded ZIPs/manifests in _Final_Delivery_ZIP/ so only the latest verified release remains")
    args = p.parse_args()

    res = package_project(
        pr=Path(args.project_root),
        version=args.version,
        include_lessons=args.include_lessons,
        include_heavy=args.include_heavy,
        register_rag=not args.no_register,
        clean_old=args.clean_old,
    )
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
