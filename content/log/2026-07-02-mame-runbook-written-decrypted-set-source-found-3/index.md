+++
title = "MAME runbook written; decrypted-set source found"
date = 2026-07-02
projects = ["segasonic"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from chats "Setting up MAME for encrypted ROM patching on Arch Linux" and "Finding decrypted SSTH ROMs" (2026-07-02).*
- Checked MAME master: `sonic` has no V60 opcode decryption. `decrypt_protrom()` only serves the V25-MCU games (Golden Axe 2, Arabian Fight). SegaSonic's protection is a RAM write handler on 0x20E5C4 that reads a plain table from program ROM, so MAME's program ROMs should be the plaintext base the conversion was patched from, and a binary diff against board dumps should show the patch directly.
- Wrote MAME-RUNBOOK-segasonic.md: the Arch `extra` MAME 0.288 package as the reference build (master was 0.289), the `cmp -l` diff shortcut, a watchpoint session on 0x20E5C4/0x20F06E to list every writer, a slim segas32-only source build, a `sonicdes` clone that loads the XEPR images without the protection handler, and a 0xDEAD poison test for the new-game path.
- Guru's System 32 page is live with SegaSonic-only and all-games decrypted archives, credited to Apocalypse and last updated January 2018 (pre-fix). The page lists the ROM-board PAL as 315-5552 at IC23, with a JED.
- Apocalypse's October 2017 arcadefixer blog post on the System 32 conversions has been removed by its author. Only Wayback captures remain, and the exact capture URL wasn't recovered.
- Community check: no corrected set published; the newest thread activity was the December 2024 request for this fix.
- Decided: diff first. Build the clone only if the diff comes back as noise, or later for final validation.
- Next: dump the board's chips on the T48 and run the diff.
