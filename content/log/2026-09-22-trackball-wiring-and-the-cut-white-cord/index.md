+++
title = "Trackball wiring and the cut white cord"
date = 2026-09-22
projects = ["multicade"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Trackball and iPac2 wiring" (2026-09-22).*
- The trackball from the multicade had a small tan board between its encoders and a severed white cord. Read from the photo: the tan board is a quadrature-to-PS/2 mouse converter, its J2 header is labeled CLK / DATA / GND / +5V, so the white cord is the PS/2 output (the 1900-in-1 board read the trackball as a PS/2 mouse). To confirm, beep each conductor of the cord to the J2 pins.
- Plan: drop the converter and the cord, and wire the two optical encoder harnesses straight to the I-PAC2 TRACKBALL header: +5V, GND, X1/X2, Y1/Y2. Trace each wire to its label on the converter's J3 before pulling it, because the harness colors aren't standard. A backwards axis means swapping that axis's two signal wires; swapped axes mean swapping the harnesses. J1 LB/MB/RB were the converter's button inputs, so the trackball buttons go to spare I-PAC2 inputs. Clean the rollers and the encoder wheel slots while it's open.
- Test: evtest on the -if01-event-mouse device; REL_X and REL_Y should count smoothly both ways.
- DECIDED: none recorded.
- NEXT: wire and test. No result recorded.
