+++
title = "Public decrypted set matches the board; order table corrected"
date = 2026-07-13
projects = ["segasonic"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from chat "Search functionality clarification" (2026-07-12/13).*
- Pulled a fresh copy of Guru's SegaSonic decrypted archive. All five program-side images CRC-match the board dumps: IC17 `ca8a12cf`, IC8 `fc4b7a25`, IC9 `2db66fd2`, IC18 `65b06c25`, IC36 `0fe7422e`. The board runs the canonical public patch, so a fixed IC17 applies 1:1 to the public set, and IC8's 2-byte change at 0x1F08C (CPU 0x9F08C) is Apocalypse's own. No readme in the archive.
- Byte-checked the patch layout: JSR trampolines at 0x6F3 and 0x764 confirmed. Fixup A's RET at 0x1F60E is the only non-FF byte between fixup A and fixup B, followed by 241 erased bytes, so fixup A can be extended in place without relocating anything. Free space 0x1F727–0x1FFFF confirmed at 2,265 bytes of 0xFF. The IC8 jump table at 0x9988E (14 entries) and the fault byte 0x37 at 0x99892 are where the crash analysis put them.
- Correction: LEVEL_ORDER_ARRAY is a little-endian u16 table at IC17 0x2639, not big-endian at 0x263A. MAME's handler returns correct values only because every high byte is 0x00. An 18th slot sits at 0x265B, matching the article's 17/18-slot note. The fixups read the RAM copy at 0x20F500, so the patch plan doesn't change.
- Explained six mask-ROM CRC mismatches in the archive (mpr-15788, -15789, -15791, -15793, -15795, -15797): each is a 1MB payload doubled into a 2MB file with identical halves. The first 1MB of each matches MAME's CRC, consistent with segas32.cpp declaring those six at 0x100000.
- DECIDED: none recorded.
- NEXT: unblocked the in-place fixup A design and confirmed the fix will apply to every board on the public set.
