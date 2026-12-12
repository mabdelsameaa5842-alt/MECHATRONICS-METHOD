#!/usr/bin/env python3
"""Deterministic Engineering Drawing Sheet Size, Scale & Print Media Advisor (ISO 5457 / ISO 5455 / DIN 824)."""
from __future__ import annotations
import argparse
import json

ISO_SHEETS = [
    ("A4", 210, 297, 175, 257),
    ("A3", 420, 297, 380, 257),
    ("A2", 594, 420, 554, 380),
    ("A1", 841, 594, 801, 554),
    ("A0", 1189, 841, 1149, 801),
]
STD_SCALES = [2.0, 1.0, 0.5, 0.2, 0.1, 0.05, 0.02]

MEDIA_MAP = {
    "office": ("120 gsm Matte CAD Bond", "600 DPI Vector Color/Mono", "ISO 5457 / DIN 824 standard binder fold"),
    "defense": ("160 gsm Heavy Matte CAD Plotter Bond", "600 DPI Vector High-Contrast", "Flat tube transport or DIN 824 presentation fold"),
    "cnc": ("Waterproof Synthetic Tyvek / Polypropylene (or 120 gsm Matte Laminated)", "600 DPI Vector High-Contrast Mono", "Flat laminated sheet (anti-glare, oil & coolant resistant)"),
    "workshop": ("Waterproof Tyvek or 120 gsm Matte Laminated", "600 DPI Vector Mono/Color", "Flat or single half-fold (oil/grease resistant)"),
    "field": ("Waterproof Tear-Resistant Tyvek / Synthetic Paper", "600 DPI Vector High-Contrast", "DIN 824 pocket/clipboard fold (UV & weather resistant)"),
    "archive": ("90-110 gsm Translucent Vellum / Archival Bond", "600 DPI Vector Monochrome", "DIN 824 archival fold with title block facing out"),
}

def advise(part_w: float, part_h: float, views: int, env: str, dtype: str) -> dict:
    # Estimate required drawing area based on view layout density
    cols = 2 if views <= 4 else 3
    rows = 2 if views <= 4 else 3
    req_w = part_w * cols * 1.35 + 80
    req_h = part_h * rows * 1.35 + 70

    # Domain minimum sheet preferences
    min_idx = {"mechanical": 1, "assembly": 3, "schematic": 1, "harness": 3, "panel": 3}.get(dtype, 1)
    if dtype == "mechanical" and part_w < 80 and part_h < 80 and views <= 3:
        min_idx = 0

    chosen_sheet, chosen_scale = "A0", 0.1
    found = False
    for idx in range(min_idx, len(ISO_SHEETS)):
        name, sw, sh, uw, uh = ISO_SHEETS[idx]
        for sc in STD_SCALES:
            if (req_w * sc) <= uw and (req_h * sc) <= uh:
                chosen_sheet, chosen_scale = name, sc
                found = True
                break
        if found:
            break

    scale_str = f"{int(chosen_scale)}:1" if chosen_scale >= 1 else f"1:{int(round(1/chosen_scale))}"
    media, dpi, fold = MEDIA_MAP.get(env, MEDIA_MAP["workshop"])
    return {
        "recommended_sheet_iso": chosen_sheet,
        "recommended_scale": scale_str,
        "media_and_paper": media,
        "print_resolution": dpi,
        "folding_standard": fold,
        "drawing_type": dtype,
        "target_environment": env,
        "min_legible_text_mm": 2.5,
        "standards": ["ISO 5457", "ISO 128", "ISO 5455", "ASME Y14.5 / ISO 1101", "DIN 824"],
    }

def main() -> None:
    p = argparse.ArgumentParser(description="MECHATRONICS Print-Ready Sheet & Media Advisor")
    p.add_argument("--part-w", type=float, required=True, help="Envelope width in mm")
    p.add_argument("--part-h", type=float, required=True, help="Envelope height in mm")
    p.add_argument("--views", type=int, default=4, help="Number of drawing views")
    p.add_argument("--env", choices=list(MEDIA_MAP.keys()), default="workshop")
    p.add_argument("--type", choices=["mechanical", "assembly", "schematic", "harness", "panel"], default="mechanical")
    args = p.parse_args()
    print(json.dumps(advise(args.part_w, args.part_h, args.views, args.env, args.type), indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
