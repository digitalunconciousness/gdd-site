+++
title = "fastener schedule + sealed nut trap"
date = 2026-08-24
projects = ["gatbox"]
modules = ["rail", "enclosure"]
repairs = []
imported = true
reconstructed = false
+++
- VERIFIED by ray-cast down each fastener axis on the c4 hull.
- Pi bosses CORRECT: pilot 4.40..9.00 open upward. 4× M2.5×4×3.5
  heat-set + 4× M2.5×8. 8mm is right because of the 2.8 relief
  (1.6 PCB + 4 insert + 2.4 tip). ~240°C for PETG.
- BUG: shelf boss hex pocket SEALED. Solid 17.35..21.97 below
  it, 3.4 hole above — nut unfittable from either end. My error,
  printed into the c4 hull.
- WORKAROUND (printed part): omit shelf screws entirely. Shelf
  rides two full-length rails, meter loads it, door captures the
  meter. Fallback: M2.5 insert into the 3.4 hole (0.1 interference
  only — add a filament sliver) — CSK HEADS ONLY, those two
  points sit under the meter and a proud head rocks it.
- rev c5: shelf bosses → top-entry M2.5 heat-set, same as the Pi
  bosses. Verified reachable. BOM now ONE insert + ONE screw.
  Shelf reprint gets 2.9 clear / 5.4 CSK for a true flush seat.
- LEARNED: any blind pocket needs an access path checked by
  ray-cast, not by eye. A hex trap with a smaller hole above it
  and solid material below is a sealed void.
