# Full-System Digital-Twin Assembly & Coupled Multi-Physics Simulation Protocol (`v3.1.0`)

> **Mandatory Rule (`FULL_SYSTEM_DIGITAL_TWIN`):** Whenever a user provides real CAD drawings, photos, or measured dimensions of a vehicle, chassis, robot, or machine, modeling ONLY an isolated electronics box or standalone bracket is **STRICTLY INSUFFICIENT**. Push Tier-1 Pro tools (`SOLIDWORKS 2027`, `Ansys 2025 R2`, `MATLAB/Simulink`, `LTspice`, `KiCad 10`, `STM32`, `Proteus 8`) to their full digital-twin capability BEFORE any physical fabrication!

## 1. Mandatory Bare-to-Running 4-Stage Digital-Twin Pipeline
1. **Bare Structure -> Full Assembled System in SOLIDWORKS (`SolidWorks_CAD/`):**
   - Model/import the bare primary frame/chassis (`Chassis_Bare.SLDPRT`) to the user's exact measured dimensions.
   - Assemble ALL physical subsystems (engine/motors, drivetrain/axle, radiator/cooling, fuel/battery, suspension/steering, harness corridors, AND the custom controller enclosure + mounting bracket) into **`Full_System_Assembly.SLDASM`** with real Mates.
   - Run **Interference Detection** (`0` interferences), extract full-assembly **Mass / Center of Gravity (CoG) / Inertia Tensor JSON**, and export 300 DPI visual progression renders (`Bare Chassis` -> `Full Assembled` -> `Exploded View` -> `Cross-Section`) into `_Assets_Rendered/`.
2. **Coupled Full-System Structural, Vibration & Thermal FEA in Ansys (`Ansys_FEA_CFD/`):**
   - Run real **Ansys Mechanical / Workbench / Fluent** on the **assembled structure + controller mount + bay thermal environment** (Modal natural frequencies, crash/shock load transfer through chassis-to-mount, and thermal coupling from engine/radiator bay + PCB heat load).
3. **Coupled Full-System + Controller Closed-Loop Dynamic Simulation in MATLAB/Simulink (`MATLAB_Simulink/`):**
   - Build **`Full_System_Controller_Digital_Twin.m` / `.slx`** where the real controller algorithms drive the complete assembled vehicle/machine plant end-to-end (driver/operator inputs -> actuators -> powertrain/drivetrain -> tire/load dynamics -> feedback sensors -> safety fault-trip), proving the complete system operates together numerically before wiring hardware!
4. **Integrated Electrical & MCU Co-Simulation (`LTspice_Analog/`, `KiCad_PCB/`, `STM32_Firmware/`, `Proteus_Sim/`):**
   - Verify full harness power/transient loads, 4-layer PCB (`0` DRC), MISRA-C firmware (`.elf`/`.hex`), and Proteus VSM / HIL fault-injection against the same system numbers.

## 2. Professor-Grade Quantitative Documentation (Zero Agent Names!)
- Document the **ENTIRE** engineering journey in both English (`_EN`) and Arabic RTL (`_AR`) PDFs & Animated PPTXs: from initial concept (*how and why we thought this way*), through bare-to-assembled CAD progression, coupled multi-physics simulation results with exact equations and numbers, and full issue-resolution chronicle — attributing **100%** of the engineering work to the engineer/project team with **ZERO** internal agent names!
