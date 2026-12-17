#!/usr/bin/env python3
"""Automated Visual, Bilingual & Zero-Agent-Name Document QA Gatekeeper (MECHATRONICS-METHOD v3.1.0).

Inspects PDF and PPTX deliverables using PyMuPDF (pymupdf) and python-pptx:
1. Detects horizontal/vertical word bounding-box collisions (e.g., ReportLab raw-string table bleed).
2. Detects text overflowing outside page margins.
3. Detects PDF size > 10 MB (WhatsApp delivery budget).
4. Checks PPTX slide count, speaker notes, and XML transitions/animations.
5. Enforces ZERO_AGENT_NAMES_IN_DELIVERABLES — rejects ANY PDF or PPTX (including speaker notes)
   that leaks internal agent names (Viktor, Elena, Nadia, Claire, Julian, etc.) or framework names.
6. Optionally checks full 4-file Bilingual Pack (_EN.pdf, _AR.pdf, _EN.pptx, _AR.pptx).
Exits with code 5 (`HALT: VISUAL_QA_REJECTED`) on ANY defect!
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import zipfile
from pathlib import Path
from typing import Any

FORBIDDEN_AGENT_NAMES = [
    "Viktor", "Elena", "Marcus", "Marco", "Henrik", "Clara", "Sora", "Mateo",
    "Aria", "Soren", "Nikola", "Maya", "Celine", "Lukas", "Dieter", "Freya",
    "Arthur", "Kael", "Bruno", "Owen", "Iris", "Toby", "Dante", "Gideon",
    "Julian", "Claire", "Nadia", "Karim", "Layla", "Omar", "Rami", "Ziad",
    "Selim", "Samir", "Farida", "Bassel", "Salma", "Hossam", "Nour", "Khaled", "Adel",
    "MECHATRONICS-METHOD", "mechatronics-agent-",
    "فيكتور", "إيلينا", "ماركوس", "ماركو", "هنريك", "كلارا", "سورا", "ماتيو",
    "آريا", "سورين", "نيكولا", "مايا", "سيلين", "لوكاس", "ديتر", "فريا",
    "آرثر", "كايل", "برونو", "أوين", "أيريس", "توبي", "دانتي", "جيديون",
    "جوليان", "كلير", "نادية", "كريم", "ليلى", "عمر", "رامي", "زياد",
    "سليم", "سمير", "فريدة", "باسل", "سلمى", "حسام", "نور", "خالد", "عادل",
]


def _find_agent_leaks(text: str) -> list[str]:
    found: list[str] = []
    for name in FORBIDDEN_AGENT_NAMES:
        if re.search(rf"(?<!\w){re.escape(name)}(?!\w)", text, flags=re.IGNORECASE):
            found.append(name)
    return found


def _boxes_overlap(a: tuple[float, float, float, float], b: tuple[float, float, float, float], tol: float = 1.5) -> bool:
    ax0, ay0, ax1, ay1 = a
    bx0, by0, bx1, by1 = b
    x_ov = min(ax1, bx1) - max(ax0, bx0)
    y_ov = min(ay1, by1) - max(ay0, by0)
    return x_ov > tol and y_ov > tol


def inspect_pdf(pdf_path: Path, render_dir: Path | None = None) -> dict[str, Any]:
    import pymupdf as fitz  # PyMuPDF

    defects: list[dict[str, Any]] = []
    size_mb = round(pdf_path.stat().st_size / (1024 * 1024), 2)
    if size_mb > 10.0:
        defects.append({"type": "PDF_TOO_LARGE", "detail": f"{size_mb} MB exceeds 10.0 MB WhatsApp limit"})

    doc = fitz.open(str(pdf_path))
    pages_rendered: list[str] = []

    for pno in range(len(doc)):
        page = doc[pno]
        rect = page.rect
        page_text = page.get_text("text")
        leaks = _find_agent_leaks(page_text)
        if leaks:
            defects.append({
                "type": "AGENT_NAME_LEAK",
                "page": pno + 1,
                "leaked_names": sorted(set(leaks))[:10],
                "detail": "Internal agent/framework names are STRICTLY FORBIDDEN in user-facing PDFs; attribute all work to the engineer/project team.",
            })
        words = page.get_text("words")  # (x0, y0, x1, y1, word, block_no, line_no, word_no)

        # 1. Check page margin overflow
        overflows = []
        for w in words:
            x0, y0, x1, y1, txt = w[0], w[1], w[2], w[3], w[4]
            if x1 > rect.width - 8.0 or x0 < 4.0 or y1 > rect.height - 6.0:
                overflows.append(f"'{txt}' at x1={x1:.1f}/{rect.width:.1f}")
        if overflows:
            defects.append({
                "type": "PAGE_OVERFLOW",
                "page": pno + 1,
                "count": len(overflows),
                "samples": overflows[:5],
            })

        # 2. Check cross-block / cross-cell word overlap (ReportLab raw-string table bleed!)
        overlaps = []
        n = len(words)
        for i in range(n):
            wi = words[i]
            bi = (wi[0], wi[1], wi[2], wi[3])
            for j in range(i + 1, n):
                wj = words[j]
                # Only flag words from DIFFERENT blocks/lines colliding on the same horizontal band
                if wi[5] == wj[5] and wi[6] == wj[6]:
                    continue
                if abs(wi[1] - wj[1]) > 14.0:
                    continue
                bj = (wj[0], wj[1], wj[2], wj[3])
                if _boxes_overlap(bi, bj, tol=2.0):
                    overlaps.append(f"'{wi[4]}' collides with '{wj[4]}'")
                    if len(overlaps) >= 8:
                        break
            if len(overlaps) >= 8:
                break
        if overlaps:
            defects.append({
                "type": "TEXT_OVERLAP",
                "page": pno + 1,
                "count": len(overlaps),
                "samples": overlaps[:5],
            })

        if render_dir is not None and pno < 4:
            render_dir.mkdir(parents=True, exist_ok=True)
            out_png = render_dir / f"{pdf_path.stem}_p{pno+1}.png"
            pix = page.get_pixmap(dpi=130)
            pix.save(str(out_png))
            pages_rendered.append(str(out_png))

    page_count = len(doc)
    doc.close()
    return {
        "file": pdf_path.name,
        "pages": page_count,
        "size_mb": size_mb,
        "defects": defects,
        "rendered_previews": pages_rendered,
        "status": "PASS" if not defects else "REJECTED",
    }


def inspect_pptx(pptx_path: Path) -> dict[str, Any]:
    from pptx import Presentation

    defects: list[dict[str, Any]] = []
    prs = Presentation(str(pptx_path))
    slide_count = len(prs.slides)
    if slide_count < 8:
        defects.append({"type": "TOO_FEW_SLIDES", "detail": f"Only {slide_count} slides (expected >= 8)"})

    notes_count = 0
    for idx, slide in enumerate(prs.slides, 1):
        slide_texts: list[str] = []
        if slide.has_notes_slide and slide.notes_slide.notes_text_frame.text.strip():
            notes_count += 1
            slide_texts.append(slide.notes_slide.notes_text_frame.text)
        # Check shape bounds against slide width/height
        sw, sh = prs.slide_width, prs.slide_height
        overflow_flagged = False
        for shp in slide.shapes:
            if shp.has_text_frame:
                slide_texts.append(shp.text_frame.text)
            if shp.has_table:
                for row in shp.table.rows:
                    for cell in row.cells:
                        slide_texts.append(cell.text)
            if not overflow_flagged and (shp.left < -50000 or (shp.left + shp.width) > (sw + 100000) or (shp.top + shp.height) > (sh + 100000)):
                defects.append({"type": "SLIDE_SHAPE_OVERFLOW", "slide": idx, "shape": shp.name})
                overflow_flagged = True
        slide_words = len(" ".join(slide_texts).split())
        if slide_words > 220:
            defects.append({"type": "CLUTTERED_WALL_OF_TEXT_SLIDE", "slide": idx, "words": slide_words, "detail": "Slide exceeds 220 words; editorial standard requires visual-first slides with <=140-220 words."})
        leaks = _find_agent_leaks("\n".join(slide_texts))
        if leaks:
            defects.append({
                "type": "AGENT_NAME_LEAK",
                "slide": idx,
                "leaked_names": sorted(set(leaks))[:10],
                "detail": "Internal agent/framework names are STRICTLY FORBIDDEN in user-facing PPTX slides & speaker notes.",
            })

    if notes_count < max(1, slide_count // 2):
        defects.append({"type": "MISSING_SPEAKER_NOTES", "detail": f"Only {notes_count}/{slide_count} slides have speaker notes"})

    # Check XML transitions/animations inside PPTX zip
    has_transition = False
    with zipfile.ZipFile(pptx_path, "r") as zf:
        for name in zf.namelist():
            if name.startswith("ppt/slides/slide") and name.endswith(".xml"):
                xml_txt = zf.read(name).decode("utf-8", errors="ignore")
                if "transition" in xml_txt or "timing" in xml_txt:
                    has_transition = True
                    break
    if not has_transition:
        defects.append({"type": "MISSING_ANIMATIONS_OR_TRANSITIONS", "detail": "No slide transitions or entrance animations found in PPTX XML"})

    return {
        "file": pptx_path.name,
        "slides": slide_count,
        "speaker_notes_slides": notes_count,
        "has_transitions_or_animations": has_transition,
        "defects": defects,
        "status": "PASS" if not defects else "REJECTED",
    }


def main() -> None:
    p = argparse.ArgumentParser(description="Visual & Bilingual Publication QA Gatekeeper (Claire Stage 25 — v3.0.0)")
    p.add_argument("--pdf", default="", help="Inspect a single PDF file")
    p.add_argument("--pptx", default="", help="Inspect a single PPTX file")
    p.add_argument("--pub-dir", default="", help="Inspect an entire 24_Publications_Julian directory")
    p.add_argument("--require-bilingual", action="store_true", help="Require BOTH _EN and _AR editions of PDF and PPTX")
    p.add_argument("--render-previews", default="", help="Optional directory to render PNG previews of PDF pages")
    args = p.parse_args()

    render_dir = Path(args.render_previews) if args.render_previews else None
    results: dict[str, Any] = {"pdfs": [], "pptxs": [], "bilingual_check": "SKIPPED", "total_defects": 0}

    pdf_targets: list[Path] = []
    pptx_targets: list[Path] = []

    if args.pdf:
        pdf_targets.append(Path(args.pdf))
    if args.pptx:
        pptx_targets.append(Path(args.pptx))
    if args.pub_dir:
        pd = Path(args.pub_dir)
        pdf_targets.extend(sorted(pd.glob("*.pdf")))
        pptx_targets.extend(sorted(pd.glob("*.pptx")))

    for pf in pdf_targets:
        if pf.exists():
            res = inspect_pdf(pf, render_dir)
            results["pdfs"].append(res)
            results["total_defects"] += len(res["defects"])

    for xf in pptx_targets:
        if xf.exists():
            res = inspect_pptx(xf)
            results["pptxs"].append(res)
            results["total_defects"] += len(res["defects"])

    if args.require_bilingual:
        pnames = [p.name.lower() for p in pdf_targets]
        xnames = [x.name.lower() for x in pptx_targets]
        missing = []
        if not any("_en" in n for n in pnames):
            missing.append("English PDF (*_EN.pdf)")
        if not any("_ar" in n for n in pnames):
            missing.append("Arabic RTL PDF (*_AR.pdf)")
        if not any("_en" in n for n in xnames):
            missing.append("English PPTX (*_EN.pptx)")
        if not any("_ar" in n for n in xnames):
            missing.append("Arabic RTL PPTX (*_AR.pptx)")
        if missing:
            results["bilingual_check"] = {"status": "REJECTED", "missing": missing}
            results["total_defects"] += len(missing)
        else:
            results["bilingual_check"] = {"status": "PASS"}

    if results["total_defects"] > 0:
        results["status"] = "HALT: VISUAL_QA_REJECTED"
        print(json.dumps(results, indent=2, ensure_ascii=False), file=sys.stderr)
        sys.exit(5)

    results["status"] = "PASS: VISUAL_QA_APPROVED"
    print(json.dumps(results, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
