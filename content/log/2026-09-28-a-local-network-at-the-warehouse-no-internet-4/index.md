+++
title = "A local network at the warehouse, no internet"
date = 2026-09-28
projects = ["multicade"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "Local network setup for multicade" chat.*
- A TP-Link Archer AX21 works with no WAN: set it up and update it at home first, then take it to the warehouse.
- Ethernet to the multicade's mini PC, DHCP reservations so addresses stay put, SSH and Samba into Batocera; the router's
  USB port can share machine PDFs (its Samba is old, so a Linux client may need `client min protocol = NT1`; FTP is the
  simple fallback).
- Without internet, GATBOX's clock drifts unless the RTC has a battery (fitted 2026-09-26).
