+++
title = "A second answer on debounce: WinIPAC only"
date = 2026-07-13
projects = ["multicade"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Flashing iPac2 with mycab.json" (2026-07-13).*
*Dated from the chat's last update.*
- Steps for flashing mycab.json from ~/Documents with umtool: the same build and udev steps as above, with git, autoconf, automake, libtool and pkgconf added to the package list.
- This chat said umtool does not expose debounce, that adding it is an open feature request, and that debounce needs WinIPAC v2 on Windows once (board settings, pick the debounce value, then File, Force Board Reconfigure). It also said variable debounce needs I-PAC2 firmware 1.38 or later. Ways to reach Windows: a throwaway VM in virt-manager on the ThinkPad with d209:0420 passed through, Wine (usually fails at the programming step), or a spare Windows box. A longer debounce is the right direction for chatter, but it masks a worn switch rather than fixing it.
- This contradicts the earlier 2026-07-13 entry, which read the debounce key in umtool's source. That source still parses debounce as of 2026-12-14, so the earlier entry holds. The project docs carried this chat's "not exposed" line forward. I couldn't find an Ultimarc page confirming the 1.38 firmware figure.
- DECIDED: none recorded.
- NEXT: flash. No result recorded.
