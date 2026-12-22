+++
title = "LOGIC v4 built"
date = 2026-12-22
projects = ["gatbox"]
modules = ["logic"]
+++
I approved LOGIC v4 in the morning and Claude built both halves by the end of the night. Neither is
merged yet: they wait on my review and a run on the Pi.

The beginner half (v4a):

- A capture exports as VCD or CSV, so PulseView, a spreadsheet or anything else can open it.
- Every finding says what to check next. A stuck line says hook on the wrong pin, or the board not
  running.
- Every limit says where it came from: a datasheet and its page, a measurement on a real board, or
  a GATBOX default with the reason for it.
- A doc puts the tab next to PulseView and Saleae Logic and says plainly what it can't do yet, and
  a build doc covers the analyzer itself.

The power half (v4b):

- HUNT captures over and over until a check fails, an expectation breaks, a reading flags, or the
  capture stops matching the known-good one. Then it files the bad capture and the one before it. It
  gives up after 30 minutes or 500 captures, and it says how long the analyzer was blind between
  captures, since a glitch in that gap never gets caught.
- SHORT PULSES finds every pulse on a line shorter than a width I pick, and each one is a button
  that jumps to it.
- OVERLAY draws the known-good capture faintly under the new one, lined up on the trigger or the
  first edge, with the lines matched by name. ALIGN B ON A lines them up by hand.
- Triggers on more than one line wait. Task 0 D on the Pi says whether the analyzer can do them at
  all.
- The LOGIC job's unit gets a longer timeout (40 minutes, up from 5) so a full HUNT fits. That's a
  system change, so it waits for my OK.

Next: my review of both PRs, then Task 0 on the Pi with a real board.
