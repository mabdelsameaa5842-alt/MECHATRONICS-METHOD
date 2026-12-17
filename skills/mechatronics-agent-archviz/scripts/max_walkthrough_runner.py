#!/usr/bin/env python3
"""Genuine Autodesk 3ds Max 2024 Camera Walkthrough Runner via 3dsmaxbatch.exe (MECHATRONICS-METHOD v7.1.0).

Executes real 3D modeling/import, Arnold/Physical materials, lighting, and animated Camera Walkthrough
inside `3dsmaxbatch.exe`, saves the native `.max` scene, outputs real sequential 3D PNG frames (`>= 90`),
and writes a verifiable `3dsmaxbatch_run.log`. Zero static-image fake slideshows!
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

MAXBATCH = Path(r"C:\Program Files\Autodesk\3ds Max 2024\3dsmaxbatch.exe")

DEFAULT_WALKTHROUGH_MS = r"""
-- Lilian / Architectural Real 3D Camera Walkthrough Scene in 3ds Max 2024 (v7.1.0)
resetMaxFile #noPrompt
units.DisplayType = #Metric
units.MetricType = #Meters

-- Materials (PBR PhysicalMaterial)
matSandstone = PhysicalMaterial name:"MAT_Warm_Sandstone" Base_Color:(color 214 193 158) roughness:0.62
matBronze    = PhysicalMaterial name:"MAT_Dark_Bronze" Base_Color:(color 76 50 22) metalness:0.88 roughness:0.28
matGlass     = PhysicalMaterial name:"MAT_LowIron_Glass" Base_Color:(color 150 195 220) Transparency:0.65 roughness:0.05
matPlanter   = PhysicalMaterial name:"MAT_Planter_Foliage" Base_Color:(color 44 98 48) roughness:0.55
matMarble    = PhysicalMaterial name:"MAT_Lobby_Marble_Cream" Base_Color:(color 236 226 208) roughness:0.15
matRoad      = PhysicalMaterial name:"MAT_Street_Asphalt" Base_Color:(color 58 60 66) roughness:0.75

-- Street & Site Ground
groundMesh = Box name:"Site_Asphalt" length:44.0 width:48.0 height:0.2 pos:[9.0, 7.5, -0.2] material:matRoad
paveMesh   = Box name:"Sidewalk_Plinth" length:24.0 width:26.0 height:0.15 pos:[9.0, 7.5, 0.0] material:matMarble

-- Tower Core Massing (GF Commercial + 8 Typical Floors + Parapet + Interlocking Bronze Frames + Planters)
gfCore = Box name:"GF_Commercial_Core" length:14.2 width:18.0 height:4.0 pos:[9.0, 7.1, 0.15] material:matSandstone
gfGlass = Box name:"GF_Shopfront_Glass" length:14.3 width:17.2 height:3.3 pos:[9.0, 7.1, 0.35] material:matGlass
lobbyFloor = Box name:"Lobby_Marble_Floor" length:7.0 width:4.2 height:0.1 pos:[9.0, 10.6, 0.25] material:matMarble

for fl = 1 to 8 do (
    zBase = 4.15 + (fl - 1) * 3.0
    slabObj = Box name:("Floor_Slab_" + fl as string) length:15.4 width:19.25 height:2.85 pos:[9.6, 7.7, zBase] material:matSandstone
    winObj  = Box name:("Floor_Glazing_" + fl as string) length:15.5 width:12.0 height:1.8 pos:[9.6, 7.7, zBase + 0.65] material:matGlass
    plObj   = Box name:("Balcony_Planter_" + fl as string) length:0.5 width:7.5 height:0.45 pos:[9.6, 15.55, zBase + 0.1] material:matPlanter
    if (mod fl 2) == 1 then (
        frObj = Box name:("Bronze_Frame_" + fl as string) length:15.8 width:19.6 height:0.35 pos:[9.6, 7.7, zBase + 2.8] material:matBronze
    )
)
roofParapet = Box name:"Roof_Parapet" length:15.6 width:19.45 height:1.5 pos:[9.6, 7.7, 28.15] material:matSandstone
roofDeck    = Box name:"Roof_Terrace" length:15.0 width:18.8 height:0.15 pos:[9.6, 7.7, 28.15] material:matMarble

-- Warm Sun + Interior Lobby Light (avoid reserved MaxScript identifier `Sunlight`)
vorderKeySun = TargetdirectionalLight name:"Cairo_Golden_Sun" pos:[-32, 38, 42] target:(Targetobject pos:[9, 7, 12]) rgb:(color 255 244 220) multiplier:2.1 castShadows:true
vorderSkyFill = Skylight name:"Sky_Fill" rgb:(color 210 225 245) multiplier:0.65
vorderLobbyLight = Omnilight name:"Lobby_Warm_Light" pos:[9, 11, 2.8] rgb:(color 255 214 150) multiplier:1.8

-- Animated 3D Camera Walkthrough Path: Exterior Street -> Lobby Approach -> Facade Orbit -> Rooftop
vorderCamTarget = Targetobject name:"Walk_Target" pos:[9.6, 8.0, 1.8]
vorderCam = TargetCamera name:"Walk_Camera" pos:[26.0, 32.0, 2.2] target:vorderCamTarget fov:48.0

animationRange = interval 0 __MAX_FRAME__
animate on (
    at time 0 (
        vorderCam.pos = [28.0, 34.0, 2.5]
        vorderCamTarget.pos = [9.5, 8.0, 12.0]
    )
    at time (__HALF_THIRD__) (
        vorderCam.pos = [9.0, 24.0, 2.0]
        vorderCamTarget.pos = [9.0, 10.0, 2.0]
    )
    at time (__TWO_THIRD__) (
        vorderCam.pos = [9.0, 13.8, 1.7]
        vorderCamTarget.pos = [9.0, 8.0, 1.8]
    )
    at time __MAX_FRAME__ (
        vorderCam.pos = [24.0, 26.0, 31.5]
        vorderCamTarget.pos = [9.6, 7.7, 26.0]
    )
)

viewport.setCamera vorderCam
saveMaxFile @"__OUT_MAX__"

renderers.current = Default_Scanline_Renderer()
renderWidth = __WIDTH__
renderHeight = __HEIGHT__
rendSaveFile = true
rendTimeType = 2
rendStart = 0
rendEnd = __MAX_FRAME__
rendOutputFilename = @"__OUT_FRAME_PREFIX__"
max quick render
"""


def run_max_walkthrough(
    out_dir: Path,
    scene_name: str = "Tower_ArchViz_3D",
    maxscript_file: Path | None = None,
    frames: int = 90,
    width: int = 1280,
    height: int = 720,
) -> dict:
    if not MAXBATCH.exists():
        print(json.dumps({
            "status": "HALT",
            "reason": "PRO_TOOL_MISSING_OR_FAULT",
            "missing_tool": str(MAXBATCH),
            "escalate_to": "mechatronics-agent-tool-doctor (Adel)",
        }, indent=2), file=sys.stderr)
        sys.exit(8)

    out_dir = out_dir.resolve()
    frames_dir = out_dir / "frames"
    frames_dir.mkdir(parents=True, exist_ok=True)
    out_max = out_dir / f"{scene_name}.max"
    frame_prefix = frames_dir / "frame_.png"
    log_path = out_dir / "3dsmaxbatch_run.log"
    ms_path = out_dir / f"{scene_name}_walkthrough.ms"

    if maxscript_file and maxscript_file.exists():
        ms_code = maxscript_file.read_text(encoding="utf-8")
    else:
        max_f = max(2, frames - 1)
        ms_code = (
            DEFAULT_WALKTHROUGH_MS
            .replace("__MAX_FRAME__", str(max_f))
            .replace("__HALF_THIRD__", str(max(1, max_f // 3)))
            .replace("__TWO_THIRD__", str(max(2, (2 * max_f) // 3)))
            .replace("__OUT_MAX__", str(out_max))
            .replace("__WIDTH__", str(width))
            .replace("__HEIGHT__", str(height))
            .replace("__OUT_FRAME_PREFIX__", str(frame_prefix))
        )
    ms_path.write_text(ms_code, encoding="utf-8")

    proc = subprocess.run(
        [str(MAXBATCH), str(ms_path), "-v", "4", "-log", str(log_path)],
        capture_output=True,
        text=True,
        timeout=600,
    )
    rendered = sorted(frames_dir.glob("frame_*.png"))
    status = "PASS" if proc.returncode == 0 and out_max.exists() and len(rendered) >= frames else "FAIL"
    return {
        "status": status,
        "returncode": proc.returncode,
        "max_scene": str(out_max),
        "max_exists": out_max.exists(),
        "frames_count": len(rendered),
        "frames_dir": str(frames_dir),
        "log_path": str(log_path),
        "stdout_tail": proc.stdout[-400:] if proc.stdout else "",
        "stderr_tail": proc.stderr[-400:] if proc.stderr else "",
    }


def main() -> None:
    p = argparse.ArgumentParser(description="Execute real Autodesk 3ds Max 2024 3D Camera Walkthrough via 3dsmaxbatch.exe")
    p.add_argument("--out-dir", required=True)
    p.add_argument("--scene-name", default="Tower_ArchViz_3D")
    p.add_argument("--maxscript", default="")
    p.add_argument("--frames", type=int, default=90)
    p.add_argument("--width", type=int, default=1280)
    p.add_argument("--height", type=int, default=720)
    args = p.parse_args()
    ms = Path(args.maxscript) if args.maxscript else None
    res = run_max_walkthrough(Path(args.out_dir), args.scene_name, ms, args.frames, args.width, args.height)
    print(json.dumps(res, indent=2, ensure_ascii=False))
    if res["status"] != "PASS":
        sys.exit(8)


if __name__ == "__main__":
    main()
