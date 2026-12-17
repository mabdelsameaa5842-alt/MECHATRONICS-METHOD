---
name: mechatronics-production-line-studio
description: "End-to-end turnkey production line workflow led by Khaled (Stage 39): enforces mandatory Pro-tool pre-flight check (Factory Design Utilities, CODESYS/OpenPLC, AutoCAD Electrical) via Adel, then executes VSM/Takt-Time/OEE SimPy+MATLAB modeling, Inventor/SOLIDWORKS station CAD, Navisworks 4D layout, PLC/SCADA/Safety interlocks, FAT/SAT, and 4-Zone commercial release."
---

# Turnkey Production Line & Smart Factory Engineering Studio

## Execution Protocol (MECHATRONICS-METHOD v7.0.0)
1. **Pre-Flight Check:** Run `render_skill.py --project-root "<Root>" --skill "mechatronics-production-line-studio" --require-version 7`.
2. **Tool-Health Gate:** If any required Pro tool is missing or faults, **HALT (`HALT: PRO_TOOL_MISSING_OR_FAULT`, exit code 8)** and escalate immediately to `🩺 Adel` (`mechatronics-agent-tool-doctor`).
3. **Dynamic Isolated Subagent Dispatch:** Spawn each required specialist in its own isolated subagent task (`1-Agent = 1-Task`). Never blend specialists.
4. **3-Round High-Collision War Room + Viktor Verdict + Continuous Learning (`agent_memory.py --learn`).**
5. **4-Zone Commercial Packaging (`🗂️ Nour`) + Motion Videos (`🎬 Ziad`) + Egyptian Voice Brief (`🎙️ Karim`).**
