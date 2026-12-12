# Security & Privacy Policy

## Built-In Safety Principles
1. **Zero Telemetry & Zero Cloud Exfiltration:** All Python runtime scripts (`knowledge.py`, `setup.py`, `detect_mcp_env.py`, `sheet_advisor.py`, `sequence_router.py`) run 100% locally using Python's standard library. No data is ever sent to external servers.
2. **Local-Only MCP Execution:** Engineering tools (MATLAB, SolidWorks, FreeCAD, KiCad, LTspice, Ansys, STM32/PlatformIO) communicate over local stdio/loopback MCP transports only.
3. **Secret Hygiene:** Never commit API keys, GitHub tokens, CAD license keys, or `*.user.toml` personal override files into any repository. Our `.gitignore` and CI workflow (`validate_manifests.py`) automatically block common secret patterns.
4. **Controlled Failure Protocol (`HALT`):** No agent or workflow executes blind retries or destructive deletes on engineering files. Failures trigger an immediate `HALT`, root-cause diagnosis, Fix Plan approval, and Continuation Plan approval.

## Reporting a Vulnerability
If you discover a security issue, please open a private GitHub Security Advisory on this repository rather than posting sensitive details in a public issue.
