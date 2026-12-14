+++
title = "MAME romset options and a failed 0.139 pull"
date = 2026-05-06
projects = ["multicade"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "MAME romset selection for Batocera" (2026-07-13).*
- I had a MAME 2003 (0.78) romset and asked what works better on Batocera on an x86_64 mini PC. Options weighed: MAME 2003, MAME 2003-Plus, MAME 2010 (0.139), current libretro or standalone MAME, and FBNeo as a second emulator for CPS1/2/3, Neo Geo and fighters. The chat recommended a current non-merged MAME set as primary and FBNeo as secondary, with the full source set kept on my homelab ZFS pool so updated zips can be pulled again after a Batocera upgrade.
- Tried to pull a MAME 0.139 collection from the Internet Archive with wget against the item's /compress/ endpoint, straight onto the homelab pool. The wget log (2026-05-06 21:12) shows a 302 to the server-side zip builder, then `ERROR 503: Service Unavailable`. That endpoint builds one big zip on the fly and gives up on large items.
- Workaround: recursive wget against /download/ (`-r -l1 --no-parent -nd -nc -c -A zip,7z,chd --tries=0 --read-timeout=60 --wait=1`), or the `ia download` CLI, which checks checksums. Run either in tmux.
- Correction, checked 2026-12-14: the chat said MAME 2003-Plus was removed from Batocera in v41 and suggested the mame2010 core for the 0.139 set. The Batocera wiki says it was MAME 2010 that was removed in v41, and the Batocera 44 build config still builds libretro-mame2003-plus for every target. So v44 has no core for a 0.139 set.
- DECIDED: none recorded in this chat. (Current non-merged MAME as primary with FBNeo secondary shows up as a settled decision in the 2026-11-18 notes.)
- NEXT: finish the pull through /download/ or ia. No result recorded.
