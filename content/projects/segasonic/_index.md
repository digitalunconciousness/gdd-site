+++
title = "SegaSonic the Hedgehog: the desuicide crash fix"
+++

## Level select (pre-release)

Sega left a hidden stage select menu in SegaSonic. Ryou at sudden-desu documented the menu and its buttons on November 6, 2020: [SegaSonic the Hedgehog stage select and debug tools](https://sudden-desu.net/entry/segasonic-the-hedgehog-stage-select-and-debug-tools). It isn't our find.

I made an optional IC17 image that turns the menu on. It includes the v1 fix, so it goes in place of the v1 chip. It's a pre-release for now: [level-select-v2 on GitHub](https://github.com/digitalunconciousness/segasonic-ic17-fix/releases/tag/level-select-v2).

To open the menu, hold SERVICE during a game and press player 1 jump. The player 1 trackball picks a stage and player 1 Start confirms.

**It isn't stable yet.** The first version ran on our board with problems. It locked up the one time we tried the menu in the attract demo, and a character froze once after a pick. v2 blocks the menu in the demo and while a player is going down, but so far it has only run in MAME. Another time the characters stopped in the last hallway and then the ending played; v2 doesn't change that, and we haven't looked into it yet. A board test of v2 is planned. If you want a machine you can leave on for players, run the [v1 fix](/repairs/segasonic-ic17-how-to/) instead.
