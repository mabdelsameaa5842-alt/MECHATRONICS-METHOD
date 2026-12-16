#!/usr/bin/env python3
"""Non-destructive v4.1.0 project initializer with Hard Hidden-Path Guard, 14-Domain Native Tool Folders (41 folders), Chrome Brainstorming, Experience Mode, Learning Journey, Final ZIP Dir, RAG_INDEX.md & Global Registry."""
from __future__ import annotations
import argparse
import datetime
import json
import re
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
    "25_QA_Visual_Claire",
    "26_Auditor_Nadia",
    "27_Voice_Brief_Karim",
    "28_BIM_Layla",
    "29_MEP_HVAC_Omar",
    "30_Facility_TCO_Rami",
    "31_Video_Motion_Ziad",
    "MATLAB_Simulink",
    "SolidWorks_CAD",
    "Ansys_FEA_CFD",
    "KiCad_PCB",
    "LTspice_Analog",
    "Proteus_Sim",
    "STM32_Firmware",
    "Measurements_DAQ",
    "RTL_Verilog_Sim",
    "OS_QEMU_Sim",
    "BIM_Facility_IFC",
    "MEP_EnergyPlus_Cooling",
    "_Brainstorming",
    "_Assets_Rendered",
    "_Learning_Journey",
    "_Final_Delivery_ZIP",
]
FORBIDDEN_SEGMENTS = (".gemini", "appdata", r"antigravity\scratch", "antigravity/scratch")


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


def default_config(
    name: str,
    domain: str,
    experience_mode: str = "beginner",
    course_language: str = "ar",
    director_name: str = "Engineering Director",
) -> str:
    return f"""# MECHATRONICS-METHOD v4.1.0 Project Configuration
[core]
project_name = "{name}"
domain_profile = "{domain}" # general | formula_student | robotics | industrial_plc | uav | medical
output_folder = "."
strict_real_solve = true
file_first_delivery = true
forbid_hidden_paths = true
on_failure_protocol = "halt_fix_plan_continuation_plan"

[user_experience]
lead_engineer_name = "{director_name}" # Project Engineering Director addressed in chat & credited in formal reports
experience_mode = "{experience_mode}" # beginner (deep_expanded_learning) | expert (direct_engineering)
course_language = "{course_language}" # ar | en
deep_expanded_learning = true
auto_save_lessons = true
checkpoint_quizzes = true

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


def update_experience_mode(cfg: Path, mode: str, lang: str = "ar", director_name: str = "") -> bool:
    if not cfg.exists():
        return False
    txt = cfg.read_text(encoding="utf-8")
    if "[user_experience]" in txt:
        txt = re.sub(r'experience_mode\s*=\s*"[^"]*"', f'experience_mode = "{mode}"', txt)
        txt = re.sub(r'course_language\s*=\s*"[^"]*"', f'course_language = "{lang}"', txt)
        if director_name:
            if "lead_engineer_name" in txt:
                txt = re.sub(r'lead_engineer_name\s*=\s*"[^"]*"', f'lead_engineer_name = "{director_name}"', txt)
            else:
                txt = txt.replace("[user_experience]", f'[user_experience]\nlead_engineer_name = "{director_name}"')
        if "deep_expanded_learning" not in txt:
            txt = txt.replace("[user_experience]", "[user_experience]\ndeep_expanded_learning = true")
    else:
        dn = director_name or "Engineering Director"
        block = f"""\n[user_experience]
lead_engineer_name = "{dn}"
experience_mode = "{mode}" # beginner (deep_expanded_learning) | expert (direct_engineering)
course_language = "{lang}" # ar | en
deep_expanded_learning = true
auto_save_lessons = true
checkpoint_quizzes = true
"""
        txt = txt.rstrip() + "\n" + block
    cfg.write_text(txt, encoding="utf-8")
    return True


def update_global_registry(pr: Path, name: str, domain: str, mode: str) -> str | None:
    reg = Path(r"D:\Workspace_Data\GLOBAL_RAG_REGISTRY.json")
    if not reg.parent.exists():
        return None
    data = json.loads(reg.read_text(encoding="utf-8")) if reg.exists() else {"version": "4.1.0", "projects": []}
    data["version"] = "4.1.0"
    entry = {
        "name": name,
        "domain": domain,
        "experience_mode": mode,
        "path": str(pr.resolve()),
        "rag_index": str((pr / "_mechatronics" / "RAG_INDEX.md").resolve()),
        "artifact_index": str((pr / "_mechatronics" / "artifact_index.json").resolve()),
        "learning_journey": str((pr / "_Learning_Journey").resolve()),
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
    p.add_argument("--experience-mode", choices=["beginner", "expert"], default="beginner")
    p.add_argument("--course-language", choices=["ar", "en"], default="ar")
    p.add_argument("--director-name", default="", help="Name & title of the Engineering Director (user)")
    p.add_argument("--layout", choices=["two_zone", "legacy"], default="two_zone", help="Clean Two-Zone (00_FINAL_DELIVERABLES + _INTERNAL_TEAM_OFFICE) or legacy flat layout")
    p.add_argument("--set-mode", choices=["beginner", "expert"], default="", help="Switch experience_mode on an existing project")
    p.add_argument("--status", action="store_true")
    args = p.parse_args()

    pr = Path(args.project_root)
    check_visible_path(pr)
    m_dir = pr / "_mechatronics"
    cfg = m_dir / "config.toml"
    idx = m_dir / "artifact_index.json"
    rag_md = m_dir / "RAG_INDEX.md"

    if args.status:
        mode = None
        if cfg.exists():
            m = re.search(r'experience_mode\s*=\s*"([^"]+)"', cfg.read_text(encoding="utf-8"))
            if m:
                mode = m.group(1)
        print(json.dumps({
            "initialized": cfg.exists(),
            "config_path": str(cfg),
            "experience_mode": mode,
            "index_exists": idx.exists(),
            "rag_md_exists": rag_md.exists(),
            "learning_journey_exists": (pr / "_Learning_Journey").exists(),
        }, indent=2))
        return

    (m_dir / "custom").mkdir(parents=True, exist_ok=True)
    if args.layout == "two_zone" and not (pr / "00_Chief_Viktor").exists():
        # Clean Two-Zone v5.1.0 File Empire
        for sub in (
            "00_FINAL_DELIVERABLES/01_Reports_EN_AR",
            "00_FINAL_DELIVERABLES/02_Drawings_PrintReady",
            "00_FINAL_DELIVERABLES/03_Native_Pro_Models/MATLAB_Simulink",
            "00_FINAL_DELIVERABLES/03_Native_Pro_Models/SolidWorks_CAD",
            "00_FINAL_DELIVERABLES/03_Native_Pro_Models/Ansys_FEA_CFD",
            "00_FINAL_DELIVERABLES/03_Native_Pro_Models/KiCad_PCB",
            "00_FINAL_DELIVERABLES/03_Native_Pro_Models/LTspice_Analog",
            "00_FINAL_DELIVERABLES/03_Native_Pro_Models/Proteus_Sim",
            "00_FINAL_DELIVERABLES/03_Native_Pro_Models/STM32_Firmware",
            "00_FINAL_DELIVERABLES/03_Native_Pro_Models/RTL_Verilog_Sim",
            "00_FINAL_DELIVERABLES/03_Native_Pro_Models/OS_QEMU_Sim",
            "00_FINAL_DELIVERABLES/03_Native_Pro_Models/Measurements_DAQ",
            "00_FINAL_DELIVERABLES/03_Native_Pro_Models/BIM_Facility_IFC",
            "00_FINAL_DELIVERABLES/03_Native_Pro_Models/MEP_EnergyPlus_Cooling",
            "00_FINAL_DELIVERABLES/04_Release_ZIP",
            "00_FINAL_DELIVERABLES/05_Engineering_Videos_MP4",
            "_INTERNAL_TEAM_OFFICE/War_Room_Logs",
            "_INTERNAL_TEAM_OFFICE/_Brainstorming",
            "_INTERNAL_TEAM_OFFICE/_Learning_Journey",
            "_Assets_Rendered",
        ):
            (pr / sub).mkdir(parents=True, exist_ok=True)
        for folder in AGENT_FOLDERS[:32]:
            (pr / "_INTERNAL_TEAM_OFFICE" / "Agents" / folder / "Work_Notes").mkdir(parents=True, exist_ok=True)
    else:
        for folder in AGENT_FOLDERS:
            (pr / folder).mkdir(parents=True, exist_ok=True)

    # Auto-initialize Permanent Cross-Project Company Brain + Per-Agent Private Memory & Scoped RAG
    try:
        from agent_memory import init_brain, init_project
        init_brain()
        init_project(pr)
    except Exception:
        pass

    active_mode = args.set_mode or args.experience_mode
    created = False
    if not cfg.exists():
        cfg.write_text(default_config(args.project_name, args.domain, active_mode, args.course_language, args.director_name or "Engineering Director"), encoding="utf-8")
        created = True
    elif args.set_mode or args.director_name:
        update_experience_mode(cfg, active_mode, args.course_language, args.director_name)

    if not idx.exists():
        idx.write_text(json.dumps({"version": "2.2.0", "project_name": args.project_name, "artifacts": []}, indent=2), encoding="utf-8")
    if not rag_md.exists():
        rag_md.write_text(f"# RAG_INDEX — {args.project_name}\n\n> Auto-maintained Dual Deliverables & Live RAG Index (`MECHATRONICS-METHOD v2.2.0`).\n\n| Agent | Status | Title | Path | Tags |\n| :--- | :---: | :--- | :--- | :--- |\n", encoding="utf-8")

    reg_path = update_global_registry(pr, args.project_name, args.domain, active_mode)
    print(json.dumps({
        "status": "created" if created else ("mode_updated" if args.set_mode else "existing"),
        "project_root": str(pr.resolve()),
        "experience_mode": active_mode,
        "config_path": str(cfg),
        "artifact_index": str(idx),
        "rag_index_md": str(rag_md),
        "learning_journey_dir": str((pr / "_Learning_Journey").resolve()),
        "global_registry": reg_path,
        "folders_ready": len(AGENT_FOLDERS),
    }, indent=2))


if __name__ == "__main__":
    main()
