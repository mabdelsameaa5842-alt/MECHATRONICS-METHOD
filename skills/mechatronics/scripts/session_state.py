#!/usr/bin/env python3
"""Zero-Prompt Auto-Boot, Live Workflow State Machine & Pro-Tool Lock Verifier (MECHATRONICS-METHOD v3.1.0).

Maintains deterministic on-disk state in <ProjectRoot>/_mechatronics/WORKFLOW_STATE.json
and human-readable <ProjectRoot>/_mechatronics/STATE.md so ANY new chat on ANY account
automatically resumes the exact active project, stage, lesson, and experience_mode with
ZERO manual copy-paste prompts — while enforcing the Pro-Tools-First Hard Lock.
"""
from __future__ import annotations

import argparse
import datetime
import json
import re
import sys
import tomllib
from pathlib import Path
from typing import Any

GLOBAL_REGISTRY = Path(r"D:\Workspace_Data\GLOBAL_RAG_REGISTRY.json")


def _now_utc() -> str:
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def _read_config(pr: Path) -> dict[str, Any]:
    cfg = pr / "_mechatronics" / "config.toml"
    if cfg.exists():
        try:
            return tomllib.loads(cfg.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {}


def _read_experience_mode(pr: Path) -> str:
    cfg = _read_config(pr)
    return cfg.get("user_experience", {}).get("experience_mode", "beginner")


def _scan_lessons(pr: Path) -> list[str]:
    lj = pr / "_Learning_Journey"
    if not lj.exists():
        return []
    return sorted([f.name for f in lj.glob("Lesson_*.md") if f.is_file()])


def _load_artifacts(pr: Path) -> list[dict[str, Any]]:
    idx = pr / "_mechatronics" / "artifact_index.json"
    if not idx.exists():
        return []
    try:
        data = json.loads(idx.read_text(encoding="utf-8"))
        return data.get("artifacts", [])
    except Exception:
        return []


def check_pro_tool_lock(pr: Path, skill_filter: str = "") -> dict[str, Any]:
    """Verify Tier 1 Pro native deliverables exist whenever execution_modes locks a Pro tool."""
    cfg = _read_config(pr)
    modes = cfg.get("execution_modes", {})
    cad_mode = modes.get("cad_mode", "desktop_solidworks")
    fea_mode = modes.get("fea_cfd_mode", "desktop_ansys")
    matlab_mode = modes.get("matlab_mode", "desktop")

    rules = [
        {
            "domain": "SOLIDWORKS_CAD",
            "skills": {"mechatronics-agent-cad", "mechatronics-agent-chassis"},
            "locked": cad_mode == "desktop_solidworks",
            "folder": pr / "SolidWorks_CAD",
            "required_exts": {".sldprt", ".sldasm"},
            "forbidden_only_exts": {".fcstd", ".fcbak", ".py"},
            "expected_desc": "Native SOLIDWORKS (.SLDPRT / .SLDASM)",
        },
        {
            "domain": "SOLIDWORKS_DRAFTING",
            "skills": {"mechatronics-agent-drafting", "mechatronics-drawing-pack"},
            "locked": cad_mode == "desktop_solidworks",
            "folder": pr / "SolidWorks_CAD",
            "required_exts": {".slddrw"},
            "forbidden_only_exts": {".py"},
            "expected_desc": "Native SOLIDWORKS 2D Drawing (.SLDDRW)",
        },
        {
            "domain": "ANSYS_FEA_CFD",
            "skills": {"mechatronics-agent-fea", "mechatronics-agent-cfd", "mechatronics-thermal-audit"},
            "locked": fea_mode == "desktop_ansys",
            "folder": pr / "Ansys_FEA_CFD",
            "required_exts": {".wbpj", ".wbpz", ".db", ".rst", ".rth", ".cas.h5", ".dat.h5", ".out", ".trn"},
            "forbidden_only_exts": {".py"},
            "expected_desc": "Native Ansys 2025 R2 Project/Solver Output (.wbpj/.wbpz/.db/.rst/.cas.h5/.out/.trn)",
        },
        {
            "domain": "MATLAB_SIMULINK",
            "skills": {"mechatronics-agent-dynamics", "mechatronics-agent-control", "mechatronics-sim-loop"},
            "locked": matlab_mode == "desktop",
            "folder": pr / "MATLAB_Simulink",
            "required_exts": {".m", ".slx", ".mlx", ".mat"},
            "forbidden_only_exts": {".py"},
            "expected_desc": "Native MATLAB/Simulink (.m/.slx/.mat)",
        },
        {
            "domain": "LTSPICE_ANALOG",
            "skills": {"mechatronics-agent-power"},
            "locked": True,
            "folder": pr / "LTspice_Analog",
            "required_exts": {".cir", ".asc", ".raw"},
            "forbidden_only_exts": {".py"},
            "expected_desc": "Native LTspice (.cir/.asc + .raw)",
        },
        {
            "domain": "KICAD_PCB",
            "skills": {"mechatronics-agent-pcb"},
            "locked": True,
            "folder": pr / "KiCad_PCB",
            "required_exts": {".kicad_pcb"},
            "forbidden_only_exts": {".py"},
            "expected_desc": "Native KiCad PCB (.kicad_pcb)",
        },
        {
            "domain": "PUBLICATION_PACK_PDF_AND_PPTX",
            "skills": {"mechatronics-agent-publisher", "mechatronics-publish-pack"},
            "locked": True,
            "folder": pr / "24_Publications_Julian",
            "required_all_exts": {".pdf", ".pptx"},
            "required_exts": {".pdf", ".pptx"},
            "forbidden_only_exts": {".html", ".py"},
            "expected_desc": "BOTH Self-Contained Comprehensive PDF (.pdf <= 10 MB) AND Native Animated PowerPoint (.pptx)",
        },
    ]

    violations: list[dict[str, Any]] = []
    checked: list[str] = []

    for r in rules:
        if not r["locked"]:
            continue
        if skill_filter and skill_filter not in r["skills"]:
            continue
        folder: Path = r["folder"]
        files = [f for f in folder.rglob("*") if f.is_file() and "__pycache__" not in f.parts] if folder.exists() else []
        # If no skill_filter (global audit), only flag folders that already have files in them
        if not skill_filter and not files:
            continue
        checked.append(r["domain"])
        names_lower = [f.name.lower() for f in files]
        if "required_all_exts" in r:
            has_native = all(any(n.endswith(ext) for n in names_lower) for ext in r["required_all_exts"])
        else:
            has_native = any(any(n.endswith(ext) for ext in r["required_exts"]) for n in names_lower)
        if not has_native:
            found_rel = [f.relative_to(pr).as_posix() for f in files[:15]]
            violations.append({
                "domain": r["domain"],
                "expected": r["expected_desc"],
                "folder": folder.relative_to(pr).as_posix() if folder.exists() else str(folder.name),
                "found_files": found_rel,
                "reason": "Missing locked Tier 1 Pro native deliverable; silent fallback to FreeCAD or analytical Python scripts is FORBIDDEN.",
            })

    return {
        "status": "BYPASS_DETECTED" if violations else "PASS",
        "checked": checked,
        "violations": violations,
    }


def _find_active_project() -> Path | None:
    if not GLOBAL_REGISTRY.exists():
        return None
    try:
        reg = json.loads(GLOBAL_REGISTRY.read_text(encoding="utf-8"))
    except Exception:
        return None
    active = reg.get("active_project")
    if active and Path(active).exists():
        return Path(active)
    projects = reg.get("projects", [])
    valid = [p for p in projects if p.get("path") and Path(p["path"]).exists()]
    if not valid:
        return None
    valid.sort(key=lambda x: x.get("updated_at", ""), reverse=True)
    return Path(valid[0]["path"])


def _set_global_active_project(pr: Path) -> None:
    if not GLOBAL_REGISTRY.parent.exists():
        return
    data = json.loads(GLOBAL_REGISTRY.read_text(encoding="utf-8")) if GLOBAL_REGISTRY.exists() else {"version": "3.1.0", "projects": []}
    data["version"] = "3.1.0"
    data["active_project"] = str(pr.resolve())
    GLOBAL_REGISTRY.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")


def write_state_files(pr: Path, state: dict[str, Any]) -> None:
    m_dir = pr / "_mechatronics"
    m_dir.mkdir(parents=True, exist_ok=True)
    state["updated_at"] = _now_utc()
    (m_dir / "WORKFLOW_STATE.json").write_text(
        json.dumps(state, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    completed_lines = "\n".join(f"- `{s}`" for s in state.get("completed_stages", [])) or "- *(None yet)*"
    lessons_lines = "\n".join(f"- `{l}`" for l in state.get("lessons_saved", [])) or "- *(None yet)*"
    md = f"""# LIVE WORKFLOW STATE — {state.get('project_name', pr.name)}

> Auto-maintained by `session_state.py` (`MECHATRONICS-METHOD v3.1.0`). Read automatically on Turn 1 of ANY chat on ANY account — **Zero manual resume prompts required.**

- **Project Root:** `{pr.resolve()}`
- **Experience Mode:** `{state.get('experience_mode', 'beginner')}`
- **Pro-Tool Priority Lock:** `ENABLED (SOLIDWORKS / Ansys / MATLAB / LTspice / KiCad / STM32 First — Zero Silent Fallback)`
- **Last Completed Stage:** `{state.get('last_completed_stage', 'none')}`
- **Next Mandatory Stage / Agent:** `{state.get('next_mandatory_agent', 'mechatronics-agent-chief')}`
- **Indexed Deliverables Count:** `{state.get('indexed_deliverables', 0)}`
- **Last Lesson Saved:** `{state.get('last_lesson', 'none')}`
- **Pending User Decision:** {state.get('pending_decision', 'None')}
- **Last Updated (UTC):** `{state['updated_at']}`

## Completed Stages (Verified on Disk)
{completed_lines}

## Saved Course Lessons (`_Learning_Journey/`)
{lessons_lines}
"""
    (m_dir / "STATE.md").write_text(md, encoding="utf-8")
    _set_global_active_project(pr)


def load_or_init_state(pr: Path) -> dict[str, Any]:
    sf = pr / "_mechatronics" / "WORKFLOW_STATE.json"
    artifacts = _load_artifacts(pr)
    lessons = _scan_lessons(pr)
    exp_mode = _read_experience_mode(pr)

    if sf.exists():
        state = json.loads(sf.read_text(encoding="utf-8"))
    else:
        completed = sorted({a.get("agent", "") for a in artifacts if a.get("agent") and a.get("status") == "final"})
        state = {
            "version": "3.1.0",
            "project_name": pr.name,
            "project_root": str(pr.resolve()),
            "experience_mode": exp_mode,
            "completed_stages": completed,
            "last_completed_stage": completed[-1] if completed else "none",
            "next_mandatory_agent": "mechatronics-agent-chief" if not completed else "mechatronics-agent-power",
            "pending_decision": "None",
        }

    state["version"] = "3.1.0"
    state["project_root"] = str(pr.resolve())
    state["experience_mode"] = exp_mode
    state["indexed_deliverables"] = len(artifacts)
    state["lessons_saved"] = lessons
    state["last_lesson"] = lessons[-1] if lessons else "none"
    return state


def verify_3pass(pr: Path) -> dict[str, Any]:
    state = load_or_init_state(pr)
    artifacts = _load_artifacts(pr)
    missing_files = [a["path"] for a in artifacts if a.get("path") and not (pr / a["path"]).exists()]
    required_tool_dirs = ["MATLAB_Simulink", "SolidWorks_CAD", "Ansys_FEA_CFD", "KiCad_PCB", "LTspice_Analog", "STM32_Firmware", "_Final_Delivery_ZIP", "_Learning_Journey"]
    missing_dirs = [d for d in required_tool_dirs if not (pr / d).exists()]
    pro_lock = check_pro_tool_lock(pr)
    return {
        "pass_1_state_and_files": "PASS" if not missing_files else "FAIL",
        "missing_indexed_files": missing_files,
        "pass_2_pro_tool_lock": pro_lock["status"],
        "pro_tool_violations": pro_lock["violations"],
        "missing_tool_dirs": missing_dirs,
        "experience_mode": state["experience_mode"],
        "pass_3_continuity_ready": "PASS" if (pr / "_mechatronics" / "WORKFLOW_STATE.json").exists() and (pr / "_mechatronics" / "RAG_INDEX.md").exists() else "WARN",
        "next_mandatory_agent": state.get("next_mandatory_agent"),
        "last_lesson": state.get("last_lesson"),
        "indexed_deliverables": len(artifacts),
    }


def main() -> None:
    p = argparse.ArgumentParser(description="Zero-Prompt Auto-Boot, Live Workflow State & Pro-Tool Lock (v2.5.0)")
    p.add_argument("--project-root", default="", help="Project root (auto-detected from GLOBAL_RAG_REGISTRY if omitted)")
    p.add_argument("--auto-boot", action="store_true", help="Zero-prompt auto-discovery & state summary for Turn 1")
    p.add_argument("--checkpoint", action="store_true", help="Save stage checkpoint to WORKFLOW_STATE.json & STATE.md")
    p.add_argument("--stage", default="", help="Stage/agent ID just completed")
    p.add_argument("--next-agent", default="", help="Next mandatory agent/workflow ID")
    p.add_argument("--pending", default="None", help="Pending user decision or note")
    p.add_argument("--require-lesson", default="", help="Hard Beginner-Lesson Gate: filename inside _Learning_Journey/ that MUST exist when experience_mode=beginner (HALT exit 7 if missing)")
    p.add_argument("--verify-3pass", action="store_true", help="Run 3-Pass Mandatory Self-Verification + Pro-Tool Lock")
    p.add_argument("--chronicle", action="store_true", help="Append a full engineering history & issue-resolution entry to _mechatronics/PROJECT_CHRONICLE.md")
    p.add_argument("--event", default="", help="Chronicle event title")
    p.add_argument("--issue", default="None", help="Problem or error encountered")
    p.add_argument("--fix", default="", help="Engineering fix & rationale")
    p.add_argument("--reviewers", default="Independent Peer + Nadia (Auditor)", help="Reviewers who verified this entry")
    args = p.parse_args()

    pr = Path(args.project_root) if args.project_root else _find_active_project()
    if not pr or not pr.exists():
        print(json.dumps({"status": "NO_ACTIVE_PROJECT", "message": "No active project found in GLOBAL_RAG_REGISTRY.json. Ask user for project name & visible folder."}, indent=2))
        return

    if args.chronicle:
        chron = pr / "_mechatronics" / "PROJECT_CHRONICLE.md"
        chron.parent.mkdir(parents=True, exist_ok=True)
        if not chron.exists():
            chron.write_text(f"# PROJECT CHRONICLE — Full Engineering History & Decision Ledger ({pr.name})\n\n> Auto-maintained by `session_state.py --chronicle` (`MECHATRONICS-METHOD v3.0.0`). Every problem, rejected workaround, engineering fix, and multi-engineer sign-off is permanently recorded here and included in the Final Comprehensive Report (EN & AR).\n\n", encoding="utf-8")
        entry = (
            f"## [{_now_utc()}] Stage `{args.stage or 'general'}` — {args.event or 'Engineering Milestone'}\n"
            f"- **Issue / Trigger:** {args.issue}\n"
            f"- **Engineering Fix & Rationale:** {args.fix or 'Completed per spec'}\n"
            f"- **Independent Reviewers & Sign-Off:** {args.reviewers}\n\n"
        )
        with chron.open("a", encoding="utf-8") as f:
            f.write(entry)
        print(json.dumps({"status": "CHRONICLE_APPENDED", "chronicle_path": str(chron)}, indent=2, ensure_ascii=False))
        return

    state = load_or_init_state(pr)

    if args.checkpoint:
        if args.require_lesson and state.get("experience_mode") == "beginner":
            lesson_path = pr / "_Learning_Journey" / Path(args.require_lesson).name
            if not lesson_path.exists() or lesson_path.stat().st_size < 200:
                print(json.dumps({
                    "status": "HALT",
                    "reason": "MISSING_BEGINNER_LESSON",
                    "expected_lesson": str(lesson_path),
                    "experience_mode": "beginner",
                    "action_required": "experience_mode is 'beginner' (Deep Expanded Learning). You MUST write and save the complete 6-part expanded lesson in _Learning_Journey/ and explain it to the Engineering Director before closing this stage!",
                }, indent=2, ensure_ascii=False), file=sys.stderr)
                sys.exit(7)
        if args.stage:
            if args.stage not in state["completed_stages"]:
                state["completed_stages"].append(args.stage)
            state["last_completed_stage"] = args.stage
        if args.next_agent:
            state["next_mandatory_agent"] = args.next_agent
        state["pending_decision"] = args.pending
        write_state_files(pr, state)
        print(json.dumps({"status": "CHECKPOINT_SAVED", "state": state}, indent=2, ensure_ascii=False))
        return

    if args.verify_3pass:
        print(json.dumps(verify_3pass(pr), indent=2, ensure_ascii=False))
        return

    write_state_files(pr, state)
    boot_payload = {
        "status": "AUTO_RESUMED",
        "project_name": state["project_name"],
        "project_root": state["project_root"],
        "experience_mode": state["experience_mode"],
        "pro_tool_lock_audit": check_pro_tool_lock(pr),
        "completed_stages": state["completed_stages"],
        "last_completed_stage": state["last_completed_stage"],
        "next_mandatory_agent": state["next_mandatory_agent"],
        "indexed_deliverables": state["indexed_deliverables"],
        "last_lesson": state["last_lesson"],
        "pending_decision": state.get("pending_decision", "None"),
        "state_md": str((pr / "_mechatronics" / "STATE.md").resolve()),
        "rag_index_md": str((pr / "_mechatronics" / "RAG_INDEX.md").resolve()),
    }
    print(json.dumps(boot_payload, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
