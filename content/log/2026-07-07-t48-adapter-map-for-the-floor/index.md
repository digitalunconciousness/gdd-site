+++
title = "T48 adapter map for the floor"
date = 2026-07-07
projects = ["gatbox"]
modules = ["t48"]
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "T48 accessories and uses" chat.*
- The T48 arrived with three SOIC clamshell sockets (150, 200-208 and 300 mil), PLCC32 and PLCC44 to DIP boards, and an
  ISP cable. Mapped every chip type on the roster against them (T48 software V13.16).
- Most classic boards on the floor use DIP EPROMs that go straight in the ZIF, no adapter. SOIC adapters reach serial
  EEPROMs and SPI flash (24/25/93/95 series); PLCC boards reach parallel EPROM/flash and 8051-family MCUs.
- Suicide boards aren't a T48 job: CPS-2 needs OpenKey or Darksoft; FD1094 boards usually get decrypted no-MCU ROMs on
  the ZIF with a stock 68000 (watch the 27C1000/27C301 pinout).
- To do now: back up the Daytona USA 2 (Model 3) security EEPROM through the SOIC adapter. Easy win: a Neo Geo UniBIOS burn.
- Record: `catbox-record-t48-adapter-map.html`.
