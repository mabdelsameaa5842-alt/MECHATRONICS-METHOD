# Zero-Conflict Tool Boundaries, Proteus VSM, Measuring/DAQ & Optimal Code-Language Matrix (`v2.6.0`)

## 1. Zero-Conflict Boundary Matrix (`LTspice` vs `Proteus VSM` vs `KiCad 10`)
Never duplicate the same verification role across competing ECAD/SPICE tools:
| Tool | Exclusive Responsibility (Zero Overlap) | Native Folder & Formats |
| :--- | :--- | :--- |
| **LTspice** | High-precision analog/power transient physics: ISO 7637-2 Load-Dump, reverse polarity, MOSFET switching/conduction losses, non-programmable hardware BSPD comparators. | `LTspice_Analog/` (`.cir`, `.asc`, `.raw`, 300 DPI `.png`) |
| **Proteus Design Suite (VSM)** *(or `Wokwi` / `Renode` if Proteus is not installed)* | **Hardware-Software Co-Simulation:** Load compiled STM32/MCU `.hex`/`.elf` firmware together with peripheral circuits + **Virtual Oscilloscope, Logic Analyzer, CAN/UART Terminal** before soldering hardware. | `Proteus_Sim/` (`.pdsprj`, `.hex`/`.elf`, virtual scope captures `.png`) |
| **KiCad 10** | Final multi-layer automotive PCB layout, 120 Ω / 90 Ω controlled impedance, solid GND plane, 0-error DRC, Gerbers, Drill, Pick-and-Place, and 3D `.STEP` for SOLIDWORKS enclosure fit. | `KiCad_PCB/` (`.kicad_pcb`, `drc_report.json`, `Gerbers/`, `.step`) |

## 2. Optimal Code-Language-by-Layer Matrix
Each engineering layer MUST use its native optimal language:
| Engineering Layer | Mandatory Optimal Language | Why (Zero Conflict) |
| :--- | :--- | :--- |
| **Plant Dynamics, Control, Bode/PID/MPC** | **MATLAB / Simulink (`.m`, `.slx`, `.mat`)** | Native control/system-ID solver & optional Embedded Coder export. |
| **Real-Time MCU Firmware (STM32 / ESP32)** | **Embedded C / C++ (MISRA-C, `.c`, `.h`)** | Deterministic bare-metal/RTOS execution compiling to `.elf`/`.bin`/`.hex`. |
| **Structural / Modal / Thermal / CFD FEA** | **Ansys APDL / Mechanical / Fluent (`.inp`, `.wbpj`, `.cas.h5`)** | Real commercial PDE solver (never substitute analytical Python scripts). |
| **Analog & Power Circuits** | **SPICE Netlist / Schematic (`.cir`, `.asc`)** | True non-linear semiconductor & transient physics. |
| **Tool Automation, COM/API Glue & Packaging** | **Python (`.py` — `pywin32`, `KiCad`, `matplotlib`, `release_packager`)** | Fastest, cleanest glue to drive SOLIDWORKS COM, parse LTspice `.raw`, and build PDF/ZIP packages. |

## 3. Measuring, Metrology & Instrumentation Protocol (`Measurements_DAQ/`)
Owned jointly by **Mateo** (`estimation` — sensor calibration & uncertainty), **Owen** (`hil` — virtual/bench test automation), and **Toby** (`commissioning` — safe bring-up & scope debugging):
1. **Oscilloscope Rule:** Scope bandwidth `>= 5x` highest signal frequency (`>= 100 MHz` for 20 kHz PWM edges & 500 kbps–1 Mbps CAN). Always use short ground-spring clips for switching/ripple checks.
2. **Logic Analyzer Rule:** Sample rate `>= 4x–8x` protocol clock (SPI/UART/CAN decoding via Saleae Logic / PulseView / Proteus Virtual Logic Analyzer).
3. **CAN Bus Physical Layer Check:** Unpowered bus resistance `60 Ohm +/- 2 Ohm` (two `120 Ohm` terminators in parallel), differential recessive `~0 V`, dominant `~2.0 V` (`ISO 11898-2`).
4. **Calibration & Uncertainty (`ISO/IEC 17025` + `JCGM 100 GUM`):** Log zero-offset, gain slope, linearity error, Type A (repeatability std dev) and Type B (instrument spec) combined uncertainty `u_c` in `Measurements_DAQ/Calibration_and_Test_Log.csv`.
