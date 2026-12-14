+++
title = "Capture script rebuilt for a stage-select run"
date = 2026-09-21
projects = ["segasonic"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from chat "Current status and next steps" (2026-09-21).*
- Picked the project back up after a gap since 2026-07-13. Community check: still no public corrected set; the newest report is still December 2024.
- `wp-trace.txt` had been missing from the project files since the July audit, so it was rebuilt. It logs every write to CLEARED_LEVELS (0x20E5C4), CURRENT_LEVEL (0x20F06E), the status word (0x20F0BC) and the mode byte (0x20F061) with the writer's PC; breaks at the stock 0x764 site (registers, for the fixup-B question) and at both fixups (return address and state, for A/B order); and keeps the conditional break at 0x99881 (R0==4), which halts before the fault and dumps registers, token, script bytes, pointer fields and the stack to files.
- Stage-select procedure: start a game, set CLEARED_LEVELS to 0x0D, CURRENT_LEVEL to 0x0B and the mode byte to 8, press P1 Start without touching the trackball (moving it resets the stage value), save state once the stage loads, beat stage 0x0B, check the ending reaches CLEARED_LEVELS 0x0E / CURRENT_LEVEL 0x11, then start a new game. Fallback is a full playthrough with the same script.
- Pre-flight: confirm MAME is still 0.288, since save states are version-locked; rotate debug.log before launch.
- DECIDED: rebuild the script and run the capture through the stage-select shortcut, with a full playthrough as fallback.
- NEXT: the capture run itself. Its results decide the R10 caller, the 0x84 origin and whether the fix belongs in A, B or both. No capture result is recorded yet.
