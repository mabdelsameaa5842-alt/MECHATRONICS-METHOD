#!/usr/bin/env python3
"""CI Validator: verifies all skills, TOML manifests, sequence graph integrity, and zero secret/privacy leaks."""
from __future__ import annotations
import argparse
import re
import sys
import tomllib
from pathlib import Path

FORBIDDEN_PATTERNS = [
    (r"ghp_[A-Za-z0-9]{15,}", "GitHub Classic PAT leaked"),
    (r"github_pat_[A-Za-z0-9_]{15,}", "GitHub Fine-Grained PAT leaked"),
    (r"AIza[0-9A-Za-z\-_]{30,}", "Google API Key leaked"),
    (r"sk-[A-Za-z0-9]{20,}", "OpenAI/Secret Key leaked"),
    (r"C:\\Users\\", "Personal Windows path leaked"),
    (r"\bbmad\b", "Third-party framework name found"),
]

def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--repo-root", default=".")
    args = p.parse_args()
    root = Path(args.repo_root).resolve()
    skills_dir = root / "skills"
    errors: list[str] = []

    roster_path = skills_dir / "mechatronics" / "roster.toml"
    bmod_path = skills_dir / "mechatronics" / "bmod.toml"
    if not roster_path.exists() or not bmod_path.exists():
        print("FAIL: Missing roster.toml or bmod.toml", file=sys.stderr)
        sys.exit(1)

    roster = tomllib.loads(roster_path.read_text(encoding="utf-8"))
    bmod = tomllib.loads(bmod_path.read_text(encoding="utf-8"))

    expected_skills = ["mechatronics"] + bmod["skills"]["agents"] + bmod["skills"]["workflows"]
    valid_ids = set(expected_skills) | {"user"}

    for sk in expected_skills:
        sdir = skills_dir / sk
        if not (sdir / "SKILL.md").exists():
            errors.append(f"Missing SKILL.md in {sk}")
        else:
            sk_txt = (sdir / "SKILL.md").read_text(encoding="utf-8")
            fm = re.match(r"^---\s*\n(.*?)\n---", sk_txt, flags=re.S)
            if not fm:
                errors.append(f"Missing YAML frontmatter in {sk}/SKILL.md")
            else:
                for ln in fm.group(1).splitlines():
                    if ln.startswith("description:"):
                        val = ln.split(":", 1)[1].strip()
                        if val.startswith("'") and val.endswith("'") and "'" in val[1:-1]:
                            errors.append(f"YAML quote error in {sk}/SKILL.md: unescaped apostrophe inside single quotes")
        if not (sdir / "customize.toml").exists():
            errors.append(f"Missing customize.toml in {sk}")
        else:
            try:
                tomllib.loads((sdir / "customize.toml").read_text(encoding="utf-8"))
            except Exception as e:
                errors.append(f"Invalid TOML in {sk}/customize.toml: {e}")

    for node in roster["agents"] + roster["workflows"]:
        for ref in node.get("upstream_owners", []) + node.get("downstream_mandatory", []):
            if ref not in valid_ids:
                errors.append(f"Invalid sequence reference '{ref}' in {node['id']}")

    # Security & privacy scan across all text files (skipping this validator script itself)
    this_file = Path(__file__).resolve()
    for f in root.rglob("*"):
        if f.is_dir() or ".git" in f.parts or f.resolve() == this_file:
            continue
        if f.suffix.lower() in {".md", ".toml", ".py", ".yml", ".yaml", ".json", ".ps1", ".sh", ".txt"}:
            txt = f.read_text(encoding="utf-8", errors="ignore")
            for pat, msg in FORBIDDEN_PATTERNS:
                if re.search(pat, txt, flags=re.IGNORECASE):
                    errors.append(f"SECURITY/HYGIENE FAIL ({msg}) in {f.relative_to(root)}")


    # Self-consistency & zero-conflict check across master/setup/packager (v2.7.0)
    STALE_CONSISTENCY_CHECKS = [
        (skills_dir / "mechatronics" / "SKILL.md", r"\b10[- ]domain|\b24[- ]agent|\b14 workflows\b", "Stale 10-domain/24-agent/14-workflow count"),
        (skills_dir / "mechatronics-setup" / "SKILL.md", r"\b10[- ]domain", "Stale 10-domain count"),
        (skills_dir / "mechatronics" / "scripts" / "release_packager.py", r"by_bucket\.get\('06_ECAD_PCB_SPICE'\)|by_bucket\.get\('08_BOM_Safety_Standards'\)", "Old ZIP bucket key in README_DELIVERY.md"),
    ]
    for fpath, pat, desc in STALE_CONSISTENCY_CHECKS:
        if fpath.exists() and re.search(pat, fpath.read_text(encoding="utf-8"), flags=re.I):
            errors.append(f"CONSISTENCY FAIL ({desc}) in {fpath.relative_to(root)}")

    # Strict 1-to-1 Sovereign Agent Isolation Gate (v6.0.0)
    roster_agent_ids = [a["id"] for a in roster["agents"]]
    disk_agent_ids = sorted([d.name for d in skills_dir.iterdir() if d.is_dir() and d.name.startswith("mechatronics-agent-")])
    if len(roster_agent_ids) != len(set(roster_agent_ids)):
        errors.append("ISOLATION FAIL: Duplicate agent IDs in roster.toml")
    if set(roster_agent_ids) != set(disk_agent_ids):
        errors.append(f"ISOLATION FAIL: roster agents vs disk mismatch: {set(roster_agent_ids) ^ set(disk_agent_ids)}")
    for aid in roster_agent_ids:
        if not (skills_dir / aid / "references" / "domain_playbook_and_dna.md").exists():
            errors.append(f"ISOLATION FAIL: Missing dedicated references/domain_playbook_and_dna.md in {aid}")

    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)

    print(f"PASS: Validated {len(expected_skills)} skills ({len(roster_agent_ids)} isolated specialists + {len(roster['workflows'])} workflows), 1-to-1 Isolation Gate, TOML manifests, and ZERO security/privacy leaks!")

if __name__ == "__main__":
    main()
