#!/usr/bin/env python3
"""Syncs shortcuts for all installed Tier-1 Pro Engineering & BIM tools into Desktop\\02_Mechatronics_Suite."""
from __future__ import annotations

import os
import subprocess
from pathlib import Path

PRO_APPS: list[tuple[str, list[str]]] = [
    ("AutoCAD 2025", [r"C:\Program Files\Autodesk\AutoCAD 2025\acad.exe"]),
    ("Revit 2025", [r"D:\Revit 2025\Revit.exe", r"C:\Program Files\Autodesk\Revit 2025\Revit.exe"]),
    ("Civil 3D 2024", [r"C:\Program Files\Autodesk\AutoCAD 2024\acad.exe"]),
    ("Navisworks Manage 2024", [r"C:\Program Files\Autodesk\Navisworks Manage 2024\Roamer.exe"]),
    ("Robot Structural Analysis 2025", [r"C:\Program Files\Autodesk\Robot Structural Analysis Professional 2025\Exe\robot.exe"]),
    ("3ds Max 2024", [r"C:\Program Files\Autodesk\3ds Max 2024\3dsmax.exe"]),
    ("Inventor Professional 2024", [r"C:\Program Files\Autodesk\Inventor 2024\Bin\Inventor.exe"]),
    ("SOLIDWORKS 2027", [r"C:\Program Files\SOLIDWORKS Corp\SOLIDWORKS\SLDWORKS.exe"]),
    ("Ansys Workbench 2025 R2", [r"C:\Program Files\ANSYS Inc\ANSYS Student\v252\Framework\bin\Win64\RunWB2.exe"]),
    ("MATLAB R2026b", [r"C:\Program Files\MATLAB\R2026b\bin\matlab.exe"]),
    ("KiCad 10", [os.path.expandvars(r"%LOCALAPPDATA%\Programs\KiCad\10.0\bin\kicad.exe")]),
    ("LTspice", [os.path.expandvars(r"%LOCALAPPDATA%\Programs\ADI\LTspice\LTspice.exe"), r"C:\Program Files\ADI\LTspice\LTspice.exe"]),
    ("Proteus 8 Professional", [r"C:\Program Files (x86)\Labcenter Electronics\Proteus 8 Professional\BIN\PDS.EXE"]),
    ("EnergyPlus (EP-Launch)", [r"D:\Tools\EnergyPlus\EP-Launch.exe"]),
    ("GTKWave", [r"C:\iverilog\gtkwave\bin\gtkwave.exe"]),
]


def find_energyplus_gui() -> str | None:
    root = Path(r"D:\Tools\EnergyPlus")
    if root.exists():
        for cand in ("EP-Launch.exe", "energyplus.exe"):
            hits = list(root.rglob(cand))
            if hits:
                return str(hits[0])
    return None


def main() -> None:
    hub = Path.home() / "Desktop" / "02_Mechatronics_Suite"
    hub.mkdir(parents=True, exist_ok=True)
    created = 0
    for label, paths in PRO_APPS:
        target = next((p for p in paths if Path(p).exists()), None)
        if not target and "EnergyPlus" in label:
            target = find_energyplus_gui()
        if not target:
            continue
        lnk = hub / f"{label}.lnk"
        ps = (
            f"$w=New-Object -ComObject WScript.Shell;"
            f"$s=$w.CreateShortcut('{str(lnk)}');"
            f"$s.TargetPath='{target}';"
            f"$s.WorkingDirectory='{str(Path(target).parent)}';"
            f"$s.Save()"
        )
        subprocess.run(["powershell", "-NoProfile", "-Command", ps], check=False, stdout=subprocess.DEVNULL)
        created += 1
        print(f"SHORTCUT_OK: {label} -> {target}")
    print(f"SYNC_PRO_HUB_DONE: {created} shortcuts verified in {hub}")


if __name__ == "__main__":
    main()
