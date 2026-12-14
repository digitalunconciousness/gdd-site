+++
title = "BlackWidow pads working through keyboardToPads"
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
- Wrote a keyboardToPads YAML for the BlackWidow (USB 1532:0221), RazerBlackWidowChromaV2.v1532.p0221.yml, by hand in nano, with input /dev/input/by-id/usb-Razer_Razer_BlackWidow_Chroma_V2-event-kbd.
- The daemon died on start with `cannot interpret  1 as an integer` on the line `"abs:hat0x: 1"`. The space before the 1 broke it. A Python YAML check had passed because YAML reads the value as a string. Removed the space and the daemon created js0 and js1 ("BlackWidow P1" and "BlackWidow P2").
- Other bumps: the custom config belongs in /userdata/system/configs/keyboardToPads/inputs/, not one folder up. `batocera-save-overlay` failed with getcwd() errors because my shell was sitting in the Ventoy stick's mount (/media/VTOYEFI); running it from /userdata fixed that.
- The pads came back after a reboot. P1 select = key 5, P2 select = key 6.
- DECIDED: none recorded.
- NEXT: ES controller wizard for both pads, then a 2-player MAME test.
