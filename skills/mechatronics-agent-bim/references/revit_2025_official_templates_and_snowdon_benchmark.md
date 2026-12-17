# Official Revit 2025 Metric Templates & Snowdon Towers 7-Discipline Benchmark

> **Zero-Fabrication Disclosure Rule (`v7.1.0`):** `Autodesk Revit 2025` is a GUI-driven application; `MECHATRONICS-METHOD` NEVER claims `.rvt` edits unless Revit itself is live-attached via a `.NET` Add-in OR the exported `.ifc` + `.rte` learning package is prepared with full transparency.

## 1. Official Metric Templates Installed Locally (`D:\Templates\`)
- **Primary Multi-Discipline Metric Template:** `D:\Templates\Default_M_ENU.rte` (`3.59 MB`)
- Use this exact template as the starting seed for every new residential/commercial/datacenter BIM model in Revit 2025 (preset metric units `mm`/`m`, levels, grids, wall families, MEP systems, and structural analytical defaults).
- **Family Templates (`D:\Family Templates\`):** `1,328` `.rft` parametric family seeds for doors, windows, columns, structural framing, lighting fixtures, and MEP equipment.

## 2. Official Autodesk 7-Discipline Tower Benchmark (`D:\Revit 2025\Samples\`)
Open and study **Snowdon Towers** inside Revit 2025 to see true commercial multi-discipline separation:
1. `Snowdon Towers Sample Architectural.rvt` (`93.25 MB`) — Levels, grids, rooms, interior partitions, lobby & vertical cores.
2. `Snowdon Towers Sample Structural.rvt` (`26.65 MB`) — Columns, shear walls, beams, foundations & analytical model linked to Robot.
3. `Snowdon Towers Sample Facades.rvt` (`50.27 MB`) — Curtain walls, shading frames & exterior cladding separated cleanly.
4. `Snowdon Towers Sample Electrical.rvt` (`38.63 MB`) — Lighting fixtures, receptacles, panels, risers & schedules.
5. `Snowdon Towers Sample HVAC.rvt` (`21.16 MB`) — Air terminals, ducts, chillers/VRFs & EnergyPlus thermal spaces.
6. `Snowdon Towers Sample Plumbing.rvt` (`39.78 MB`) — Domestic cold/hot water, sanitary risers, drains & pump rooms.
7. `Snowdon Towers Sample Site.rvt` (`51.82 MB`) — Shared Survey Point, topography & Civil 3D coordination.

## 3. Direct Learning Bridge (`revit_project_bridge.py`)
Run `revit_project_bridge.py --project-root "<Root>" --copy-template` to copy `Default_M_ENU.rte` into the project's `_Learning_Journey/Revit_BIM_Templates/` folder, create desktop-ready `.lnk` shortcuts to **Snowdon Towers** samples, and validate every `.ifc` handoff via `ifcopenshell`.
