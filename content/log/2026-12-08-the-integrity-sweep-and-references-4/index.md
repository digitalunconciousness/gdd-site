+++
title = "the integrity sweep and REFERENCES"
date = 2026-12-08
projects = ["gatbox"]
modules = ["disk"]
repairs = []
imported = true
reconstructed = false
+++
- The owner's next two picks, taken together: an image integrity sweep and a test-fixture library. A reference image is only
  worth checking a card against if its own bytes are still the ones read, so both re-read images against the SHA-256 kept
  when they were read. Design note: `docs/plans/2026-12-08-sweep-and-fixtures.md`.
- Her answers: each image re-hashed once a week (the sweep looks every 4 hours and checks only what is due, so a store that is
  often unplugged still gets checked); a damaged copy on the archive is sent again by the deck on its own when the deck's copy
  matched; CHECK AGAINST THE REFERENCES uses the FOR machine's references, all of them for NOT ARCADE; a reference needs no MAME
  CHECK; and a SWEEP NOW button on SYSTEM ("a sweep now button in the settings could be good").
- Task 0 on the Pi: the store is behind the MEGA4 at 5000M, ext4. Nine images, about 324 GB as files and 169 GB on the drive
  (RUSH2049's 149 GB image takes 1.8 GB: the rest are holes). Two 75 GB images, `simpsons/TEST2` and `unassigned/wd800jd-test`,
  end in the same eight digits of SHA-1, so they are most likely the same bytes stored twice. Nothing here deletes either; the
  choice is hers.
- Task 0's timings: `sha256sum` of CARDGL's 15 GB image (no holes) took 3 min, 18 s of it CPU, and printed the SHA-256 in
  its sidecar: about 5 GB a minute (83 to 89 MB/s), twice the 11-16 rate, the drive setting the pace. RUSH2049's 149 GB
  image ran 1 min 31 s on 71 s of CPU before it was stopped: its holes cost CPU, not the drive. A first sweep reads the
  store's 169 GB of data in about 33 minutes. The sweep's journal line now gives each matched image's size, the part on
  the drive and the rate. `chdman verify -i` of the CarnEvil CHD (1.6 GB) printed
  "Overall SHA1 verification successful!" and exited 0, which is what the sweep reads as good.
- The deck's sweep is its own job and user, reads the store and nothing else, and stops whenever a disk job is queued. An image
  that differs is read again before it is called a MISMATCH; two reads that disagree are their own answer (the drive or its
  link is failing). The DISK tab says INTEGRITY on the store line and the last check on each image, and an image that failed
  says not to write it and whether the archive's copy matches.
- REFERENCES is a segment on DISK. MARK changes the image's sidecar only; the check reads a drive once and answers MATCHES,
  DIFFERS (with where, and whether it looks like the game's own audit writes) or NO REFERENCE. A reference whose own last check
  failed is left out of every check, saying why.
- The archive sweeps its copies the same way, a disk image that fails is moved aside and kept, and the deck sends it again or
  holds it and says why.
- Built on `sweep-fixtures`, not installed. It needs system config (a user, a spool, three units, two lines in gatbox-web's
  unit; two units on the archive), shown in the pull request; she OK'd it the same evening.
- Next: the merge, the install on both sides, and a first SWEEP NOW on the 7″.
