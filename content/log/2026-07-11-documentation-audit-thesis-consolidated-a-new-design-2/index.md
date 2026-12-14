+++
title = "Documentation audit; thesis consolidated; a new design question"
date = 2026-07-11
projects = ["segasonic"]
modules = []
repairs = []
imported = true
reconstructed = false
+++
*From the SegaSonic project's journal.*

Re-read the raw 2026-07-05 crash log line-by-line against the fixup disassembly, and the
remaining open question — *why does the new-game reset leave `CLEARED_LEVELS` at `0x0E`?* —
closed:

**Fixup A never stores to `CLEARED_LEVELS`.** Its body writes `CURRENT_LEVEL` and one
status byte, nothing else. The original reset-site instruction it replaced performed the
zeroing *as the store itself*; the trampoline dropped that side effect. The only other
zeroing writer, the `0x525` boot sweep, doesn't run on the ending→new-game path — which is
precisely why cold boots work and post-ending new games don't. The log shows it plainly:
fixup A fires (`CURRENT_LEVEL ← 0x0007 @0x1F600`) with **no** `CLEARED_LEVELS ← 0`
anywhere, then fixup B increments the stale `0x0E → 0x0F`, clamps, and re-drives
`CURRENT_LEVEL` to the sentinel `0x11` before the VM dispatches. Full causal chain, no
gaps except the final `R10`/`0x84` hop the armed capture will pin.

The same re-read surfaced a **patch-design question** that must be answered before writing
code: fixup B fires *immediately after* fixup A on the new-game path. If that B-site call
is unconditional at new-game, then zeroing the counter in A alone leaves the game starting
on `leveltable[1]` (level 6) instead of `leveltable[0]` (level 7) — because Apocalypse's B
replaced what may have been a *register-value store* at the original `0x764` site with an
unconditional *increment*, and the two diverge exactly when the game intends to store a
fresh value (like 0) rather than count+1. Two deciders queued: disassemble the original
instruction at ~`0x764` in the stock image versus the JSR bytes in the patched image, and
obtain a stock ending→new-game writer trace as the golden comparison (checking whether the
existing 59 MB stock log already contains it).

Also reverified against current MAME master: the set is dated 1992 (`GAME( 1992, sonic,
…)`), the protection install is the single `install_write_handler` line in `init_sonic()`,
and no opcode decryption exists for this set — all consistent with the diff-first approach.
Community check: still no corrected set published by anyone. Rewrote the project's main
reference doc (`CLAUDE.md`) around the confirmed chain; started this journal.
