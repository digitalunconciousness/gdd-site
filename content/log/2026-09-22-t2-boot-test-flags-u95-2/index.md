+++
title = "T2 boot test flags U95"
date = 2026-09-22
projects = ["raf"]
modules = []
repairs = []
imported = true
reconstructed = false
draft = true
+++
*Dated from the chat's last update.*
*Reconstructed 2026-12-14 from chat "Terminator 2 arcade gun repair" (2026-09-22).*
- The boot screen reports U95 as a bad ROM. The game still boots and plays normally.
- U95 is a graphics ROM on the CPU board, so it has nothing to do with the gun fault. Another owner with a failing U95 (KLOV thread) saw backgrounds in some scenes turn into vertical lines.
- DECIDED: none recorded.
- NEXT: pull U95, clean legs and socket, reseat. If it still fails, read it on the T48 and run `mame -romident` against it. No match means burn a new chip for the revision on its label (don't copy the old chip). A match means the problem is the socket or the board. No result recorded.
