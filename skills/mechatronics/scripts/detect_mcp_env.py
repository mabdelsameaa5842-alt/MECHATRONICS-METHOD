#!/usr/bin/env python3
"""Read-only 14-domain engineering toolchain, Proteus VSM, Measuring/DAQ, RTL/QEMU, MCP & alternatives detector (MECHATRONICS-METHOD v4.1.0)."""
from __future__ import annotations

import argparse
import glob
import importlib.util
import json
import os
import platform
import shutil
from pathlib import Path
from typing import Any


def _program_roots() -> list[Path]:
    roots: list[Path] = []
    for env_var in ("ProgramFiles", "ProgramFiles(x86)", "LOCALAPPDATA", "ProgramData", "SystemDrive"):
        val = os.environ.get(env_var)
        if val:
            p = Path(val + "\\") if len(val) == 2 and val.endswith(":") else Path(val)
            if p.exists() and p not in roots:
                roots.append(p)
    for d_drive in (Path("D:\\"), Path("D:\\Tools")):
        if d_drive.exists() and d_drive not in roots:
            roots.append(d_drive)
    for unix_root in ("/usr/local/bin", "/usr/bin", "/opt", "/Applications"):
        p = Path(unix_root)
        if p.exists():
            roots.append(p)
    return roots


def _find_first_glob(patterns: list[str]) -> str | None:
    for root in _program_roots():
        for pat in patterns:
            matches = sorted(glob.glob(str(root / pat)), reverse=True)
            if matches:
                return matches[0]
    return None


def _which_any(names: list[str]) -> str | None:
    for n in names:
        hit = shutil.which(n)
        if hit:
            return hit
    return None


def _has_py_pkg(module_name: str) -> bool:
    try:
        return importlib.util.find_spec(module_name) is not None
    except Exception:
        return False


def _scan_vscode_extensions() -> list[str]:
    ext_dir = Path.home() / ".vscode" / "extensions"
    if not ext_dir.exists():
        return []
    try:
        return sorted([p.name for p in ext_dir.iterdir() if p.is_dir()])
    except Exception:
        return []


def _scan_mcp_servers() -> list[str]:
    """Read-only discovery of configured MCP server names (never reads secrets/env values)."""
    candidates = [
        Path.home() / ".gemini" / "config" / "mcp_config.json",
        Path.home() / ".gemini" / "antigravity" / "mcp_config.json",
    ]
    servers: set[str] = set()
    for cfg in candidates:
        if cfg.exists():
            try:
                data = json.loads(cfg.read_text(encoding="utf-8"))
                for name in data.get("mcpServers", {}).keys():
                    servers.add(name)
            except Exception:
                pass
    # Also check installed plugins that expose CAD/ECAD MCP servers
    plugins_dir = Path.home() / ".gemini" / "config" / "plugins"
    if plugins_dir.exists():
        try:
            for p in plugins_dir.iterdir():
                if p.is_dir() and p.name.lower() in {"cad", "cad_cad", "freecad", "platformio"}:
                    servers.add(f"{p.name} (plugin)")
        except Exception:
            pass
    return sorted(servers)


def scan() -> dict[str, Any]:
    vscode_exts = _scan_vscode_extensions()
    stm32_vscode = [e for e in vscode_exts if e.lower().startswith("stmicroelectronics.stm32cube-ide")]
    pio_vscode = [e for e in vscode_exts if "platformio" in e.lower()]
    mcp_servers = _scan_mcp_servers()

    # Core runtimes
    runtimes = {
        "python": _which_any(["python", "python3"]),
        "uv": _which_any(["uv"]),
        "git": _which_any(["git"]),
        "node": _which_any(["node"]),
        "pnpm": _which_any(["pnpm"]),
        "dotnet": _which_any(["dotnet"]),
        "ffmpeg": _which_any(["ffmpeg"]),
    }

    # Python engineering packages
    py_pkgs = {
        pkg: _has_py_pkg(pkg)
        for pkg in ("win32com", "numpy", "scipy", "sympy", "control", "matplotlib", "ezdxf", "pptx", "reportlab", "pyvisa", "can", "serial", "ifcopenshell")
    }

    # 14 Engineering Domains with Detected Primary Tools + Alternatives
    domains: list[dict[str, Any]] = [
        {
            "id": "cad_3d",
            "domain": "3D Mechanical CAD",
            "detected": {
                "SOLIDWORKS": _find_first_glob([
                    "SOLIDWORKS Corp/SOLIDWORKS*/SLDWORKS.exe",
                    "SOLIDWORKS Corp/SOLIDWORKS/SLDWORKS.exe",
                ]),
                "SOLIDWORKS_COM_pywin32": "available" if py_pkgs["win32com"] else None,
                "FreeCAD": _which_any(["freecadcmd", "FreeCADCmd", "freecad"]) or _find_first_glob([
                    "FreeCAD*/bin/FreeCADCmd.exe",
                    "FreeCAD*/bin/freecadcmd.exe",
                    "FreeCAD*/bin/freecad.exe",
                    "Programs/FreeCAD*/bin/FreeCADCmd.exe",
                    "Programs/FreeCAD*/bin/freecadcmd.exe",
                    "Programs/FreeCAD*/bin/freecad.exe",
                ]),
                "Fusion_or_Inventor": _find_first_glob(["Autodesk/Inventor*/Bin/Inventor.exe", "Autodesk/webdeploy/production/*/Fusion360.exe"]),
            },
            "mcp_bridges": [s for s in mcp_servers if any(k in s.lower() for k in ("cad", "freecad"))],
            "alternatives": [
                "Onshape (Cloud Browser — Free Education)",
                "Build123d / CadQuery / OpenSCAD (Zero-License Open-Source via cad_cad MCP)",
                "FreeCAD Desktop / Headless MCP",
            ],
        },
        {
            "id": "fea_structural_thermal",
            "domain": "Structural & Thermal FEA",
            "detected": {
                "Ansys_Workbench": _find_first_glob(["ANSYS Inc/ANSYS Student/v*/Framework/bin/Win64/RunWB2.exe", "ANSYS Inc/v*/Framework/bin/Win64/RunWB2.exe"]),
                "Ansys_Discovery": _find_first_glob(["ANSYS Inc/ANSYS Student/v*/Discovery/Discovery.exe", "ANSYS Inc/v*/Discovery/Discovery.exe"]),
                "CalculiX_ccx": _which_any(["ccx", "ccx_static"]),
                "Gmsh": _which_any(["gmsh"]),
            },
            "mcp_bridges": [s for s in mcp_servers if any(k in s.lower() for k in ("cad", "freecad", "ansys", "pymechanical"))],
            "alternatives": [
                "CalculiX + Gmsh (Open-Source FEA via cad_cad MCP)",
                "FreeCAD FEM Workbench",
                "Python Analytical Hand-Calc Verification (Marked Pending Solver)",
            ],
        },
        {
            "id": "cfd_aero_thermal",
            "domain": "Aerodynamics & Thermal CFD",
            "detected": {
                "Ansys_Fluent": _find_first_glob(["ANSYS Inc/ANSYS Student/v*/fluent/ntbin/win64/fluent.exe", "ANSYS Inc/v*/fluent/ntbin/win64/fluent.exe"]),
                "Ansys_CFD_Post": _find_first_glob(["ANSYS Inc/ANSYS Student/v*/CFD-Post/bin/cfdpost.exe", "ANSYS Inc/v*/CFD-Post/bin/cfdpost.exe"]),
            },
            "mcp_bridges": [s for s in mcp_servers if any(k in s.lower() for k in ("fluent", "cad"))],
            "alternatives": [
                "SimScale (Cloud Browser CFD — Free Academic)",
                "OpenFOAM (Open-Source Linux/WSL)",
            ],
        },
        {
            "id": "math_control_sim",
            "domain": "Dynamics, Control & Math Simulation",
            "detected": {
                "MATLAB_Desktop": _which_any(["matlab"]) or _find_first_glob(["MATLAB/R*/bin/matlab.exe"]),
                "Python_SciPy_SymPy": "available" if (py_pkgs["scipy"] or py_pkgs["numpy"]) else None,
                "Python_Control": "available" if py_pkgs["control"] else None,
            },
            "mcp_bridges": [s for s in mcp_servers if "matlab" in s.lower()],
            "alternatives": [
                "MATLAB Online in Chrome (Free Student / Formula Student)",
                "Python Control Systems Library (scipy + control + sympy + matplotlib)",
                "GNU Octave / Scilab (Open-Source)",
            ],
        },
        {
            "id": "ecad_pcb",
            "domain": "ECAD & Multi-Layer PCB",
            "detected": {
                "KiCad_CLI": _which_any(["kicad-cli"]) or _find_first_glob([
                    "KiCad/*/bin/kicad-cli.exe",
                    "KiCad/bin/kicad-cli.exe",
                    "Programs/KiCad/*/bin/kicad-cli.exe",
                ]),
                "KiCad_GUI": _find_first_glob([
                    "KiCad/*/bin/kicad.exe",
                    "KiCad/bin/kicad.exe",
                    "Programs/KiCad/*/bin/kicad.exe",
                ]),
                "Altium_Designer": _find_first_glob(["Altium/AD*/X2.EXE"]),
                "Cadence_Allegro": _which_any(["allegro"]),
            },
            "mcp_bridges": [s for s in mcp_servers if any(k in s.lower() for k in ("cad (plugin)", "cad_cad", "kicad", "altium", "allegro"))],
            "alternatives": [
                "KiCad 9/10 Open-Source (Desktop + cad_cad MCP)",
                "EasyEDA Pro (Browser Cloud)",
            ],
        },
        {
            "id": "analog_spice",
            "domain": "Analog & Power SPICE Simulation",
            "detected": {
                "LTspice": _which_any(["LTspice", "XVIIx64"]) or _find_first_glob([
                    "ADI/LTspice/LTspice.exe",
                    "LTC/LTspiceXVII/XVIIx64.exe",
                    "Programs/ADI/LTspice/LTspice.exe",
                ]),
                "Ngspice": _which_any(["ngspice"]),
            },
            "mcp_bridges": [s for s in mcp_servers if any(k in s.lower() for k in ("cad (plugin)", "cad_cad", "spice"))],
            "alternatives": [
                "Ngspice (Open-Source SPICE via cad_cad MCP)",
                "gemcad_power_and_spice_calc (Buck/Boost/LDO Analytical Sizer)",
                "Falstad Circuit Simulator (Browser)",
            ],
        },
        {
            "id": "embedded_firmware",
            "domain": "Embedded Firmware & RTOS (STM32 / ESP32)",
            "detected": {
                "STM32CubeIDE_Standalone": _which_any(["stm32cubeide"]) or _find_first_glob(["ST/STM32CubeIDE*/STM32CubeIDE/stm32cubeide.exe"]),
                "VS_Code_STM32CubeIDE_Extensions": f"{len(stm32_vscode)} extensions installed" if stm32_vscode else None,
                "PlatformIO_CLI": _which_any(["pio", "platformio"]) or (f"VS Code extension ({pio_vscode[0]})" if pio_vscode else None),
                "ARM_GCC": _which_any(["arm-none-eabi-gcc"]),
                "VS_Code": _which_any(["code"]) or _find_first_glob(["Programs/Microsoft VS Code/Code.exe", "Microsoft VS Code/Code.exe"]),
            },
            "mcp_bridges": [s for s in mcp_servers if any(k in s.lower() for k in ("platformio", "stm32"))],
            "alternatives": [
                "PlatformIO MCP + VS Code STM32CubeIDE Extensions",
                "Wokwi (Browser MCU & Circuit Simulator)",
                "Keil Studio Cloud / ARM Mbed",
            ],
        },
        {
            "id": "plc_dotnet_telemetry",
            "domain": "Industrial PLC, .NET & Telemetry",
            "detected": {
                "Visual_Studio": _find_first_glob(["Microsoft Visual Studio/*/*/Common7/IDE/devenv.exe"]),
                "DotNet_SDK": runtimes["dotnet"],
                "Python_Runtime": runtimes["python"],
                "Node_Runtime": runtimes["node"],
            },
            "mcp_bridges": [],
            "alternatives": [
                "OpenPLC / CODESYS (IEC 61131-3 PLC)",
                "Python / .NET Real-Time CAN Telemetry Dashboards",
            ],
        },
        {
            "id": "drafting_2d",
            "domain": "2D Production Drawings & GD&T",
            "detected": {
                "ezdxf_Python": "available" if py_pkgs["ezdxf"] else None,
                "Sheet_Advisor": "built-in (sheet_advisor.py)",
                "AutoCAD": _find_first_glob(["Autodesk/AutoCAD*/acad.exe"]),
            },
            "mcp_bridges": [s for s in mcp_servers if "cad" in s.lower()],
            "alternatives": [
                "SOLIDWORKS / FreeCAD TechDraw (600 DPI Vector PDF + DXF)",
                "ezdxf + sheet_advisor.py (Zero-License Programmatic DXF + DIN 824 Sheet Card)",
                "LibreCAD / QCAD (Open-Source)",
            ],
        },
        {
            "id": "publications_visual",
            "domain": "Executive PDFs & Animated Presentations",
            "detected": {
                "ArtCraft_PdfCraft": _find_first_glob(["ArtCraft/PdfCraft/pdfcraft.exe"]),
                "ArtCraft_DeckCraft": _find_first_glob(["ArtCraft/DeckCraft/deckcraft.exe"]),
                "Python_pptx": "available" if py_pkgs["pptx"] else None,
                "Python_reportlab": "available" if py_pkgs["reportlab"] else None,
                "Python_matplotlib": "available" if py_pkgs["matplotlib"] else None,
            },
            "mcp_bridges": [],
            "alternatives": [
                "Julian (/mechatronics-publish-pack) -> Branded PDF + Animated HTML/PPTX Deck",
                "ArtCraft Suite (PdfCraft / DeckCraft / WordCraft)",
                "WeasyPrint / ReportLab / python-pptx / Reveal.js",
            ],
        },
        {
            "id": "proteus_cosim",
            "domain": "MCU & Circuit Co-Simulation (Proteus VSM)",
            "detected": {
                "Proteus_Design_Suite": _find_first_glob([
                    "Labcenter Electronics/Proteus*/BIN/PDS.EXE",
                    "Labcenter Electronics/Proteus*/BIN/ISIS.EXE",
                ]),
                "Renode_Simulator": _which_any(["renode"]),
                "QEMU_ARM": _which_any(["qemu-system-arm"]),
            },
            "mcp_bridges": [s for s in mcp_servers if "platformio" in s.lower()],
            "alternatives": [
                "Proteus 8/9 VSM (.pdsprj + compiled .hex/.elf + Virtual Oscilloscope)",
                "Wokwi (Browser MCU + Circuit Simulator)",
                "Renode (Open-Source Deterministic STM32F4 Co-Simulator)",
                "LTspice (Analog Power) + PlatformIO Unit Tests (Zero-Conflict Split)",
            ],
        },
        {
            "id": "measuring_daq",
            "domain": "Measuring, Metrology & Instrumentation (DAQ / Scope / Logic)",
            "detected": {
                "STM32CubeMonitor": _find_first_glob(["STMicroelectronics/STM32CubeMonitor*/STM32CubeMonitor.exe"]),
                "Saleae_Logic": _find_first_glob(["Logic/Logic.exe", "Saleae*/Logic.exe"]),
                "PulseView_sigrok": _which_any(["sigrok-cli", "pulseview"]) or _find_first_glob(["sigrok/PulseView/pulseview.exe"]),
                "NI_LabVIEW_or_DAQ": _find_first_glob(["National Instruments/LabVIEW*/LabVIEW.exe"]),
                "SavvyCAN": _find_first_glob(["SavvyCAN*/SavvyCAN.exe"]),
                "Python_PyVISA": "available" if py_pkgs["pyvisa"] else None,
                "Python_CAN_Serial": "available" if (py_pkgs["can"] or py_pkgs["serial"]) else None,
            },
            "mcp_bridges": [s for s in mcp_servers if "platformio" in s.lower()],
            "alternatives": [
                "Proteus VSM Virtual Oscilloscope & Logic Analyzer (Pre-Hardware)",
                "STM32CubeMonitor + PlatformIO Serial/CAN Capture",
                "PulseView / sigrok + SavvyCAN + PyVISA + GUM ISO 17025 Calibration Sheet",
            ],
        },
        {
            "id": "digital_rtl_sim",
            "domain": "Digital IC, FPGA & RTL Processor Simulation (Verilog / GTKWave)",
            "detected": {
                "Icarus_Verilog": _which_any(["iverilog"]) or _find_first_glob([
                    "iverilog/bin/iverilog.exe",
                    "Icarus*/bin/iverilog.exe",
                ]),
                "GTKWave": _which_any(["gtkwave"]) or _find_first_glob([
                    "iverilog/gtkwave/bin/gtkwave.exe",
                    "gtkwave/bin/gtkwave.exe",
                ]),
                "Verilator": _which_any(["verilator"]),
            },
            "mcp_bridges": [],
            "alternatives": [
                "Icarus Verilog (iverilog + vvp) + GTKWave (Official Free RTL & Waveform Suite)",
                "Verilator (High-Speed C++ Cycle-Accurate RTL Simulator)",
                "EDA Playground (Browser Verilog / SystemVerilog)",
            ],
        },
        {
            "id": "os_system_emulation",
            "domain": "OS, RISC-V & ARM Full-System Emulation (QEMU / Renode)",
            "detected": {
                "QEMU_RISCV64": _which_any(["qemu-system-riscv64"]) or _find_first_glob([
                    "qemu/qemu-system-riscv64.exe",
                ]),
                "QEMU_ARM": _which_any(["qemu-system-arm"]) or _find_first_glob([
                    "qemu/qemu-system-arm.exe",
                ]),
                "Renode": _which_any(["renode"]),
            },
            "mcp_bridges": [],
            "alternatives": [
                "QEMU Official (qemu-system-riscv64 / qemu-system-arm — Full Kernel & Bare-Metal Boot)",
                "Renode (Deterministic Multi-Node SoC & Peripheral Emulation)",
                "WSL2 / Linux Cross-Toolchain",
            ],
        },
        {
            "id": "bim_architecture_ifc",
            "domain": "BIM Architecture, ISO 19650, IFC & Revit/.NET Automation",
            "detected": {
                "Autodesk_Revit": _find_first_glob(["Autodesk/Revit*/Revit.exe"]),
                "Autodesk_Navisworks": _find_first_glob(["Autodesk/Navisworks*/Roamer.exe"]),
                "IfcOpenShell_Python": "available" if py_pkgs["ifcopenshell"] else None,
                "FreeCAD_BIM": _find_first_glob(["FreeCAD*/bin/freecad.exe", "FreeCAD*/bin/FreeCADCmd.exe", "Programs/FreeCAD*/bin/freecad.exe"]),
                "DotNet_Revit_API_Ready": runtimes["dotnet"],
            },
            "mcp_bridges": [s for s in mcp_servers if "cad" in s.lower()],
            "alternatives": [
                "Autodesk Revit + Navisworks + Robot (100% Free Student Education License)",
                "IfcOpenShell + BonsaiBIM + FreeCAD BIM (Zero-License OpenBIM ISO 16739 .IFC)",
                "Tekla Structures Educational (Free Student LOD 400 Steel/Rebar)",
            ],
        },
        {
            "id": "building_mep_cooling_tco",
            "domain": "Building MEP, Full Rooftop Cooling-Cycle & Facility TCO",
            "detected": {
                "EnergyPlus": _which_any(["energyplus"]) or _find_first_glob(["EnergyPlus*/energyplus.exe"]),
                "BIM_Facility_Engine": "built-in (bim_facility_engine.py)",
                "FFmpeg_Video_Motion": runtimes["ffmpeg"],
                "Ansys_Fluent_Hall_CFD": _find_first_glob(["ANSYS Inc/ANSYS Student/v*/fluent/ntbin/win64/fluent.exe", "ANSYS Inc/v*/fluent/ntbin/win64/fluent.exe"]),
            },
            "mcp_bridges": [s for s in mcp_servers if any(k in s.lower() for k in ("fluent", "cad"))],
            "alternatives": [
                "EnergyPlus (US DOE Official Free Building & Rooftop HVAC Simulator) + OpenStudio",
                "bim_facility_engine.py (Full Chip-to-Rooftop Cooling Loop + 5-Year Silicon TCO) + MATLAB",
                "DIALux evo (Free Lighting) + Ansys Fluent Porous-Rack CFD",
            ],
        },
    ]

    for d in domains:
        d["installed_list"] = {k: v for k, v in d["detected"].items() if v}
        d["ready"] = bool(d["installed_list"] or d["mcp_bridges"])

    v7_pro_suite = {
        "AutoCAD_2025": _find_first_glob([r"Autodesk\AutoCAD 2025\acad.exe"]),
        "Revit_2025": _find_first_glob([r"Revit 2025\Revit.exe", r"Autodesk\Revit 2025\Revit.exe"]),
        "Civil_3D_2024": _find_first_glob([r"Autodesk\AutoCAD 2024\acad.exe"]),
        "Navisworks_Manage_2024": _find_first_glob([r"Autodesk\Navisworks Manage 2024\Roamer.exe"]),
        "Robot_Structural_2025": _find_first_glob([r"Autodesk\Robot Structural Analysis Professional 2025\Exe\robot.exe"]),
        "3ds_Max_2024": _find_first_glob([r"Autodesk\3ds Max 2024\3dsmax.exe"]),
        "Inventor_Pro_2024": _find_first_glob([r"Autodesk\Inventor 2024\Bin\Inventor.exe"]),
        "EnergyPlus": _find_first_glob([r"EnergyPlus*\energyplus.exe", r"EnergyPlus\*\energyplus.exe"]),
        "ifcopenshell_py": "installed" if _has_py_pkg("ifcopenshell") else None,
        "simpy_py": "installed" if _has_py_pkg("simpy") else None,
    }
    production_line_gate_tools = {
        "Autodesk_Factory_Design_Utilities": _find_first_glob([r"Autodesk\Factory Design Utilities*\*.exe", r"Autodesk\Inventor *\Bin\Factory*.dll"]),
        "CODESYS_or_OpenPLC": _find_first_glob([r"CODESYS*\CODESYS\Common\CODESYS.exe", r"OpenPLC Editor*\*.exe"]),
        "AutoCAD_Electrical": _find_first_glob([r"Autodesk\AutoCAD *\Acade\*.dll", r"Autodesk\AutoCAD Electrical*\acad.exe"]),
    }

    return {
        "version": "7.0.0",
        "os": platform.platform(),
        "runtimes": {k: v for k, v in runtimes.items() if v},
        "mcp_servers": mcp_servers,
        "v7_pro_suite": {k: v for k, v in v7_pro_suite.items() if v},
        "production_line_gate_tools": {
            "installed": [k for k, v in production_line_gate_tools.items() if v],
            "missing": [k for k, v in production_line_gate_tools.items() if not v],
        },
        "summary": {
            "domains_ready": sum(1 for d in domains if d["ready"]),
            "domains_total": len(domains),
            "v7_pro_tools_detected": sum(1 for v in v7_pro_suite.values() if v),
        },
        "domains": domains,
    }


def render_markdown(report: dict[str, Any]) -> str:
    lines = [
        f"## Engineering Toolchain, MCP & Alternatives Readiness ({report['summary']['domains_ready']}/{report['summary']['domains_total']} Domains Ready)",
        "",
        f"- **Active MCP Servers:** {', '.join(report['mcp_servers']) if report['mcp_servers'] else 'None detected'}",
        f"- **Core Runtimes:** {', '.join(report['runtimes'].keys()) if report['runtimes'] else 'None'}",
        "",
        "| # | Engineering Domain | Status | Detected Local Tools & MCP | Cloud / Open-Source Alternatives |",
        "| :---: | :--- | :---: | :--- | :--- |",
    ]
    for i, d in enumerate(report["domains"], 1):
        status = "READY" if d["ready"] else "ALT ONLY"
        found = list(d["installed_list"].keys())
        if d["mcp_bridges"]:
            found.append("MCP: " + ", ".join(d["mcp_bridges"]))
        found_str = ", ".join(found) if found else "Not installed locally"
        alt_str = " • ".join(d["alternatives"])
        lines.append(f"| {i} | **{d['domain']}** | `{status}` | {found_str} | {alt_str} |")
    return "\n".join(lines)


def main() -> None:
    p = argparse.ArgumentParser(description="Detect local engineering apps, MCP servers & alternatives (v2.2.0)")
    p.add_argument("action", choices=["scan"], default="scan", nargs="?")
    p.add_argument("--project-root", type=str, default="")
    p.add_argument("--markdown", action="store_true", help="Print a scannable Markdown readiness & alternatives table")
    args = p.parse_args()
    report = scan()
    if args.markdown:
        print(render_markdown(report))
    else:
        print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
