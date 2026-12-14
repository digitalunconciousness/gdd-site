+++
title = "MEGA4 hookup plan"
date = 2026-11-15
projects = ["gatbox"]
modules = ["rail", "t48", "hub"]
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "Mega4 hookup and integration" chat.*
- Port plan: the dock and the 4 TB store on the Pi's USB 3 ports; the MEGA4 upstream on a USB 2 port through a USB 3
  extension; the touch on the other USB 2 port; MEGA4 ports 1-4 for the T48, the PL-2303, the scanner and the CF reader.
  Plain 5 V into its USB-C.
- Tradeoffs: the USB 2 uplink caps the CF reader at about 30 MB/s; the Pi's ports share about 1.6 A; the hub doesn't
  back-power the Pi.
- Software: `uhubctl`, skip UUGear's installer and web UI, `usbcore.autosuspend=-1` by hand. The udev rules key on USB IDs,
  so `/dev/gatbox-dmm` survives the move. Prove switching with a USB light. Never cut the T48 mid-burn or the meter mid-log.
- (Superseded on 2026-12-08: the analyzer, store and T48 sit behind the MEGA4, which has its own supply.)
