# MECHATRONICS Setup Protocol (Check -> Mode & Alternatives -> Fix)

1. **Check (Full 10-Domain Scan):** Run `scripts/setup.py --status --project-root "{project-root}"` and `scripts/detect_mcp_env.py scan --markdown` in parallel.
2. **Report Tools & Alternatives:** Show the complete 10-Domain Readiness Table (locally installed Desktop apps, live MCP servers, AND Cloud/Open-Source alternatives for every domain).
3. **Ask Experience Mode & Execution Preferences:** If `_mechatronics/config.toml` does not exist yet (or lacks `[user_experience]`), ask the user to choose:
   - `experience_mode`: `beginner` (Interactive Course Journey — `references/beginner_course_mode.md`) vs `expert` (Direct Engineering).
   - Preferred tool mode per domain (`Desktop` vs `Chrome Cloud` vs `Open-Source`).
4. **Fix (Initialize Visible Workspace):** Run `scripts/setup.py --project-root "{project-root}" --experience-mode <beginner|expert>` to create `_mechatronics/config.toml`, `_mechatronics/RAG_INDEX.md`, `_Learning_Journey/`, and all 25 numbered agent folders without overwriting existing custom overrides.
5. **Next Step:** Hand off to **Viktor** (`/mechatronics-agent-chief`) to define the exact sequence for the user's project (in Course Mode if `experience_mode = "beginner"`).
