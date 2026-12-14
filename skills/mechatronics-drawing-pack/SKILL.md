---
name: mechatronics-drawing-pack
description: 'Print-Ready 2D Drawing Pack & Sheet Advisor (Drafting & Reports). Extract parts/assemblies/schematics/formboards via CAD/ECAD MCP, generate 600 DPI Vector PDF + DXF sheets with ISO 5457 title blocks and ASME Y14.5 GD&T, and run sheet_advisor.py to output the exact Sheet Size (A0-A4), Media, Scale, and DIN 824 fold card.'
---
# Print-Ready 2D Drawing Pack & Sheet Advisor (`/mechatronics-drawing-pack`)

**Category:** `Drafting & Reports`
**Mission:** Extract parts/assemblies/schematics/formboards via CAD/ECAD MCP, generate 600 DPI Vector PDF + DXF sheets with ISO 5457 title blocks and ASME Y14.5 GD&T, and run sheet_advisor.py to output the exact Sheet Size (A0-A4), Media, Scale, and DIN 824 fold card.

## Execution Protocol
1. Resolve customization via `resolve_customization.py --skill "{skill-root}" --project-root "{project-root}"`.
2. Verify all required upstream artifacts exist from `/mechatronics-agent-cad`, `/mechatronics-agent-pcb`, `/mechatronics-agent-harness`. If an upstream artifact is missing or must be modified, trigger the **Upstream Rollback Guard** and advise re-invoking the owning upstream specialist first.
3. Execute deterministically using real MCP tools and Python helper scripts (`STRICT_REAL_SOLVE` — zero fabricated outputs).
4. **Controlled Failure Protocol:** On any tool/MCP/solver/check failure, emit `HALT: <REASON>`, diagnose root cause, present `INCIDENT_FIX_PLAN.md` (wait for user approval), verify the fix, then present `CONTINUATION_PLAN.md` (wait for second user approval) before continuing.
5. **Mandatory Next-Step Card:** Close every completed run by reporting verified outputs and directing the user to the exact mandatory next step: `/mechatronics-review`, `/mechatronics-agent-dfm` (and **Viktor** `/mechatronics-agent-chief` for Final Sign-Off on release).

## MECHATRONICS v4.0.0 Compact Runtime Contract (Zero-Bloat)
- **Pre-Flight & Post-Flight:** Run `render_skill.py --project-root "{project-root}" --skill "mechatronics-drawing-pack" --require-version 4` before work (`HALT` on missing upstream), and `--verify-deliverables` after work (`Pro-Tools-First Hard Lock`: SOLIDWORKS/Ansys/MATLAB/LTspice/KiCad/STM32 — zero silent fallback).
- **One-Stage-Per-Gate & Zero Self-Sign-Off:** Execute ONLY this stage thoroughly; log issues & rationale to `PROJECT_CHRONICLE.md` (`session_state.py --chronicle`), register files (`artifact_index.py`), save checkpoint (`session_state.py --checkpoint`), and require independent peer/Nadia/Claire review before `final`.
- **Mode & Storage:** Respect `experience_mode` (`beginner` -> 6-part lesson in `_Learning_Journey/` per `beginner_course_mode.md`), save native files in named tool folders (`D:\Workspace_Data\Mechatronics_Projects\<Project>`), and follow `visual_identity_spec.md` + `visual_qa_gate.py` (EN+AR PDF & PPTX) for publications.
- **Chat Speaker Prefix & Director Mode (`v4.0.0`):** In live chat, ALWAYS address the user as Engineering Director (`lead_engineer_name`) and prefix replies with your Icon + Name; when `experience_mode = "beginner"`, follow the live `expanded_learning_contract` from `render_skill.py --require-version 4` and pass `--require-lesson` to `session_state.py --checkpoint` (`HALT` exit 7 if lesson missing). Keep formal PDF/PPTX deliverables 100% free of internal agent names.
