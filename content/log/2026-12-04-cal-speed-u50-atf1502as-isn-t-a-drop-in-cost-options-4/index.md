+++
title = "Cal Speed U50: ATF1502AS isn't a drop-in, cost options"
date = 2026-12-04
projects = ["raf"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Unlinkable Cali speeds CPU fix" (2026-12-04).*
- DigiKey suggests the ATF1502AS-10JU44 for the EPM7032. Right part physically (5 V, PLCC44, 10 ns, Microchip's replacement for EPM7032-family parts), but it ships blank. Using one means reading the logic out of a good A-21859 with a programmer that supports the EPM7032 (Midway may have read-protected it), converting the .pof with Microchip's POF2JED, and programming over JTAG. That means pulling my only good 150 chip and hoping it reads.
- No public dump of the A-21859 found on Dec 4. Still none found on 2026-12-14.
- Costs found Dec 4: ATF1502AS-10JU44 about $3.36 each; Microchip ATDH1150USB JTAG cable $92.89 at DigiKey, plus a reader for the original. No standalone A-21859 for sale. Working Seattle boards: Blitz 2000 Gold with CF listed at $300, dropped to $250 before it sold; Blitz with SSD $449.95 on eBay; Blitz 99 with its drive $275.
- The spare A-22139 (200 MHz) is wanted by Vapor TRX, Hyperdrive and Mace owners, so it's trade bait.
- Nothing decided on record. Claude's suggestion was to trade the A-22139 for an A-21859, then a dead Blitz or CarnEvil board if nobody bites in a week or two.
- Next: post a want-to-trade. No result recorded.
