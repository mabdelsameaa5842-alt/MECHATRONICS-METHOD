# Changelog

## [7.1.0] - 2026-12-17 — Anti-Fake Pro Execution Gate, Real 3dsMax Walkthroughs, 18-Layer AutoCAD, Chrome Brainstorm Wait Gate & Luxury Editorial Standard
- **Universal Anti-Fake & Real Pro-Tool Gate (`universal_pro_artifact_gate.py`, Exit Code `10`):**
  - Strictly bans `matplotlib` for architectural/structural/CAD plans, 3D building massings, or ArchViz boards (`ANTI_MATPLOTLIB_CAD_BAN`).
  - Rejects static PNG slideshow fakes pretending to be 3D walkthrough videos and cropped client concept boards (`REAL_3DSMAX_AND_ANTI_SLIDESHOW_GATE`).
  - Verifies `_mechatronics/BRAINSTORM_OPENED.json` live Chrome PID proof (`BRAINSTORM_LAUNCH_HARD_GATE`).
- **Real Pro Execution Runners & Bridges:**
  - Added `skills/mechatronics-agent-archviz/scripts/max_walkthrough_runner.py` (`3dsmaxbatch.exe` real 3D camera walkthrough -> `.max` + `>=60` rendered frames + `3dsmaxbatch_run.log`).
  - Added `skills/mechatronics-agent-bim/scripts/cad_multilayer_builder.py` (18 ISO/AIA Layers + `ezdxf` + `AutoCAD 2025 accoreconsole.exe` `.dwg` & 600 DPI Vector PDF).
  - Added `skills/mechatronics-agent-bim/scripts/revit_project_bridge.py` + `revit_2025_official_templates_and_snowdon_benchmark.md` linking `D:\Templates\Default_M_ENU.rte` and all 7 `Snowdon Towers` discipline `.rvt` samples.
- **Executive Editorial Visual Identity & QA (`visual_identity_spec.md` + `visual_qa_gate.py`):**
  - Archived user's luxury Brown/Beige Real-Estate PPTX, Architecture Brochure ZIP, and `Kiann_Pro_Official_Logo.jpg` into Julian's `DOMAIN_TEMPLATES/Executive_Benchmarks/`.
  - Updated `visual_qa_gate.py` to block all 41 internal agent names AND enforce editorial conciseness (`<= 220` words/slide).
- **Mandatory Chrome Brainstorm Wait Gate (`brainstorm_engine.py` + `SKILL.md`):** Explicitly launches `chrome.exe --new-window`, writes `BRAINSTORM_OPENED.json`, and requires waiting for the Engineering Director's selection before planning or coding.

## [7.0.0] - 2026-12-17 — Vorder Sovereign Engineering OS (`41` Isolated Specialists, `18` Workflows, 4-Zone CDE, Continuous Learning & Universal Tool-Fault Triage)
- **9 New Sovereign Isolated Specialists (`Stages 32–40`):**
  - `🧭 Selim` (`mechatronics-agent-dispatcher`): Always-On Global Intent Monitor, Brainstorming Router & Dynamic Isolated-Task Dispatcher.
  - `🗺️ Samir` (`mechatronics-agent-civil-infra`): Civil Infrastructure, Site Grading, Roads & Hydrology (`Autodesk Civil 3D 2024`).
  - `🏗️ Farida` (`mechatronics-agent-structural-civil`): Structural Civil, RC/Steel & Seismic Codes (`Autodesk Robot Structural Analysis 2025`).
  - `🔎 Bassel` (`mechatronics-agent-bim-clash`): 4D/5D BIM Coordination, Clash Detection & TimeLiner (`Autodesk Navisworks Manage 2024`).
  - `🎨 Salma` (`mechatronics-agent-archviz`): Photorealistic Architectural & Industrial Visualization (`Autodesk 3ds Max 2024` + ArtCraft Suite).
  - `⚙️ Hossam` (`mechatronics-agent-inventor-plm`): Heavy Machinery, Sheet Metal & Tube/Pipe Routing (`Autodesk Inventor Professional 2024`).
  - `🗂️ Nour` (`mechatronics-agent-document-control`): ISO 19650 4-Zone Commercial CDE & PLM Release Governor (`cde_4zone_manager.py`).
  - `🏭 Khaled` (`mechatronics-agent-production-lines`): Turnkey Production Lines, OEE/Takt-Time (`SimPy` + `MATLAB`) & FAT/SAT Lead.
  - `🩺 Adel` (`mechatronics-agent-tool-doctor`): Engineering Software Diagnostics & Universal Tool-Fault Triage Lead.
- **2 New Workflows (`#17–#18`):** `/mechatronics-auto-dispatch` and `/mechatronics-production-line-studio`.
- **3 Constitutional Laws Enforced in Code:** `1-Agent = 1-Task = 1-Vault` (`41 x 8`-asset vaults in `agent_memory.py` with `--learn` & `--verify-learning-delta`), High-Collision Persona War Rooms, and **Universal Pro-Tool Halt & Triage (`HALT: PRO_TOOL_MISSING_OR_FAULT`, exit code 8 -> escalate to `Adel`)**.
- **230-Method Bilingual Chrome Brainstorming Studio** (`+50` new Civil/Structural/Production-Lines/Commercial-CDE methods) + **114 Global Domains** + `sync_pro_desktop_hub.py` + `NREL EnergyPlus 26.2.0` + `ifcopenshell` + `simpy`.

## [6.0.0] - 2026-12-16
### Added
- **Full BIM, Rooftop Cooling-Cycle & Sovereign-vs-Silicon TCO Suite (49 Skills: 1 Master + 32 Sovereign Specialists + 16 Workflows, 16 Domains):**
  - `🏛️ Layla` (`/mechatronics-agent-bim`, Stage 28): ISO 19650, IFC 4.3, Revit/`.NET` API, Clash Detection & `ECP 201` Structural Loads.
  - `❄️ Omar` (`/mechatronics-agent-mep-hvac`, Stage 29): Full Chip-to-Rooftop Closed Cooling-Cycle Simulation under Cairo `+45°C` Peak (`bim_facility_engine.py` + EnergyPlus + Ansys Fluent + MATLAB) & Facility Power/PUE.
  - `💰 Rami` (`/mechatronics-agent-facility-tco`, Stage 30): 5D BIM BOQ & Ruthless 5-Year Sovereign-vs-Silicon TCO Competitiveness Gate.
  - `🎬 Ziad` (`/mechatronics-agent-video-capture`, Stage 31 — **FIXED MOTION & VIDEO TASK**): Deterministic `1080p H.264 .mp4` generator (`video_capture_engine.py`: `stitch-frames`, `record-window`, `verify-video` + 6-keyframe `Claire` QA) for every CAD assembly, angle/efficiency/pulse graph, CFD/FEA animation, BIM 4D walkthrough, and live OS/app recording.
  - `/mechatronics-bim-studio` (Workflow #16) + `180`-Method Chrome Brainstorm Studio (15 Domains).
- **Strict 1-to-1 Sovereign Isolation Across All 32 Specialists:** Dedicated `references/domain_playbook_and_dna.md` inside every specialist skill + 6-asset Permanent Company Brain Vault (`PITFALLS_NEVER_REPEAT.md` + `DOMAIN_TEMPLATES/`) + automated `1-to-1 Isolation Gate` in `validate_manifests.py`.

## [5.2.0] - 2026-12-15
### Added
- **Specialist #28 (`Stage 27` — `🎙️ Karim` / `/mechatronics-agent-voice-brief`) — Permanent Final Fixed Task (`44` Skills Total):** Independent Egyptian Arabic Executive Voice Briefing & Dialect QA Lead permanently wired as `Step K+5` after Viktor's Verdict.
- **Studio Egyptian Voice Engine (`voice_brief_engine.py` + `egyptian_dialect_master_prompt.md` + `egyptian_engineering_lexicon.json`):** Strictly bans robotic `gTTS`; uses Tier-1 `Gemini Native TTS` (`gemini-3.8-flash-tts`) or Tier-2 `Microsoft Neural Egyptian Arabic` (`ar-EG-ShakirNeural` / `ar-EG-SalmaNeural`) + `ffmpeg -14 LUFS` mastering, self-learning pronunciation lexicon RAG, and mandatory 3-Pass Audio Listen-Back QA via `read_file`.

## [5.1.0] - 2026-12-15
### Added
- **Permanent Cross-Project Self-Learning Company Brain (`agent_memory.py` -> `D:\Workspace_Data\Mechatronics_Company_Brain\`):** Every one of the 27 specialists owns a permanent lifetime headquarters (`IDENTITY_CARD.md`, `CAREER_EXPERIENCE_LOG.md`, `REUSABLE_PLAYBOOK.md`, `PERSONAL_RAG_INDEX.json`) that accumulates speed-ups, verified snippets, and avoided pitfalls across ALL projects.
- **Per-Agent Private Project Memory & Scoped RAG (`AGENT_MEMORY.md` + `AGENT_RAG.json` + `knowledge.py --agent <id> --rag`):** Isolates every specialist's private project memory and file index from other domains, auto-injected into every isolated task by `render_skill.py`.
- **Clean Two-Zone Project Architecture (`setup.py` + `release_packager.py`):** Strictly separates clean final deliverables (`00_FINAL_DELIVERABLES/`) from internal specialist offices (`_INTERNAL_TEAM_OFFICE/Agents/`, `War_Room_Logs/`, `_Brainstorming/`, `_Learning_Journey/`), with 100% backward compatibility for existing projects.

## [5.0.0] - 2026-12-15
### Added
- **True Isolated-Subagent Execution & 3-Round High-Collision War Room (`references/war_room_and_subagent_protocol.md` + `RENDERER_VERSION = 5`):** Eliminates monolithic roleplay soup (`Elena + Freya + Viktor:` in 1 turn). Enforces 1 dedicated visible task/subagent per active specialist (`1..K`), followed by 3 separate War Room rounds (`Round 1: Cross-Domain Clashes` -> `Round 2: Forced Redesign BEFORE -> AFTER` -> `Round 3: Nadia + Claire + Iris Adversarial Stress-Test`), closing ALWAYS with **Viktor's Binding Final Verdict** (`APPROVE` | `REJECT & REWORK <Specialist>` | `ESCALATE TO ENGINEERING DIRECTOR`).
- **27-Specialist Engineering Persona DNA (`references/specialist_personas_dna.md`):** Distinct engineering voices, non-negotiable physics red lines, and primary War Room clash partners injected live via `render_skill.py --require-version 5`.
- **160-Method High-Precision Chrome Brainstorming Studio (`brainstorm-composer.html` + `mechatronics-methods.csv`):** Expanded from 50 to **160 deep mechatronics methods across 14 engineering domains**, with `Great For` Goal Filters, `AI Chooses +1`, `Invent +1`, `Random 4`, **Zero-Stub Rich Precision Prompts** (full execution directive + mandatory quantitative deliverable + v5.0.0 War Room protocol), Obsidian/Emerald/Lime UI, EN default + instant `EN | عربي` RTL toggle, and `--keep-alive` persistent Chrome launch.

## [4.1.1] - 2026-12-15
### Changed
- **Premium `MohamedPortfolio`-Grade Chrome Brainstorming UI (`brainstorm-composer.html`):** Upgraded to Obsidian Dark Studio aesthetic (`#07090c` + Emerald `#10b981` + Electric Lime `#a3f717` + Architectural Blueprint Grid + Floating Glass Pill Navbar + Dark/Light Theme toggle), **English (`EN`) default** with instant **`EN | عربي`** full LTR/RTL switcher, live removable selected-method pills tray, `/` keyboard search shortcut, and animated copy toast (100% offline).
### Fixed
- Fixed RFC-4180 CSV quoting in `mechatronics-methods.csv` so all 50 English and Arabic method descriptions parse cleanly with zero split fields.

## [4.1.0] - 2026-12-15
### Added
- **Interactive Chrome Brainstorming Studio (`/mechatronics-brainstorm v4.1.0`):** Self-contained offline bilingual (Arabic/English) Chrome UI (`assets/brainstorm-composer.html` + `assets/mechatronics-methods.csv` + `scripts/brainstorm_engine.py`) with **50 engineering ideation methods** across 8 categories, Agent Stance selector (`facilitator`, `co-inventor`, `autonomous`), Random Pick, Invent N, 1-click Copy Prompt, and persistent `_Brainstorming/<slug>/ideas.md` logging + Live RAG indexing.
- **14 Engineering Domains & 41 Standardized Project Folders:** Expanded `detect_mcp_env.py`, `setup.py`, `release_packager.py`, and `references/mcp_routing.md` with `#13 Digital IC, FPGA & RTL Processor Simulation (Icarus Verilog + GTKWave -> RTL_Verilog_Sim/)` and `#14 OS, RISC-V & ARM Full-System Emulation (QEMU -> OS_QEMU_Sim/)`, plus `_Brainstorming/`.
- **Universal 3-Pass Deep Audit (`UNIVERSAL_3PASS_DEEP_AUDIT`):** Injected into EVERY specialist & workflow via `render_skill.py` (`universal_3pass_deep_audit_contract`) and Law 20 of `SKILL.md` so even text responses, engineering math, architecture decisions, and code undergo 3 deep passes (Self-Physics -> Adjacent-Domain Peer -> Independent Nadia/Claire Audit) before reaching the Engineering Director.

## [4.0.0] - 2026-12-14
### Added
- **Live Deterministic Runtime Compiler (`render_skill.py`, `RENDERER_VERSION = 4` + `--require-version 4`):** Dynamically injects the Engineering Director identity (`lead_engineer_name`), mandatory live Chat Speaker Prefix (`Icon + Name`), Full-Employee Workflow Contract, live upstream handoff files (`artifact_index.json` + `USER_INPUT_ASSETS.json`), and the full 6-Part Deep Expanded Learning Contract whenever `experience_mode = "beginner"`.
- **Hard Beginner-Lesson Exit Gate (`session_state.py --checkpoint --require-lesson`):** Emits `HALT: MISSING_BEGINNER_LESSON` (exit code `7`) if a stage attempts to close in `beginner` mode without saving its expanded lesson inside `_Learning_Journey/`.
- **Clear Separation of Chat Transparency vs Formal Report Attribution:** Live chat always shows the acting specialist & teaches in full depth; formal PDFs/PPTXs remain 100% free of internal agent names and credited to the Engineering Director.

## [3.2.0] - 2026-12-14
### Added
- **Deterministic Physical Completeness Gate (`scripts/engineering_quality_gate.py` — Exit Code 6):** Rejects sparse/unrouted schematic-less KiCad PCBs (`<25` footprints or `<40` copper traces or missing `.kicad_sch`), blank undimensioned 2D DXF drawings (`<6` real `DIMENSION` entities), and ignored user CAD assets (`USER_INPUT_ASSETS.json`).
- **Engineering Craftsmanship & Mandatory Visual Inspection Standard (`references/engineering_visual_craftsmanship_standard.md`):** Mandates opening EVERY CAD/2D/PCB/FEA `.png` via `read_file` before any `PASS`, bans primitive floating-block CAD, and requires `assert feat is not None` + `CloseDoc()` in SOLIDWORKS COM scripts.

## [3.1.0] - 2026-12-14
### Added
- **Full-System Digital-Twin Assembly & Coupled Multi-Physics Simulation Protocol (`references/full_system_digital_twin_protocol.md`):** Mandates building bare-to-full-system SOLIDWORKS assemblies (`.SLDASM`) + coupled Ansys full-system FEA/thermal + coupled MATLAB/Simulink vehicle+controller closed-loop simulations whenever real chassis/machine drawings are provided, with full professor-grade quantitative documentation.
- **Strict Zero-Agent-Name Attribution Law (`ZERO_AGENT_NAMES_IN_DELIVERABLES` + `visual_qa_gate.py` `AGENT_NAME_LEAK` detector):** Prohibits any internal agent name (English or Arabic) or framework name from appearing in any user-facing PDF, PPTX, Speaker Notes, HTML, or `README_DELIVERY.md` (auto-rejected with exit code `5`).

## [3.0.0] - 2026-12-14
### Added
- **2 New Independent QA & Audit Specialists (27 Agents + 15 Workflows = 43 Skills):**
  - **Claire (`/mechatronics-agent-qa-visual`, Stage 25):** Automated PDF/PPTX visual & bilingual QA gatekeeper (`scripts/visual_qa_gate.py` using `PyMuPDF` word-bbox collision/overflow detection + `python-pptx` checks). Emits `HALT: VISUAL_QA_REJECTED` (exit 5) on any overlapping table text, page overflow, broken Arabic RTL, or missing animations/speaker notes.
  - **Nadia (`/mechatronics-agent-auditor`, Stage 26):** Independent cross-domain technical auditor enforcing 2nd/3rd-pass cross-tool verification and zero self-sign-off.
- **Official Light Academic Visual Identity & Mandatory Bilingual EN+AR Editions (`references/visual_identity_spec.md`):** Modeled on clean light academic slides (`Arial/Calibri/Tahoma`, `Paragraph()` wrapped tables, `arabic-reshaper` + `python-bidi` RTL shaping) delivering `_EN.pdf`, `_AR.pdf`, `_EN.pptx`, and `_AR.pptx`.
- **Full Project History Ledger (`session_state.py --chronicle` -> `_mechatronics/PROJECT_CHRONICLE.md`)** and **`release_packager.py --clean-old`** (retains only the latest verified release ZIP).
### Changed
- **Token Optimization (~45–60% Boilerplate Compression):** Consolidated repeated v2.0–v2.6 boilerplate across all sub-skills into one compact `v3.0.0` runtime contract dynamically enforced by `render_skill.py`.

## [2.7.0] - 2026-12-14
### Added
- **Triple Executive Publication Mandate (`references/executive_publication_standard.md` + `session_state.py` `PUBLICATION_PACK` gate):** Enforces delivering BOTH a Self-Contained Comprehensive Engineering Report (`.pdf <= 10 MB`, WhatsApp-ready) AND a Native Animated PowerPoint (`.pptx` with Transitions, Entrance Animations & Speaker Notes) PLUS Interactive `.html` and Sendable `.zip`. `render_skill.py --skill mechatronics-agent-publisher --verify-deliverables` halts if either `.pdf` or `.pptx` is missing.
- **Automated Zero-Conflict CI Checks (`validate_manifests.py`):** Prevents stale count or ZIP-bucket regressions automatically.
### Fixed
- Fixed `release_packager.py` `README_DELIVERY.md` bucket keys (`06_ECAD_PCB_SPICE_Proteus` & `08_Measurements_DAQ_BOM_Safety`) so file counts match the actual ZIP folders 100%.
- Unified all stale references (`25 agents`, `15 workflows`, `12 domains`) across all 41 skills, `roster.toml`, `help.md`, `setup.md`, and `detect_mcp_env.py`.

## [2.6.0] - 2026-12-14
### Added
- **12-Domain Toolchain Scanner (`detect_mcp_env.py v2.6.0`):** Expanded from 10 to 12 domains by adding `#11 MCU & Circuit Co-Simulation (Proteus VSM / Wokwi / Renode)` and `#12 Measuring, Metrology & Instrumentation (STM32CubeMonitor / Saleae / PulseView / NI LabVIEW / SavvyCAN / PyVISA)`.
- **Zero-Conflict Boundaries & Optimal Language Matrix (`references/measuring_proteus_and_language_matrix.md`):** Clearly separates `LTspice` vs `Proteus VSM` vs `KiCad 10`, codifies `MATLAB` vs `Embedded C` vs `APDL` vs `SPICE` vs `Python Automation`, and adds `Proteus_Sim/` + `Measurements_DAQ/` folders to `setup.py` and `release_packager.py`.
### Fixed
- **RAG Build-Bloat Filter (`artifact_index.py v2.6.0`):** Automatically excludes and prunes `.pio/build/*.o`, `__pycache__`, and Ansys solver scratch binaries (`*.esav`, `*.full`, `*.mode`, `*.page`) so `RAG_INDEX.md` indexes only clean engineering deliverables.

## [2.5.0] - 2026-12-13
### Added
- **Pro-Tools-First Hard Lock & Zero Silent Fallback (`render_skill.py --verify-deliverables`, `session_state.py`, `mcp_routing.md`):** Locks Tier 1 Pro Desktop tools (`SOLIDWORKS`, `Ansys Mechanical/Workbench/Fluent`, `MATLAB/Simulink`, `LTspice`, `KiCad`, `STM32`) as mandatory Priority #1. Automatically emits `HALT: PRO_TOOL_BYPASS_DETECTED` (exit code `4`) if an agent silently substitutes `FreeCAD` or analytical `Python` scripts without explicit user approval.

## [2.4.0] - 2026-12-13
### Added
- **Zero-Prompt Account-Switch Auto-Recovery (`session_state.py`):** Maintains live `<ProjectRoot>/_mechatronics/WORKFLOW_STATE.json`, `<ProjectRoot>/_mechatronics/STATE.md`, and `active_project` in `GLOBAL_RAG_REGISTRY.json`. Any new chat on any account automatically recovers full context, last lesson, and next mandatory stage via `--auto-boot` with zero manual prompts.
- **Deterministic Runtime Gatekeeper & 3-Pass Self-Verification (`render_skill.py`):** Verifies upstream deliverables on disk before every agent/workflow runs (`HALT: UPSTREAM_GATE_NOT_SATISFIED` if missing) and injects a mandatory 3-Pass Pre-Output Self-Check across all 41 skills.

## [2.3.0] - 2026-12-13
### Added
- **Dedicated Native Multi-Tool Folders (`setup.py v2.3.0`):** Automatically creates `MATLAB_Simulink/`, `SolidWorks_CAD/`, `Ansys_FEA_CFD/`, `KiCad_PCB/`, `LTspice_Analog/`, `STM32_Firmware/`, and `_Final_Delivery_ZIP/` alongside the 25 numbered specialist folders.
- **Deterministic Sendable ZIP Packager (`release_packager.py`):** Compresses the Executive Report (with embedded high-res renders) + individual standalone print-ready drawings + native tool files + `README_DELIVERY.md` + SHA-256 `PACKAGING_MANIFEST.json` into `_Final_Delivery_ZIP/<ProjectName>_Release_vX.Y.zip`, excluding build bloat and auto-registering in Live RAG.

## [2.2.0] - 2026-12-13
### Added
- **Full 10-Domain Tool, MCP & Alternatives Scanner (`detect_mcp_env.py v2.2.0`):** Automatically runs on Turn 1 of `/mechatronics` and `/mechatronics-setup` to detect local Desktop apps (SOLIDWORKS, Ansys Workbench/Fluent/Discovery, MATLAB, KiCad, FreeCAD, LTspice, VS Code STM32CubeIDE extensions, PlatformIO, Visual Studio/.NET, ArtCraft), live MCP servers, and Cloud/Open-Source alternatives for every domain.
- **Dual Experience Mode (`beginner` Interactive Course vs `expert`):** Added `[user_experience]` to `_mechatronics/config.toml`, `references/beginner_course_mode.md` (6-part Course Lesson protocol across all 25 agents & 15 workflows), auto-created `_Learning_Journey/` folder, and instant mode switching via `setup.py --set-mode beginner|expert`.
### Fixed
- Fixed Python 3.12 `SyntaxWarning` in `setup.py` `FORBIDDEN_SEGMENTS` using raw string literal.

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
