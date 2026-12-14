#!/usr/bin/env python3
"""Live Artifact Index & Dual RAG_INDEX.md Manager (MECHATRONICS-METHOD v2.6.0 — Build-Bloat Free)."""
from __future__ import annotations
import argparse
import datetime
import json
from pathlib import Path

IGNORED_DIRS = {
    "_mechatronics", ".git", ".pio", "__pycache__", "node_modules", ".vs",
    "debug", "release", ".venv", "venv",
}
IGNORED_SUFFIXES = {
    ".o", ".a", ".d", ".dblite", ".pyc", ".pyo", ".tmp", ".bak", ".fcbak",
    ".lock", ".lck", ".esav", ".full", ".mode", ".page", ".err", ".mlv",
    ".stat", ".dsp", ".mntr", ".emat", ".sub",
}


def _is_ignored(rel_path: str) -> bool:
    p = Path(rel_path)
    if p.name.startswith("~$"):
        return True
    if any(part.lower() in IGNORED_DIRS for part in p.parts):
        return True
    if p.suffix.lower() in IGNORED_SUFFIXES:
        return True
    if p.name.lower().startswith("cleanup-ansys-"):
        return True
    return False


def load_index(idx_path: Path) -> dict:
    if idx_path.exists():
        return json.loads(idx_path.read_text(encoding="utf-8"))
    return {"version": "2.6.0", "artifacts": []}


def write_rag_md(project_root: Path, data: dict) -> None:
    rag_md = project_root / "_mechatronics" / "RAG_INDEX.md"
    lines = [
        f"# RAG_INDEX — {data.get('project_name', project_root.name)}",
        "",
        "> Auto-maintained Dual Deliverables & Live RAG Index (`MECHATRONICS-METHOD v2.6.0` — Build/Scratch Bloat Filtered).",
        f"> Total Indexed Deliverables: **{len(data.get('artifacts', []))}**",
        "",
        "| Agent | Status | Title | Relative Path | Tags |",
        "| :--- | :---: | :--- | :--- | :--- |",
    ]
    for a in sorted(data.get("artifacts", []), key=lambda x: x.get("path", "")):
        tags = ", ".join(a.get("tags", []))
        lines.append(f"| `{a.get('agent','')}` | `{a.get('status','draft')}` | {a.get('title','')} | `{a.get('path','')}` | {tags} |")
    rag_md.write_text("\n".join(lines) + "\n", encoding="utf-8")


def scan_project(project_root: Path, data: dict) -> tuple[int, int]:
    # Prune deleted files or previously indexed build/scratch bloat
    before = len(data.get("artifacts", []))
    cleaned = [
        a for a in data.get("artifacts", [])
        if a.get("path") and not _is_ignored(a["path"]) and (project_root / a["path"]).exists()
    ]
    pruned = before - len(cleaned)
    data["artifacts"] = cleaned
    data["version"] = "2.6.0"

    added = 0
    existing = {a["path"] for a in data["artifacts"]}
    for f in sorted(project_root.rglob("*")):
        if f.is_dir():
            continue
        rel = str(f.relative_to(project_root)).replace("\\", "/")
        if _is_ignored(rel):
            continue
        if rel not in existing:
            top = rel.split("/")[0]
            data["artifacts"].append({
                "path": rel,
                "agent": top,
                "title": f.name,
                "status": "final",
                "tags": [top, f.suffix.lstrip(".")],
                "updated_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
            })
            added += 1
    return added, pruned


def main() -> None:
    p = argparse.ArgumentParser(description="MECHATRONICS Artifact Index & Dual RAG Manager (v2.6.0)")
    p.add_argument("--project-root", required=True)
    p.add_argument("--list", action="store_true")
    p.add_argument("--scan", action="store_true", help="Auto-index clean deliverables & prune build/scratch bloat")
    p.add_argument("--search", default="")
    p.add_argument("--add", default="")
    p.add_argument("--agent", default="mechatronics-agent-chief")
    p.add_argument("--title", default="")
    p.add_argument("--status", choices=["draft", "final"], default="draft")
    p.add_argument("--tags", default="")
    args = p.parse_args()

    pr = Path(args.project_root)
    idx_path = pr / "_mechatronics" / "artifact_index.json"
    idx_path.parent.mkdir(parents=True, exist_ok=True)
    data = load_index(idx_path)
    if "project_name" not in data:
        data["project_name"] = pr.name

    if args.scan:
        added, pruned = scan_project(pr, data)
        idx_path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
        write_rag_md(pr, data)
        print(json.dumps({"status": "scanned", "newly_indexed": added, "pruned_bloat_or_deleted": pruned, "total": len(data["artifacts"])}, indent=2))
        return

    if args.add:
        entry = {
            "path": args.add.replace("\\", "/"),
            "agent": args.agent,
            "title": args.title or Path(args.add).name,
            "status": args.status,
            "tags": [t.strip() for t in args.tags.split(",") if t.strip()],
            "updated_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        }
        data["artifacts"] = [a for a in data["artifacts"] if a["path"] != entry["path"]] + [entry]
        idx_path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
        write_rag_md(pr, data)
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
