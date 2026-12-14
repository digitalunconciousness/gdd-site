+++
title = "Options for saving Centipede high scores"
date = 2026-07-13
projects = ["simulator"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Saving high scores on centipede arcade" (2026-07-13).*
*Dated from the chat's last update.*
- Asked what can be done to save high scores on a Centipede cabinet.
- Original board, as the chat put it: scores sit in volatile RAM and are lost at power-off. Fixes listed: a DS1220 NVRAM swap, a pre-made NVRAM module, or a CR2032 backup with a blocking diode. Also check DIP settings and watchdog resets.
- Under Batocera/MAME: MAME writes a `.nvram` file per set, so keep the NVRAM folder on persistent storage, not a ramdisk. The hiscore plugin writes `.hi` files; enable it with `hiscore 1` in `plugin.ini`, with `hiscore.dat` in the plugin folder. A script could watch the `.hi` or NVRAM file and push scores to the PostgreSQL leaderboard.
- Conflict: plan v0.1 (same day) lists an EAROM on Centipede's address decoder, which doesn't fit "scores in volatile RAM". Checked 2026-12-14: the header of MAME's `centiped.cpp` says the EA ROM saves the top 3 high scores, and the driver uses an EAROM device; a parts listing names the ER2055 EAROM (Atari P/N 137161-001) as used in Centipede for scores and settings; the Centipede self-test procedure maps error code 4 to the EAROM at E5. So an original board should keep its scores unless the EAROM or its supply has failed. Not checked on our board.
- DECIDED: none recorded.
- NEXT: none recorded. No result recorded on which cabinet this was for or whether anything was changed.
