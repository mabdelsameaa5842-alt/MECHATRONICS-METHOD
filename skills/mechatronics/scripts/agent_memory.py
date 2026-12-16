#!/usr/bin/env python3
"""Per-Agent Private Memory, Scoped RAG & Permanent Cross-Project Self-Learning Company Brain (MECHATRONICS-METHOD v5.1.0).

Two-Tier File Empire:
1. Permanent Cross-Project Company Brain (`D:\\Workspace_Data\\Mechatronics_Company_Brain` or env `MECHATRONICS_BRAIN_ROOT`):
   Each of the 27 specialists owns:
     - `IDENTITY_CARD.md`         (Full persona DNA, red lines & clash partners)
     - `CAREER_EXPERIENCE_LOG.md` (Cumulative lessons, speed-ups & avoided pitfalls across ALL projects)
     - `REUSABLE_PLAYBOOK.md`     (Reusable formulas, CAD/Ansys/LTspice/KiCad/RTL snippets)
     - `PERSONAL_RAG_INDEX.json`  (Private lifetime RAG index across projects)
2. Project-Level Per-Agent Office (`_INTERNAL_TEAM_OFFICE/Agents/<AgentFolder>/` or legacy `<AgentFolder>/`):
     - `AGENT_MEMORY.md`          (Private project memory: decisions, War-Room clashes, BEFORE->AFTER mutations)
     - `AGENT_RAG.json`           (Scoped RAG index limited strictly to this specialist's files & memory)
"""
from __future__ import annotations

import argparse
import datetime
import json
import os
import sys
from pathlib import Path

AGENT_MAP: dict[str, tuple[str, str]] = {
    "mechatronics-agent-chief": ("00_Chief_Viktor", "Viktor"),
    "mechatronics-agent-research": ("01_Research_Elena", "Elena"),
    "mechatronics-agent-standards": ("02_Standards_Marcus", "Marcus"),
    "mechatronics-agent-chassis": ("03_Chassis_Marco", "Marco"),
    "mechatronics-agent-dynamics": ("04_Dynamics_Henrik", "Henrik"),
    "mechatronics-agent-control": ("05_Control_Clara", "Clara"),
    "mechatronics-agent-robotics": ("06_Robotics_Sora", "Sora"),
    "mechatronics-agent-estimation": ("07_Estimation_Mateo", "Mateo"),
    "mechatronics-agent-autonomy": ("08_Autonomy_Aria", "Aria"),
    "mechatronics-agent-powertrain": ("09_Powertrain_Soren", "Soren"),
    "mechatronics-agent-power": ("10_Power_Nikola", "Nikola"),
    "mechatronics-agent-pcb": ("11_PCB_Maya", "Maya"),
    "mechatronics-agent-harness": ("12_Harness_Celine", "Celine"),
    "mechatronics-agent-cad": ("13_CAD_Lukas", "Lukas"),
    "mechatronics-agent-fea": ("14_FEA_Dieter", "Dieter"),
    "mechatronics-agent-cfd": ("15_CFD_Freya", "Freya"),
    "mechatronics-agent-drafting": ("16_Drafting_Arthur", "Arthur"),
    "mechatronics-agent-firmware": ("17_Firmware_Kael", "Kael"),
    "mechatronics-agent-plc": ("18_PLC_Bruno", "Bruno"),
    "mechatronics-agent-hil": ("19_HIL_Owen", "Owen"),
    "mechatronics-agent-safety": ("20_Safety_Iris", "Iris"),
    "mechatronics-agent-commissioning": ("21_Commissioning_Toby", "Toby"),
    "mechatronics-agent-telemetry": ("22_Telemetry_Dante", "Dante"),
    "mechatronics-agent-dfm": ("23_DFM_Gideon", "Gideon"),
    "mechatronics-agent-publisher": ("24_Publications_Julian", "Julian"),
    "mechatronics-agent-qa-visual": ("25_QA_Visual_Claire", "Claire"),
    "mechatronics-agent-auditor": ("26_Auditor_Nadia", "Nadia"),
    "mechatronics-agent-voice-brief": ("27_Voice_Brief_Karim", "Karim"),
    "mechatronics-agent-bim": ("28_BIM_Layla", "Layla"),
    "mechatronics-agent-mep-hvac": ("29_MEP_HVAC_Omar", "Omar"),
    "mechatronics-agent-facility-tco": ("30_Facility_TCO_Rami", "Rami"),
    "mechatronics-agent-video-capture": ("31_Video_Motion_Ziad", "Ziad"),
}


def get_brain_root() -> Path:
    env_root = os.environ.get("MECHATRONICS_BRAIN_ROOT", "").strip()
    if env_root:
        return Path(env_root)
    d_root = Path(r"D:\Workspace_Data")
    if d_root.exists():
        return d_root / "Mechatronics_Company_Brain"
    return Path.home() / "Mechatronics_Company_Brain"


def resolve_agent_key(agent_query: str) -> tuple[str, str, str]:
    q = agent_query.strip().lower()
    for skill_id, (folder, name) in AGENT_MAP.items():
        if q in (skill_id, name.lower(), folder.lower()):
            return skill_id, folder, name
    raise ValueError(f"Unknown specialist '{agent_query}'.")


def resolve_project_agent_dir(project_root: Path, folder: str) -> Path:
    two_zone = project_root / "_INTERNAL_TEAM_OFFICE" / "Agents" / folder
    if (project_root / "_INTERNAL_TEAM_OFFICE").exists():
        return two_zone
    return project_root / folder


def _now_utc() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


def _read_dna_row(name: str) -> str:
    dna = Path(__file__).resolve().parent.parent / "references" / "specialist_personas_dna.md"
    if dna.exists():
        key = f"**{name}**"
        for line in dna.read_text(encoding="utf-8").splitlines():
            if key in line:
                return line.strip()
    return f"| -- | **{name}** | Mechatronics Specialist | Quantitative physics-first engineer | Zero unverified claims | Adjacent specialists |"


def _rebuild_dir_rag(target_dir: Path, rag_filename: str, skill_id: str, name: str, scope: str) -> Path:
    entries = []
    for f in sorted(target_dir.rglob("*")):
        if not f.is_file() or f.name == rag_filename:
            continue
        rel = f.relative_to(target_dir).as_posix()
        snippet = ""
        if f.suffix.lower() in (".md", ".txt", ".json", ".csv", ".py", ".m", ".c", ".h", ".v", ".cir", ".inp"):
            try:
                snippet = f.read_text(encoding="utf-8", errors="ignore")[:320].replace("\n", " ").strip()
            except Exception:
                snippet = ""
        entries.append({
            "rel_path": rel,
            "size_bytes": f.stat().st_size,
            "updated_utc": datetime.datetime.fromtimestamp(f.stat().st_mtime, datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
            "preview": snippet,
        })
    rag_path = target_dir / rag_filename
    rag_path.write_text(json.dumps({
        "version": "5.1.0",
        "scope": scope,
        "agent_id": skill_id,
        "agent_name": name,
        "indexed_files": len(entries),
        "updated_utc": _now_utc(),
        "files": entries,
    }, indent=2, ensure_ascii=False), encoding="utf-8")
    return rag_path


def init_brain() -> dict:
    brain = get_brain_root()
    brain.mkdir(parents=True, exist_ok=True)
    created = 0
    for skill_id, (folder, name) in AGENT_MAP.items():
        adir = brain / folder
        adir.mkdir(parents=True, exist_ok=True)
        id_file = adir / "IDENTITY_CARD.md"
        if not id_file.exists():
            id_file.write_text(
                f"# {name} — Permanent Specialist Identity Card (`{skill_id}`)\n\n"
                f"- **Folder:** `{folder}`\n"
                f"- **Persona DNA:**\n  `{_read_dna_row(name)}`\n"
                f"- **Self-Learning Mandate:** After every task, log project decisions to `AGENT_MEMORY.md` and distill reusable engineering speed-ups & avoided pitfalls into `CAREER_EXPERIENCE_LOG.md` and `REUSABLE_PLAYBOOK.md`.\n",
                encoding="utf-8",
            )
            created += 1
        exp_file = adir / "CAREER_EXPERIENCE_LOG.md"
        if not exp_file.exists():
            exp_file.write_text(
                f"# {name} — Cumulative Cross-Project Career Experience Log\n\n"
                f"> Permanent self-learning memory across ALL engineering projects. Every completed task makes {name} faster, sharper, and less error-prone.\n\n",
                encoding="utf-8",
            )
            created += 1
        play_file = adir / "REUSABLE_PLAYBOOK.md"
        if not play_file.exists():
            play_file.write_text(
                f"# {name} — Reusable Engineering Playbook & Fast-Track Snippets\n\n"
                f"> Verified formulas, SOLIDWORKS/Ansys/MATLAB/LTspice/KiCad/RTL/QEMU/BIM/FFmpeg templates, and local workshop rules accumulated by {name}.\n\n",
                encoding="utf-8",
            )
            created += 1
        pit_file = adir / "PITFALLS_NEVER_REPEAT.md"
        if not pit_file.exists():
            pit_file.write_text(
                f"# {name} — Pitfalls Never To Repeat (`{skill_id}`)\n\n"
                f"> Every mistake, solver trap, clash, or miscalculation {name} ever encountered — logged permanently so it is NEVER repeated.\n\n",
                encoding="utf-8",
            )
            created += 1
        (adir / "DOMAIN_TEMPLATES").mkdir(parents=True, exist_ok=True)
        _rebuild_dir_rag(adir, "PERSONAL_RAG_INDEX.json", skill_id, name, "permanent_company_brain")
    return {"status": "BRAIN_READY", "brain_root": str(brain), "specialists": len(AGENT_MAP), "new_files_created": created}


def init_project(project_root: Path) -> dict:
    pr = project_root.resolve()
    created = 0
    for skill_id, (folder, name) in AGENT_MAP.items():
        adir = resolve_project_agent_dir(pr, folder)
        adir.mkdir(parents=True, exist_ok=True)
        mem = adir / "AGENT_MEMORY.md"
        if not mem.exists():
            mem.write_text(
                f"# {name} — Private Project Memory (`{pr.name}`)\n\n"
                f"- **Specialist ID:** `{skill_id}`\n"
                f"- **Persona DNA:** `{_read_dna_row(name)}`\n"
                f"- **Permanent Career Brain:** `{get_brain_root() / folder}`\n\n"
                f"## Decisions, War-Room Clashes & BEFORE -> AFTER Mutations\n\n",
                encoding="utf-8",
            )
            created += 1
        _rebuild_dir_rag(adir, "AGENT_RAG.json", skill_id, name, f"project_private:{pr.name}")
    return {"status": "PROJECT_AGENT_MEMORY_READY", "project_root": str(pr), "specialists": len(AGENT_MAP), "new_memory_files": created}


def log_project_memory(project_root: Path, agent_query: str, kind: str, text: str) -> dict:
    skill_id, folder, name = resolve_agent_key(agent_query)
    pr = project_root.resolve()
    adir = resolve_project_agent_dir(pr, folder)
    adir.mkdir(parents=True, exist_ok=True)
    mem = adir / "AGENT_MEMORY.md"
    if not mem.exists():
        init_project(pr)
    with mem.open("a", encoding="utf-8") as f:
        f.write(f"- **[{_now_utc()}] [{kind.upper()}]** {text.strip()}\n")
    rag = _rebuild_dir_rag(adir, "AGENT_RAG.json", skill_id, name, f"project_private:{pr.name}")
    return {"status": "LOGGED", "agent": name, "memory_file": str(mem), "rag_file": str(rag)}


def distill_career(agent_query: str, project_name: str, lesson: str, playbook: str = "") -> dict:
    skill_id, folder, name = resolve_agent_key(agent_query)
    brain_dir = get_brain_root() / folder
    if not brain_dir.exists():
        init_brain()
    exp = brain_dir / "CAREER_EXPERIENCE_LOG.md"
    with exp.open("a", encoding="utf-8") as f:
        f.write(f"- **[{_now_utc()}] [{project_name}]** {lesson.strip()}\n")
    if playbook.strip():
        pb = brain_dir / "REUSABLE_PLAYBOOK.md"
        with pb.open("a", encoding="utf-8") as f:
            f.write(f"- **[{_now_utc()}] [{project_name}]** {playbook.strip()}\n")
    rag = _rebuild_dir_rag(brain_dir, "PERSONAL_RAG_INDEX.json", skill_id, name, "permanent_company_brain")
    return {"status": "CAREER_DISTILLED", "agent": name, "brain_dir": str(brain_dir), "personal_rag": str(rag)}


def recall_agent(project_root: Path | None, agent_query: str, query: str = "") -> dict:
    skill_id, folder, name = resolve_agent_key(agent_query)
    brain_dir = get_brain_root() / folder
    q = query.strip().lower()

    def _tail_bullets(p: Path, limit: int = 8) -> list[str]:
        if not p.exists():
            return []
        bullets = [ln.strip() for ln in p.read_text(encoding="utf-8").splitlines() if ln.strip().startswith("- ")]
        if q:
            bullets = [b for b in bullets if q in b.lower()]
        return bullets[-limit:]

    res: dict = {
        "agent_id": skill_id,
        "agent_name": name,
        "permanent_brain_dir": str(brain_dir),
        "career_experience_highlights": _tail_bullets(brain_dir / "CAREER_EXPERIENCE_LOG.md", 6),
        "reusable_playbook_highlights": _tail_bullets(brain_dir / "REUSABLE_PLAYBOOK.md", 6),
    }
    if project_root:
        adir = resolve_project_agent_dir(project_root.resolve(), folder)
        res["project_workspace_dir"] = str(adir)
        res["project_memory_file"] = str(adir / "AGENT_MEMORY.md")
        res["project_rag_file"] = str(adir / "AGENT_RAG.json")
        res["recent_project_memory"] = _tail_bullets(adir / "AGENT_MEMORY.md", 8)
        rag_p = adir / "AGENT_RAG.json"
        if rag_p.exists():
            rdata = json.loads(rag_p.read_text(encoding="utf-8"))
            files = rdata.get("files", [])
            if q:
                files = [x for x in files if q in json.dumps(x, ensure_ascii=False).lower()]
            res["private_rag_file_count"] = rdata.get("indexed_files", 0)
            res["private_rag_hits"] = files[:10]
    return res


def main() -> None:
    p = argparse.ArgumentParser(description="MECHATRONICS v5.1.0 Per-Agent Memory, Private RAG & Permanent Company Brain")
    p.add_argument("--init-brain", action="store_true", help="Initialize permanent cross-project Company Brain for all 27 specialists")
    p.add_argument("--init-project", action="store_true", help="Initialize AGENT_MEMORY.md + AGENT_RAG.json for all 27 specialists in a project")
    p.add_argument("--log", action="store_true", help="Log an entry into a specialist's private project memory")
    p.add_argument("--distill-career", action="store_true", help="Promote a reusable lesson/speed-up into the specialist's permanent Company Brain")
    p.add_argument("--recall", action="store_true", help="Recall a specialist's private project memory + permanent career brain + private RAG")
    p.add_argument("--project-root", type=str, default="")
    p.add_argument("--agent", type=str, default="")
    p.add_argument("--kind", choices=["decision", "clash", "mutation", "pitfall", "handoff"], default="decision")
    p.add_argument("--text", type=str, default="")
    p.add_argument("--project", type=str, default="general")
    p.add_argument("--lesson", type=str, default="")
    p.add_argument("--playbook", type=str, default="")
    p.add_argument("--query", type=str, default="")
    args = p.parse_args()

    if args.init_brain:
        print(json.dumps(init_brain(), indent=2, ensure_ascii=False))
        return
    if args.init_project:
        if not args.project_root:
            print("HALT: --project-root required", file=sys.stderr)
            sys.exit(2)
        print(json.dumps(init_project(Path(args.project_root)), indent=2, ensure_ascii=False))
        return
    if args.log:
        print(json.dumps(log_project_memory(Path(args.project_root), args.agent, args.kind, args.text), indent=2, ensure_ascii=False))
        return
    if args.distill_career:
        print(json.dumps(distill_career(args.agent, args.project, args.lesson, args.playbook), indent=2, ensure_ascii=False))
        return
    if args.recall:
        pr = Path(args.project_root) if args.project_root else None
        print(json.dumps(recall_agent(pr, args.agent, args.query), indent=2, ensure_ascii=False))
        return
    p.print_help()


if __name__ == "__main__":
    main()
