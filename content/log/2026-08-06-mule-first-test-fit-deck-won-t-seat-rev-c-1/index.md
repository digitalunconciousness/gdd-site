+++
title = "Mule first test fit: deck won't seat → Rev C.1"
date = 2026-08-06
projects = ["gatbox"]
modules = ["enclosure"]
repairs = []
imported = true
reconstructed = false
+++
- First full dry-fit of the printed set. Deck sits proud of the body rim.
- ROOT CAUSE: Rev C's downstand lip is a full perimeter ring at wall+0.25;
  the four rim bosses reach 14.5 mm in from each corner. The lip lands ON
  the bosses — geometry collision, present in the model, invisible in the
  assembly render (OpenSCAD doesn't flag overlaps).
- **FIXED:** Rev C.1 (`gatbox-mule-revc1.scad`) — lip notched 15.5 mm at all
  four corners; 16 mm relief behind the +X grommet (Rev C lip walled off the
  lead U-notch from inside and would have pinched the test leads).
- Salvage path for the printed Rev C deck: flush-cut + file the lip back
  ~15.5 mm from each corner, open the grommet gap. Only the DECK changes —
  body, cradle, tray geometry untouched.
- Surface triage on the printed set: (1) wisps + sparkly pebbled walls =
  wet filament — dry before any reprint; (2) rough band near the rim =
  travel scarring where bosses/louvers/grommet add moves — combing, seam to
  corner, −5 °C; (3) boss undersides are 12 mm bridges BY DESIGN (nut loads
  from below, face must stay flat/open) — fix in slicer bridging, not CAD.
- DECIDED: boss underside roughness is acceptable-internal; no chamfer, it
  would bury the hex pockets.
- NEXT: dry filament → reprint deck face-down, 5 top layers.
  *(Rev C line retired a week later by the Mk II cut.)*
