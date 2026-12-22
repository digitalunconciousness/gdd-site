+++
title = "GATBOX"
+++
GATBOX is a diagnostic deck for arcade boards: a Raspberry Pi 5 with a 7-inch touch screen that I
leave inside a cabinet overnight. It logs the cabinet's supply rails off a bench meter, dumps and
burns EPROMs on a T48 programmer and checks them against MAME's hashes, captures logic signals, and
images the hard drives and CF cards some games boot from. All of it works offline, right at the
cabinet.

The rule the whole thing is built on is "simple enough for beginners, powerful enough for a power
user". Every part has a guided layer, an everyday layer and a full layer, all reading the same data.
The rest of the philosophy is in
[PHILOSOPHY.md](https://github.com/digitalunconciousness/Gatbox/blob/main/PHILOSOPHY.md). The code
is under the AGPL, version 3 or later, and every copy keeps the credit.
