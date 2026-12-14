+++
title = "The push preset: brittle parts and wet PETG"
date = 2026-10-20
projects = ["gatbox"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "3D print issues and dehydrator problems" chat.*
- SYMPTOM at 66% of a GATBOX enclosure print on a "push" preset (low infill, the head visibly rocking): thin LED fence
  pieces breaking, a rough, warpy surface with stringing, snap latches bending out of shape.
- CAUSES: the filament dryer's timer (55 °C max) ran out overnight, so the PETG took on moisture mid-print; speed past
  what the hotend can melt (Overture's range is 30-50 mm/s); too few wall loops for 4.0 mm walls; rocking from high
  acceleration.
- The owner wants magnet latches instead of snaps (8×3 mm N52 discs, polarity marked; keep them away from CRTs).
- A Claude Code diagnostic prompt: diff the push presets against the baseline, review flow, change one variable at a time.
