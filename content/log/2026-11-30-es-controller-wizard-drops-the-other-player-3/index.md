+++
title = "ES controller wizard drops the other player"
date = 2026-11-30
projects = ["multicade"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Bootable image not booting" (2026-12-02) and the project doc claude/CLAUDE.md.*
- Both virtual pads share one GUID (0000000010ba00008ace000000000000) because keyboardToPads hardcodes device-id ba10:ce8a. Saving one player in the ES wizard deletes the other player's entry.
- es_input.cfg is now kept by hand in the repo: both players, our wizard layout, hotkey = coin. ES restarted with it fine and didn't rewrite it. The wizard also leaves an es_last_input.cfg, which isn't tracked.
- Button map verified, in MK numbering (bottom row 1-2-3, top row 4-5-6): buttons 1 to 6 = jstest 0/1/5/3/2/4 (A/B/TR/Y/X/TL), coin = 6 (Select), start = 7.
- This corrects the 3/2/4/0/1/5 in the older notes. The notes explain the old number as the same wiring counted top row first. The record also allows another reading: the 2026-06-10 readout of 3/2/4/0/1/5 was in MK numbering but taken before the row swap, and after the swap P2 read 0/1/5/3/2/4 apart from the bridged pair.
- Decided: don't use the ES controller wizard; edit es_input.cfg in the repo and deploy.
- Next: panel test.
