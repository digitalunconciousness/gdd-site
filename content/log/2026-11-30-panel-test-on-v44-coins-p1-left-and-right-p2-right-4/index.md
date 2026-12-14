+++
title = "Panel test on v44: coins, P1 left and right, P2 right"
date = 2026-11-30
projects = ["multicade"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Bootable image not booting" (2026-12-02) and the project doc claude/CLAUDE.md.*
- Raw evtest on the kbd interface plus jstest. All 12 buttons clean.
- The coins were wired NC, so they latched as held and Select/hotkey looked held. Swapped the leads; clean.
- P1 left and right sent nothing at first: a stray lead on a different switch, plus a bad P1 right switch. Fixed both; clean on retest.
- P2 right chattered on every press and release, about 30 to 50 ms of bounce at the board. Swapping leads showed it was the switch, not the input. Rewired that switch from NC to NO, and all directions were clean. The P2 left and right leads I'd swapped for the test went back in place; on 2026-12-02 I confirmed left goes left.
- Useful trick: `evtest --query <kbd> EV_KEY KEY_x` returns 10 while the key is held. Held at rest means the lead is on the NC terminal.
- Start1 + Start2 sends Esc from the kbd interface (confirmed on the real buttons on 2026-12-02, held 100 to 200 ms; the 2026-11-30 captures missed it). P1 Start is the shift key: on its own it sends a tap of about 70 ms of "1" on release.
- DECIDED: none recorded.
- NEXT: get the exit working inside games.
