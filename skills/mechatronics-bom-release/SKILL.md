---
name: mechatronics-bom-release
description: 'Final Manufacturing & Release Gate (vX.Y) (Review & Release). Verify all quality gates (0 ERC/DRC, SF PASS, Print-Ready Drawings + Sheet Card, Signed DFMEA, Priced BOM), package Release_vX.Y (STEP+PDF+DXF+Gerber+BOM+FW+Reports), and route to Viktor (chief) for Final Sign-Off.'
---
# Final Manufacturing & Release Gate (vX.Y) (`/mechatronics-bom-release`)

**Category:** `Review & Release`
**Mission:** Verify all quality gates (0 ERC/DRC, SF PASS, Print-Ready Drawings + Sheet Card, Signed DFMEA, Priced BOM), package Release_vX.Y (STEP+PDF+DXF+Gerber+BOM+FW+Reports), and route to Viktor (chief) for Final Sign-Off.

## Execution Protocol
1. Resolve customization via `resolve_customization.py --skill "{skill-root}" --project-root "{project-root}"`.
2. Verify all required upstream artifacts exist from `/mechatronics-agent-dfm`, `/mechatronics-review`. If an upstream artifact is missing or must be modified, trigger the **Upstream Rollback Guard** and advise re-invoking the owning upstream specialist first.
3. Execute deterministically using real MCP tools and Python helper scripts (`STRICT_REAL_SOLVE` — zero fabricated outputs).
4. **Controlled Failure Protocol:** On any tool/MCP/solver/check failure, emit `HALT: <REASON>`, diagnose root cause, present `INCIDENT_FIX_PLAN.md` (wait for user approval), verify the fix, then present `CONTINUATION_PLAN.md` (wait for second user approval) before continuing.
5. **Mandatory Next-Step Card:** Close every completed run by reporting verified outputs and directing the user to the exact mandatory next step: `/mechatronics-agent-chief` (and **Viktor** `/mechatronics-agent-chief` for Final Sign-Off on release).
