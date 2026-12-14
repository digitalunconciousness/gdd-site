+++
title = "A built-in microscope and thermal camera, proposed"
date = 2026-12-09
projects = ["gatbox"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "Microscope and thermal camera feasibility" chat. No decision recorded.*
- Wanted: her own, not an off-the-shelf unit. Feasible: a bare FLIR Lepton 3.5 (160 × 120) on SPI1 for thermal, and a
  Raspberry Pi HQ camera with a C-mount zoom lens on the second CSI port for the microscope. The HDMI screen leaves both
  camera ports free.
- Rejected: Tiny1-C (USB, saves nothing), MLX90640 (too coarse).
- Watch: no glass or plastic in front of the thermal sensor; a rigid separate stand for the microscope; the Pi 5 has no
  hardware H.264.
- Order: the Lepton head, the microscope, then a Camera Module 3 for a thermal overlay. It would replace the P2 Pro in the
  plan.
