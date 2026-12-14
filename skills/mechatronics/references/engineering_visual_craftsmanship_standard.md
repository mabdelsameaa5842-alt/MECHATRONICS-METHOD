# Engineering Craftsmanship, Anti-Primitive & Mandatory Visual Inspection Standard (`v3.2.0`)

> **ZERO-TOLERANCE LAW (`ANTI_PRIMITIVE_GARBAGE_LAW`):**
> Never deliver amateur primitive-block CAD (floating wheels, disconnected tube cages, missing standoffs, blank undimensioned 2D sheets, or unrouted schematic-less PCBs) to an engineer or professor!

## 1. Mandatory Visual Inspection via `read_file` BEFORE Any `PASS`
- **Every generated CAD, 2D Drawing, PCB, and FEA image (`*.png`) MUST be opened directly via `read_file`** by BOTH the owning specialist (`Lukas` / `Arthur` / `Maya` / `Dieter`) AND **Claire** (`/mechatronics-agent-qa-visual`) BEFORE marking any stage complete!
- **Immediate Rejection Criteria (Reject & Rebuild if ANY of these appear in the image):**
  1. Floating/disconnected wheels, shafts, or frame tubes.
  2. Primitive grey bricks/cylinders impersonating an engine, suspension, radiator, or real chassis.
  3. Missing mechanical features (e.g., only 1 of 4 PCB standoffs extruded, missing J2 cutout, un-cut mounting flange holes, missing lid/O-ring groove/fillets/fasteners).
  4. Blank 2D drawing with `0` dimensions, empty Title Block, or cropped sheet border.
  5. Sparse/empty PCB with `< 25` footprints, `< 40` routed copper traces, or missing `.kicad_sch` schematic.

## 2. Real User CAD Asset Lock (`_mechatronics/USER_INPUT_ASSETS.json`)
- Whenever the user supplies real existing CAD files (`.SLDPRT`, `.SLDASM`, `.STEP`), **Viktor** registers their paths in `_mechatronics/USER_INPUT_ASSETS.json` and copies them into `SolidWorks_CAD/`.
- **STRICTLY FORBIDDEN** to ignore the user's real chassis/parts and draw a fake geometry from scratch! Always mount new components directly onto the user's real CAD base, and fetch real COTS `.STEP` models via `cots_search_and_fetch_part` for standard parts.

## 3. SOLIDWORKS COM Reliability & Memory Safety Rules
- **Assert Every Feature:** After EVERY `FeatureExtrusion`, `FeatureCut`, `Fillet`, or `AddMate` call, execute `assert feat is not None, "SOLIDWORKS feature failed!"` — NEVER continue silently if `SelectByID2` misses a face or sketch!
- **Prevent Committed-Memory Exhaustion:** Always call `swApp.CloseDoc(title)` immediately after saving each part/assembly so at most ONE document is open in SOLIDWORKS at any moment!

## 4. Deterministic Automated Gate (`engineering_quality_gate.py`)
Run before closing any PCB, 2D Drawing, or CAD Assembly stage:
```bash
python "{skill-root}/../mechatronics/scripts/engineering_quality_gate.py" --project-root "{project-root}" --all
```
- Exits with code `6` (`HALT: ENGINEERING_QUALITY_REJECTED`) on any schematic-less/unrouted PCB, undimensioned 2D DXF, or ignored user CAD asset!
