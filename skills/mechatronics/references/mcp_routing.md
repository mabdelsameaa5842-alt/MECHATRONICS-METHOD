# MCP Server Routing & STRICT_REAL_SOLVE Contract

| Engineering Domain | Desktop / CLI Tool | Recommended MCP Server | Owning Specialists |
| :--- | :--- | :--- | :--- |
| **Control & Multibody Sim** | MATLAB & Simulink | `matlab-mcp-server`, `simulink-agentic-toolkit` | Henrik, Clara, Sora, Mateo, Dante |
| **3D Mechanical CAD** | SolidWorks / FreeCAD | `cad_cad`, `Solidworks-MCP`, `freecad-mcp` | Lukas, Marco, Arthur, Gideon |
| **2D Drafting & Sheets** | SolidWorks / FreeCAD / CADCraft | `cad_cad`, `sheet_advisor.py` | Arthur, Celine, Bruno |
| **FEA & CFD Physics** | Ansys Mechanical / Fluent / CalculiX | `pymechanical-mcp`, `pyfluent-mcp`, `cad_cad` | Dieter, Freya |
| **Analog & Power Sim** | LTspice / Ngspice | `ltspice-mcp`, `cad_cad` | Nikola, Soren |
| **PCB & ECAD** | KiCad 9 / Altium / Allegro | `kicad-mcp-server`, `cad_cad` | Maya, Celine |
| **Embedded Firmware** | STM32CubeIDE / PlatformIO | `mcp-stm32cubeide-server`, `platformio-mcp` | Kael, Owen, Toby |

**STRICT_REAL_SOLVE Rule:** If an MCP server or desktop tool is offline, emit `HALT: <MCP_OFFLINE>`, provide a Fix Plan (`Proceed`), verify health, then present a Continuation Plan (`Proceed`). Never fabricate simulation numbers.
