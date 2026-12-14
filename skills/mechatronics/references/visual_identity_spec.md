# Official Visual Identity & Bilingual Publication Specification (`MECHATRONICS-METHOD v3.0.0`)

> **Reference Benchmark:** Modeled on the clean, bright, high-legibility academic presentation style of `D:\30_Study\31_Mechatronics_Courses\measring\data analysist.ppt` — clean white/light canvas, crisp `Arial / Calibri / Tahoma` typography, clear top title banner, generous whitespace, high projector contrast (`WCAG >= 4.5:1`), and zero visual clutter.

## 1. Mandatory Visual Design Tokens (PDF & PPTX)
- **Canvas Background:** Clean White (`#FFFFFF`) or Soft Ice (`#F8FAFC`) — NEVER heavy dark slides that wash out on lecture-hall projectors.
- **Primary Brand Accent:** Deep Engineering Navy (`#1B365D`) for top title bars, chapter headers, and table headers.
- **Secondary Accent:** Crisp Steel Blue (`#2B6CB0`) for KPI callouts, borders, and subheadings; Emerald (`#15803D`) for `PASS` badges; Crimson (`#B91C1C`) for `FAIL/HALT` alerts.
- **Typography:**
  - **English (`_EN`):** `Calibri` / `Arial` / `Helvetica` (Title `24–28 pt`, H1 `16–18 pt`, Body `10–11 pt` in PDF / `14–16 pt` in PPTX, Table Cells `8.5–9.5 pt`).
  - **Arabic (`_AR` — RTL):** Embedded Unicode TTF (`Tahoma` / `Arial` / `Segoe UI` / `Cairo`) shaped deterministically via `arabic_reshaper.reshape()` + `bidi.algorithm.get_display()` for ReportLab PDFs, and native `rtl="1"` right-aligned paragraphs for `python-pptx`!
- **Zero-Overlap Table Law (ReportLab & PPTX):**
  - **NEVER** pass raw Python strings into ReportLab `Table()` cells! Every single cell MUST be wrapped in `Paragraph(text, cell_style)` with explicit `colWidths` summing to `<= usable_page_width` and `wordWrap="CJK"` / `splitLongWords=1`.
  - Every table must have `TOPPADDING >= 5`, `BOTTOMPADDING >= 5`, `LEFTPADDING >= 5`, `RIGHTPADDING >= 5`, subtle alternating row shading (`#FFFFFF` / `#F1F5F9`), and `repeatRows=1`.

## 2. Mandatory 4-File Bilingual Deliverable Pack (in `24_Publications_Julian/`)
Every final release MUST deliver **BOTH English AND Arabic editions** (each PDF `<= 10 MB` WhatsApp-ready):
1. `<Project>_Comprehensive_Report_EN.pdf` — Full self-contained English engineering report (including `PROJECT_CHRONICLE.md` history & all figures).
2. `<Project>_Comprehensive_Report_AR.pdf` — Full self-contained Arabic RTL engineering report (including `PROJECT_CHRONICLE.md` history & all figures).
3. `<Project>_Defense_Presentation_EN.pptx` — 16:9 Animated English PowerPoint (`p:transition` + `p:timing` + `Speaker Notes`).
4. `<Project>_Defense_Presentation_AR.pptx` — 16:9 Animated Arabic RTL PowerPoint (`p:transition` + `p:timing` + `Speaker Notes`).

## 3. Mandatory Visual QA Gate (`visual_qa_gate.py` — Enforced by Claire, Stage `25`)
Before ANY publication is shown to the user or zipped, **Claire** (`/mechatronics-agent-qa-visual`) MUST run `visual_qa_gate.py`:
- Detects **word/cell bounding-box collisions (`TEXT_OVERLAP`)** on every PDF page via `PyMuPDF (fitz)`.
- Detects **page margin overflow / clipped text (`PAGE_OVERFLOW`)**.
- Detects **unshaped/broken Arabic glyphs** in `_AR.pdf`.
- Verifies **all 4 bilingual files exist**, PDF size `<= 10 MB`, PPTX has `Speaker Notes` & `Transitions/Animations`, and exports PNG snapshots of key pages for direct visual inspection.
- Emits **`HALT: VISUAL_QA_REJECTED` (Exit Code `5`)** on ANY defect — forcing **Julian** to fix and re-submit until `0` defects!
## 4. Strict Zero-Agent-Name Attribution Law (`ZERO_AGENT_NAMES_IN_DELIVERABLES` — v3.1.0)
- NEVER write any internal agent name (`Viktor`, `Elena`, `Nadia`, `Claire`, `Julian`, etc. — English or Arabic) or internal framework label (`MECHATRONICS-METHOD`) inside any PDF, PPTX, HTML, or speaker notes.
- Attribute 100% of engineering discoveries, calculations, audits, and design modifications directly to the engineer/project team so the document is 100% ready for university professors.
- Enforced automatically by `visual_qa_gate.py` (`AGENT_NAME_LEAK` -> `HALT: VISUAL_QA_REJECTED`, exit code `5`).
