+++
title = "Update: GL booted on the new card; weekend soak started"
date = 2026-11-13
projects = ["gatbox"]
modules = ["disk"]
repairs = []
imported = true
reconstructed = false
+++
- **Cleanup done.** `/dev/sdX` removed, image, map and hash copied to the homelab, original card labelled.
- **Boot.** The new card is in the cab and **GL booted on it**. From the game's settings, a **disk check and a file check
  were run, and both passed.**
- **Not reported here:** the self-test battery status, adjustments and Texts In, the 3+ games, and the 5 cold boots from
  the in-cab checklist (PDF §5.4).
- **Soak.** The cab is left powered on over the weekend, at least, to see whether it freezes.
- **Reading the result.**
  - **If it freezes on the new card:** the copy is byte-verified and the game's own disk and file checks pass, so card
    contents are not the cause. Go to power: +12V at the drive connector (11.5–12.5 V) with a MARK, +5V against 4.90–5.10 V
    (trim to 5.00–5.05 at the board if it sits low), the mains-switch contacts, and the SNAPHAT battery status in Test
    mode.
  - **If the weekend is clean:** that points at the old card but doesn't prove it. The old card read back identically
    three times on the bench, so whatever failed was not visible in a plain read (a write-side or under-power fault).
    Keep the original unwritten, as evidence.
  - **One change at a time.** If the +5V trim or the switch swap happens this weekend, note it, or a clean weekend can't
    be credited to the card. The mains switch is a safety item and shouldn't wait for the attribution.
  - If it freezes, note the wall-clock time and what the screen shows. The bar has no NTP, so logged clock times are
    unverified (09-25), but durations are right.
- **Open-item update** for `gatbox-journal.md`, Phase 1 follow-through. Supersedes the one above. Replace the Gauntlet
  Legends line with:
  `- [x] GL CF card read twice (identical), imaged; new 16 GB CF written and verified 2026-11-12; booted 2026-11-13, game disk check and file check passed.`
  `- [ ] Gauntlet Legends: weekend soak on the new card (from 2026-11-13) → replace the half-off mains switch → self-test (SNAPHAT battery) → restore settings, Texts In = English → next log +12V at the drive connector with a MARK at the crash.`
- **NEXT:** check the cab after the weekend and record freeze or no freeze, with times. If it froze, log +12V at the drive
  connector. Keep the original card unwritten.
