+++
title = "CarnEvil: an old hard drive moved to an SSD"
date = 2026-11-02
lastmod = 2026-11-02
status = "fixed"
depth = "note"
from_memory = false
owner_ok = true
draft = false
games = ["CarnEvil"]
makers = ["Midway"]
year = 1998
hardware = ["Midway Seattle"]
boards = []
chips = []
safety = []
symptom = "None yet: the game ran fine. The original IDE drive is an old Quantum Fireball, a model known for failing."
root_cause = "Preventive: replaced before the drive could fail."
fix = "Imaged the drive, wrote the image to a SATA SSD behind an IDE-to-SATA bridge, verified by SHA-256. The game boots."
next_tech = "The dock gave source and target the same /dev/disk/by-id name. Tell drives apart by size before every write."
tools = ["IDE/SATA USB dock (XinTop XT-U33502)", "IDE-to-SATA bridge (StarTech IDE2SAT2)", "ddrescue", "dd", "sha256sum"]
related = ["repairs/carnevil-k7600-weak-picture"]
+++

## Fix

On site at the customer's: imaged the failing drive on a laptop through the dock, wrote the image to a SATA SSD fitted behind the IDE2SAT2 bridge, and checked the SSD against the image by SHA-256. The cabinet booted and ran.

## For the next tech

- Source and target showed up with the same `/dev/disk/by-id` name on this dock. Check each drive's size before every write.
- After a replug, wait for the dock to re-enumerate before you verify, or you hash the wrong thing.
- A laptop's built-in SD card slot is a block device too. Don't mistake it for a USB stick.

The monitor on this cabinet was a separate job: see the K7600 entry.
