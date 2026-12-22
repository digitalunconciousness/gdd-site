+++
title = "hull outer wall poorly bonded"
date = 2026-08-24
projects = ["gatbox"]
modules = ["enclosure"]
repairs = []
imported = true
reconstructed = false
+++
- Symptom: outermost wall of the hull loosely connected, pickable.
- CAUSE 1 (mine): the 60–80% fan I specced for the PIN print is
  pin-specific. On a large PETG part that fan level delaminates
  the outer wall. Hull wants ~25%.
- CAUSE 2: 6 wall loops vs a 4.0mm wall. 0.42 outer + 0.45 inner
  → 6 loops needs 2.67/side but only 2.0 exists. Slicer packs ~4
  and leaves one starved gap-fill bead. Wall becomes concentric
  shells with no infill crosshatch tying the faces. Same failure
  mode as the Rev C 2.4mm walls, different thickness.
- Standing rule revised: 4.0mm walls want 3 loops + 25–30% grid.
  More loops is NOT stronger once loops crowd out the infill.
- Also: 245°C, outer wall 25mm/s, Inner/Outer order, seam aligned.
- Verify with a 20mm cube in the new profile before the overnight.
