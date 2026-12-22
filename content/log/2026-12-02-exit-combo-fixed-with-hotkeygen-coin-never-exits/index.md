+++
title = "Exit combo fixed with hotkeygen; coin never exits"
date = 2026-12-02
projects = ["multicade"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Bootable image not booting" (2026-12-02) and the project doc claude/CLAUDE.md.*
- Batocera was losing short exit presses. Per the session notes, hotkeygen waits 100 ms before pressing the exit key, so a KEY_EXIT shorter than that became a 0.2 ms press that RetroArch missed. P1 Start is always a tap of about 70 ms, so P1 coin + Start could never work.
- Fix in the repo: cab/system/configs/hotkeygen/default_mapping.conf and common_context.conf route KEY_EXIT to `hotkeygen --send exit`, which holds it for 300 ms. cab/system/configs/hotkeys.keys replaces the shipped file with no P1 coin shortcuts at all, so a token drop can't exit, load a state or open a menu. P2 never had any.
- Verified: replaying raw I-PAC2 keys into Old-Towers (RetroArch), a 70 ms Esc exits; hold P1 Start + press P2 Start exits on the real buttons; it still works after a reboot (exited a C64 game).
- After changing these files: `hotkeygen --default-context` with no game running, or reboot.
- es_input.cfg still has hotkey = coin, so RetroArch gets `input_enable_hotkey_btn = "6"` with nothing else bound to it.
- We didn't recheck the 100 ms behavior against the current hotkeygen source.
- Decided: customers exit with hold P1 Start + press P2 Start. Coins are paid tokens, so coin is never part of an exit combo, and all P1 coin shortcuts are off.
- Next: with MAME/FBNeo ROMs on, test the exit combo, and test that a token adds a credit while other buttons are held. No result recorded.
