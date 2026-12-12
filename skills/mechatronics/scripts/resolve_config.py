#!/usr/bin/env python3
"""Project config resolver for _mechatronics/config.toml."""
from __future__ import annotations
import argparse
import json
import tomllib
from pathlib import Path

def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--project-root", required=True)
    args = p.parse_args()
    cfg = {}
    for rel in ("_mechatronics/config.toml", "_mechatronics/custom/config.toml", "_mechatronics/custom/config.user.toml"):
        f = Path(args.project_root) / rel
        if f.exists():
            cfg.update(tomllib.loads(f.read_text(encoding="utf-8")))
    print(json.dumps(cfg, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
