+++
title = "Static analysis, the patch is readable in plaintext"
date = 2026-07-05
projects = ["segasonic"]
modules = []
repairs = []
imported = true
reconstructed = false
+++
*From the SegaSonic project's journal; dated from the chat it came from.*

Key realization, verified directly against the MAME source (`segas32.cpp` /
`segas32_m.cpp`): **there is no V60 opcode decryption for `sonic`.** The only decryption in
the System 32 driver (`decrypt_protrom`) belongs to the V25-MCU games. For SegaSonic, MAME
simulates the FD1149 as a bus device — a write handler on `0x20E5C4` that recomputes the
current level from a plain big-endian table at ROM `0x263A`. Consequence: MAME's stock
`epr-15786c/787c` images are the **plaintext base** that Apocalypse patched, so a simple
`cmp -l` against the board dumps reads his patch directly off the binary. (Earlier project
notes calling these images "encrypted" were wrong and have been corrected.)

Diff results:

- **IC17 carries the entire patch.** Two write sites redirected via a JSR trampoline
  convention — `e8 f3 <addr32-LE>` plus `cd` padding over ≥6 relocated bytes — into fixup
  routines placed in erased space: **fixup A @0x1F600** (reset/first-level path) and
  **fixup B @0x1F700** (level-clear increment + recompute). Remaining free space in IC17:
  `0x1F727–0x1FFFF`, 2,265 bytes of `0xFF`.
- **IC8 differs by only 2 bytes at 0x1F08C**, unrelated to the bug — most plausibly the
  self-test **checksum compensation** Apocalypse described as his standard practice
  (patch one ROM, adjust bytes in a second so the test-menu checksum still passes).
- This **retired the project's original thesis.** Going in, the working model (from DogP's
  forum analysis) was that 2–3 `CLEARED_LEVELS` write sites had been missed by the patch;
  early static candidates at 0x902 and 0x151C were investigated and ruled out. The diff and
  the later dynamic runs showed **zero missed writers** — the actual defect is subtler.

Memory-map ground truth pinned in the same pass: work-RAM base `R25 = 0x208000`;
`CLEARED_LEVELS = 0x20E5C4`, `CURRENT_LEVEL = 0x20F06E`, status words `0x20F0BC/BE`;
the fixups index a RAM-resident copy of the level table at `0x20F500`. maincpu load map:
IC17 → `0x00000–0x1FFFF` (file offset = CPU address), IC8 → `0x80000–0x9FFFF`.
