#!/usr/bin/env python3
"""Non-destructive v2.1.0 project initializer with Hard Hidden-Path Guard, RAG_INDEX.md & Global Registry."""
from __future__ import annotations
import argparse
import datetime
import json
import sys
from pathlib import Path

AGENT_FOLDERS = [
  "00_Chief_Viktor",
  "01_Research_Elena",
  "02_Standards_Marcus",
  "03_Chassis_Marco",
  "04_Dynamics_Henrik",
  "05_Control_Clara",
  "06_Robotics_Sora",
  "07_Estimation_Mateo",
  "08_Autonomy_Aria",
  "09_Powertrain_Soren",
  "10_Power_Nikola",
  "11_PCB_Maya",
  "12_Harness_Celine",
  "13_CAD_Lukas",
  "14_FEA_Dieter",
  "15_CFD_Freya",
  "16_Drafting_Arthur",
  "17_Firmware_Kael",
  "18_PLC_Bruno",
  "19_HIL_Owen",
  "20_Safety_Iris",
  "21_Commissioning_Toby",
  "22_Telemetry_Dante",
  "23_DFM_Gideon",
  "24_Publications_Julian",
  "_Assets_Rendered"
]
FORBIDDEN_SEGMENTS = (".gemini", "appdata", "antigravity\scratch", "antigravity/scratch")

def check_visible_path(pr: Path) -> None:
    low = str(pr.resolve()).lower()
    for seg in FORBIDDEN_SEGMENTS:
        if seg in low:
            print(json.dumps({
                "status": "HALT",
                "error": "FORBIDDEN_HIDDEN_PATH",
                "rejected_path": str(pr),
                "message": "Projects MUST NOT be created inside hidden .gemini, AppData, or scratch folders. Use a clean visible ASCII Workspace root (e.g., D:\\Workspace_Data\\Mechatronics_Projects\\<ProjectName> or ./<ProjectName>)."
            }, indent=2), file=sys.stderr)
            sys.exit(2)

def default_config(name: str, domain: str) -> str:
    return f"""# MECHATRONICS-METHOD v2.1.0 Project Configuration
[core]
project_name = "{name}"
domain_profile = "{domain}" # general | formula_student | robotics | industrial_plc | uav | medical
output_folder = "."
strict_real_solve = true
file_first_delivery = true
forbid_hidden_paths = true
on_failure_protocol = "halt_fix_plan_continuation_plan"

[execution_modes]
matlab_mode = "desktop"         # desktop | chrome_online | opensource
cad_mode = "desktop_solidworks" # desktop_solidworks | desktop_freecad | chrome_onshape
fea_cfd_mode = "desktop_ansys"  # desktop_ansys | opensource_calculix

[drafting]
default_environment = "workshop"
default_standard = "ISO"

[publications]
mentor_agent = "mechatronics-agent-publisher"
export_pdf = true
export_animated_deck = true
render_dpi = 300
"""

def update_global_registry(pr: Path, name: str, domain: str) -> str | None:
    reg = Path(r"D:\Workspace_Data\GLOBAL_RAG_REGISTRY.json")
    if not reg.parent.exists():
        return None
    data = json.loads(reg.read_text(encoding="utf-8")) if reg.exists() else {"version": "2.1.0", "projects": []}
    entry = {
        "name": name,
        "domain": domain,
        "path": str(pr.resolve()),
        "rag_index": str((pr / "_mechatronics" / "RAG_INDEX.md").resolve()),
        "artifact_index": str((pr / "_mechatronics" / "artifact_index.json").resolve()),
        "updated_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    }
    data["projects"] = [x for x in data.get("projects", []) if x.get("path") != entry["path"]] + [entry]
    reg.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    return str(reg)

def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--project-root", required=True)
    p.add_argument("--project-name", default="My_Mechatronics_Project")
    p.add_argument("--domain", default="general")
    p.add_argument("--status", action="store_true")
    args = p.parse_args()

    pr = Path(args.project_root)
    check_visible_path(pr)
    m_dir = pr / "_mechatronics"
    cfg = m_dir / "config.toml"
    idx = m_dir / "artifact_index.json"
    rag_md = m_dir / "RAG_INDEX.md"

    if args.status:
        print(json.dumps({"initialized": cfg.exists(), "config_path": str(cfg), "index_exists": idx.exists(), "rag_md_exists": rag_md.exists()}, indent=2))
        return

    (m_dir / "custom").mkdir(parents=True, exist_ok=True)
    for folder in AGENT_FOLDERS:
        (pr / folder).mkdir(parents=True, exist_ok=True)

    created = False
    if not cfg.exists():
        cfg.write_text(default_config(args.project_name, args.domain), encoding="utf-8")
        created = True
    if not idx.exists():
        idx.write_text(json.dumps({"version": "2.1.0", "project_name": args.project_name, "artifacts": []}, indent=2), encoding="utf-8")
    if not rag_md.exists():
        rag_md.write_text(f"# RAG_INDEX — {args.project_name}\n\n> Auto-maintained Dual Deliverables & Live RAG Index (`MECHATRONICS-METHOD v2.1.0`).\n\n| Agent | Status | Title | Path | Tags |\n| :--- | :---: | :--- | :--- | :--- |\n", encoding="utf-8")

    reg_path = update_global_registry(pr, args.project_name, args.domain)
    print(json.dumps({
        "status": "created" if created else "existing",
        "project_root": str(pr.resolve()),
        "config_path": str(cfg),
        "artifact_index": str(idx),
        "rag_index_md": str(rag_md),
        "global_registry": reg_path,
        "folders_ready": len(AGENT_FOLDERS)
    }, indent=2))

if __name__ == "__main__":
    main()
