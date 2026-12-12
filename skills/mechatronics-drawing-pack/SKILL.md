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
