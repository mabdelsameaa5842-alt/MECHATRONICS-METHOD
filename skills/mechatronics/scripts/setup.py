#!/usr/bin/env python3
"""Non-destructive project initializer for _mechatronics/."""
from __future__ import annotations
import argparse
import json
from pathlib import Path

DEFAULT_CONFIG = """# MECHATRONICS-METHOD Project Configuration
[core]
project_name = "My_Mechatronics_Project"
domain_profile = "general" # general | formula_student | robotics | industrial_plc | uav | medical
output_folder = "_mechatronics_output"
strict_real_solve = true
on_failure_protocol = "halt_fix_plan_continuation_plan"

[drafting]
default_environment = "workshop" # office | defense | cnc | workshop | field | archive
default_standard = "ISO"         # ISO | ASME
"""

def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--project-root", required=True)
    p.add_argument("--status", action="store_true")
    args = p.parse_args()

    pr = Path(args.project_root)
    m_dir = pr / "_mechatronics"
    cfg = m_dir / "config.toml"

    if args.status:
        print(json.dumps({"initialized": cfg.exists(), "config_path": str(cfg)}, indent=2))
        return

    (m_dir / "custom").mkdir(parents=True, exist_ok=True)
    created = False
    if not cfg.exists():
        cfg.write_text(DEFAULT_CONFIG, encoding="utf-8")
        created = True
    print(json.dumps({"status": "created" if created else "existing", "config_path": str(cfg)}, indent=2))

if __name__ == "__main__":
    main()
