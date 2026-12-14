+++
title = "Cal Speed pair won't link: Board B is a 200 MHz board"
date = 2026-12-04
projects = ["raf"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Unlinkable Cali speeds CPU fix" (2026-12-04).*
- The two Cal Speeds won't link because their Seattle boards run at different CPU speeds.
- Speed is set by U50, the socketed Altera EPM7032 PLD (PLCC44) near the middle of the board, not by DIPs or jumpers. A collector identified it as an EPM7032LC44-10.
- U50 labels from photos: Board A "Seattle A-21859 U50 (c)1997 Midway", no speed marked, so 150 MHz. Board B "SEATTLE 200 U50 A-22139 (c)1998 MIDWAY", so 200 MHz.
- Cal Speed needs 150 MHz (KLOV California Speed linking thread: an owner who tried 200 MHz got the same failure). Seattle boards exist at 144, 150, 192 and 200 MHz. Per collectors, Blitz, Blitz 99, Blitz 2000, CarnEvil and Cal Speed are 150 MHz games; Hyperdrive, Mace and Vapor TRX are 200.
- Fix: an A-21859 in Board B. A dead board is a fine donor since the chip is socketed. Use a PLCC extractor. The 200-rated CPU runs fine at 150.
- DECIDED: none recorded.
- NEXT: source an A-21859.
