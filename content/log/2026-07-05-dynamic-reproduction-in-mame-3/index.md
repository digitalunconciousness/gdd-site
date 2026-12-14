+++
title = "Dynamic reproduction in MAME"
date = 2026-07-05
projects = ["segasonic"]
modules = []
repairs = []
imported = true
reconstructed = false
+++
*From the SegaSonic project's journal.*

Instrumented MAME 0.288's debugger with a two-watchpoint script (`wp.txt`) logging every
write to `CLEARED_LEVELS` and `CURRENT_LEVEL` with value and PC.

**Run A — stock set (FD1149 simulated), golden reference.** Played to the bad ending; no
crash. Complete stock writer set for `CLEARED_LEVELS`: `0x525` (boot RAM-clear sweep,
uncaught side effect), `0x6F3` (reset/new-game zero — trampolined in the desuicide),
`0x764` (the level-clear stores — trampolined). The FD1149 recompute itself is invisible to
watchpoints in stock (direct memory, not CPU bus). Process casualty: a `-debug` instance
ignored SIGTERM while holding `debug.log` open, so renaming the log mid-run just moved the
write target — the reference signal was recovered from the 59 MB renamed backup. Standing
procedure since: rotate logs to timestamped backups **before** launch, exit via `exit` in
the debugger console, and `kill -9` explicit PIDs for stuck instances.

**Run B — desuicided images under the stock driver.** Assembled the romset by symlink
(patched ic8/ic17 + stock everything else); MAME's `WRONG CHECKSUMS` warning confirmed the
patched images loaded. Beat the game — full ending — started a new game: **immediate fatal
error, `Unhandled OpCode found : 37 at 00099892`,** MAME exits. The hardware failure,
reproduced in emulation. Notably this happens **with the FD1149 still emulated**, which
means the crash path is not governed by the protection handler at all — the first hard
evidence that the "missed protection write" model was incomplete.
