+++
title = "Ryou's debug-tools article cross-checked"
date = 2026-07-12
projects = ["segasonic"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from chat "Search functionality clarification" (2026-07-12/13) and the saved sudden-desu.net article.*
- Read Ryou's 2020-11-06 sudden-desu.net article on SegaSonic's debug tools, written against Rev. C (the final).
- Its stage-order table independently confirms the recompute chain: entry[0x0E] = 0x11 (the ending is itself a stage ID) and entry[1] = 0x06, which is the wrong first stage an A-only zero would produce if B still fires (stage 6 instead of 7). The article puts the table at 0x2639; project docs had 0x263A (settled 2026-07-13).
- The gameplay mode byte is 0x20F061, and stage select survives as mode 8 in stock IC17 code that the conversion patch doesn't touch. Setting it brings up the stage select, so a late stage can be loaded directly, cutting a crash repro to about 5 minutes instead of a full playthrough. The unused mode-8 input check sits at 0x1459.
- The mode architecture (cutscenes and the end-of-stage tally are sub-modes off 0x20F061) makes a mode handler the likely R10 caller.
- Gap: nothing in the article on the IC8 bytecode VM, token 0x84, or its dispatchers.
- DECIDED: none recorded.
- NEXT: stage select as the fast path for the capture run, with the mode byte logged alongside the crash breakpoint.
