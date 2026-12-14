+++
title = "Daytona USA 2 (Model 3) drive board Error 22, no FFB"
date = 2026-07-15
projects = ["gatbox"]
modules = ["logic"]
repairs = []
imported = true
reconstructed = false
+++
*Chat-only: drafted in the "Daytona USA 2 drive board error 22" chat and never saved to a file. Copied as written.*
- Floor unit: replaced steering pot. Game now drives great, steering reads
  correct values in test mode, but FFB is completely dead. Drive board
  shows "Er 22" on its 7-segment display.
- Error 22 is a documented Model 3 drive board fault (838-13481 for
  Daytona USA 2) — forum precedent ties it to the FFB motor system, not
  steering input. One documented case (Super GT) with the same error
  traced to a bad servo motor drive board.
- Model 3 FFB is TWO boards: the "Drive Board" (838-13481, logic +
  7-seg error display — what's throwing Er 22) and the separate "Servo
  Motor Drive Board" (838-12912-01, the actual motor amplifier). Error
  22 alone doesn't say which board is at fault.
- Typical failure mode in this board family: blown output transistors
  + zener diodes in the motor driver stage, often with visible scorch
  marks / burnt resistors — commodity through-hole parts, repairable
  IF schematic is in hand and damage is visually identifiable.
- DECIDED: diagnostic order is (1) reseat all drive board connectors,
  (2) ohm out FFB motor windings for short/open, (3) visually inspect
  servo motor drive board for scorched components before assuming the
  logic board itself is bad.
- NEXT: pull the board stack, inspect servo motor drive board first
  (documented failure point for this symptom). If clean, error-code
  table + schematics live at gamoover.net (French, translatable) —
  worth pulling before going further blind. Used 838-13481 boards do
  turn up on the secondhand market as a fallback if repair stalls.
