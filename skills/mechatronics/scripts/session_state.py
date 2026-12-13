#!/usr/bin/env python3
"""Zero-Prompt Auto-Boot & Live Workflow State Machine (MECHATRONICS-METHOD v2.4.0).

Maintains deterministic on-disk state in <ProjectRoot>/_mechatronics/WORKFLOW_STATE.json
and human-readable <ProjectRoot>/_mechatronics/STATE.md so ANY new chat on ANY account
automatically resumes the exact active project, stage, lesson, and experience_mode with
ZERO manual copy-paste prompts.
"""
from __future__ import annotations

import argparse
import datetime
import json
import re
from pathlib import Path
from typing import Any

GLOBAL_REGISTRY = Path(r"D:\Workspace_Data\GLOBAL_RAG_REGISTRY.json")


def _now_utc() -> str:
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def _read_experience_mode(pr: Path) -> str:
    cfg = pr / "_mechatronics" / "config.toml"
    if cfg.exists():
        m = re.search(r'experience_mode\s*=\s*"([^"]+)"', cfg.read_text(encoding="utf-8"))
        if m:
            return m.group(1)
    return "beginner"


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
    data = json.loads(GLOBAL_REGISTRY.read_text(encoding="utf-8")) if GLOBAL_REGISTRY.exists() else {"version": "2.4.0", "projects": []}
    data["version"] = "2.4.0"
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

> Auto-maintained by `session_state.py` (`MECHATRONICS-METHOD v2.4.0`). Read automatically on Turn 1 of ANY chat on ANY account — **Zero manual resume prompts required.**

- **Project Root:** `{pr.resolve()}`
- **Experience Mode:** `{state.get('experience_mode', 'beginner')}`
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
            "version": "2.4.0",
            "project_name": pr.name,
            "project_root": str(pr.resolve()),
            "experience_mode": exp_mode,
            "completed_stages": completed,
            "last_completed_stage": completed[-1] if completed else "none",
            "next_mandatory_agent": "mechatronics-agent-chief" if not completed else "mechatronics-agent-power",
            "pending_decision": "None",
        }

    state["version"] = "2.4.0"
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
    return {
        "pass_1_state_and_files": "PASS" if not missing_files else "FAIL",
        "missing_indexed_files": missing_files,
        "pass_2_rules_and_folders": "PASS" if not missing_dirs else "WARN",
        "missing_tool_dirs": missing_dirs,
        "experience_mode": state["experience_mode"],
        "pass_3_continuity_ready": "PASS" if (pr / "_mechatronics" / "WORKFLOW_STATE.json").exists() and (pr / "_mechatronics" / "RAG_INDEX.md").exists() else "WARN",
        "next_mandatory_agent": state.get("next_mandatory_agent"),
        "last_lesson": state.get("last_lesson"),
        "indexed_deliverables": len(artifacts),
    }


def main() -> None:
    p = argparse.ArgumentParser(description="Zero-Prompt Auto-Boot & Live Workflow State Machine (v2.4.0)")
    p.add_argument("--project-root", default="", help="Project root (auto-detected from GLOBAL_RAG_REGISTRY if omitted)")
    p.add_argument("--auto-boot", action="store_true", help="Zero-prompt auto-discovery & state summary for Turn 1")
    p.add_argument("--checkpoint", action="store_true", help="Save stage checkpoint to WORKFLOW_STATE.json & STATE.md")
    p.add_argument("--stage", default="", help="Stage/agent ID just completed")
    p.add_argument("--next-agent", default="", help="Next mandatory agent/workflow ID")
    p.add_argument("--pending", default="None", help="Pending user decision or note")
    p.add_argument("--verify-3pass", action="store_true", help="Run 3-Pass Mandatory Self-Verification")
    args = p.parse_args()

    pr = Path(args.project_root) if args.project_root else _find_active_project()
    if not pr or not pr.exists():
        print(json.dumps({"status": "NO_ACTIVE_PROJECT", "message": "No active project found in GLOBAL_RAG_REGISTRY.json. Ask user for project name & visible folder."}, indent=2))
        return

    state = load_or_init_state(pr)

    if args.checkpoint:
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

    # Default / --auto-boot
    write_state_files(pr, state)
    boot_payload = {
        "status": "AUTO_RESUMED",
        "project_name": state["project_name"],
        "project_root": state["project_root"],
        "experience_mode": state["experience_mode"],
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
