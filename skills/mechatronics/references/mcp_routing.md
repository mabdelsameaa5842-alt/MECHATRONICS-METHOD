# MCP Server Routing & Pro-Tools-First Hard Lock Contract (`v2.5.0`)

> **ZERO SILENT FALLBACK LAW (`PRO_TOOL_PRIORITY_LOCK`):**
> Whenever a Tier 1 Pro Commercial Desktop tool is installed and selected in `_mechatronics/config.toml` (`[execution_modes]`), agents MUST execute that Tier 1 tool natively and produce its native file formats.
> **Silently falling back to Tier 2 (FreeCAD, CalculiX, or pure Python analytical equations) is STRICTLY FORBIDDEN** unless the user explicitly asks for the lightweight/simple alternative!

| Engineering Domain | Tier 1 — Locked Primary Pro Tool (Mandatory First) | Required Native Deliverables | Tier 2 — Forbidden Unless User Explicitly Requests | Owning Specialists |
| :--- | :--- | :--- | :--- | :--- |
| **Control & Multibody Sim** | **MATLAB & Simulink Desktop** (`matlab_mode = "desktop"`) | `.m`, `.slx`, `.mat` + 300 DPI plots in `MATLAB_Simulink/` | MATLAB Online (Chrome), Python `scipy`/`control`, Octave | Henrik, Clara, Sora, Mateo, Dante |
| **3D Mechanical CAD** | **SOLIDWORKS Desktop** (`cad_mode = "desktop_solidworks"`) via `cad_cad` MCP / `pywin32` COM | `.SLDPRT`, `.SLDASM` + `.STEP` + PNG renders in `SolidWorks_CAD/` | FreeCAD (`.FCStd`), Build123d, CadQuery, Onshape | Lukas, Marco |
| **2D Drafting & Sheets** | **SOLIDWORKS Drawing** (`cad_mode = "desktop_solidworks"`) + `sheet_advisor.py` | `.SLDDRW` + 600 DPI Vector `.pdf` + `.dxf` + Sheet Card | FreeCAD TechDraw, standalone `ezdxf` scripts | Arthur, Celine, Bruno |
| **Structural & Thermal FEA** | **Ansys Mechanical / Workbench** (`fea_cfd_mode = "desktop_ansys"`) via PyMechanical / Workbench | `.wbpj` / `.wbpz` / `.db` / `.rst` / Ansys solver transcript + 300 DPI contours in `Ansys_FEA_CFD/` | CalculiX (`ccx`), FreeCAD FEM, Python analytical hand-calcs | Dieter |
| **Aerodynamics & Thermal CFD** | **Ansys Fluent** (`fea_cfd_mode = "desktop_ansys"`) via `pyfluent` MCP / Fluent | `.wbpj` / `.cas.h5` / `.dat.h5` / `.trn` + contours in `Ansys_FEA_CFD/` | OpenFOAM, SimScale | Freya |
| **Analog & Power SPICE** | **LTspice Desktop** | `.cir` / `.asc` + `.raw` solver waveforms + 300 DPI plots in `LTspice_Analog/` | Ngspice, Python analytical estimates | Nikola, Soren |
| **PCB & ECAD** | **KiCad 9/10 / Altium / Allegro** | `.kicad_pcb` + `drc_report.json` (0 errors) + Gerbers + `.step` in `KiCad_PCB/` | EasyEDA | Maya, Celine |
| **Embedded Firmware** | **STM32CubeIDE (VS Code Extensions) / PlatformIO** | Clean `.c`/`.h`/`.ioc`/`platformio.ini` + verified build log in `STM32_Firmware/` | Wokwi, QEMU | Kael, Owen, Toby |
| **MCU + Circuit Co-Simulation** | **Proteus Design Suite VSM** *(when installed)* | `.pdsprj` + compiled `.hex`/`.elf` + Virtual Scope captures in `Proteus_Sim/` (Zero conflict with LTspice/KiCad) | Wokwi (Browser), Renode (STM32), STM32CubeMonitor | Owen, Kael, Nikola |
| **Measuring, Metrology & DAQ** | **Oscilloscope / Logic Analyzer / CAN Analyzer / STM32CubeMonitor / NI DAQ** | Calibration sheets (`ISO 17025` / `GUM`), Scope/Logic/CAN captures in `Measurements_DAQ/` | Proteus Virtual Scope/Logic, PulseView/sigrok, SavvyCAN, PyVISA | Mateo, Owen, Toby |
| **Digital IC, FPGA & RTL Sim** | **Icarus Verilog (`iverilog`/`vvp`) + GTKWave** | `.v` / `.sv` RTL + testbenches + `.vcd` waveform captures in `RTL_Verilog_Sim/` | Verilator, EDA Playground | Kael, Owen, Nikola |
| **OS & Full-System Emulation** | **QEMU (`qemu-system-riscv64` / `qemu-system-arm`)** | Kernel / bare-metal images + boot logs + device trees in `OS_QEMU_Sim/` | Renode, WSL2 Linux | Kael, Aria, Owen |

## Mandatory HALT Rule on Tier 1 Failure
If a Tier 1 Pro tool (e.g., SOLIDWORKS 2027, Ansys 2025 R2, MATLAB R2026b) fails to launch, errors out, or lacks an active COM/MCP bridge:
1. **Emit `HALT: PRO_TOOL_UNAVAILABLE (<ToolName>)`** immediately.
2. Present `INCIDENT_FIX_PLAN.md` explaining the exact root cause and how to fix/launch the Pro tool (or explicitly ask the user if they authorize a Tier 2 fallback).
3. **NEVER silently substitute FreeCAD or Python analytical scripts and pretend the stage passed!**
4. Verify compliance with `render_skill.py --project-root "{project-root}" --skill "<id>" --verify-deliverables` (exits with code `4` and `HALT: PRO_TOOL_BYPASS_DETECTED` if Tier 1 native deliverables are missing).
