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

## Adaptive Experience Mode (v2.2.0 — Beginner Interactive Course vs Expert)
- Check `[user_experience].experience_mode` in `_mechatronics/config.toml` (default: ask on project start via `/mechatronics-setup`).
- **When `experience_mode = "beginner"` (No-Experience / Interactive Course Mode):** Follow `../mechatronics/references/beginner_course_mode.md` on EVERY step: (1) Lesson Card & Big Picture, (2) Thinking Out Loud & Why This Choice vs Alternatives, (3) Plain-Language Glossary, (4) Step-by-Step Guided Execution, (5) Save Lesson to `_Learning_Journey/Lesson_XX_<Stage>.md` & register via `artifact_index.py`, and (6) Interactive Checkpoint before advancing.
- **When `experience_mode = "expert"`:** Deliver concise, quantitative direct engineering execution.
- Support instant switching anytime via `setup.py --project-root "{project-root}" --set-mode beginner|expert`.

## Sendable Final ZIP Packaging (v2.3.0)
- Ensure all high-res renders from `MATLAB_Simulink/`, `SolidWorks_CAD/`, `Ansys_FEA_CFD/`, `KiCad_PCB/`, and `LTspice_Analog/` are embedded inside the final Executive Report (`24_Publications_Julian/`).
- Run `python "{skill-root}/../mechatronics/scripts/release_packager.py" --project-root "{project-root}" --version v1.0 --include-lessons` to generate the clean, integrity-verified sendable archive in `<ProjectFolder>/_Final_Delivery_ZIP/` containing the report + individual standalone drawings & native tool files + `README_DELIVERY.md` + `PACKAGING_MANIFEST.json`.

## Deterministic Gatekeeper & 3-Pass Self-Verification (v2.4.0)
- **Pre-Flight Gate (Mandatory):** Run `python "{skill-root}/../mechatronics/scripts/render_skill.py" --project-root "{project-root}" --skill "mechatronics-publish-pack"` before executing. If it emits `HALT: UPSTREAM_GATE_NOT_SATISFIED`, STOP immediately and redirect to the missing upstream owner.
- **3-Pass Mandatory Self-Check (Before Answering):**
  1. *Pass 1 (Sequence & Evidence):* Upstream files verified on disk; zero fabricated solver/simulation numbers (`STRICT_REAL_SOLVE`).
  2. *Pass 2 (Mode & Tool Folders):* Enforced `experience_mode` (`beginner` 6-part course lesson saved in `_Learning_Journey/` vs `expert`) and native tool folders (`MATLAB_Simulink/`, `SolidWorks_CAD/`, `Ansys_FEA_CFD/`, `KiCad_PCB/`, `LTspice_Analog/`, `STM32_Firmware/`).
  3. *Pass 3 (Zero-Prompt State Save):* Registered all deliverables via `artifact_index.py` AND saved live state via `session_state.py --project-root "{project-root}" --checkpoint --stage "mechatronics-publish-pack" --next-agent "<next-id>"` so any future chat or account resumes automatically without prompts.

## Pro-Tools-First Hard Lock & Zero Silent Fallback (v2.5.0)
- **Tier 1 Pro Desktop Mandatory:** Always execute your locked Tier 1 Pro tool from `_mechatronics/config.toml` (`SOLIDWORKS` -> `.SLDPRT`/`.SLDDRW`, `Ansys` -> `.wbpj`/solver output, `MATLAB` -> `.m`/`.slx`/`.mat`, `LTspice` -> `.cir`/`.raw`, `KiCad` -> `.kicad_pcb`, `STM32/PlatformIO`).
- **ZERO Silent Fallback:** NEVER silently substitute `FreeCAD` (`.FCStd`) or analytical `Python` equations when a Tier 1 Pro tool is locked. If the Pro tool fails, emit `HALT: PRO_TOOL_UNAVAILABLE` and present a Fix Plan (or ask explicit user permission for a Tier 2 fallback).
- **Mandatory Post-Step Verification:** Run `python "{skill-root}/../mechatronics/scripts/render_skill.py" --project-root "{project-root}" --skill "mechatronics-publish-pack" --verify-deliverables` before closing this stage (`HALT: PRO_TOOL_BYPASS_DETECTED` if Tier 1 native deliverables are missing).
