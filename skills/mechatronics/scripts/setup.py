#!/usr/bin/env python3
"""Non-destructive v2.0.0 project initializer: creates _mechatronics/, execution_modes, artifact_index.json, and all 25 numbered agent folders."""
from __future__ import annotations
import argparse
import json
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

def default_config(name: str, domain: str) -> str:
    return f"""# MECHATRONICS-METHOD v2.0.0 Project Configuration
[core]
project_name = "{name}"
domain_profile = "{domain}" # general | formula_student | robotics | industrial_plc | uav | medical
output_folder = "."
strict_real_solve = true
file_first_delivery = true
on_failure_protocol = "halt_fix_plan_continuation_plan"

[execution_modes]
# User-selectable tool backends (ask user on first run or override here):
matlab_mode = "desktop"       # desktop | chrome_online | opensource
cad_mode = "desktop_solidworks" # desktop_solidworks | desktop_freecad | chrome_onshape
fea_cfd_mode = "desktop_ansys"  # desktop_ansys | opensource_calculix

[drafting]
default_environment = "workshop" # office | defense | cnc | workshop | field | archive
default_standard = "ISO"         # ISO | ASME

[publications]
mentor_agent = "mechatronics-agent-publisher"
export_pdf = true
export_animated_deck = true
render_dpi = 300
"""

def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--project-root", required=True)
    p.add_argument("--project-name", default="My_Mechatronics_Project")
    p.add_argument("--domain", default="general")
    p.add_argument("--status", action="store_true")
    args = p.parse_args()

    pr = Path(args.project_root)
    m_dir = pr / "_mechatronics"
    cfg = m_dir / "config.toml"
    idx = m_dir / "artifact_index.json"

    if args.status:
        print(json.dumps({"initialized": cfg.exists(), "config_path": str(cfg), "index_exists": idx.exists()}, indent=2))
        return

    (m_dir / "custom").mkdir(parents=True, exist_ok=True)
    for folder in AGENT_FOLDERS:
        (pr / folder).mkdir(parents=True, exist_ok=True)

    created = False
    if not cfg.exists():
        cfg.write_text(default_config(args.project_name, args.domain), encoding="utf-8")
        created = True
    if not idx.exists():
        idx.write_text(json.dumps({"version": "2.0.0", "project_name": args.project_name, "artifacts": []}, indent=2), encoding="utf-8")

    print(json.dumps({
        "status": "created" if created else "existing",
        "project_root": str(pr),
        "config_path": str(cfg),
        "artifact_index": str(idx),
        "folders_ready": len(AGENT_FOLDERS)
    }, indent=2))

if __name__ == "__main__":
    main()
