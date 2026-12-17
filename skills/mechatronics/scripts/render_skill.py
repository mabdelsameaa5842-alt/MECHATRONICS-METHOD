#!/usr/bin/env python3
"""Live Deterministic Runtime Compiler, Interconnection Injector & Hard Gatekeeper (MECHATRONICS-METHOD v4.0.0).

Executed before ANY specialist or workflow runs (`--require-version 4`), and with `--verify-deliverables` after execution:
1. Enforces `--require-version` lock so stale cached instructions halt immediately.
2. Enforces hard upstream sequence gates (`HALT: UPSTREAM_GATE_NOT_SATISFIED`, exit 3).
3. Enforces hard Pro-Tools-First Lock (`--verify-deliverables` -> `HALT: PRO_TOOL_BYPASS_DETECTED`, exit 4).
4. Dynamically compiles & injects the LIVE execution brief:
   - Engineering Director identity (`lead_engineer_name`) addressed in chat & credited in formal reports.
   - Mandatory Chat Speaker Prefix (`Icon + Name`, required in chat / strictly forbidden in PDF & PPTX).
   - Full-Employee Workflow Contract (Pro Tool -> Julian Stage Report -> Visual `read_file` & Peer QA -> Packaged ZIP).
   - Live Upstream Handoff Files (`artifact_index.json` + `USER_INPUT_ASSETS.json`).
   - Full 6-Part Expanded Learning Mode Contract + exact `next_lesson_file` whenever `experience_mode == "beginner"`.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import tomllib
from pathlib import Path

from agent_memory import AGENT_MAP, recall_agent
from detect_mcp_env import scan as scan_mcp_env
from session_state import check_pro_tool_lock, load_or_init_state

RENDERER_VERSION = 8

AGENT_ICONS = {
    "mechatronics-agent-chief": "🏗️",
    "mechatronics-agent-research": "🔬",
    "mechatronics-agent-standards": "📜",
    "mechatronics-agent-chassis": "🏎️",
    "mechatronics-agent-dynamics": "⚙️",
    "mechatronics-agent-control": "🎛️",
    "mechatronics-agent-robotics": "🤖",
    "mechatronics-agent-estimation": "📡",
    "mechatronics-agent-autonomy": "👁️‍🗨️",
    "mechatronics-agent-powertrain": "⚡",
    "mechatronics-agent-power": "🔋",
    "mechatronics-agent-pcb": "🟩",
    "mechatronics-agent-harness": "🔌",
    "mechatronics-agent-cad": "📐",
    "mechatronics-agent-fea": "🔥",
    "mechatronics-agent-cfd": "💨",
    "mechatronics-agent-drafting": "🖨️",
    "mechatronics-agent-firmware": "💻",
    "mechatronics-agent-plc": "🏭",
    "mechatronics-agent-hil": "🧪",
    "mechatronics-agent-safety": "⛑️",
    "mechatronics-agent-commissioning": "🔧",
    "mechatronics-agent-telemetry": "📊",
    "mechatronics-agent-dfm": "📦",
    "mechatronics-agent-publisher": "🎨",
    "mechatronics-agent-qa-visual": "👁️",
    "mechatronics-agent-auditor": "🛡️",
    "mechatronics-agent-voice-brief": "🎙️",
    "mechatronics-agent-bim": "🏛️",
    "mechatronics-agent-mep-hvac": "❄️",
    "mechatronics-agent-facility-tco": "💰",
    "mechatronics-agent-video-capture": "🎬",
    "mechatronics-agent-dispatcher": "🧭",
    "mechatronics-agent-civil-infra": "🗺️",
    "mechatronics-agent-structural-civil": "🏗️",
    "mechatronics-agent-bim-clash": "🔎",
    "mechatronics-agent-archviz": "🎨",
    "mechatronics-agent-inventor-plm": "⚙️",
    "mechatronics-agent-document-control": "🗂️",
    "mechatronics-agent-production-lines": "🏭",
    "mechatronics-agent-tool-doctor": "🩺",
}


def _find_node(roster: dict, skill_id: str) -> dict | None:
    for group in ("agents", "workflows"):
        for node in roster.get(group, []):
            if node.get("id") == skill_id:
                return node
    return None


def _read_director_name(pr: Path) -> str:
    cfg = pr / "_mechatronics" / "config.toml"
    if cfg.exists():
        try:
            data = tomllib.loads(cfg.read_text(encoding="utf-8"))
            dn = data.get("user_experience", {}).get("lead_engineer_name", "")
            if dn:
                return dn
        except Exception:
            pass
    return "Engineering Director (ask user for their preferred name if not set in config.toml)"


def _collect_upstream_handoff(pr: Path, upstream_ids: list[str]) -> dict:
    idx = pr / "_mechatronics" / "artifact_index.json"
    matched: list[str] = []
    if idx.exists():
        try:
            arts = json.loads(idx.read_text(encoding="utf-8")).get("artifacts", [])
            for a in arts:
                if a.get("agent") in upstream_ids and a.get("path"):
                    matched.append(a["path"])
        except Exception:
            pass
    user_assets_path = pr / "_mechatronics" / "USER_INPUT_ASSETS.json"
    user_assets = []
    if user_assets_path.exists():
        try:
            user_assets = json.loads(user_assets_path.read_text(encoding="utf-8")).get("cad_assets", [])
        except Exception:
            pass
    return {
        "upstream_verified_files": matched[:20],
        "user_real_cad_assets": user_assets,
    }


def _read_persona_dna(scripts_dir: Path, agent_name: str) -> str:
    dna_file = scripts_dir.parent / "references" / "specialist_personas_dna.md"
    if dna_file.exists() and agent_name:
        key = f"**{agent_name}**"
        for line in dna_file.read_text(encoding="utf-8").splitlines():
            if key in line:
                return line.strip()
    return "Distinct quantitative engineering specialist — enforce domain physics red lines and resist artificial consensus."


def _next_lesson_filename(lessons: list[str], skill_id: str) -> str:
    max_num = 0
    for l in lessons:
        m = re.match(r"Lesson_(\d+)_", l)
        if m:
            max_num = max(max_num, int(m.group(1)))
    short = skill_id.replace("mechatronics-agent-", "").replace("mechatronics-", "").replace("-", "_").title()
    return f"_Learning_Journey/Lesson_{max_num + 1:02d}_{short}.md"


def main() -> None:
    p = argparse.ArgumentParser(description="Live Runtime Compiler & Hard Gatekeeper (MECHATRONICS v4.0.0)")
    p.add_argument("--project-root", required=True)
    p.add_argument("--skill", required=True, help="Skill ID (e.g., mechatronics-agent-cad, mechatronics-agent-fea)")
    p.add_argument("--require-version", type=int, default=0, help="Require minimum renderer version (e.g., 4)")
    p.add_argument("--verify-deliverables", action="store_true", help="Enforce Pro-Tools-First native deliverable lock for this skill")
    p.add_argument("--user-approved-fallback", action="store_true", help="Allow Tier 2 fallback ONLY when user explicitly approved")
    p.add_argument("--force-override", action="store_true", help="Allow upstream gate bypass only when explicitly approved")
    args = p.parse_args()

    if args.require_version > RENDERER_VERSION:
        print(json.dumps({
            "status": "HALT",
            "reason": "STALE_RENDERER_VERSION",
            "required": args.require_version,
            "installed": RENDERER_VERSION,
            "action_required": "Update MECHATRONICS-METHOD skills before running this workflow.",
        }, indent=2), file=sys.stderr)
        sys.exit(2)

    pr = Path(args.project_root).resolve()

    if args.verify_deliverables:
        lock_res = check_pro_tool_lock(pr, skill_filter=args.skill)
        if lock_res["status"] == "BYPASS_DETECTED" and not args.user_approved_fallback:
            print(json.dumps({
                "status": "HALT",
                "reason": "PRO_TOOL_BYPASS_DETECTED",
                "skill": args.skill,
                "violations": lock_res["violations"],
                "action_required": "Delete unauthorized workaround files and re-run natively in the locked Tier 1 Pro tool (SOLIDWORKS / Ansys / MATLAB / LTspice / KiCad) — OR obtain explicit user permission before using a Tier 2 fallback.",
            }, indent=2, ensure_ascii=False), file=sys.stderr)
            sys.exit(4)
        print(json.dumps({
            "status": "PRO_TOOL_LOCK_VERIFIED",
            "renderer_version": RENDERER_VERSION,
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
        "mechatronics-agent-dispatcher", "mechatronics-agent-tool-doctor",
        "mechatronics-auto-dispatch",
    }

    # Universal Pro-Tool Missing/Fault Halt Gate (v7.0.0 — Exit Code 8 -> Escalate to Adel)
    if args.skill in {"mechatronics-agent-production-lines", "mechatronics-production-line-studio"} and not args.force_override:
        env_scan = scan_mcp_env()
        missing_pl = env_scan.get("production_line_gate_tools", {}).get("missing", [])
        if missing_pl:
            print(json.dumps({
                "status": "HALT",
                "reason": "PRO_TOOL_MISSING_OR_FAULT",
                "requested_skill": args.skill,
                "missing_required_pro_tools": missing_pl,
                "escalate_to": "mechatronics-agent-tool-doctor (🩺 Adel)",
                "action_required": "HALTED BY v7.0.0 LAW: Refuse to start production-line execution until missing Pro tools are installed or Engineering Director explicitly approves --force-override. Invoke Adel to emit TOOL_FAULT_DIAGNOSTIC_REPORT.md with official download links.",
            }, indent=2, ensure_ascii=False), file=sys.stderr)
            sys.exit(8)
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
    director_name = _read_director_name(pr)
    icon = AGENT_ICONS.get(args.skill, "⚙️")
    agent_name = node.get("name", args.skill) if node else args.skill
    agent_title = node.get("title", "Mechatronics Specialist") if node else "Mechatronics Specialist"
    next_lesson = _next_lesson_filename(state.get("lessons_saved", []), args.skill)

    agent_brain_context = None
    if args.skill in AGENT_MAP:
        try:
            agent_brain_context = recall_agent(pr, args.skill)
            agent_brain_context["mandatory_self_learning_commands"] = {
                "log_project_memory": f'python "{{skill-root}}/../mechatronics/scripts/agent_memory.py" --log --project-root "{pr}" --agent "{args.skill}" --kind <decision|clash|mutation|pitfall> --text "<concise technical takeaway>"',
                "distill_permanent_career_brain": f'python "{{skill-root}}/../mechatronics/scripts/agent_memory.py" --distill-career --agent "{args.skill}" --project "{pr.name}" --lesson "<reusable engineering insight>" --playbook "<reusable formula/snippet/rule>"',
            }
        except Exception:
            agent_brain_context = None

    brief = {
        "status": "GATE_PASS",
        "renderer_version": RENDERER_VERSION,
        "skill": args.skill,
        "project_name": state["project_name"],
        "project_root": state["project_root"],
        "engineering_director": director_name,
        "chat_speaker_prefix": f"{icon} **{agent_name} ({agent_title}):**  [MANDATORY IN LIVE CHAT — STRICTLY FORBIDDEN IN PDF/PPTX REPORTS!]",
        "employee_workflow_contract": [
            f"1. Report directly to {director_name} as a dedicated specialist employee.",
            "2. Execute real Tier-1 Pro tool work (SOLIDWORKS/Ansys/MATLAB/LTspice/KiCad/STM32/Proteus/Icarus Verilog/QEMU/AutoCAD/3dsMax/Robot/EnergyPlus — ZERO silent fallback; assert every SOLIDWORKS feature + CloseDoc()).",
            "3. Hand verified numbers & 300-600 DPI renders to Julian (/mechatronics-agent-publisher) per Executive_Benchmarks & visual_identity_spec.md.",
            "4. Visually inspect EVERY rendered PNG/contact sheet via read_file + pass universal_pro_artifact_gate.py + engineering_quality_gate.py & 3-Pass Deep Audit (ZERO self-sign-off).",
            "5. Record learnings via agent_memory.py --learn, register files via artifact_index.py, append PROJECT_CHRONICLE.md, and package cleanly.",
        ],
        "anti_fake_pro_execution_v7_1": {
            "ACTIVE": True,
            "mandatory_rules": [
                "1. ANTI_MATPLOTLIB_CAD_BAN: matplotlib is STRICTLY BANNED for architectural/structural/CAD floor plans, 3D building massings, or ArchViz boards! Use cad_multilayer_builder.py (18 ISO/AIA Layers + ezdxf + AutoCAD 2025 accoreconsole) so zooming reveals walls, hatches, columns, beams, doors, glazing, dims, electrical, plumbing & HVAC.",
                "2. REAL_3DSMAX_AND_ANTI_SLIDESHOW_LAW: ArchViz & walkthrough videos MUST run max_walkthrough_runner.py (3dsmaxbatch.exe) producing real .max scenes + >=60 sequential 3D camera frames (street -> lobby -> rooms -> rooftop) + 3dsmaxbatch_run.log. FFmpeg zoompan slideshows over static PNGs or cropped client boards are REJECTED (Exit 10)!",
                "3. HONEST_REVIT_AND_TEMPLATE_LAW: NEVER fabricate .rvt claims without live Revit COM/.NET execution. Always prepare Default_M_ENU.rte & Snowdon Towers 7-discipline learning links via revit_project_bridge.py.",
                "4. BRAINSTORM_CHROME_PID_AND_WAIT: Launch brainstorm_engine.py open-composer --project-root <Root> --keep-alive (IsDaemon=true), confirm BRAINSTORM_OPENED.json, and WAIT for the Director to pick methods before planning/coding.",
                "5. EXECUTIVE_EDITORIAL_LUXURY_STANDARD: Follow visual_identity_spec.md & Julian's Executive_Benchmarks (Brown/Beige Real-Estate & Navy/Amber Profile, <=140-220 words/slide, Headless Chrome Print-to-PDF <=10MB + Master PPTX, ZERO agent names).",
                "6. HARD_EXIT_GATE: Claire, Nadia & Viktor MUST run `python skills/mechatronics/scripts/universal_pro_artifact_gate.py --project-root <Root>` (Exit 10 on ANY fake output) before signing PASS!",
            ],
        },
        "universal_3pass_deep_audit_contract": {
            "ACTIVE": True,
            "applies_to": "EVERY deliverable — including text analysis, engineering math, architecture decisions, RTL/C/MATLAB code, CAD, FEA, PCB, AND PDF/PPTX publications (NEVER PDF/PPTX only!).",
            "mandatory_passes": [
                "Pass 1 (Self-Physics & Dimensional Check): Verify units, boundary conditions, conservation laws, numerical bounds, and zero unverified claims.",
                "Pass 2 (Adjacent-Domain Peer Cross-Check): Cross-check interfaces, tolerances, pinouts, mass/power/thermal budgets, and upstream/downstream compatibility with the neighboring specialist.",
                "Pass 3 (Independent Adversarial Audit — Nadia & Claire): Challenge hidden assumptions, check cross-domain numerical contradictions, inspect visual outputs via read_file, and confirm zero premature sign-off.",
            ],
            "required_response_badge": "Include a compact 3-line '3-Pass Deep Audit' summary confirming Pass 1, Pass 2, and Pass 3 findings before handing off to the Engineering Director.",
        },
        "isolated_execution_and_war_room_v5": {
            "ACTIVE": True,
            "specialist_persona_dna": _read_persona_dna(scripts_dir, agent_name),
            "anti_roleplay_soup_guard": "STRICTLY FORBIDDEN to lump multiple specialists into one monolithic reply (e.g., 'Elena + Freya + Viktor:') with 3 generic checklist steps! Every participating specialist MUST execute in its OWN isolated task/subagent with its own visible checklist row.",
            "mandatory_visible_task_blueprint": [
                "Steps 1..K: 1 dedicated visible update_steps row + isolated invoke_subagent per active specialist (each carrying only its own Persona DNA and producing its own standalone file/numbers).",
                "Step K+1: War Room Round 1 — Cross-Domain Clashes & Contradictions (each specialist speaks in distinct voice; >= 2 hard physics/interface clashes required; zero polite agreement).",
                "Step K+2: War Room Round 2 — Forced Redesign & Counter-Proposals (each challenged specialist visibly mutates their own design/numbers in an explicit BEFORE -> AFTER delta table).",
                "Step K+3: War Room Round 3 — Independent Adversarial Stress-Test (Nadia + Claire + Iris verify zero residual cross-domain contradictions or visual defects).",
                "Step K+4: Viktor — Chief Architect Final Verdict (explicitly issues APPROVE, REJECT & REWORK <Specialist>, or ESCALATE TO ENGINEERING DIRECTOR).",
                "Step K+5 (FIXED MOTION/VIDEO TASK whenever motion/assembly/graphs exist): Ziad (/mechatronics-agent-video-capture) — Produces 1080p H.264 .mp4 motion/turntable/animated-graph/screen-record videos verified by ffprobe + Claire 6-keyframe read_file QA.",
                "Step K+6 (ALWAYS FINAL FIXED TASK): Karim (/mechatronics-agent-voice-brief) — Analyzes ONLY verified completed deliverables, generates broadcast-grade Egyptian Arabic Voice Note (.mp3, -14 LUFS; gTTS strictly banned), and passes 3-round read_file audio listen-back QA.",
            ],
            "protocol_reference": "references/war_room_and_subagent_protocol.md",
            "agent_private_memory_and_brain": agent_brain_context,
        },
        "universal_pro_tool_halt_and_triage_v7": {
            "ACTIVE": True,
            "rule": "If ANY required Pro tool is missing OR faults/crashes during execution (COM crash, Revit add-in error, ODIS RebootRequired lock, Ansys/MATLAB failure, low RAM/disk), HALT IMMEDIATELY (Exit Code 8), refuse silent fallback, and escalate in an isolated task to 🩺 Adel (mechatronics-agent-tool-doctor) for a forensic TOOL_FAULT_DIAGNOSTIC_REPORT.md.",
        },
        "continuous_learning_law_3_v7": {
            "ACTIVE": True,
            "mandatory_post_task_command": f'python "{{skill-root}}/../mechatronics/scripts/agent_memory.py" --agent "{args.skill}" --project-root "{pr}" --learn "<new heuristic / pitfall avoided / Engineering Director preference>"',
            "verification_gate": f'python "{{skill-root}}/../mechatronics/scripts/agent_memory.py" --agent "{args.skill}" --verify-learning-delta',
        },
        "commercial_cde_4zone_contract_v7": {
            "ACTIVE": True,
            "governor": "🗂️ Nour (mechatronics-agent-document-control)",
            "zones": [
                "00_COMMERCIAL_DELIVERABLES_FINAL/ (PUBLISHED: Client-ready only, ZERO WIP, ZERO agent names, includes 00_COMMERCIAL_DELIVERABLE_MANIFEST.md)",
                "01_PROJECT_PHASES_WIP/ (SHARED: Phase_01..Phase_06 separated folders, each with PHASE_XX_REPORT.md)",
                "02_INTERNAL_TEAM_OFFICE/ (WIP: 41 isolated specialist desks + _Learning_Journey/)",
                "_mechatronics/ (CONTROL PLANE: Live RAG, WORKFLOW_STATE.json, artifact_index.json, PROJECT_CHRONICLE.md)",
            ],
        },
        "live_upstream_handoff": _collect_upstream_handoff(pr, upstream),
        "upstream_owners": upstream,
        "downstream_mandatory": downstream,
        "experience_mode": exp_mode,
        "expanded_learning_contract": (
            {
                "ACTIVE": True,
                "mandatory_lesson_file": next_lesson,
                "rules": [
                    "DO NOT abbreviate or skip teaching! Expand and deeply explain EVERY concept, equation, tool step, and design trade-off to teach BOTH the Engineering Director AND enrich the team's Live RAG.",
                    "1. Lesson Card & Big Picture (Why this stage now?)",
                    "2. Engineering Mindset & Alternatives (Why this choice over alternatives?)",
                    "3. Plain-Language Glossary (Define every technical term & unit with real-world analogies)",
                    "4. Step-by-Step Guided Walkthrough (Explain every number, equation, CAD/FEA/PCB/code action)",
                    f"5. Save full expanded lesson to `{next_lesson}` & register via artifact_index.py",
                    "6. Interactive Checkpoint (1-2 quick questions + Wait for Director approval before next stage)",
                    f"HARD EXIT GATE: session_state.py --checkpoint --require-lesson \"{Path(next_lesson).name}\" will HALT (Exit 7) if this lesson is missing!",
                ],
            }
            if exp_mode == "beginner"
            else {"ACTIVE": False, "mode": "expert_direct_engineering"}
        ),
    }
    print(json.dumps(brief, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
