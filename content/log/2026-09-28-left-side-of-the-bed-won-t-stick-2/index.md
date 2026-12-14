+++
title = "Left side of the bed won't stick"
date = 2026-09-28
projects = ["gatbox"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "LED ladder adhesion issue" chat. The outcome wasn't recorded.*
- SYMPTOM: an LED ladder print fails in the top-left corner of the plate; centred prints lift in the bottom-left for a
  couple of layers, then catch. Moving the part showed the fault follows the position, not the part.
- Read: the nozzle sits too high on the left, likely after the hotend rebuild.
- Checks, in order: `M420 S1` actually in the start G-code; `M420 V` for a dip in the left columns; `M851` probe offset
  and left-edge extrapolation; Z offset re-set after the hotend rebuild; the left bed springs.
