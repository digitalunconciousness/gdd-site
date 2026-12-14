+++
title = "No 3D scanner inside; heat-sets instead of printed standoffs"
date = 2026-07-20
projects = ["gatbox"]
modules = ["scanner"]
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "3D scanner integration feasibility" chat.*
- A 3D scanner in the box is out: none of the consumer scanners' fusion software runs on ARM64 Linux, so the Pi can't
  host it. A scanner stays a bench accessory, and calipers plus a parametric model beat scanning for mating parts anyway
  (and glossy black arcade plastic is the worst case for structured light).
- Idea kept: the Pi as a Klipper / Moonraker / Mainsail print server, so the box closes the loop from diagnosis to a
  printed part.
- The PLA draft Pi holder and covers printed, but one corner peeled and the holder's printed standoffs broke. DECIDED:
  M2.5 screws into heat-set inserts (the Pi's own mounting spec is M2.5 on a 58 × 49 mm rectangle), on short fat bosses.
