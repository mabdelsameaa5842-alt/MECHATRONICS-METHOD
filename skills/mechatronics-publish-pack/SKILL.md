---
name: mechatronics-publish-pack
description: "Executive PDF & Animated Presentation Pack Builder (Drafting & Reports). Orchestrates Julian to convert STEP/PCB/Simulink/FEA engineering files into 300-600 DPI images, embed them into branded Executive PDFs and animated PPTX/HTML decks, register outputs in artifact_index.json, and verify disk hygiene."
---
# Executive PDF & Animated Presentation Pack Builder (`/mechatronics-publish-pack`)

**Category:** `Drafting & Reports`
**Lead Specialist:** 🎨 **Julian** (`/mechatronics-agent-publisher`)

## Execution Protocol
1. Read `_mechatronics/artifact_index.json` via `artifact_index.py --list` to locate all settled engineering artifacts (`status: final`).
2. Render visual snapshots (`300-600 DPI PNG/SVG`) of CAD assemblies, PCB layouts, Simulink/Bode plots, and FEA/CFD contours into `<ProjectFolder>/_Assets_Rendered/`.
3. Compile the **Executive Engineering PDF** (cover page, KPI cards, embedded renders, structured tables, headers/footers) and **Animated Presentation Deck (`PPTX` / `Interactive HTML`)** inside `<ProjectFolder>/24_Publications_Julian/`.
4. Register all outputs in `_mechatronics/artifact_index.json` and run `storage_guard.py`.
5. On any rendering/tool failure, execute `HALT -> INCIDENT_FIX_PLAN.md (Proceed) -> CONTINUATION_PLAN.md (Proceed)`.
6. Close with the **Mandatory Next-Step Card** handing off to **Viktor** (`/mechatronics-agent-chief`) for Final Sign-Off.
