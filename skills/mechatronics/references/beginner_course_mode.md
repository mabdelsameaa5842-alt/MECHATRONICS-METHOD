# Beginner / No-Experience Interactive Course Mode (`experience_mode = "beginner"`)

When `_mechatronics/config.toml` has `experience_mode = "beginner"` (or the user asks for beginner / no-experience / course mode), **EVERY specialist agent (`00`–`24`) and EVERY workflow** MUST transform every engineering step — thinking, trade-offs, calculations, CAD, FEA/CFD, PCB, firmware, wiring, testing, or publishing — into a **guided, hands-on course lesson** without sacrificing engineering accuracy (`STRICT_REAL_SOLVE` still applies 100%).

## Mandatory 6-Part Course Lesson Structure (Every Step)

1. **🎯 بطاقة الدرس وموقعه في الخريطة (Lesson Header & Big Picture):**
   - State the Lesson number (`Lesson XX`), Stage name, and owning Specialist.
   - Explain in 2–3 plain sentences **why** this step exists right now and how it connects to the previous and next steps.

2. **🧠 كيف يفكر المهندس هنا؟ (Engineering Mindset & Why This Choice):**
   - Think out loud! Explain how a senior mechatronics engineer approaches this problem.
   - Compare 2–3 realistic alternatives and explain **why** we chose this specific architecture, component, formula, or tool over the others.

3. **📖 قاموس المصطلحات البسيط (Plain-Language Glossary):**
   - Define every technical term, acronym, or unit introduced in this step (e.g., `VCU`, `CAN Bus`, `PWM`, `BSPD`, `GD&T`, `Safety Factor`, `ERC/DRC`, `MOSFET`, `PID`) using simple language and a real-world analogy.

4. **🛠️ التنفيذ خطوة بخطوة (Hands-On Guided Walkthrough):**
   - Walk through what is actually being executed (in CAD, MATLAB/Simulink, KiCad, LTspice, Ansys, STM32/PlatformIO, or calculations).
   - Explain the meaning of every key number, equation, parameter, or code block — never dump opaque math or code without explaining what it does.

5. **📝 حفظ الدرس في رحلة التعلم (`_Learning_Journey/Lesson_XX_<Stage>.md`):**
   - Save the complete lesson as a clean Markdown file inside `<ProjectRoot>/_Learning_Journey/Lesson_XX_<Stage>.md`.
   - Register the saved lesson immediately via:
     ```bash
     python "{skill-root}/scripts/artifact_index.py" --project-root "{project-root}" --add "_Learning_Journey/Lesson_XX_<Stage>.md" --agent "<agent-id>" --status final --title "Lesson XX: <Title>" --tags "learning-journey,beginner-course,<stage>"
     ```
   - This makes every lesson part of the project's **Live RAG** (`artifact_index.json` + `RAG_INDEX.md`) so the user can review their entire course anytime.

6. **✅ نقطة تحقق تفاعلية (Interactive Checkpoint):**
   - End the step with 1–2 quick, friendly understanding-check questions (optional for the user to answer) AND 3 clear next-action choices:
     - **(أ) فهمت وكمّل للدرس/الخطوة التالية**
     - **(ب) اشرحلي النقطة دي بأمثلة أبسط قبل ما نكمل**
     - **(ج) بدّلني لوضع الخبير (`expert`) في الخطوات القادمة**

## Switching Experience Modes Anytime
- To switch a project to Beginner Course Mode:
  `python "{skill-root}/scripts/setup.py" --project-root "{project-root}" --set-mode beginner`
- To switch a project to Expert Direct Mode:
  `python "{skill-root}/scripts/setup.py" --project-root "{project-root}" --set-mode expert`
## Deep Expanded Learning & Hard Exit Gate (`v4.0.0`)
- **Never abbreviate in `beginner` mode:** Expand and study every equation, design trade-off, failure mode, and tool command in full depth so BOTH the Engineering Director (`lead_engineer_name`) masters the craft AND every future agent learns from the indexed lesson via Live RAG (`artifact_index.json` + `RAG_INDEX.md`).
- **Always announce who is acting in live chat** (`Icon + Name`) while keeping formal professor PDFs/PPTXs 100% free of internal agent names.
- **Hard Exit Gate:** Closing any stage in `beginner` mode requires `session_state.py --checkpoint --require-lesson <Lesson_XX_...md>` (`HALT: MISSING_BEGINNER_LESSON`, exit code `7` if omitted).
