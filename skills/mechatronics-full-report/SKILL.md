---
name: mechatronics-full-report
description: 'Comprehensive Engineering Report & Thesis Builder (Drafting & Reports). Compile verified outputs from dynamics, control, FEA/CFD, PCB, firmware, HIL, and BOM into publication-grade SRS/SDS reports, graduation thesis chapters, or client proposals ready for WordCraft/PdfCraft/DeckCraft.'
---
# Comprehensive Engineering Report & Thesis Builder (`/mechatronics-full-report`)

**Category:** `Drafting & Reports`
**Mission:** Compile verified outputs from dynamics, control, FEA/CFD, PCB, firmware, HIL, and BOM into publication-grade SRS/SDS reports, graduation thesis chapters, or client proposals ready for WordCraft/PdfCraft/DeckCraft.

## Execution Protocol
1. Resolve customization via `resolve_customization.py --skill "{skill-root}" --project-root "{project-root}"`.
2. Verify all required upstream artifacts exist from `/mechatronics-agent-dfm`. If an upstream artifact is missing or must be modified, trigger the **Upstream Rollback Guard** and advise re-invoking the owning upstream specialist first.
3. Execute deterministically using real MCP tools and Python helper scripts (`STRICT_REAL_SOLVE` — zero fabricated outputs).
4. **Controlled Failure Protocol:** On any tool/MCP/solver/check failure, emit `HALT: <REASON>`, diagnose root cause, present `INCIDENT_FIX_PLAN.md` (wait for user approval), verify the fix, then present `CONTINUATION_PLAN.md` (wait for second user approval) before continuing.
5. **Mandatory Next-Step Card:** Close every completed run by reporting verified outputs and directing the user to the exact mandatory next step: `/mechatronics-agent-chief` (and **Viktor** `/mechatronics-agent-chief` for Final Sign-Off on release).
