#!/usr/bin/env python3
"""Live Artifact Index Manager (_mechatronics/artifact_index.json) for File-First Delivery & RAG."""
from __future__ import annotations
import argparse
import datetime
import json
import sys
from pathlib import Path

def load_index(idx_path: Path) -> dict:
    if idx_path.exists():
        return json.loads(idx_path.read_text(encoding="utf-8"))
    return {"version": "2.0.0", "artifacts": []}

def main() -> None:
    p = argparse.ArgumentParser(description="MECHATRONICS Artifact Index & RAG Registry")
    p.add_argument("--project-root", required=True)
    p.add_argument("--list", action="store_true")
    p.add_argument("--search", default="")
    p.add_argument("--add", default="", help="Relative or absolute file path to register")
    p.add_argument("--agent", default="mechatronics-agent-chief")
    p.add_argument("--title", default="")
    p.add_argument("--status", choices=["draft", "final"], default="draft")
    p.add_argument("--tags", default="", help="Comma-separated RAG tags")
    args = p.parse_args()

    idx_path = Path(args.project_root) / "_mechatronics" / "artifact_index.json"
    data = load_index(idx_path)

    if args.add:
        idx_path.parent.mkdir(parents=True, exist_ok=True)
        entry = {
            "path": args.add,
            "agent": args.agent,
            "title": args.title or Path(args.add).name,
            "status": args.status,
            "tags": [t.strip() for t in args.tags.split(",") if t.strip()],
            "updated_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        }
        data["artifacts"] = [a for a in data["artifacts"] if a["path"] != args.add] + [entry]
        idx_path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
        print(json.dumps({"status": "registered", "entry": entry}, indent=2, ensure_ascii=False))
        return

    if args.search:
        q = args.search.lower()
        hits = [a for a in data["artifacts"] if q in json.dumps(a, ensure_ascii=False).lower()]
        print(json.dumps({"query": args.search, "matches": len(hits), "artifacts": hits}, indent=2, ensure_ascii=False))
        return

    print(json.dumps(data, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
