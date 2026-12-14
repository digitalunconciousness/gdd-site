+++
title = "Stick bounce on release found with evtest"
date = 2026-06-10
projects = ["multicade"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "MAME multicab keyboard control setup" (2026-06-10).*
*Dated from the chat's last update.*
- In the ES wizard, pushing up and letting go jumped the cursor back to select and overwrote that slot.
- Raw evtest on usb-Ultimarc_I-PAC_2_4-event-kbd with the ipac service stopped: holding a direction gives one value 1, a stream of value 2 (normal key repeat), then the release, and on the sticks an extra 0 or 1 after the release. That's switch bounce, on both sticks.
- To get through the wizard: release the stick slowly.
- Fixes planned: raise the I-PAC2 debounce, and swap the direction microswitches before the cab goes out. This chat named a Linux tool called "ipacutil" for debounce; the later chats give different answers on how debounce gets set (see the 2026-07-13 entries).
- DECIDED: none recorded.
- NEXT: debounce and new direction switches. No result recorded for the switch swap.
