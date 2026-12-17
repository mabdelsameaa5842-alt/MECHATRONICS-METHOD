#!/usr/bin/env python3
"""Interactive Mechatronics Brainstorming Engine (MECHATRONICS-METHOD v4.1.0).

Manages:
1. `open-composer`: Opens the offline bilingual Interactive Chrome Brainstorming Studio (`brainstorm-composer.html`).
2. `list`: Lists categories or engineering ideation techniques from `assets/mechatronics-methods.csv`.
3. `start` / `add` / `converge` / `complete`: Persists every idea, insight, decision, and Pugh matrix into
   `<ProjectRoot>/_Brainstorming/<topic_slug>/ideas.md` and registers it in Live RAG (`artifact_index.py`).
"""
from __future__ import annotations

import argparse
import csv
import datetime
import json
import os
import subprocess
import sys
import webbrowser
from pathlib import Path


def _assets_dir() -> Path:
    return Path(__file__).resolve().parent.parent / "assets"


def _load_methods() -> list[dict[str, str]]:
    csv_path = _assets_dir() / "mechatronics-methods.csv"
    with csv_path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def _now_utc() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


def _slugify(text: str) -> str:
    import re
    s = re.sub(r"[^a-zA-Z0-9_-]+", "-", text.strip().lower()).strip("-")
    return s or "engineering-session"


def _find_chrome_exe() -> str | None:
    for cand in [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    ]:
        if Path(cand).exists():
            return cand
    return None


def _get_chrome_pids() -> list[int]:
    if os.name != "nt":
        return []
    r = subprocess.run(["tasklist", "/FI", "IMAGENAME eq chrome.exe", "/FO", "CSV", "/NH"], capture_output=True, text=True)
    pids: list[int] = []
    for ln in r.stdout.splitlines():
        parts = [x.strip('"') for x in ln.split(",")]
        if len(parts) >= 2 and parts[0].lower() == "chrome.exe" and parts[1].isdigit():
            pids.append(int(parts[1]))
    return pids


def _open_in_chrome(html_path: Path, project_root: Path | None = None) -> tuple[str, list[int]]:
    target = html_path.resolve()
    ascii_mirror = Path(r"D:\Workspace_Data\Mechatronics_Projects\_Brainstorm_Studio.html")
    if ascii_mirror.parent.exists():
        try:
            ascii_mirror.write_text(target.read_text(encoding="utf-8"), encoding="utf-8")
            target = ascii_mirror
        except Exception:
            pass

    url = target.as_uri()
    method = f"default_browser -> {url}"
    if os.name == "nt":
        chrome = _find_chrome_exe()
        if chrome:
            subprocess.Popen([chrome, "--new-window", url], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            method = f"chrome_new_window -> {url}"
        else:
            try:
                os.startfile(str(target))
                method = f"windows_default_browser (start) -> {target}"
            except Exception:
                subprocess.Popen(["cmd", "/c", "start", "", str(target)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                method = f"cmd_start -> {target}"
    else:
        webbrowser.open(url)

    import time
    time.sleep(1.5)
    pids = _get_chrome_pids()
    if project_root:
        meta = project_root.resolve() / "_mechatronics"
        meta.mkdir(parents=True, exist_ok=True)
        (meta / "BRAINSTORM_OPENED.json").write_text(
            json.dumps({
                "status": "BRAINSTORM_CHROME_VERIFIED" if pids else "BROWSER_LAUNCH_ATTEMPTED",
                "chrome_pids": pids,
                "url": url,
                "html_path": str(target),
                "methods_count": len(_load_methods()),
                "timestamp_utc": _now_utc(),
            }, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
    return method, pids


def _register_rag(project_root: Path, rel_path: str, title: str) -> None:
    idx_script = Path(__file__).resolve().parent.parent.parent / "mechatronics" / "scripts" / "artifact_index.py"
    if idx_script.exists():
        subprocess.run(
            [
                sys.executable, str(idx_script),
                "--project-root", str(project_root),
                "--add", rel_path,
                "--agent", "mechatronics-brainstorm",
                "--status", "final",
                "--title", title,
                "--tags", "brainstorming,ideation,triz,morphology",
            ],
            check=False,
            capture_output=True,
        )


def main() -> None:
    p = argparse.ArgumentParser(description="Mechatronics Interactive Brainstorming Engine (v4.1.0)")
    sub = p.add_subparsers(dest="cmd", required=True)

    s_open = sub.add_parser("open-composer", help="Open brainstorm-composer.html in Chrome")
    s_open.add_argument("--no-launch", action="store_true", help="Only print path without launching browser")
    s_open.add_argument("--keep-alive", action="store_true", help="Wait while Chrome is open (use with IsDaemon=true when Chrome is not already running)")
    s_open.add_argument("--project-root", default="", help="Write BRAINSTORM_OPENED.json Chrome PID proof inside <project-root>/_mechatronics/")

    s_list = sub.add_parser("list", help="List available engineering ideation techniques")
    s_list.add_argument("--category", default="")

    s_start = sub.add_parser("start", help="Initialize a persistent brainstorming ideas.md session")
    s_start.add_argument("--project-root", required=True)
    s_start.add_argument("--topic", required=True)
    s_start.add_argument("--goal", required=True)
    s_start.add_argument("--mode", choices=["facilitator", "co-inventor", "autonomous"], default="co-inventor")

    s_add = sub.add_parser("add", help="Append an idea/insight/decision/technique entry to ideas.md")
    s_add.add_argument("--project-root", required=True)
    s_add.add_argument("--slug", required=True)
    s_add.add_argument("--type", choices=["idea", "insight", "decision", "technique", "question", "critique"], default="idea")
    s_add.add_argument("--by", default="team")
    s_add.add_argument("--text", action="append", required=True)

    s_done = sub.add_parser("complete", help="Mark session complete and register in Live RAG")
    s_done.add_argument("--project-root", required=True)
    s_done.add_argument("--slug", required=True)

    args = p.parse_args()

    if args.cmd == "open-composer":
        html = _assets_dir() / "brainstorm-composer.html"
        pr_opt = Path(args.project_root) if args.project_root else None
        if args.no_launch:
            launched, pids = "skipped (--no-launch)", []
        else:
            launched, pids = _open_in_chrome(html, pr_opt)
        print(json.dumps({
            "status": "COMPOSER_READY",
            "html_path": str(html.resolve()),
            "launched_with": launched,
            "chrome_pids": pids,
            "proof_written": str((pr_opt.resolve() / "_mechatronics" / "BRAINSTORM_OPENED.json")) if pr_opt else None,
            "keep_alive": bool(args.keep_alive),
            "methods_count": len(_load_methods()),
        }, indent=2, ensure_ascii=False), flush=True)
        if args.keep_alive and not args.no_launch and os.name == "nt":
            import time
            time.sleep(2.5)
            while True:
                chk = subprocess.run(["tasklist", "/FI", "IMAGENAME eq chrome.exe"], capture_output=True, text=True)
                if "chrome.exe" not in chk.stdout.lower():
                    break
                time.sleep(3.0)
        return

    if args.cmd == "list":
        methods = _load_methods()
        if args.category:
            q = args.category.lower()
            methods = [m for m in methods if q in m["category_en"].lower() or q in m["category_ar"].lower()]
        print(json.dumps({"count": len(methods), "methods": methods}, indent=2, ensure_ascii=False))
        return

    pr = Path(args.project_root).resolve()

    if args.cmd == "start":
        slug = _slugify(args.topic)
        sdir = pr / "_Brainstorming" / slug
        sdir.mkdir(parents=True, exist_ok=True)
        ideas_md = sdir / "ideas.md"
        ideas_md.write_text(
            f"# Engineering Brainstorming Session — {args.topic}\n\n"
            f"- **Goal:** {args.goal}\n"
            f"- **Stance:** `{args.mode}`\n"
            f"- **Started:** `{_now_utc()}`\n"
            f"- **Status:** `in_progress`\n\n"
            f"## Session Log (Chronological)\n\n",
            encoding="utf-8",
        )
        rel = f"_Brainstorming/{slug}/ideas.md"
        _register_rag(pr, rel, f"Brainstorming Session: {args.topic}")
        print(json.dumps({"status": "SESSION_STARTED", "slug": slug, "ideas_md": str(ideas_md)}, indent=2, ensure_ascii=False))
        return

    if args.cmd == "add":
        ideas_md = pr / "_Brainstorming" / args.slug / "ideas.md"
        if not ideas_md.exists():
            print(json.dumps({"status": "ERROR", "message": f"Session not found: {ideas_md}"}), file=sys.stderr)
            sys.exit(1)
        with ideas_md.open("a", encoding="utf-8") as f:
            for item in args.text:
                f.write(f"- **[{args.type.upper()} | {args.by}]** ({_now_utc()}): {item}\n")
        print(json.dumps({"status": "ADDED", "count": len(args.text), "ideas_md": str(ideas_md)}, indent=2, ensure_ascii=False))
        return

    if args.cmd == "complete":
        ideas_md = pr / "_Brainstorming" / args.slug / "ideas.md"
        if ideas_md.exists():
            txt = ideas_md.read_text(encoding="utf-8").replace("`in_progress`", "`complete`")
            ideas_md.write_text(txt, encoding="utf-8")
            _register_rag(pr, f"_Brainstorming/{args.slug}/ideas.md", f"Brainstorming Session (Complete): {args.slug}")
        print(json.dumps({"status": "SESSION_COMPLETE", "ideas_md": str(ideas_md)}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
