+++
title = "SegaSonic the Hedgehog, IC17 part 2: reading the originals, burning the repair chips, and the one thing that nearly went wrong"
date = 2026-12-17
lastmod = 2026-12-30
status = "partial"
depth = "full"
from_memory = false
owner_ok = true
draft = false
projects = ["segasonic"]
games = ["SegaSonic the Hedgehog"]
makers = ["Sega"]
year = 1993
hardware = ["Sega System 32"]
boards = ["Sega System 32 ROM board, Japan Rev.C"]
chips = ["27C1024", "27C020"]
safety = []
symptom = "Freezes on the frame it was rendering after a failed or finished game. See part 1 for the cause."
root_cause = "Conversion code never clears the cleared-levels counter at new game."
fix = "Repaired IC17 (131072 bytes, SHA-256 `2850d4f23d0ade3104a7a82e3b412752f7d542f190e52816b4d42a54818c1a2b`, CRC32 `82B00210`) programmed onto a new AMD AM27C1024-150DC. IC9 re-burned onto a new AMD AM27C020-120DC because the original had a leg broken off. Status: **programmed and verified; on Dec 21 the board ran with the repaired IC17 and a new game after the ending played normally. Full acceptance still to do.**"
next_tech = "Read the original chip twice and check its hash against what you think is on the board before you burn anything. Don't trust a checklist written for the stock ROM set when your board runs a conversion."
tools = ["XGecu T48", "minipro 0.7.4", "GATBOX (Raspberry Pi 5)", "MAME (pre-checks)"]
related = ["repairs/segasonic-ic17-part-1-the-diagnosis", "repairs/segasonic-ic17-part-3-the-board-test"]
[[parts]]
ref = "IC17"
part = "AM27C1024-150DC"
note = "New AMD chip with the repaired image. The original EPR-15787C is kept, marked DO NOT BURN."
[[parts]]
ref = "IC9"
part = "AM27C020-120DC"
note = "New AMD chip burned from the stock image. The original EPR-15780C (TI TMS27C020) looked like it had a pin broken off. The pin was only bent, and we saved the original (part 3)."
[[parts]]
ref = "IC8, IC18"
part = "original"
note = "Stay original."
+++

**Status: the board runs with the repaired IC17. A new game after the ending played normally on Dec 21. The full acceptance tests are still to do.**
Part 1 was the diagnosis and the patch. This part is the physical phase, up to the moment before power. Part 3 is the board test.

**Want to fix your own board? The patch file and the steps are in [the how-to](/repairs/segasonic-ic17-how-to/).**

*Update, Dec 28: after a week on, the board got its first full clear, and the new game after the good ending started with no freeze. [Part 3](/repairs/segasonic-ic17-part-3-the-board-test/) has it. A public test comes before we call it fixed.*

## Update, Dec 21: the first power-on

We wired up the cab's power and turned it on.

1. The game had sound but no picture.
2. We put the original ROMs back in. Nothing changed, so the missing picture wasn't the new chips.
3. We ran wires and found the screen sync wires weren't separated properly. Once they were, the game ran.
4. We put the repaired IC17 back in and played through to the bad ending.
5. The new game after that ending started and played normally. That's the path that froze before, so this is the first time the fix has worked on the real board.

That's one pass, not acceptance. Still to do, from the plan at the end of this page: three cold power-ons, a full clear through the credits and name entry (we plan to try that on Dec 23), repeated successful and failed escapes without a reset, continues, and extended play. Part 3 goes up after that.

For the next tech: if a board has sound and no picture after work on the cab, check the video wiring before you blame the chips you just changed. Swapping the original ROMs back in is a quick way to rule them out.

The rest of this page is as written on Dec 17, before the board was powered.

## Reading the originals first

Before I programmed anything, I read the two original program chips twice each on the T48 and compared them with the files I'd built the repair from.

- **IC17 (EPR-15787C):** two separate reads, identical, and equal to the baseline I patched from.
- **IC8 (EPR-15786C):** two separate reads, identical, and equal to the IC8 I expected.

Each job also compared two reads internally, and the chip ID check passed on every one. That matters because my patch is a 20 byte change to IC17, and its checksum fix depends on IC8 being the conversion IC8 I'd assumed. If IC8 on the board had been something else, a perfectly good IC17 could still fail the game's self-test. It wasn't. Both chips matched.

The firmware on the T48 reads 00.1.32. My old notes said 00.1.03 because I'd updated it in September and the notes were stale. I checked the programmer's own output instead of trusting either.

## The runbook that would have burned the wrong chip

GATBOX has burn-safety rules now, and a written runbook for this job. I read it carefully, and I stopped at one part.

The runbook was written for MAME's stock `sonic` set. It said to burn MAME's stock IC17 image and to expect IC8 to match the stock IC8. But this board is a conversion with the protection module removed. Its chips are not the stock ones. Burning the stock image would not have carried my fix, and it would not have suited a board without the protection module.

It would have worked as far as the software was concerned. The burn gate checked the image against the stock hash, and the stock file would have passed. The gate was working. It was checking against the wrong thing.

The fix was in the data, not the code. The IC17 profile now expects the SHA-256 of the repaired image instead of MAME's stock ROM, and the byte order comes from the IC8 read. A tool that refuses to burn anything that doesn't match is only as good as what you tell it to match.

## IC9

The original IC9 (EPR-15780C, a TI TMS27C020) has a pin broken off, so I didn't try to read it. I burned a new chip from the known-good image, which matches MAME's list for that ROM. That's the right image for this board: the conversion leaves IC9 stock and only changes IC8 and IC17.

*Update: the pin turned out to be just bent up, not broken off, and we were able to save the original IC9. It was the one in the board for the test in [part 3](/repairs/segasonic-ic17-part-3-the-board-test/).*

The tool did, in order: the profile check, a blank check of the new AMD AM27C020, a check that the chip read all 0xFF, the write, minipro's verify, and two read-backs. All passed, and both read-backs equalled the image hash. I then reseated the chip and read it again, and it matched again.

## IC17

Same sequence, on the new AMD AM27C1024-150DC: blank check, all-0xFF check, write, verify, two read-backs equal to the frozen image hash. Then I reseated it and read it back once more, and it matched the image hash:

```
SHA-256  2850d4f23d0ade3104a7a82e3b412752f7d542f190e52816b4d42a54818c1a2b
CRC32    82B00210
size     131072 bytes
```

If you end up with the same conversion and the same patch, that's the number to compare against. The game's own ROM self-test expects the CRC value CC74 for this chip, which the two compensation bytes at the end of the file are there to hit.

### The voltage question

minipro programs both AMD parts at VPP 13 V and VCC 6.5 V. The chip is marked "12.75V PGM", and I don't guess at programming voltages. So I read the AMD datasheets (Am27C1024 publication 06780 Rev I, Am27C020 publication 11507 Rev J).

- Both say programming is at VPP = 12.75 V ± 0.25 V, so 12.5 to 13.0 V. minipro's 13 V is inside that, at the top edge, and 0.5 V under the 13.5 V absolute maximum.
- Both say the programming pass runs at VCC = 6.25 V. minipro uses 6.5 V. I could not find a tolerance for that value in the text I could read. The datasheets point to a DC programming characteristics table that isn't in them. It's under the 7.0 V absolute maximum.

I couldn't settle that second number. The same settings burned and verified IC9 and an earlier chip on the same programmer, so I went ahead, and I'm saying so here. The reseated read-backs and the board tests are what show it worked.

## A labelling slip

My first reseated read-back of the new IC9 was labelled with IC17's name. It passed, but it was archived as `EPR-15787C_...` with IC9's contents in it, right beside the real IC17 original. The hash in the filename is what tells them apart. The archive is write-protected, so I couldn't rename it. I used a different label for the IC17 read-back. My label maker couldn't fit the socket, hash and date on one label, so each burned chip is labelled with what's on it (IC17-FIXUP-A-V1, EPR-15780C), the originals are marked DO NOT BURN, and the hashes live in the run records.

The same thing happened to this board once before: IC8 and IC17 got transposed between read attempts. That's why the hashes in the run records matter more than the labels.

I took no photos of the chips in their sockets before they were pulled, so for socket-of-origin I'm relying on my own memory and the silkscreen. Next time, photograph first.

## What I haven't done

- I haven't fitted the new chips or powered the board.
- I haven't made a spare copy of IC8. The blank chips I had were not blank, and they're in the UV eraser.
- I haven't tested the repair on hardware at all. The emulator says it works. A real board has to say so too.

## How this was done, and who helped

I did the physical work and made the decisions. Claude Code helped with the analysis and kept the log, and almost every claim above traces back to a hash, a run record or a datasheet line. It's also why the stock-versus-conversion problem got caught: it checked the runbook's hashes against the files I'd read from the board before anything was copied to the programmer.

## What's next

Part 3 is the fit and the test: orientation checks, a dim-bulb tester on the first power-on if I have one, then three cold power-ons, a full game from boot through credits and name entry, repeated successful and failed escapes without resets, continues, and extended play. Anything that fails gets recorded before I clear it, and the original IC17 goes back in.
