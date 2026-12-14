+++
title = "Gauntlet Legends CF: read twice, imaged, new card written and verified"
date = 2026-11-12
projects = ["gatbox"]
modules = ["disk"]
repairs = []
imported = true
reconstructed = false
+++
- **Setup.** Arch laptop and the XinTop dock again (USB 1f75:0611), now with a CF-to-IDE adapter (MK-218P type) on the
  IDE header. This is the CF dry run that didn't happen on 11-02 (the four-slot reader has a broken pin); the adapter
  on the dock stands in for it. The adapter takes +5V only, through its 4-pin header, and there was no floppy lead on
  hand, so power was the snag. It was sorted and the card enumerated as `sdb`.
- **Source.** The GL card: 4,110,188,544 bytes (8,027,712 × 512), LOG-SEC 512, no filesystem Linux recognizes. Sector 0
  is all zeros, but the first 64 MB holds **43,113,223** non-zero bytes, so it's real data. Set read-only with
  `blockdev --setro` before the first read.
- **Hashed twice.** Full reads with `iflag=direct`: 3m25s and 3m26s at about 20 MB/s. Both SHA-256
  `aada9f3f9c35eab0ef27a01cab21836af3b96f2cbd285eedc3d09ba34e64eeec`. dmesg clean.
- **Imaged.** `ddrescue -d -b 512`: 100.00%, 0 bad areas, 0 read errors, 4m02s. The image's SHA-256 equals both card
  reads, so three reads agree.
- **Written.** New CF, 16,022,200,320 bytes (31,293,360 × 512), lsblk model `CF16NGZXB-XX10K-`. It carried a partition
  (sdb1). First-64-MB fingerprint 66,846,074, against the original's 43,113,223, so the swap was proven. dd of the
  4,110,188,544-byte image with `conv=fsync`: 41.5 s, about 99 MB/s. The ~11.9 GB beyond the image is untouched.
- **Verified.** The first 4,110,188,544 bytes of the new card, read twice with O_DIRECT, both equal the image hash.
- **Snag.** The first write went to a literal `/dev/sdX` (a placeholder in the pasted command). That isn't a device,
  so dd created a regular 3.97 GB file in `/dev` (RAM-backed) until it hit "No space left on device". Nothing reached any
  card. The first verify attempts also read that file (one printed a different hash, `7d0d6dbc…`), and were re-run
  against `/dev/sdb`. **Cleanup: `sudo rm /dev/sdX` (not confirmed done).**
- **Fix.** Every write now carries `conv=nocreat`. Placeholders are written `‹X›` so a pasted one fails harmlessly.
  Commands use literal paths, no variables, so they run in bash, zsh and fish.
- **Verdict on the card.** Nothing shows it failing: no differing reads, no errors, steady speed. That clears the
  read side on the bench only. It says nothing about cab power, heat or writes, and the cause of the GL crash is still
  open. The new card is written and verified but **not yet booted**.
- **Not yet done:** the image, map and hash are only on the laptop (homelab rsync pending), and the original card still
  needs labelling "ORIGINAL — DO NOT WRITE".
- **Deliverable.** `Arcade_Drive_Imaging_Procedure.pdf`, 9 pages: CF procedure (this job as the example), IDE drive to
  SSD (CarnEvil as the example), things to look for, a 17-row troubleshooting table, job records and a blank record.
  It reflects this log and the 11-02 job.
- **Plan feedback (`gatbox-disk-imaging-plan.md`):**
  - **Confirms by hand:** §4.1 step 7 (second read for flash) and §4.3 step 5 (O_DIRECT, exactly the image's bytes).
    CF read speed through the dock and adapter is about 20 MB/s: 4.1 GB is about 3m25s per pass, so a 16 GB card is
    about 13 min per pass.
  - **New requirement:** a write target that isn't a block device (missing path, or a regular file) must be refused with
    nothing created. The plan's identify and O_EXCL checks imply it; add a test so it's proven: path missing → refused,
    no file created; path is a regular file → refused.
  - **New requirement:** TARGET CHECK's "non-blank" test (§4.2 step 5, `blkid -p` / `lsblk -f`, "no signatures found")
    **misses this card.** It has no signature Linux recognizes and still holds the game, and sector 0 is all zeros. A
    GL-format card would read as blank and `needs_ack` wouldn't fire. The check needs a data-based test as well, for
    example the non-zero byte count over the first N MB.
  - **Idea, not decided:** show that same first-64-MB count as a fingerprint, to prove a swapped card isn't the original.
- **Open-item update** for `gatbox-journal.md`, Phase 1 follow-through. Replace the Gauntlet Legends line with:
  `- [ ] Gauntlet Legends: replace the half-off mains switch → boot + self-test (SNAPHAT battery) → restore settings,
  Texts In = English → next log +12V at the drive connector with a MARK at the crash.`
  and add: `- [x] GL CF card read twice (identical) and imaged; new 16 GB CF written and verified 2026-11-12. Cab boot test pending.`
  (Superseded by the 2026-11-13 update below.)
- **NEXT:** `sudo rm /dev/sdX`; rsync the image, map and hash to the homelab; label the original; boot GL on the new
  card and run the in-cab checklist (PDF §5.4: self-test and battery status, adjustments, Texts In = English, 3+ games,
  5 cold boots); then the open GL items (mains switch, +5V trim, +12V log with a MARK).
