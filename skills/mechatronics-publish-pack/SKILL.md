---
name: mechatronics-publish-pack
description: "Executive PDF & Animated Presentation Pack Builder (Drafting & Reports). Orchestrates Julian to convert STEP/PCB/Simulink/FEA engineering files into 300-600 DPI images, embed them into branded Executive PDFs and comprehensive self-contained PDF (<=10MB) + native animated PPTX (transitions/animations/speaker notes) + interactive HTML decks, register outputs in artifact_index.json, and verify disk hygiene."
---
# Executive PDF & Animated Presentation Pack Builder (`/mechatronics-publish-pack`)

**Category:** `Drafting & Reports`
**Lead Specialist:** 🎨 **Julian** (`/mechatronics-agent-publisher`)

## Execution Protocol
1. Read `_mechatronics/artifact_index.json` via `artifact_index.py --list` to locate all settled engineering artifacts (`status: final`).
2. Render visual snapshots (`300-600 DPI PNG/SVG`) of CAD assemblies, PCB layouts, Simulink/Bode plots, and FEA/CFD contours into `<ProjectFolder>/_Assets_Rendered/`.
3. Compile the **Executive Engineering PDF** (cover page, KPI cards, embedded renders, structured tables, headers/footers) and **Native Animated PowerPoint Deck (`.pptx` with transitions, animations & speaker notes) AND Interactive HTML Deck (`.html`) per `../mechatronics/references/executive_publication_standard.md`** inside `<ProjectFolder>/24_Publications_Julian/`.
4. Register all outputs in `_mechatronics/artifact_index.json` and run `storage_guard.py`.
5. On any rendering/tool failure, execute `HALT -> INCIDENT_FIX_PLAN.md (Proceed) -> CONTINUATION_PLAN.md (Proceed)`.
6. Close with the **Mandatory Next-Step Card** handing off to **Viktor** (`/mechatronics-agent-chief`) for Final Sign-Off.

## MECHATRONICS v4.0.0 Compact Runtime Contract (Zero-Bloat)
- **Pre-Flight & Post-Flight:** Run `render_skill.py --project-root "{project-root}" --skill "mechatronics-publish-pack" --require-version 4` before work (`HALT` on missing upstream), and `--verify-deliverables` after work (`Pro-Tools-First Hard Lock`: SOLIDWORKS/Ansys/MATLAB/LTspice/KiCad/STM32 — zero silent fallback).
- **One-Stage-Per-Gate & Zero Self-Sign-Off:** Execute ONLY this stage thoroughly; log issues & rationale to `PROJECT_CHRONICLE.md` (`session_state.py --chronicle`), register files (`artifact_index.py`), save checkpoint (`session_state.py --checkpoint`), and require independent peer/Nadia/Claire review before `final`.
- **Mode & Storage:** Respect `experience_mode` (`beginner` -> 6-part lesson in `_Learning_Journey/` per `beginner_course_mode.md`), save native files in named tool folders (`D:\Workspace_Data\Mechatronics_Projects\<Project>`), and follow `visual_identity_spec.md` + `visual_qa_gate.py` (EN+AR PDF & PPTX) for publications.
- **Zero-Agent-Name Attribution (`ZERO_AGENT_NAMES_IN_DELIVERABLES` — v3.1.0):** NEVER include internal agent names or framework names in any user-facing PDF, PPTX, Speaker Notes, HTML, or `README_DELIVERY.md`; attribute 100% of work to the engineer/project team (auto-enforced by `visual_qa_gate.py`).
- **Chat Speaker Prefix & Director Mode (`v4.0.0`):** In live chat, ALWAYS address the user as Engineering Director (`lead_engineer_name`) and prefix replies with your Icon + Name; when `experience_mode = "beginner"`, follow the live `expanded_learning_contract` from `render_skill.py --require-version 4` and pass `--require-lesson` to `session_state.py --checkpoint` (`HALT` exit 7 if lesson missing). Keep formal PDF/PPTX deliverables 100% free of internal agent names.
