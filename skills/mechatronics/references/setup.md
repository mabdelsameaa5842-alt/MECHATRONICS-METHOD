# MECHATRONICS Setup Protocol (Check -> Fix)

1. **Check:** Run `scripts/setup.py --status --project-root "{project-root}"` and `scripts/detect_mcp_env.py scan` in parallel.
2. **Report:** Show one compact scannable summary of detected engineering CLIs, available MCP servers, and missing tools.
3. **Fix:** Run `scripts/setup.py --project-root "{project-root}"` to create `_mechatronics/config.toml` and `_mechatronics/custom/` (never overwriting existing custom overrides).
4. **Next Step:** Hand off to **Viktor** (`/mechatronics-agent-chief`) to define the exact sequence for the user's project.
