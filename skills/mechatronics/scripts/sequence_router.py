#!/usr/bin/env python3
"""Native Sequence-Aware Router & Upstream/Downstream Validator."""
from __future__ import annotations
import argparse
import json
import sys
import tomllib
from pathlib import Path

def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--current", required=True, help="Current skill ID (e.g. mechatronics-agent-cad)")
    args = p.parse_args()

    roster = tomllib.loads((Path(__file__).resolve().parent.parent / "roster.toml").read_text(encoding="utf-8"))
    all_nodes = roster.get("agents", []) + roster.get("workflows", [])
    match = [n for n in all_nodes if n["id"] == args.current]
    if not match:
        print(f"HALT: Unknown sequence node '{args.current}'", file=sys.stderr)
        sys.exit(1)
    node = match[0]
    out = {
        "current": node["id"],
        "stage_index": node.get("stage_index", "workflow"),
        "upstream_owners": node.get("upstream_owners", []),
        "downstream_mandatory": node.get("downstream_mandatory", []),
        "alpha_omega_reviewer": roster.get("alpha_omega_reviewer", "mechatronics-agent-chief"),
    }
    print(json.dumps(out, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
