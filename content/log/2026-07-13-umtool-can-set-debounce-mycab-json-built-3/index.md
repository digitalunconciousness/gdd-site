+++
title = "umtool can set debounce; mycab.json built"
date = 2026-07-13
projects = ["multicade"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Multicade project control panel progress" (2026-07-13).*
*Dated from the chat's last update.*
- Read the Ultimarc-linux source: umtool's I-PAC2 JSON has a "config" block with a "debounce" key that accepts none, standard, short or long (parsed in src/libs/ipacseries.c). The repo's ipac2_2015_default.json ships "standard".
- The same default file already sets `"1/2 shift key": "1start"` and gives 2start a shifted key of "esc", so Start1 + Start2 sending Esc is the factory default. No keymap change needed.
- Built mycab.json from that default with `"debounce": "long"`, version 2, product ipac2 and the standard MAME keymap, and added it to the event run-book as Appendix A. Build on the Arch laptop: base-devel, json-c and libusb; `./autogen.sh`, `./configure --disable-shared`, `make`; copy 21-ultimarc.rules to /etc/udev/rules.d/, reload and trigger udev, then replug the board (skip that and umtool fails with "Unable to claim interface"). Flash with `sudo ./src/umtool/umtool mycab.json` and look for `Configuration is IPAC2. [Validated]`.
- Rechecked 2026-12-14: umtool's source on master still parses debounce the same way.
- DECIDED: none recorded.
- NEXT: flash, then check that Esc from a plain keyboard exits a game. No result recorded for the flash.
