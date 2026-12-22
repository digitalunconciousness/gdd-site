+++
title = "I-PAC2 wired in, old encoder removed"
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
- The panel's original encoder PCB (an X-Arcade board, per this chat) was fried, so every switch was wired fresh to the I-PAC2: COM to a daisy-chained ground, NO to the labeled input pin. The switches kept their .250" spades; the I-PAC2 side is screw terminals.
- Panel, per player: a stick, 6 main buttons, and 1 extra button as button 7 (xSW7). There's also a trackball with 2 buttons beside it. Our I-PAC2 is the 2015+ revision with a trackball header (X1/X2, Y1/Y2, 5V, GND); trackball motion shows up as a separate mouse device.
- `keyboardToPads --search` found "Ultimarc I-PAC 2" (USB d209:0420, read on this board) and reported the config file name UltimarcIPAC2.vd209.p0420.yml. The working `ipac` service in /userdata/system/services/ passed the shipped UltimarcIPAC2ultimarcIPAC2.vd209.p0420.yml with --config and /dev/input/by-id/usb-Ultimarc_I-PAC_2_4-event-kbd with --input. (The service text is copied in the 2026-12-02 chat.)
- Test game: Primal Rage.
- Decided: none beyond the encoder swap.
- Next: check every input with jstest.
