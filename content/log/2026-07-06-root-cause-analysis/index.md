+++
title = "Root-cause analysis"
date = 2026-07-06
projects = ["segasonic"]
modules = []
repairs = []
imported = true
reconstructed = false
+++
*From the SegaSonic project's journal.*

Disassembled outward from the fault (`unidasm`, offline V60):

- `0x99892` is not an instruction boundary. The surrounding code (IC8, `0x9979A–0x998C0`)
  is a **bytecode interpreter** that builds level/object data into work RAM: `R10` is the
  script cursor, `R11` the destination pointer, `R12` the copy-source base (`0x20F300`),
  with command tokens dispatched through three **unscaled** jump tables (`0x997BC`,
  `0x99841`, `0x9988E`) — no bounds or alignment checks anywhere.
- Dispatch math at `0x99881`: target = `0x9988E + (byte & 0x7F)`. The faulting target
  `0x99892` requires script byte **`0x84`** — invalid (valid tokens are `0x80 + 3k`). It
  lands one byte inside a 3-byte table entry, and the V60 decodes the displacement byte
  `0x37` as an opcode. That is the freeze.
- Decoded both fixups. Fixup B (inc → clamp `0x0E` → `CURRENT_LEVEL = leveltable[count]`)
  is correct and consistent with the logs for every mid-game clear. The ending drives the
  counter to the clamp and `CURRENT_LEVEL` to the end-of-game sentinel `0x11`.
- Traced `R10`: inside the interpreter it is only ever advanced and read, never loaded —
  it is an **input from the caller**, selected from level/object state. Static candidates
  for the loading instruction cluster around fields adjacent to `CURRENT_LEVEL`
  (`0x20F0DA/EA/EC`) and `CLEARED_LEVELS` (`0x20E590`, `0x20E5CE`), plus object-structure
  fields off `R20`. Linear disassembly can't resolve which one feeds the crash — that needs
  a dynamic capture.

Wrote up the session (`SEGASONIC-SESSION-LOG.md`) with the crash log annotated.
