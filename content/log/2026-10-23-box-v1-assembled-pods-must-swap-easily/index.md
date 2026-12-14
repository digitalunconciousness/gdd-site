+++
title = "Box v1 assembled; pods must swap easily"
date = 2026-10-23
projects = ["gatbox"]
modules = ["rail", "scanner", "disk", "enclosure"]
repairs = []
imported = true
reconstructed = false
+++
### Box v1 assembled and working
- Built from the gatbox-box-v1-2026-10-17 pack.
- Scanner pod attached with v1's stopgap: 2 × M2.5 × 8 from inside the pod into heat-sets in the core's left wall
  (y 100 z 20, y 180 z 24).

### Requirement (the owner): pods are easily swappable
- Pods were always meant to swap easily, with only the pods a job needs attached.
- Screwing them through the side wall goes against that. **Fix it in the next revision.**
- The owner recalls a Picatinny-rail-like system.

History:
- Picatinny came up in the 2026-09-28 design-concepts chat. It was dropped there for a "metal spine" plus hook plus
  one thumbscrew.
- The Monolith record then specified hook pockets (z 60) + a 25 × 3 alu splice bar per slot (belongs to the pod,
  60 under the neighbour) + one thumbscrew from below + a dock pass-through (Ø10, z 20).
- Core v1 has the pockets and pass-throughs but no bar. The bar isn't bought, and the side screws stood in for it.
- Not flagged as breaking swappability at the time. It should have been.

Constraints any mount has to live with:
- Pods are flush with a 0.6 reveal, so there's no gap for a rail between modules.
- The core's left wall is the meter well's wall (1 mm meter clearance). It can't be thickened or recessed, and the
  hook pockets already leave 1.5 mm.
- Pods keep the lid snap-tongue zone clear (y 22–42, z 68–95, 3 deep).

**DECIDED (the owner, 2026-10-23): rails (option B).**
- Draw to the real MIL-STD-1913 profile, so printed and aluminium rails are interchangeable and the pods never change.
- Print PETG rails to prove fit. Buy aluminium for keeps: a rail has to span the whole rig (250 now, 310 with the
  garage), which is past what the bed can print in one piece (about 210 straight, about 290 diagonal). Under the
  handle it is also the spine holding the pods up, and metal levers chew printed flanks.
- Clamps are printed, in the module floors, with metal where it wears: a cross-bolt into a rail slot to locate it,
  plus a lever or thumbscrew to lock it.
- Layout to draw: two loose rails, front and back, which become the feet. Every module, core included, clamps
  down onto them. Each module gets a fixed jaw on the back rail and one lever on the front rail, in the front
  undercut, so there's one lever per pod.

Material question (same day):
- Console shells are injection-moulded ABS, usually flame-retardant grades, sometimes PC/ABS.
- The console look is mostly mould texture.
- Path: stay in PETG for the rails revision. Use ASA (acetone-weldable, naturally matte) for final shells once the
  50-60 W heater, an enclosure and an all-metal heatbreak are in, or send the shells out to a print service.

Options that were on the table:
- **A. Splice bar (as recorded).**
  - Pros: cheap, hidden, no height change. The metal carries the load.
  - Cons: pods chain outward, so removing one means removing everything outboard of it. The thumbscrew is under
    the floor, so the rig gets tipped to swap.
- **B. Rail spine under the rig (Picatinny-like).**
  - Two aluminium MIL-STD-1913 rails, front and back, along X under the floors. Each module's floor carries a rail
    clamp with a tool-less QD lever.
  - Pros: any pod lifts off on its own, uses a standard cheap rail, and becomes the TSTAK sled interface later.
  - Cons: about +5 mm height (rail replaces the 5 mm feet), rail length sets the rig width, and the core base floor
    gets reworked.
- **Either way:** the electrical half of swappable is a dock connector at the Ø10 pass-through (pigtail, later
  blind-mate). The scanner's USB should stop looping round the back.
