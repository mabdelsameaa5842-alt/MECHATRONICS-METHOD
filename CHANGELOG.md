# Changelog

## [2.1.0] - 2026-12-13
### Added
- **Hard Hidden-Path Guard (`FORBID_HIDDEN_PATHS`) in `setup.py`:** Automatically blocks creating projects inside `.gemini`, `AppData`, or `scratch` folders with `HALT: FORBIDDEN_HIDDEN_PATH`.
- **Dual Deliverables = Live RAG (`_mechatronics/RAG_INDEX.md` + `artifact_index.py --scan` + `GLOBAL_RAG_REGISTRY.json`):** Every deliverable written by any of the 25 agents is simultaneously a clean file and an indexed RAG entry searchable across projects via `knowledge.py --rag`.

## [2.0.0] - 2026-12-13
### Added
- **Agent #25 (`Julian` — `/mechatronics-agent-publisher`):** 50-Year Corporate & Institutional Publications Master & Mentor for all 24 agents — converts CAD/PCB/Simulink/FEA files into 300-600 DPI visual assets and embeds them into branded Executive PDFs and animated PPTX/HTML presentations.
- **Workflow #15 (`/mechatronics-publish-pack`):** Automated visual rendering + Executive PDF + Animated Deck builder.
- **File-First Delivery Architecture:** Viktor asks Project Name & Location on kickoff, creating 25 numbered agent folders (`00_Chief_Viktor/` .. `24_Publications_Julian/`) + `_Assets_Rendered/` + live `_mechatronics/artifact_index.json` (`artifact_index.py`).
- **Unified 3-Layer RAG (`knowledge.py --rag`):** Searches across the 800-Expert Canon, workspace map, and project `artifact_index.json`.
- **Execution Mode Selection (`[execution_modes]`):** Choose Desktop (`MATLAB`, `SolidWorks`, `Ansys`), Chrome Cloud (`MATLAB Online`, `Onshape`), or Open-Source (`FreeCAD`, `CalculiX`, `Python`).
- **Storage Guard (`storage_guard.py`):** Permanent disk-space hygiene monitor + YAML frontmatter check in `validate_manifests.py`.

## [1.0.0] - 2026-12-12
### Added
- Initial public release of **MECHATRONICS-METHOD**: Universal Multi-Agent Engineering OS for Mechatronics, Robotics, Industrial Automation, Automotive/EV, and Formula Student (FSAE).
- **Master Router (`/mechatronics` & `/mechatronics help`)** with deterministic Python runtime (`knowledge.py`, `setup.py`, `detect_mcp_env.py`, `resolve_customization.py`, `resolve_config.py`, `sheet_advisor.py`, `sequence_router.py`, `validate_manifests.py`).
- **24 Named Specialist Engineering Agents** (`Viktor` through `Toby`) with embedded `[sequence]` awareness, Upstream Rollback Guard, Mandatory Next-Step Guidance, and `STRICT_REAL_SOLVE` MCP contracts.
- **14 Engineering Workflows** including Print-Ready Drawing Pack + Automatic Sheet & Media Advisor (`A0-A4`, `Plotter Bond`, `Waterproof Tyvek`, `Matte Laminated`, `DIN 824`), 6-Lens Parallel Independent Review, and High-Collision Design Review Board (`PDR/CDR`).
- **800-Expert Engineering Knowledge Canon** spanning 32 engineering pillars and international standards (ISO, IEC, ASME, IPC, SAE, MISRA-C).
- Automated GitHub Actions CI validation (`validate.yml`).
