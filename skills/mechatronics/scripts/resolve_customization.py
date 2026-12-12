#!/usr/bin/env python3
"""4-layer TOML customization merger for MECHATRONICS-METHOD."""
from __future__ import annotations
import argparse
import json
import tomllib
from pathlib import Path

def merge_dicts(base: dict, over: dict) -> dict:
    out = dict(base)
    for k, v in over.items():
        if k in out and isinstance(out[k], dict) and isinstance(v, dict):
            out[k] = merge_dicts(out[k], v)
        elif k in out and isinstance(out[k], list) and isinstance(v, list):
            out[k] = out[k] + [x for x in v if x not in out[k]]
        else:
            out[k] = v
    return out

def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--skill", required=True)
    p.add_argument("--project-root", default="")
    p.add_argument("--key", action="append", default=[])
    args = p.parse_args()

    skill_dir = Path(args.skill)
    data = {}
    shipped = skill_dir / "customize.toml"
    if shipped.exists():
        data = tomllib.loads(shipped.read_text(encoding="utf-8"))

    if args.project_root:
        pr = Path(args.project_root) / "_mechatronics" / "custom"
        for suffix in (f"{skill_dir.name}.toml", f"{skill_dir.name}.user.toml"):
            ov = pr / suffix
            if ov.exists():
                data = merge_dicts(data, tomllib.loads(ov.read_text(encoding="utf-8")))

    if args.key:
        data = {k: data.get(k, {}) for k in args.key}
    print(json.dumps(data, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
