# MECHATRONICS Help Protocol

When the user invokes `/mechatronics help`:
1. Run `knowledge.py --digest` to load the live roster (never recite from memory).
2. Display the **COMPLETE Invocation Map** clearly:
   - Master Router & Setup commands (`/mechatronics`, `/mechatronics help`, `/mechatronics-setup`)
   - All **24 Specialist Agents** in ordered sequence (`00` through `23`) with Persona, Upstream Owner, Mandatory Next Step, and MCP Server
   - All **14 Engineering Workflows** grouped by phase
   - **4 Quick Sequence Recipes** (Single Drawing, PCB+Firmware, Controller, Full Project)
3. If `_mechatronics/config.toml` exists, report the current project domain and recommend **1 primary next step** + why.
