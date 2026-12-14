+++
title = "LOGIC v3 built"
date = 2026-12-10
projects = ["gatbox"]
modules = ["logic"]
repairs = []
imported = true
reconstructed = false
+++
- The owner asked to keep working on the logic and to build all four gaps from the v2 review while she slept. Spec
  `docs/plans/2026-12-10-logic-v3.md`; the choices that were hers are marked "overnight" in it.
- KNOWN GOOD and COMPARE: INFO marks a capture as the known-good one for its machine and preset. COMPARE measures another
  capture against it by signal name: checks that fail here only, a latency more than 25 % off, a line stuck or no longer
  moving, an edge rate more than 25 % off, a READINGS bit stuck here only. The CHECKS pane opens with the verdict line.
- A capture's RECORD, like a session's or a dump's: the board, the capture, CHECKS, READINGS, KNOWN GOOD, whether it is on
  the archive, and the blanks for the bench.
- TRIGGER beside RATE and LENGTH: a line, RISE or FALL, how much to keep from before it, how long to wait. sigrok's
  software trigger does the waiting; the .sr file doesn't say where it fired, so the summary finds the first matching edge
  and the waveform marks it with a T. A trigger that never comes ends as NOTHING TRIGGERED, pointing at CLIP CHECK.
- Captures to the archive: gatbox-disk-send now sends each capture and its sidecar (an edited sidecar alone), plugged-in
  store or not, and the archive's weekly sweep checks them. No unit change was needed: the sender could already read the
  captures.
- Found while building: COMPARE reported a stuck data line twice, as a line and as a READINGS bit; it now says it once.
- The ADC0844 presets now name their source: the owner sent the TI datasheet (SNAS523D, revised March 2013). The
  conversion time is on page 4 (tC: 30 µs typical, 40 µs tested at 25 °C, 60 µs design limit over temperature), and every
  pin number in the T2 presets matches the 20-pin diagram on page 2.
- Next: Task 0 A to C on the Pi (BRINGUP), the merge and the install, then Task 0 D to F, which need v3 on the
  Pi.
