+++
title = "A meter of her own: the DMM pod plan"
date = 2026-10-22
projects = ["gatbox"]
modules = ["rail"]
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "Building custom oscilloscope and DMM" chat and `claude/gatbox-dmm-pod-plan.md`.*
- Wanted: a full multimeter of her own design to replace the UT61E, good beyond arcade work.
- Starting point: **HydraMeter**, an open RP2040 DMM (CERN-OHL-S). Keep the ADC/PGA core, the shunt layout and the firmware
  structure; replace the MCU module, charger, isolation parts and connector; rework the divider, ohms protection and fuses
  for mains-safe use.
- Integration: an ES51922-compatible serial output, so gatbox-raillog reads it like the UT61E; it fits the meter well.
- FOUND in HydraMeter's schematic: a protection part that likely clips the top range around 150-220 V, and about 1 MΩ
  input impedance instead of 10 MΩ on two of the three voltage ranges.
- A four-phase build order; licensing notes.
