#!/usr/bin/env python3
"""Deterministic Runtime Gatekeeper, Pro-Tools-First Hard Lock & 3-Pass Renderer (MECHATRONICS-METHOD v2.5.0).

Executed before ANY agent or workflow runs (and with --verify-deliverables after execution):
1. Reads live project state (WORKFLOW_STATE.json, config.toml, artifact_index.json, roster.toml).
2. Enforces hard upstream sequence gates — emits `HALT: UPSTREAM_GATE_NOT_SATISFIED` (exit 3) if prerequisites are missing.
3. Enforces hard Pro-Tools-First Priority Lock (`--verify-deliverables`) — emits `HALT: PRO_TOOL_BYPASS_DETECTED` (exit 4)
   if SOLIDWORKS / Ansys / MATLAB / LTspice / KiCad native deliverables were silently bypassed with FreeCAD or analytical Python scripts.
4. Renders the exact live execution brief + Mandatory 3-Pass Pre-Output Self-Verification Checklist.
"""
from __future__ import annotations

import argparse
import json
import sys
import tomllib
from pathlib import Path

from session_state import check_pro_tool_lock, load_or_init_state


def _find_node(roster: dict, skill_id: str) -> dict | None:
    for group in ("agents", "workflows"):
        for node in roster.get(group, []):
            if node.get("id") == skill_id:
                return node
    return None


def main() -> None:
    p = argparse.ArgumentParser(description="Deterministic Sequence Gatekeeper & Pro-Tool Lock (v2.5.0)")
    p.add_argument("--project-root", required=True)
    p.add_argument("--skill", required=True, help="Skill ID (e.g., mechatronics-agent-cad, mechatronics-agent-fea)")
    p.add_argument("--verify-deliverables", action="store_true", help="Enforce Pro-Tools-First native deliverable lock for this skill")
    p.add_argument("--user-approved-fallback", action="store_true", help="Allow Tier 2 fallback ONLY when user explicitly approved")
    p.add_argument("--force-override", action="store_true", help="Allow upstream gate bypass only when explicitly approved")
    args = p.parse_args()

    pr = Path(args.project_root).resolve()

    if args.verify_deliverables:
        lock_res = check_pro_tool_lock(pr, skill_filter=args.skill)
        if lock_res["status"] == "BYPASS_DETECTED" and not args.user_approved_fallback:
            print(json.dumps({
                "status": "HALT",
                "reason": "PRO_TOOL_BYPASS_DETECTED",
                "skill": args.skill,
                "violations": lock_res["violations"],
                "action_required": "Delete the unauthorized workaround files and re-run natively in the locked Tier 1 Pro tool (SOLIDWORKS / Ansys / MATLAB / LTspice / KiCad) — OR obtain explicit user permission before using a Tier 2 fallback.",
            }, indent=2, ensure_ascii=False), file=sys.stderr)
            sys.exit(4)
        print(json.dumps({
            "status": "PRO_TOOL_LOCK_VERIFIED",
            "skill": args.skill,
            "checked": lock_res["checked"],
            "fallback_approved": args.user_approved_fallback,
        }, indent=2, ensure_ascii=False))
        return

    scripts_dir = Path(__file__).resolve().parent
    roster_path = scripts_dir.parent / "roster.toml"
    roster = tomllib.loads(roster_path.read_text(encoding="utf-8"))

    node = _find_node(roster, args.skill)
    state = load_or_init_state(pr)
    completed = set(state.get("completed_stages", []))

    upstream = node.get("upstream_owners", []) if node else []
    downstream = node.get("downstream_mandatory", []) if node else []

    required_upstream = [u for u in upstream if u != "user"]
    missing_upstream = [u for u in required_upstream if u not in completed]

    bootstrap_ids = {
        "mechatronics", "mechatronics-setup", "mechatronics-agent-chief",
        "mechatronics-agent-research", "mechatronics-agent-standards",
        "mechatronics-v-model", "mechatronics-brainstorm",
    }
    if required_upstream and len(missing_upstream) == len(required_upstream) and args.skill not in bootstrap_ids and not args.force_override:
        print(json.dumps({
            "status": "HALT",
            "reason": "UPSTREAM_GATE_NOT_SATISFIED",
            "requested_skill": args.skill,
            "missing_upstream_owners": missing_upstream,
            "completed_stages": sorted(completed),
            "action_required": f"Complete at least one upstream owner first ({', '.join(missing_upstream)}) and save its verified deliverable before invoking {args.skill}.",
        }, indent=2, ensure_ascii=False), file=sys.stderr)
        sys.exit(3)

    exp_mode = state.get("experience_mode", "beginner")
    brief = {
        "status": "GATE_PASS",
        "skill": args.skill,
        "project_name": state["project_name"],
        "project_root": state["project_root"],
        "experience_mode": exp_mode,
        "pro_tool_priority_lock": "ENABLED (Tier 1 Pro Desktop Mandatory: SOLIDWORKS / Ansys / MATLAB / LTspice / KiCad / STM32 — ZERO silent fallback to FreeCAD or analytical Python scripts!)",
        "upstream_owners": upstream,
        "downstream_mandatory": downstream,
        "completed_stages": sorted(completed),
        "last_lesson": state.get("last_lesson", "none"),
        "mandatory_3_pass_self_check": [
            "PASS 1 (Sequence & Pro-Tool Lock): Verified upstream deliverables exist on disk; used locked Tier 1 Pro tool natively (ZERO silent fallback to FreeCAD or analytical Python scripts); ran render_skill.py --verify-deliverables.",
            f"PASS 2 (Mode & Tool Folders): Enforced experience_mode='{exp_mode}' (if beginner -> 6-part course lesson saved in _Learning_Journey/) AND saved native tool files in MATLAB_Simulink/ | SolidWorks_CAD/ | Ansys_FEA_CFD/ | KiCad_PCB/ | LTspice_Analog/ | STM32_Firmware/ + 300-600 DPI renders in _Assets_Rendered/.",
            "PASS 3 (Persistence & Continuity): Registered all new files via artifact_index.py AND updated live state via session_state.py --checkpoint so the next chat/account resumes with ZERO prompts.",
        ],
    }
    print(json.dumps(brief, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
