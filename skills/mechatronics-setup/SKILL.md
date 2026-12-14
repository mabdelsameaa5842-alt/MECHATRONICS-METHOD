---
name: mechatronics-setup
description: 'Environment, Full 12-Domain Toolchain/Alternatives & Experience Mode Setup (Think & Plan). Automatically scan all installed engineering apps, live MCP servers, and cloud/open-source alternatives via detect_mcp_env.py, configure experience_mode (beginner interactive course vs expert), initialize _mechatronics/config.toml + _Learning_Journey/, and report exact readiness.'
---
# Environment, Toolchain Alternatives & Experience Mode Setup (`/mechatronics-setup`)

**Category:** `Think & Plan`
**Mission:** Run a complete 12-domain scan of installed engineering software, live MCP servers, and cloud/open-source alternatives via `detect_mcp_env.py scan --markdown`, ask the user for `experience_mode` (`beginner` interactive course vs `expert`), and initialize `_mechatronics/config.toml`, `_Learning_Journey/`, and `_mechatronics/RAG_INDEX.md` non-destructively.

## Execution Protocol
1. Resolve customization via `resolve_customization.py --skill "{skill-root}" --project-root "{project-root}"`.
2. Run `python "{skill-root}/../mechatronics/scripts/detect_mcp_env.py" scan --markdown` and display the complete 12-domain table (Detected Local Apps + Live MCP Servers + Cloud/Open-Source Alternatives).
3. Ask the user to confirm:
   - **Visible Project Path** (never `.gemini/antigravity/scratch` or `AppData`),
   - **Experience Mode:** `🎓 beginner` (Interactive Course Mode — every step explained like a course and saved in `_Learning_Journey/`) vs `⚡ expert` (Direct Engineering),
   - **Tool Alternatives** for any domain not installed locally.
4. Run `setup.py --project-root "{project-root}" --experience-mode <beginner|expert>` (or `--set-mode <beginner|expert>` to switch an existing project).
5. **Controlled Failure Protocol:** On any tool/MCP/solver/check failure, emit `HALT: <REASON>`, diagnose root cause, present `INCIDENT_FIX_PLAN.md` (wait for user approval), verify the fix, then present `CONTINUATION_PLAN.md` (wait for second user approval) before continuing.
6. **Mandatory Next-Step Card:** Close by reporting verified readiness and directing the user to `/mechatronics-agent-chief` (**Viktor**) — applying `references/beginner_course_mode.md` if `experience_mode = "beginner"`.

## MECHATRONICS v4.0.0 Compact Runtime Contract (Zero-Bloat)
- **Pre-Flight & Post-Flight:** Run `render_skill.py --project-root "{project-root}" --skill "mechatronics-setup" --require-version 4` before work (`HALT` on missing upstream), and `--verify-deliverables` after work (`Pro-Tools-First Hard Lock`: SOLIDWORKS/Ansys/MATLAB/LTspice/KiCad/STM32 — zero silent fallback).
- **One-Stage-Per-Gate & Zero Self-Sign-Off:** Execute ONLY this stage thoroughly; log issues & rationale to `PROJECT_CHRONICLE.md` (`session_state.py --chronicle`), register files (`artifact_index.py`), save checkpoint (`session_state.py --checkpoint`), and require independent peer/Nadia/Claire review before `final`.
- **Mode & Storage:** Respect `experience_mode` (`beginner` -> 6-part lesson in `_Learning_Journey/` per `beginner_course_mode.md`), save native files in named tool folders (`D:\Workspace_Data\Mechatronics_Projects\<Project>`), and follow `visual_identity_spec.md` + `visual_qa_gate.py` (EN+AR PDF & PPTX) for publications.
- **Chat Speaker Prefix & Director Mode (`v4.0.0`):** In live chat, ALWAYS address the user as Engineering Director (`lead_engineer_name`) and prefix replies with your Icon + Name; when `experience_mode = "beginner"`, follow the live `expanded_learning_contract` from `render_skill.py --require-version 4` and pass `--require-lesson` to `session_state.py --checkpoint` (`HALT` exit 7 if lesson missing). Keep formal PDF/PPTX deliverables 100% free of internal agent names.
