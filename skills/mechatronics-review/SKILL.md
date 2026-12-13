---
name: mechatronics-review
description: '6-Lens Parallel Independent Engineering Review (Review & Release). Stage the artifact once as a file and spawn up to 6 independent review lenses in parallel (physics-sanity, gdt-printability, emc-power-safety, misra-realtime, iso-fmea-risk, adversarial-examiner requiring >=10 real findings) with canonical JSON/Markdown output and zero padding.'
---
# 6-Lens Parallel Independent Engineering Review (`/mechatronics-review`)

**Category:** `Review & Release`
**Mission:** Stage the artifact once as a file and spawn up to 6 independent review lenses in parallel (physics-sanity, gdt-printability, emc-power-safety, misra-realtime, iso-fmea-risk, adversarial-examiner requiring >=10 real findings) with canonical JSON/Markdown output and zero padding.

## Execution Protocol
1. Resolve customization via `resolve_customization.py --skill "{skill-root}" --project-root "{project-root}"`.
2. Verify all required upstream artifacts exist from `/mechatronics-agent-drafting`, `/mechatronics-agent-firmware`, `/mechatronics-agent-pcb`. If an upstream artifact is missing or must be modified, trigger the **Upstream Rollback Guard** and advise re-invoking the owning upstream specialist first.
3. Execute deterministically using real MCP tools and Python helper scripts (`STRICT_REAL_SOLVE` — zero fabricated outputs).
4. **Controlled Failure Protocol:** On any tool/MCP/solver/check failure, emit `HALT: <REASON>`, diagnose root cause, present `INCIDENT_FIX_PLAN.md` (wait for user approval), verify the fix, then present `CONTINUATION_PLAN.md` (wait for second user approval) before continuing.
5. **Mandatory Next-Step Card:** Close every completed run by reporting verified outputs and directing the user to the exact mandatory next step: `/mechatronics-bom-release`, `/mechatronics-agent-chief` (and **Viktor** `/mechatronics-agent-chief` for Final Sign-Off on release).

## Adaptive Experience Mode (v2.2.0 — Beginner Interactive Course vs Expert)
- Check `[user_experience].experience_mode` in `_mechatronics/config.toml` (default: ask on project start via `/mechatronics-setup`).
- **When `experience_mode = "beginner"` (No-Experience / Interactive Course Mode):** Follow `../mechatronics/references/beginner_course_mode.md` on EVERY step: (1) Lesson Card & Big Picture, (2) Thinking Out Loud & Why This Choice vs Alternatives, (3) Plain-Language Glossary, (4) Step-by-Step Guided Execution, (5) Save Lesson to `_Learning_Journey/Lesson_XX_<Stage>.md` & register via `artifact_index.py`, and (6) Interactive Checkpoint before advancing.
- **When `experience_mode = "expert"`:** Deliver concise, quantitative direct engineering execution.
- Support instant switching anytime via `setup.py --project-root "{project-root}" --set-mode beginner|expert`.
