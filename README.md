# MECHATRONICS-METHOD

**Universal Multi-Agent Engineering Operating System for Mechatronics, Robotics, Industrial Automation, Automotive/EV, and Formula Student (FSAE).**

> **v6.0.0:** 32 Sovereign Isolated Specialist Engineers (1-to-1 Persona DNA, Private Memory, Scoped RAG & 6-Asset Permanent Company Brain + 3-Round War Room + Viktor Final Veto + `🎬 Ziad` Fixed Motion/Video Capture + `🎙️ Karim` Egyptian Voice Briefing) • 16 Engineering Workflows (incl. `/mechatronics-bim-studio` ISO 19650 / Rooftop Cooling-Cycle / 5-Year Sovereign-vs-Silicon TCO) • **180-Method High-Precision Chrome Brainstorming Studio** (`EN/AR`, 15 Domains) • 16 Engineering Domains • File-First Delivery • Real-Solver MCP Contracts (`MATLAB`, `SOLIDWORKS`, `Ansys`, `KiCad`, `LTspice`, `Proteus VSM`, `STM32`, `Icarus Verilog + GTKWave`, `QEMU`, `Revit/IFC`, `EnergyPlus`, `FFmpeg`) • 100% Local & Zero Telemetry.

---

## Quick Install

### Option 1 — One-Command Skills CLI (`npx`)
```bash
npx skills add mabdelsameaa5842-alt/MECHATRONICS-METHOD --skill mechatronics
```

### Option 2 — Install Full Suite (All 24 Agents + 14 Workflows + Master Router)
**Windows (PowerShell):**
```powershell
irm https://raw.githubusercontent.com/mabdelsameaa5842-alt/MECHATRONICS-METHOD/main/install.ps1 | iex
```
**macOS / Linux:**
```bash
curl -fsSL https://raw.githubusercontent.com/mabdelsameaa5842-alt/MECHATRONICS-METHOD/main/install.sh | bash
```

Then type **`/mechatronics help`** in your AI coding assistant to display the complete invocation map and live MCP readiness.

---

## Architecture: Native Sequence-Aware Engineering Mesh

```mermaid
flowchart LR
    V0["00 Viktor (/mechatronics-agent-chief — Alpha & Omega)"]
    V0 --> P1["Left-V: Elena (R&D) -> Marcus (Standards) -> Marco (Chassis)"]
    P1 --> P2["Modeling & Control: Henrik (Dynamics) -> Clara (Control) -> Sora (Robotics) -> Mateo (Sensors) -> Aria (Autonomy)"]
    P2 --> P3["Hardware & CAD: Soren (HV Powertrain) -> Nikola (Power/SPICE) -> Maya (PCB) -> Celine (Harness) -> Lukas (3D CAD)"]
    P3 --> P4["Physics & Print: Dieter (FEA) -> Freya (CFD) -> Arthur (2D Print-Ready Drawings + Sheet Advisor)"]
    P4 --> P5["Code & Verify: Kael (STM32) -> Bruno (PLC) -> Owen (HIL) -> Iris (Safety) -> Toby (Bring-Up) -> Dante (Telemetry)"]
    P5 --> P6["Delivery: Gideon (DFM/BOM/Reports) -> /mechatronics-bom-release -> Viktor Final Sign-Off"]
```

### Core Engineering Guarantees
1. **Native Sequence-Awareness:** Every single agent and workflow knows its `stage_index`, `upstream_owners`, and `downstream_mandatory`. Works seamlessly for a **single part drawing, single PCB, single controller, or a complete Formula Student vehicle**.
2. **Upstream Rollback Guard:** If a requested change affects an upstream requirement or dimension, the specialist explicitly recommends re-invoking the owning upstream agent first instead of applying a fragile hack.
3. **Mandatory Next-Step Card:** Every completed step tells you the exact next command required to finish your work.
4. **STRICT_REAL_SOLVE:** Zero fabricated FEA, CFD, SPICE, Mass/Inertia, or Bode numbers — real MCP solvers or explicitly tagged analytical estimates.
5. **Controlled Failure Protocol (`HALT -> Fix Plan -> Continuation Plan`):** No blind retries. Any failure halts immediately, presents a Fix Plan for approval, verifies the fix, and presents a Continuation Plan from the exact halted point for approval.
6. **Print-Ready Drafting + Automatic Sheet Advisor (`sheet_advisor.py`):** Generates 600 DPI Vector PDF/DXF sheets with ISO 5457 title blocks and ASME Y14.5 GD&T, and automatically recommends the optimal sheet size (`A0–A4`), scale, paper/Tyvek/laminated stock, and `DIN 824` fold for workshop, CNC, field, or defense use.

---

## Complete `/mechatronics help` Invocation Map

### 1. Master Commands
| Command | Description |
| :--- | :--- |
| `/mechatronics` | Master Orchestrator — detects project state and recommends the exact next step |
| `/mechatronics help` | Displays the complete 24-Agent + 14-Workflow map and live MCP status |
| `/mechatronics-setup` | Initializes `_mechatronics/config.toml` and scans installed engineering CLIs & MCPs |

### 2. The 25 Specialist Engineering Agents (`00`–`24`)
| # | Command | Persona | Specialty | Upstream | Mandatory Next | Bound MCP / Tools |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| `00` | `/mechatronics-agent-chief` | 🏗️ **Viktor** | Chief Mechatronics Systems Architect | user | mechatronics-agent-research, mechatronics-agent-standards | WORKSPACE_MAP, all |
| `01` | `/mechatronics-agent-research` | 🔬 **Elena** | R&D, Literature & Feasibility Lead | mechatronics-agent-chief | mechatronics-agent-standards, mechatronics-agent-chief | web-search, matlab |
| `02` | `/mechatronics-agent-standards` | ⚖️ **Marcus** | Standards, Codes & Regulatory Compliance | mechatronics-agent-chief, mechatronics-agent-research | mechatronics-agent-chassis, mechatronics-agent-dynamics, mechatronics-agent-power | standards-canon |
| `03` | `/mechatronics-agent-chassis` | 🏎️ **Marco** | Chassis, Suspension Kinematics & Structural Composites | mechatronics-agent-chief, mechatronics-agent-standards | mechatronics-agent-dynamics, mechatronics-agent-cad, mechatronics-agent-fea | solidworks, cad_cad, matlab |
| `04` | `/mechatronics-agent-dynamics` | ⚙️ **Henrik** | Multibody Dynamics & Physics Modeling | mechatronics-agent-chassis, mechatronics-agent-cad | mechatronics-agent-control, mechatronics-agent-robotics | matlab, simscape, cad_cad |
| `05` | `/mechatronics-agent-control` | 🎛️ **Clara** | Control Systems & Algorithms Lead | mechatronics-agent-dynamics, mechatronics-agent-estimation | mechatronics-agent-firmware, mechatronics-agent-hil | matlab, simulink |
| `06` | `/mechatronics-agent-robotics` | 🤖 **Sora** | Robotics, Kinematics & Motion Planning | mechatronics-agent-chief, mechatronics-agent-dynamics | mechatronics-agent-cad, mechatronics-agent-control, mechatronics-agent-power | matlab, cad_cad |
| `07` | `/mechatronics-agent-estimation` | 📡 **Mateo** | Sensors, DSP & State Estimation | mechatronics-agent-dynamics, mechatronics-agent-standards | mechatronics-agent-power, mechatronics-agent-firmware, mechatronics-agent-control | matlab, stm32 |
| `08` | `/mechatronics-agent-autonomy` | 👁️ **Aria** | Perception, Computer Vision & Autonomous Navigation | mechatronics-agent-estimation, mechatronics-agent-standards | mechatronics-agent-control, mechatronics-agent-hil, mechatronics-agent-safety | matlab, python |
| `09` | `/mechatronics-agent-powertrain` | 🔋 **Soren** | EV Powertrain, HV Accumulator & Traction Drives | mechatronics-agent-chief, mechatronics-agent-standards | mechatronics-agent-fea, mechatronics-agent-safety, mechatronics-agent-harness | matlab, ltspice |
| `10` | `/mechatronics-agent-power` | ⚡ **Nikola** | Power Electronics, Drives, Motors & Analog SPICE | mechatronics-agent-chief, mechatronics-agent-estimation | mechatronics-agent-pcb, mechatronics-agent-fea | ltspice, cad_cad |
| `11` | `/mechatronics-agent-pcb` | 🟩 **Maya** | ECAD, Multi-Layer PCB, Stackup & EMC/EMI Lead | mechatronics-agent-power, mechatronics-agent-standards | mechatronics-agent-cad, mechatronics-agent-firmware, mechatronics-agent-harness, mechatronics-agent-drafting | kicad, cad_cad |
| `12` | `/mechatronics-agent-harness` | 🔌 **Celine** | Motorsport Wiring Harness, Connectors & Loom Design | mechatronics-agent-pcb, mechatronics-agent-powertrain, mechatronics-agent-cad | mechatronics-agent-drafting, mechatronics-agent-commissioning | kicad, cadcraft |
| `13` | `/mechatronics-agent-cad` | 📐 **Lukas** | 3D Mechanical CAD & Mechanisms Lead | mechatronics-agent-chief, mechatronics-agent-chassis, mechatronics-agent-pcb | mechatronics-agent-drafting, mechatronics-agent-fea, mechatronics-agent-cfd, mechatronics-agent-dfm | solidworks, freecad, cad_cad |
| `14` | `/mechatronics-agent-fea` | 🔥 **Dieter** | Structural Vibration & Thermal FEA Lead | mechatronics-agent-cad, mechatronics-agent-power, mechatronics-agent-powertrain | mechatronics-agent-cad, mechatronics-agent-drafting, mechatronics-agent-safety | pymechanical, cad_cad |
| `15` | `/mechatronics-agent-cfd` | 🌪️ **Freya** | Fluid Dynamics, Thermal Flow & Aerodynamics | mechatronics-agent-cad, mechatronics-agent-chassis | mechatronics-agent-control, mechatronics-agent-cad | pyfluent, cad_cad |
| `16` | `/mechatronics-agent-drafting` | 🖨️ **Arthur** | 2D Production Drawings, GD&T & Sheet Advisor | mechatronics-agent-cad, mechatronics-agent-pcb, mechatronics-agent-harness, mechatronics-agent-fea | mechatronics-review, mechatronics-agent-dfm | solidworks, freecad, cadcraft, cad_cad |
| `17` | `/mechatronics-agent-firmware` | 💻 **Kael** | Embedded Firmware, RTOS & Fieldbuses | mechatronics-agent-control, mechatronics-agent-pcb, mechatronics-agent-estimation | mechatronics-agent-hil, mechatronics-agent-commissioning, mechatronics-agent-safety | stm32cubeide, platformio |
| `18` | `/mechatronics-agent-plc` | 🏭 **Bruno** | Industrial Automation, PLC, SCADA & Pneumatics | mechatronics-agent-chief, mechatronics-agent-standards | mechatronics-agent-drafting, mechatronics-agent-safety, mechatronics-agent-hil | cadcraft |
| `19` | `/mechatronics-agent-hil` | 🧪 **Owen** | V&V, MIL/SIL/PIL/HIL & Test Bench Lead | mechatronics-agent-control, mechatronics-agent-firmware, mechatronics-agent-plc | mechatronics-agent-safety, mechatronics-agent-commissioning | matlab, stm32 |
| `20` | `/mechatronics-agent-safety` | 🛡️ **Iris** | Functional Safety, FMEA & Risk Assessment | mechatronics-agent-standards, mechatronics-agent-fea, mechatronics-agent-hil, mechatronics-agent-powertrain | mechatronics-agent-commissioning, mechatronics-agent-chief | kicad, stm32 |
| `21` | `/mechatronics-agent-commissioning` | 🔧 **Toby** | Hardware Bring-Up, Bench Debug & Field Commissioning | mechatronics-agent-pcb, mechatronics-agent-harness, mechatronics-agent-firmware, mechatronics-agent-safety | mechatronics-agent-telemetry, mechatronics-agent-hil | stm32, platformio |
| `22` | `/mechatronics-agent-telemetry` | 📊 **Dante** | Telemetry, Lap-Time Sim & Race/Field Data Analytics | mechatronics-agent-commissioning, mechatronics-agent-firmware | mechatronics-agent-control, mechatronics-agent-dfm | matlab, python |
| `24` | `/mechatronics-agent-publisher` | 🎨 **Julian** | Executive Publications, Visual Renders & Animated Decks (50-Yr Mentor) | dfm, drafting, chief | publish-pack, chief | cad_cad, pdfcraft, deckcraft |
| `23` | `/mechatronics-agent-dfm` | 📦 **Gideon** | DFMA, COTS Sourcing, BOM & Technical Reports | mechatronics-agent-cad, mechatronics-agent-drafting, mechatronics-agent-pcb, mechatronics-agent-telemetry | mechatronics-bom-release, mechatronics-agent-chief | cad_cad, wordcraft, pdfcraft, gridcraft, deckcraft |

### 3. The 15 Engineering Workflows
| Category | Command | Title | Purpose |
| :--- | :--- | :--- | :--- |
| `Think & Plan` | `/mechatronics-setup` | Environment & MCP Project Setup | Scan installed engineering apps and live MCP servers via detect_mcp_env.py, initialize _mechatronics/config.toml non-destructively without touching custom/ overrides, and report exact readiness. |
| `Think & Plan` | `/mechatronics-brainstorm` | Engineering Ideation & TRIZ Trade-Off | Facilitate structured engineering ideation using TRIZ 40 Principles and Morphological Charts, stress-testing concepts against mass, cost, manufacturability, and real-time latency to select top 3 scored concepts. |
| `Think & Plan` | `/mechatronics-v-model` | V-Model Requirements & RTM Builder | Construct a traceable V-Model hierarchy linking REQ-IDs -> SYS-IDs -> DES-IDs -> TEST-IDs in a live Requirements Traceability Matrix (RTM_Matrix.csv). |
| `Think & Plan` | `/mechatronics-design-review` | High-Collision Design Review Board (PDR/CDR) | Convene 4-6 distinct specialists (e.g., Lukas, Dieter, Maya, Kael, Iris) in a real, high-collision roundtable — resisting artificial consensus to surface cross-domain clashes, logging persistent memory.md, and outputting a self-contained HTML keepsake. |
| `Drafting & Reports` | `/mechatronics-drawing-pack` | Print-Ready 2D Drawing Pack & Sheet Advisor | Extract parts/assemblies/schematics/formboards via CAD/ECAD MCP, generate 600 DPI Vector PDF + DXF sheets with ISO 5457 title blocks and ASME Y14.5 GD&T, and run sheet_advisor.py to output the exact Sheet Size (A0-A4), Media, Scale, and DIN 824 fold card. |
| `Drafting & Reports` | `/mechatronics-sheet-advisor` | Standalone Engineering Sheet & Plotter Advisor | Analyze any existing drawing's geometry, view count, smallest text/tolerance, and shop/field environment via sheet_advisor.py to prescribe the optimal ISO sheet size, scale, paper/Tyvek/laminated stock, DPI, and DIN 824 folding. |
| `Drafting & Reports` | `/mechatronics-full-report` | Comprehensive Engineering Report & Thesis Builder | Compile verified outputs from dynamics, control, FEA/CFD, PCB, firmware, HIL, and BOM into publication-grade SRS/SDS reports, graduation thesis chapters, or client proposals ready for WordCraft/PdfCraft/DeckCraft. |
| `MCP Execution` | `/mechatronics-sim-loop` | Automated Control Tuning Loop (MATLAB/Simulink) | Drive MATLAB/Simulink MCP to tune PID/LQR/MPC gains iteratively against Rise Time, Overshoot, Settling Time, and Gain/Phase Margin bounds, halting immediately on instability. |
| `MCP Execution` | `/mechatronics-circuit-verify` | Dual Analog-to-PCB Verification (LTspice -> KiCad) | Run LTspice/Ngspice transient/AC verification, confirm component derating, then execute KiCad ERC/DRC checks enforcing ZERO errors before Gerber export. |
| `MCP Execution` | `/mechatronics-cad-to-sim` | Physics Handoff Bridge (CAD -> Simscape & Ansys) | Export STEP AP214/AP242 geometry alongside exact Mass, CoG, and Inertia Tensor JSON from SolidWorks/FreeCAD/GemCAD into Simscape Multibody and Ansys Mechanical/Fluent. |
| `MCP Execution` | `/mechatronics-thermal-audit` | Structural Vibration & Thermal FEA Audit | Import 3D STEP and calculated power losses into PyMechanical/CalculiX via MCP to verify Safety Factor, 1st modal frequency > 2x excitation, and T_max within component ratings. |
| `MCP Execution` | `/mechatronics-firmware-build` | Embedded Build, MISRA Check & Flash Loop | Compile STM32/ESP32 firmware via STM32CubeIDE/PlatformIO MCP with -Wall -Wextra -Werror, verify MISRA-C constraints, flash target hardware, and capture Serial/CAN verification logs. |
| `Review & Release` | `/mechatronics-review` | 6-Lens Parallel Independent Engineering Review | Stage the artifact once as a file and spawn up to 6 independent review lenses in parallel (physics-sanity, gdt-printability, emc-power-safety, misra-realtime, iso-fmea-risk, adversarial-examiner requiring >=10 real findings) with canonical JSON/Markdown output and zero padding. |
| `Drafting & Reports` | `/mechatronics-publish-pack` | Executive PDF & Animated Presentation Pack Builder | Converts CAD/PCB/Simulink/FEA to 300-600 DPI images & builds branded PDFs + animated PPTX/HTML decks |
| `Review & Release` | `/mechatronics-bom-release` | Final Manufacturing & Release Gate (vX.Y) | Verify all quality gates (0 ERC/DRC, SF PASS, Print-Ready Drawings + Sheet Card, Signed DFMEA, Priced BOM), package Release_vX.Y (STEP+PDF+DXF+Gerber+BOM+FW+Reports), and route to Viktor (chief) for Final Sign-Off. |

---

## Quick Sequence Recipes
- **Single Print-Ready Machined Part:** `/mechatronics-agent-cad` -> `/mechatronics-agent-fea` -> `/mechatronics-agent-drafting` -> `/mechatronics-review`
- **ECU PCB + Harness + Firmware:** `/mechatronics-agent-power` -> `/mechatronics-agent-pcb` -> `/mechatronics-agent-harness` -> `/mechatronics-agent-firmware` -> `/mechatronics-agent-commissioning`
- **Vehicle / Robot Controller:** `/mechatronics-agent-dynamics` -> `/mechatronics-agent-control` -> `/mechatronics-agent-estimation` -> `/mechatronics-agent-firmware` -> `/mechatronics-agent-hil` -> `/mechatronics-agent-telemetry`
- **Full Project (Concept to Release):** `/mechatronics-agent-chief` -> Full Ordered Sequence (`01`–`23`) -> `/mechatronics-bom-release` -> `/mechatronics-agent-chief` (Final Sign-Off)

---

## Security & License
- **100% Local & Private:** Zero telemetry, zero hardcoded paths, CI-validated against secret leaks. See [`SECURITY.md`](SECURITY.md).
- **License:** MIT — see [`LICENSE`](LICENSE).

## Dual Experience Mode & Full 10-Domain Scanner (`v4.0.0`)
- **Automatic Turn-1 Readiness & Alternatives Scan:** Every activation runs `detect_mcp_env.py scan --markdown` across 10 engineering domains (Desktop Apps + Live MCP Servers + Cloud/Open-Source Alternatives).
- **Beginner Interactive Course Mode (`experience_mode = "beginner"`):** Transforms every engineering step across all 25 specialists & 15 workflows into a guided 6-part course lesson saved automatically in `_Learning_Journey/` and indexed in Live RAG (`_mechatronics/RAG_INDEX.md`). Switch anytime with `setup.py --set-mode beginner|expert`.

## Native Multi-Tool Folders & Sendable ZIP Packager (`v4.0.0`)
- Every project creates dedicated folders by tool name (`MATLAB_Simulink/`, `SolidWorks_CAD/`, `Ansys_FEA_CFD/`, `KiCad_PCB/`, `LTspice_Analog/`, `STM32_Firmware/`, `_Final_Delivery_ZIP/`).
- `release_packager.py` bundles the Executive Report (with embedded 300–600 DPI renders) + standalone drawings + individual native tool files + `README_DELIVERY.md` + SHA-256 `PACKAGING_MANIFEST.json` into a clean sendable `.zip` archive.

## Zero-Prompt Continuity & Deterministic Gatekeeper (`v4.0.0`)
- `session_state.py --auto-boot` automatically recovers the active project, completed stages, `STATE.md`, `RAG_INDEX.md`, and `experience_mode` across any new chat or account switch with zero manual prompts.
- `render_skill.py` enforces hard upstream sequence gates (`HALT:` on missing prerequisites) and a Mandatory 3-Pass Self-Verification loop before every handoff.

## Pro-Tools-First Hard Lock (`v4.0.0`)
- Tier 1 Pro Desktop tools (`SOLIDWORKS`, `Ansys`, `MATLAB`, `LTspice`, `KiCad`, `STM32`) are strictly locked as Priority #1.
- `render_skill.py --verify-deliverables` verifies native tool extensions on disk and halts (`PRO_TOOL_BYPASS_DETECTED`) on any unauthorized silent fallback to FreeCAD or analytical Python workarounds.

## 12-Domain Zero-Conflict Architecture (`v4.0.0`)
- Adds **Proteus VSM Co-Simulation** (`Proteus_Sim/`) and **Measuring, Metrology & DAQ Instrumentation** (`Measurements_DAQ/`, `ISO/IEC 17025` + `GUM` uncertainty) alongside the **Optimal Code-Language Matrix** and build-bloat-free Live RAG indexing (`artifact_index.py`).
