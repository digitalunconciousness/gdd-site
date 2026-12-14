+++
title = "DDRMAX2 cab: Extreme upgrade checklist"
date = 2026-12-02
projects = ["raf"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "DDR machine song set and mods" (2026-12-02).*
- The barcade's DDRMAX2 7thMIX cab, System 573 Digital. Very popular machine.
- Extreme is the last DDR on the 573 and runs on the same board, so the upgrade is discs plus, on the licensed route, a security cassette. Extreme's arcade list is 240 songs (per the chat's sources).
- Two routes: the original Extreme kit, which comes with a blank security cassette the install programs, or an unlicensed two-disc set that runs with no cassette and needs the stock 700A01 boot ROM or a universal mod board. On a paying floor the kit is the licensed route.
- Needs: 32MB linear-flash PCMCIA card in slot 2 (MAX2 already has one; ATA-type cards and CF adapters won't work; the Pretec 32MB linear F13032W is reported to work as a non-Konami card). A good RTC battery (a dead one can write-lock the board). A drive that reads CD-Rs if burning discs: Sony DRU-510A/810A, LG GH22NP20 or TEAC CD-W552E are known good, or a 573 CD-ROM simulator (about $259 on Dec 2, stock comes and goes).
- Install: power off, all 4 DIP switches off (up); kit cassette in, or cassette out for the two-disc set; install disc in, power on, don't cut power until it finishes; game disc in, power cycle; set coin/credit, sound and clock in the test menu.
- Rollback: keep the MAX2 disc and cassette together. 573in1 (spicyjpeg) can dump the cassette EEPROM, edit its serial and repurpose a cassette for a game of the same cassette type. Not confirmed whether MAX2 and Extreme use the same type. The 573in1 README still lists those features (checked 2026-12-14).
- Other mods looked at: PC conversion with ITGmania (MiniMaid no longer made, used about $600; J-PAC or GHETT.io boards work), FSR pad sensors, CRT to LCD (test input lag). DDR World doesn't support CRT cabs. Full fan song packs are copies of Konami's music, which is a legal risk on a paying floor.
- The cab's screen showed BOOT CHECK in the photo. If it ever hangs there, check the drive first.
- DECIDED: none recorded.
- NEXT: open the 573 and photograph the BIOS label, the drive and the RTC chip to see what's missing.
