+++
title = "A test run to prove the heater fix, then tune for speed"
date = 2026-10-19
projects = ["gatbox"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from `claude/ender-push-claude-code-prompt.md`. The result isn't recorded in the project.*
- The owner thought the heating problem was fixed and wanted the printer and OrcaSlicer set up to print fast. Wrote a Claude
  Code prompt to run on the Arch desktop over USB serial, step by step with numbers, stopping at each STOP.
- Rules: never weaken thermal protection (no firmware or G-code changes to it); on any halt, heaters and fan off, show
  the log tail and wait; one serial client at a time; start cold; no `M500` without showing old vs new values.
- Steps: `M503` snapshot; a baseline from earlier hold logs; PID re-tune at 245 °C with the fan at print level; a 30-min
  hold test against the baseline; max volumetric flow; then 245 °C PETG presets (or 240 °C capped if the verdict is in
  the middle), a short report, and a dress-rehearsal print of `00-pi_corner_TEST.stl`.
