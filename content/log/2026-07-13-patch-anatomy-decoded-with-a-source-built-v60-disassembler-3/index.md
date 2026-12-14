+++
title = "Patch anatomy decoded with a source-built V60 disassembler"
date = 2026-07-13
projects = ["segasonic"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from chat "Search functionality clarification" (2026-07-12/13).*
- Built a standalone V60 disassembler from MAME's own v60d.cpp, disasmintf.cpp and strformat.cpp, so the decode uses MAME's opcode tables.
- Disassembled both fixups and both call sites. Fixup B's previously undocumented six-byte tail at 0x1F720 is a store that zeroes the status word at 0x20F0BC, then RET at 0x1F726. B replicates the whole FD1149 handler; A omits both the CLEARED_LEVELS zero and the status clear.
- Ran a census of every CLEARED_LEVELS reference in both program ROMs (R25-relative and absolute forms) and probed IC8's checksum-table region around 0x9F060 against candidate IC17 sums. No result for the checksum method is recorded.
- DECIDED: none recorded.
- NEXT: corrected fixup A can be written from encodings already in the image (the CLEARED_LEVELS store and the status clear); the self-test checksum method is still open.
