+++
title = "CarnEvil: Wells-Gardner K7600 weak picture, flyback"
date = 2026-11-21
lastmod = 2026-12-13
status = "waiting-parts"
depth = "note"
from_memory = false
owner_ok = true
draft = true
games = ["CarnEvil"]
makers = ["Midway", "Wells-Gardner"]
year = 1998
hardware = ["Wells-Gardner K7600 (39 in)"]
boards = ["P823 deflection board"]
chips = []
safety = ["crt-hv"]
symptom = "Weak picture; colours won't lock."
root_cause = "Suspected flyback (T700). Not yet confirmed."
fix = "Waiting on a 053X0677-001. The original flyback is back in: picture, but still weak."
next_tech = "Flybacks sold as 'K7600' are often for the smaller K7xxx sets. Read the WG number off the old one before you buy."
tools = ["[fill]"]
related = ["repairs/carnevil-ide-drive-to-ssd"]
[[parts]]
ref = "T700"
part = "053X0677-001"
note = "Flyback with internal HV cap, per WG's P823 parts list"
[[sources]]
title = "Wells-Gardner P823 parts list, Rev G (T700 = 053X0677-001)"
[[sources]]
title = "Arcadecup / CRTLabs flyback listing, checked 2026-11-21"
+++

## How it was diagnosed

- The flyback was the suspect. A replacement sold as a "K7600 flyback" turned out to be for a smaller set: fitted, the monitor never reached high voltage.
- WG's P823 parts list gives T700 on the 39-inch K7600 as 053X0677-001, a flyback with the HV capacitor built in.
- With the original flyback back in there's a picture, but it's still weak.

## Before the new flyback goes in

Arcadecup warns that K7600s built with the 053X0624-001 flyback and an external 046X0560-003 cap/bleeder box should not get the 053X0677-001. The schematic for this set shows that box. Read the WG number on the old flyback and check the frame rail for the box. [fill: what the old flyback's label says, and whether the box is fitted]

## Still open

Whether the flyback is the whole story. [fill: result once the new part is in]
