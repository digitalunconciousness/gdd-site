+++
title = "the sweep installed, and its first runs"
date = 2026-12-08
projects = ["gatbox"]
modules = ["disk"]
repairs = []
imported = true
reconstructed = false
+++
- Merged (#111, then the follow-ups in #112) and installed on both sides the same evening: the bootstrap on the Pi,
  `archive/install.sh` in the archive's container. Each timer had passed its after-boot delay, so each sweep started as
  soon as it was enabled. Times below are UTC.
- The Pi, 20:56 to 21:28: eight images matched their sidecars. Images that are nearly all data read at 91 to 108 MB/s
  (CARDGL 16.0 GB in 168 s; `simpsons/TEST2` 80 GB in 14 min), a little faster than Task 0's `sha256sum`. RUSH2049's
  160 GB image, 1.8 GB of it on the drive, took 196 s. 6 min 28 s of CPU for the run.
- At 21:27:55 a disk job was queued (a FORMAT CHECK, the start of her FORMAT and RESTORE hardware test) and the sweep stopped ten minutes into `unassigned/wd800jd-test`, saying so, which is
  what it is for. The next run reads that image again from its start and then verifies the CarnEvil CHD.
- The archive, 20:55 to 21:21: "387 checked, all good". Nothing was moved aside.
- Next: that next run (the last image and the CHD), a look at DISK and SYSTEM on the 7″, and the duplicate pair
  (`TEST2` and `wd800jd-test`), hers to decide.
