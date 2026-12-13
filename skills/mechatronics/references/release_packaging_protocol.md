# Native Multi-Tool Folders & Sendable ZIP Packaging Protocol (`v2.3.0`)

Every MECHATRONICS-METHOD project maintains **dedicated native tool folders** alongside the 25 numbered specialist folders so native CAD, simulation, ECAD, and firmware deliverables can be opened directly in their originating applications AND bundled into one clean sendable `.zip` package.

## 1. Mandatory Native Tool Folders (Auto-Created by `setup.py`)
| Folder | Owning Agents | Native File Types & Standalone Visuals |
| :--- | :--- | :--- |
| `MATLAB_Simulink/` | Henrik (`dynamics`), Clara (`control`) | `.m`, `.slx`, `.mlx`, `.mat` + 300–600 DPI Bode/Step/Sim plots (`.png` / `.svg`) |
| `SolidWorks_CAD/` | Lukas (`cad`), Arthur (`drafting`), Marco (`chassis`) | `.SLDPRT`, `.SLDASM`, `.SLDDRW`, `.STEP`, `.DXF`, `.STL` + Isometric/Exploded/Section renders (`.png`) |
| `Ansys_FEA_CFD/` | Dieter (`fea`), Freya (`cfd`) | `.wbpj`, `.wbpz`, PyMechanical/PyFluent `.py`, `.inp`, `.cas.h5` + Stress/Thermal/Flow contour renders (`.png`) |
| `KiCad_PCB/` | Maya (`pcb`), Celine (`harness`) | `.kicad_sch`, `.kicad_pcb`, Gerbers, Pick-and-Place + 2D/3D board renders (`.png`) |
| `LTspice_Analog/` | Nikola (`power`) | `.asc`, `.cir`, `.plt` + Transient/AC waveform renders (`.png`) |
| `STM32_Firmware/` | Kael (`firmware`), Bruno (`plc`) | `.ioc`, `platformio.ini`, clean `.c`/`.h` source trees (no build bloat) |
| `_Final_Delivery_ZIP/` | Julian (`publisher`), Gideon (`dfm`), Viktor (`chief`) | `<ProjectName>_Release_vX.Y.zip` + `PACKAGING_MANIFEST_vX.Y.json` |

## 2. Dual Visual Rule (Standalone + Embedded in Final Report)
1. Every tool deliverable MUST export **both**:
   - The **native editable file** inside its tool folder (`MATLAB_Simulink/`, `SolidWorks_CAD/`, `Ansys_FEA_CFD/`, etc.), AND
   - A **300–600 DPI rendered image (`.png` / `.svg`)** saved in `_Assets_Rendered/` and referenced in the final Executive Report (`24_Publications_Julian/`).
2. **Julian** (`/mechatronics-agent-publisher` & `/mechatronics-publish-pack`) embeds every high-res render inside the final PDF and Animated Presentation Deck so a reviewer sees every drawing, plot, and contour directly inside the report while still having access to every individual native file inside the ZIP.

## 3. Deterministic Sendable ZIP Packaging Command
Run at final delivery (or any milestone release):
```bash
python "{skill-root}/scripts/release_packager.py" --project-root "{project-root}" --version v1.0 --include-lessons
```
- Produces `<ProjectRoot>/_Final_Delivery_ZIP/<ProjectName>_Release_v1.0.zip` with `README_DELIVERY.md`, `PACKAGING_MANIFEST.json` (SHA-256 checksums), automatic build-bloat exclusion, immediate `zipfile.testzip()` integrity check, and automatic RAG registration in `_mechatronics/artifact_index.json` + `_mechatronics/RAG_INDEX.md`.
