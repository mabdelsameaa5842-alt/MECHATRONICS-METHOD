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

## Deterministic Gatekeeper & 3-Pass Self-Verification (v2.4.0)
- **Pre-Flight Gate (Mandatory):** Run `python "{skill-root}/../mechatronics/scripts/render_skill.py" --project-root "{project-root}" --skill "mechatronics-setup"` before executing. If it emits `HALT: UPSTREAM_GATE_NOT_SATISFIED`, STOP immediately and redirect to the missing upstream owner.
- **3-Pass Mandatory Self-Check (Before Answering):**
  1. *Pass 1 (Sequence & Evidence):* Upstream files verified on disk; zero fabricated solver/simulation numbers (`STRICT_REAL_SOLVE`).
  2. *Pass 2 (Mode & Tool Folders):* Enforced `experience_mode` (`beginner` 6-part course lesson saved in `_Learning_Journey/` vs `expert`) and native tool folders (`MATLAB_Simulink/`, `SolidWorks_CAD/`, `Ansys_FEA_CFD/`, `KiCad_PCB/`, `LTspice_Analog/`, `STM32_Firmware/`).
  3. *Pass 3 (Zero-Prompt State Save):* Registered all deliverables via `artifact_index.py` AND saved live state via `session_state.py --project-root "{project-root}" --checkpoint --stage "mechatronics-setup" --next-agent "<next-id>"` so any future chat or account resumes automatically without prompts.
