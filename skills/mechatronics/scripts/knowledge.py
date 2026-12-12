#!/usr/bin/env python3
"""Deterministic Knowledge & Sequence Digest Engine for MECHATRONICS-METHOD."""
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

def print_digest(roster: dict, root_dir: Path | None) -> None:
    agents = roster.get("agents", [])
    workflows = roster.get("workflows", [])
    print(f"# MECHATRONICS-METHOD Knowledge Digest (1 Router, {len(agents)} Agents, {len(workflows)} Workflows)")
    print(f"Alpha/Omega Reviewer: `{roster.get('alpha_omega_reviewer', 'mechatronics-agent-chief')}`\n")
    print("## 24 Specialist Agents (Ordered Sequence 00-23)")
    print("| # | Command | Persona | Stage | Upstream | Mandatory Next | MCP |")
    print("| :-: | :--- | :--- | :--- | :--- | :--- | :--- |")
    for a in agents:
        up = ", ".join(a.get("upstream_owners", []))
        dn = ", ".join(a.get("downstream_mandatory", []))
        mcp = ", ".join(a.get("mcp_servers", []))
        print(f"| {a['stage_index']} | `/{a['id']}` | {a['icon']} **{a['name']}** ({a['title']}) | {a['v_model_stage']} | {up} | {dn} | {mcp} |")
    print("\n## 14 Engineering Workflows")
    print("| Category | Command | Title | Mandatory Next |")
    print("| :--- | :--- | :--- | :--- |")
    for wf in workflows:
        dn = ", ".join(wf.get("downstream_mandatory", []))
        print(f"| {wf['category']} | `/{wf['id']}` | {wf['title']} | {dn} |")

def search_canon(skill_root: Path, query: str) -> None:
    q = query.lower()
    canon = skill_root / "references" / "experts_canon.md"
    if not canon.exists():
        print("HALT: experts_canon.md missing", file=sys.stderr)
        sys.exit(1)
    hits = [ln for ln in canon.read_text(encoding="utf-8").splitlines() if q in ln.lower()]
    print(f"Matches for '{query}' in 800-Expert Canon: {len(hits)}")
    for h in hits[:25]:
        print(h)

def main() -> None:
    p = argparse.ArgumentParser(description="MECHATRONICS-METHOD Knowledge Engine")
    p.add_argument("--digest", action="store_true", help="Print full sequence & routing digest")
    p.add_argument("--search", type=str, default="", help="Search experts canon & references")
    p.add_argument("--agent", type=str, default="", help="Inspect single agent sequence contract")
    p.add_argument("--root", type=str, default="", help="Skills root directory")
    p.add_argument("--project-root", type=str, default="", help="Optional project root")
    p.add_argument("--json", action="store_true", help="Emit JSON output")
    args = p.parse_args()

    skill_root = Path(__file__).resolve().parent.parent
    roster = load_roster(skill_root)

    if args.agent:
        match = [a for a in roster["agents"] if args.agent in (a["id"], a["name"].lower())]
        if not match:
            print(f"HALT: Unknown agent '{args.agent}'", file=sys.stderr)
            sys.exit(1)
        print(json.dumps(match[0], indent=2, ensure_ascii=False))
        return

    if args.search:
        search_canon(skill_root, args.search)
        return

    if args.json:
        print(json.dumps(roster, indent=2, ensure_ascii=False))
        return

    print_digest(roster, Path(args.root) if args.root else None)

if __name__ == "__main__":
    main()
