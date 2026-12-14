+++
title = "Capture instrumentation armed"
date = 2026-07-06
projects = ["segasonic"]
modules = []
repairs = []
imported = true
reconstructed = false
+++
*From the SegaSonic project's journal; dated from the chat it came from.*

Built and validated `wp-trace.txt`: a conditional breakpoint `bpset 99881,R0==4` that fires
**only** on the invalid token (never in normal play), halts instead of letting MAME die
(an action list omitting `g` freezes pre-crash), and dumps the full picture on hit —
registers, the token byte and surrounding script bytes, `CURRENT_LEVEL`/`CLEARED_LEVELS`,
all candidate pointer fields, and the stack (the words below the pushed loop-return
`0x99870` carry the VM caller's return address, which leads straight to the `R10`-load
instruction and its source address). Pinned the debugger facts the hard way: register
symbols are uppercase, numeric literals default to hex, memory operators are `b@/w@/d@`.
Validated at startup; capture pending a replay to the crash. Save-state plan for the
replay: slot 1 just before the ending completes, slot 2 at the new-game prompt; `-record`/
`-playback` as the fallback. Deferred the T48 firmware update (00.1.03, behind current)
until after the burn job — it works with `-y`, and a programmer firmware change mid-job is
an uncontrolled variable.
