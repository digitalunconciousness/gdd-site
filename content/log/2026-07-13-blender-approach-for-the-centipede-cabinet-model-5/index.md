+++
title = "Blender approach for the Centipede cabinet model"
date = 2026-07-13
projects = ["simulator"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Modeling a realistic centipede arcade machine in Blender" (2026-07-13).*
*Dated from the chat's last update.*
- I'd never used Blender and asked where to start on a realistic Centipede cabinet that can show fault states.
- References first: classicarcadecabinets.com Centipede CNC plans as orthographic blueprints (separate cabaret page if that's the variant), KLOV photos, and high-res sideart, marquee, CPO and bezel scans from restorer archives.
- Dimensions: the chat gave roughly 71 in. H x 25 in. W x 26-33 in. D and noted the sources disagree (one lists 71 x 27 x 26, another 24 x 33 x 71). Not measured on a real cabinet.
- Learning: skip the Donut series. Grant Abbitt's "Blender for Complete Beginners" (about 3-4 hours), or CG Cookie's hard-surface intro.
- Method: trace one side panel from the blueprint, extrude to 3/4 in., Mirror modifier, box-model the rest, booleans for cutouts. Model the trackball, 1P/2P start buttons, coin mechs, marquee retainer, monitor and PCB as separate objects.
- Realism: decals from the scans, PBR laminate from ambientCG, CRT glass in Principled BSDF, a 0.5-1 mm Bevel on visible edges, a Poly Haven HDRI, Cycles for finals. Skip Sketchfab cabinets; they're single welded meshes.
- Estimate: 4-6 hours of tutorials, then 15-25 hours on the cabinet.
- DECIDED (from the project doc): every fault-prone or replaceable part is its own object; Grant Abbitt-style hard-surface workflow; blueprints from classicarcadecabinets.com; sideart from restorer scans.
- NEXT: design the component-separation scheme where the model meets the MAME side (offered in the chat, not taken up). No result recorded, and none for the model itself.
