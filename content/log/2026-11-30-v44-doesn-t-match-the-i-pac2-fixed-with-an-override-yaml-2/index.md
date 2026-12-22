+++
title = "v44 doesn't match the I-PAC2; fixed with an override YAML"
date = 2026-11-30
projects = ["multicade"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Bootable image not booting" (2026-12-02) and the project doc claude/CLAUDE.md.*
- /etc/udev/rules.d/99-keyboardtopads.rules runs keyboardToPadsLauncher for any keyboard named Ultimarc*PAC*. The launcher strips the device name to letters and digits and looks for &lt;name>.v&lt;vid>.p&lt;pid>.yml, checking the user folder first.
- The board reports itself as "Ultimarc I-PAC 2", so the launcher looked for UltimarcIPAC2.vd209.p0420.yml. Batocera ships UltimarcIPAC2ultimarcIPAC2.vd209.p0420.yml (4 joysticks, "Xtension 4P Player 1" to 4, plus hotkeys). checkconfig: "No config file found". It fell back to evsieve with one "Default virtual keyboard" and no js devices.
- Fix: the repo supplies cab/system/configs/keyboardToPads/inputs/UltimarcIPAC2.vd209.p0420.yml with players 1 and 2 plus hotkeys, mappings copied from the shipped file. After deploying, killing the fallback evsieve and running `udevadm trigger --action=add /sys/class/input/event14` gave js0/js1 = "Xtension 2P Player 1/2" plus "Xtension hotkeys", and X stopped treating the raw board as a keyboard. No ipac service needed.
- Checked 2026-12-14: Batocera's master branch still ships only the long file name, and the launcher still builds the name the same way, so the override is still needed.
- Decided: no ipac service on v44; the override YAML comes from the repo.
- Next: panel test.
