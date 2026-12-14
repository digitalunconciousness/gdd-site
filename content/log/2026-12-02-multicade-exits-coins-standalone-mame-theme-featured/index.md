+++
title = "Multicade: exits, coins, standalone MAME, theme, Featured"
date = 2026-12-02
projects = ["multicade"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the multicade repository's commit history and CLAUDE.md.*
- **Exit:** customers exit with P1 Start + P2 Start. Short presses were getting lost (the hotkey daemon waited 100 ms
  before pressing exit); now the exit key is held 300 ms. Checked at the panel and after a reboot.
- **Coins are paid tokens,** so a coin is never part of an exit combo and every player 1 coin shortcut is off. Both
  coin slots credit coin 1, because one-slot games were eating slot 2's tokens.
- MAME games run on **standalone MAME 0.289** instead of the 2003-Plus core; high scores come from MAME's hiscore plugin.
- A custom theme: arcade-only, 4:3 at 1600×1200, all the UI in a black right-hand column, Press Start 2P, the help bar
  and status icons hidden. ES starts in the Featured list.
- **Featured rotation:** 5-10 games, rotated monthly by a user service on a timer (Batocera 44 has no cron), never by
  swapping ROMs, so high scores carry over. Tested in a VM.
- A scoreboard page and a `scores.json` schema for the later leaderboard; a printable exit label for the panel; a
  handoff note.
