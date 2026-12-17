#!/usr/bin/env python3
"""Deterministic Knowledge, Sequence Digest & 3-Layer RAG Engine for MECHATRONICS-METHOD v7.0.0."""
from __future__ import annotations
import argparse
import json
import sys
import tomllib
from pathlib import Path

def load_roster(skill_root: Path) -> dict:
    roster_path = skill_root / "roster.toml"
    if not roster_path.exists():
        print(f"HALT: roster.toml not found at {roster_path}", file=sys.stderr)
        sys.exit(1)
    return tomllib.loads(roster_path.read_text(encoding="utf-8"))

def print_digest(roster: dict, version: str = "7.0.0") -> None:
    agents = sorted(roster.get("agents", []), key=lambda x: int(x.get("stage_index", 999)))
    workflows = roster.get("workflows", [])
    print(f"# MECHATRONICS-METHOD v{version} Knowledge Digest (1 Router, {len(agents)} Agents, {len(workflows)} Workflows)")
    print(f"Alpha/Omega Reviewer: `{roster.get('alpha_omega_reviewer', 'mechatronics-agent-chief')}` | Publications Mentor: `mechatronics-agent-publisher` (Julian)\n")
    print(f"## {len(agents)} Sovereign Specialist Agents (Ordered Sequence 00-{len(agents)-1:02d})")
    print("| # | Command | Persona | Stage / Phase | Upstream | Mandatory Next | MCP |")
    print("| :-: | :--- | :--- | :--- | :--- | :--- | :--- |")
    for a in agents:
        up = ", ".join(a.get("upstream_owners", []))
        dn = ", ".join(a.get("downstream_mandatory", []))
        mcp = ", ".join(a.get("mcp_servers", []))
        idx = f"{int(a.get('stage_index', 0)):02d}"
        icon = a.get("icon", "⚙️")
        stage = a.get("v_model_stage") or a.get("phase") or "Specialist"
        print(f"| {idx} | `/{a['id']}` | {icon} **{a['name']}** ({a['title']}) | {stage} | {up} | {dn} | {mcp} |")
    print(f"\n## {len(workflows)} Engineering Workflows")
    print("| Category | Command | Title | Mandatory Next |")
    print("| :--- | :--- | :--- | :--- |")
    for wf in workflows:
        dn = ", ".join(wf.get("downstream_mandatory", []))
        print(f"| {wf.get('category', 'Workflow')} | `/{wf['id']}` | {wf['title']} | {dn} |")

def rag_search(skill_root: Path, query: str, project_root: str, agent_id: str = "") -> None:
    q = query.lower()
    results = {"query": query, "scoped_agent": agent_id or None, "agent_private_rag": None, "experts_canon_hits": [], "project_artifact_hits": [], "workspace_map_hits": []}
    if agent_id:
        try:
            from agent_memory import recall_agent
            pr = Path(project_root) if project_root else None
            results["agent_private_rag"] = recall_agent(pr, agent_id, query)
        except Exception as exc:
            results["agent_private_rag"] = {"error": str(exc)}
    canon = skill_root / "references" / "experts_canon.md"
    if canon.exists():
        results["experts_canon_hits"] = [ln for ln in canon.read_text(encoding="utf-8").splitlines() if q in ln.lower()][:15]
    if project_root:
        idx = Path(project_root) / "_mechatronics" / "artifact_index.json"
        if idx.exists():
            data = json.loads(idx.read_text(encoding="utf-8"))
            results["project_artifact_hits"] = [a for a in data.get("artifacts", []) if q in json.dumps(a, ensure_ascii=False).lower()][:15]
    glob_reg = Path(r"D:\Workspace_Data\GLOBAL_RAG_REGISTRY.json")
    if glob_reg.exists():
        gdata = json.loads(glob_reg.read_text(encoding="utf-8"))
        results["global_projects_hits"] = [pr for pr in gdata.get("projects", []) if q in json.dumps(pr, ensure_ascii=False).lower()][:10]
    ws_map = Path(r"C:\Workspace\WORKSPACE_MAP.md")
    if ws_map.exists():
        results["workspace_map_hits"] = [ln for ln in ws_map.read_text(encoding="utf-8").splitlines() if q in ln.lower()][:10]
    print(json.dumps(results, indent=2, ensure_ascii=False))

def main() -> None:
    p = argparse.ArgumentParser(description="MECHATRONICS-METHOD v7.0.0 Knowledge & RAG Engine")
    p.add_argument("--digest", action="store_true")
    p.add_argument("--search", type=str, default="")
    p.add_argument("--rag", type=str, default="", help="Unified 3-layer RAG search")
    p.add_argument("--agent", type=str, default="")
    p.add_argument("--root", type=str, default="")
    p.add_argument("--project-root", type=str, default="")
    p.add_argument("--json", action="store_true")
    args = p.parse_args()

    skill_root = Path(__file__).resolve().parent.parent
    roster = load_roster(skill_root)

    if args.rag or args.search:
        rag_search(skill_root, args.rag or args.search, args.project_root, agent_id=args.agent)
        return
    if args.agent:
        match = [a for a in roster["agents"] if args.agent in (a["id"], a["name"].lower())]
        if not match:
            print(f"HALT: Unknown agent '{args.agent}'", file=sys.stderr)
            sys.exit(1)
        print(json.dumps(match[0], indent=2, ensure_ascii=False))
        return
    if args.json:
        print(json.dumps(roster, indent=2, ensure_ascii=False))
        return
    bmod_path = skill_root / "bmod.toml"
    version = "7.0.0"
    if bmod_path.exists():
        try:
            version = tomllib.loads(bmod_path.read_text(encoding="utf-8")).get("module", {}).get("version", "7.0.0")
        except Exception:
            pass
    print_digest(roster, version=version)

if __name__ == "__main__":
    main()
