+++
title = "First disk swap (CarnEvil, side job): IDE drive → SATA SSD, by hand"
date = 2026-11-02
projects = ["gatbox"]
modules = ["disk"]
repairs = []
imported = true
reconstructed = false
+++
- **Plan B.** The Gauntlet Legends CF dry run didn't happen: the four-slot CF reader has a broken pin. The CarnEvil
  swap went ahead on site anyway, since the Quantum goes on the dock's IDE header and doesn't need the reader.
- **Imaging.** Arch laptop and the XinTop dock. The Quantum Fireball ST (Midway Seattle) was imaged with ddrescue:
  3,228,696,576 bytes, SHA-256 `c6f54232…eb724fc`.
- **Writing.** dd to the customer's 128 GB SPCC SSD, which reported LOG-SEC 512, at about 221 MB/s.
- **Verify.** The SHA-256 of the SSD's first 3,228,696,576 bytes equals the image's.
- **Install and boot.** The SSD went on the StarTech IDE2SAT2, and the game boots on it. The original drive was
  labelled and left with the machine.
- **Snags along the way (none wrote anything):**
  - The dock gives every drive the same by-id name (it's the dock's USB serial), so the size was the only check that
    `DST` was the SSD.
  - The "USB stick" for the second copy was really the laptop's built-in SD slot, holding an Arch installer card.
    FAT32 couldn't have held the image anyway. The second copy goes to the homelab instead.
  - The first verify ran before the dock had re-enumerated the SSD after the replug.
  - Pasting several lines at once garbled the by-id variable twice.
- **The monitor** came back from its cap kit still needing a flyback, and maybe transistors. That's a separate job.
- **Owner:** "This work flow needs to be integrated into gatbox." The design note
  (`gatbox-disk-imaging-plan.md`) turns each snag above into a requirement. It's waiting on her OK and the §9
  decisions, including a change to hard rule 6.
