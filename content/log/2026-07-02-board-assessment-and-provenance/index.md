+++
title = "Board assessment and provenance"
date = 2026-07-02
projects = ["segasonic"]
modules = []
repairs = []
imported = true
reconstructed = false
+++
*From the SegaSonic project's journal; dated from the chat it came from.*

Confirmed the desuicide from board photos: FD1149 footprint empty, XEPR-marked EPROMs in
IC8/IC17, everything else factory. Trackball I/O on the separate 837-8685 board (µPD4701A).
Established from the MAME memory map that System 32 work RAM is volatile — no NVRAM device —
so the motherboard CR2032 backs settings only. That volatility explains both halves of the
field history: cold boots start from clean (decayed) RAM and behave, while stale level
state can only accumulate during play. It also set a testing rule that held for the whole
project: **warm resets lie; validate from cold boots only.**
