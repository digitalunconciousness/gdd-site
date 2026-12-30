+++
title = "SegaSonic the Hedgehog, IC17: a missing store instruction, a ROM checksum, and a repair I haven't burned yet"
date = 2026-12-16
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
chips = ["27C1024"]
safety = []
symptom = "On the machine, the game freezes on the frame it was rendering when it failed. In emulation of the conversion, the cause shows up after the ending or a failed escape: the next game does not start normally, it enters the ending-level state and the game script goes off the rails."
root_cause = "The conversion's replacement code never clears the cleared-levels counter at new game. The original code did."
fix = "One instruction restored in IC17. 20 bytes change in total: 18 inside a 20 byte code window, plus 2 checksum compensation bytes at the end of the chip so the game's own ROM self-test still passes. Status: **programmed on Dec 17; on Dec 21 the board ran a normal new game after an ending. Full acceptance still to do.**"
next_tech = "If you are working on a protection-removed conversion, check that every piece of original startup code the protection chip used to cover still exists. Then check the ROM self-test checksum before you burn anything."
tools = ["MAME 0.289 (locally built variant)", "MAME debugger", "Python", "minipro", "XGecu T48", "GATBOX"]
related = ["repairs/segasonic-ic17-part-2-the-burn", "repairs/segasonic-ic17-part-3-the-board-test"]
[[parts]]
ref = "IC17"
part = "787C"
note = "Replaced with a programmed spare. Part 2 has the chip used."
[[parts]]
ref = "IC8"
part = "786C"
note = "Stays original."
+++

**Part 1. Status: diagnosed, repair built, verified in emulation. Not yet tested on the board.**
Part 2 is the chip burning. Part 3 goes up after the board has been through acceptance.

**Want to fix your own board? The patch file and the steps are in [the how-to](/repairs/segasonic-ic17-how-to/).**

*Update, Dec 28: after a week on, the board got its first full clear, and the new game after the good ending started with no freeze. [Part 3](/repairs/segasonic-ic17-part-3-the-board-test/) has it. A public test comes before we call it fixed.*

*Update, Dec 21: the board runs with the repaired IC17, and the new game after an ending started normally on the first try. The full acceptance tests are still to do. [Part 2](/repairs/segasonic-ic17-part-2-the-burn/) has the details. The rest of this page is as written on Dec 16.*

## Why I'm writing this up before it works

The board belongs to a bar, and the owner has OK'd me writing it up. I'm not naming the place.

Most repair logs show the finished result. This one is a record of how I got to a repair I believe in, and how I am being careful about the step where it could go wrong on real hardware. The board work has not happened yet. I'd rather write down what I know, what I only think I know, and what I haven't tested, than have the later write-up quietly forget the doubtful parts.

## The board and the conversion

This is a System 32 SegaSonic board. The board I'm working on runs a conversion: the original protection-dependent setup has been replaced, with replacement EPROMs in the IC8 and IC17 sockets. The socket labels matter here, because 786C is IC8 and 787C is IC17, and it is easy to swap them. My earlier notes record that as a hazard, so it is the first thing I will check against the physical labels and photograph before touching anything.

## The bug

The game keeps a counter of how many levels you've cleared. A new game is supposed to reset it to zero. In the original code, that happens right at startup:

```
006F0: mov.w #0,R0
006F3: mov.h R0,65C4[R25]      ; cleared levels = 0
006F8: mov.b #6,65D3[R25]
```

R25 is 208000 in this code, so the counter lives at 20E5C4.

In the conversion, the instruction at 006F3 has been replaced with a call out to a small routine at 1F600 in IC17. That routine does the other things the original startup did (sets the current level from a table, stores a 6 at 65D3), but it never writes the counter. So the counter is never cleared.

What that does, as observed in emulation:

1. You finish the game. The counter reads 14 (0x0E).
2. A new game starts. The counter is still 14.
3. The level logic increments it to 15, clamps it back to 14, and selects the ending level instead of the first stage.
4. The game feeds bytes that are actually executable code into the script interpreter as if they were script commands, and the interpreter runs off into garbage.

A failed escape does the same thing with a smaller number, because whatever count you reached is still there when the next game begins.

On the real machine the symptom is a freeze: the picture stops on whatever frame it was drawing when the game failed. The emulator's failure chain is consistent with that, but I haven't instrumented the board's RAM to watch the counter, so I'm calling it consistent, not proven. Part 3 will say whether the freeze is gone.

## How I found it, including the wrong turns

I started from a capture of the bad state. The script interpreter hit an invalid token (84) at PC 99881. I walked the stack and the pointer chain back to a script table entry, and found that decoding the code bytes as script commands reproduced the register values I had captured exactly. That told me the interpreter was being pointed at code, not script.

I had two wrong ideas on the way, and both are written down in my notes so I don't revisit them:

- **"Fixup B replaced a store with the wrong value."** I checked the local Rev.C images and ruled it out. The second fixup is not the cause.
- **A specific table index as the source of the bad pointer.** It was disproved by the live capture and is marked "do not reuse" in my report.

There was also a second failure path. In some runs a script write at 99912 overwrote a callback pointer at 20F27C with 00FF. The next interrupt then jumped through it, landed at FF00FF, and eventually executed an operand byte as an opcode. MAME then crashed in the debugger cleanup, which is a separate emulator problem and not the arcade board's defect.

## The confounder: emulated protection hid the problem

My first tests used MAME's stock `sonic` driver, and that driver simulates the protection device. The simulated protection write handler clears some game RAM fields as a side effect of the counter write. That means the stock driver was quietly doing some of the cleanup the conversion needs, and a repair that looked fine there might not be fine on a real board.

So I built a local MAME 0.289 variant with only that simulated handler removed. To check that it did what I thought, I seeded some RAM fields with known values and wrote the counter. Stock MAME replaced the seeded fields. My variant left them alone. Both probe runs exited cleanly.

Then I ran the unmodified conversion as a negative control on that build, in normal play with no stage-select shortcut. My first attempt used a shortcut and showed missing stage events, so I did not trust it. The clean repeat reproduced the failure: full successful game, new game, counter retained at 14, ending state selected, callback overwrite attempted.

That A/B comparison, same binary and same play style, is what I think makes the diagnosis solid. It is still emulation.

## The fix

The repair puts the original store back at the start of the routine, then keeps what the routine already did:

```
1F600: mov.h R0,65C4[R25]            ; the restored original store
1F605: mov.h 7500[R25],706E[R25]     ; existing: current level from table
1F60D: mov.b #6,65D3[R25]            ; existing: byte 6 store
1F613: rsr
```

R0 is already zero at that point because the original 006F0 instruction sets it just before the call. The new first instruction uses five bytes, which come out of erased space after the routine. The second fixup, the level tables, and both call sites are untouched.

In the file that is a 20 byte window, of which 18 bytes differ. The 2 checksum bytes below bring the total to 20 changed bytes. The patch file is out, so other techs with the same conversion can fix their boards. It has no ROM in it: you apply it to a dump of your own IC17. The raw hex bytes of the window are not listed in this entry.

## The part I almost missed: the game checks its own ROM

SegaSonic's self-test calculates a checksum over each program ROM and compares it with an expected value. If I changed 20 bytes in IC17 and did nothing else, the self-test would fail, and a board that fails self-test is a worse repair than one with the original bug.

I reproduced the checksum routine from the V60 code instead of guessing at it. It seeds a 32-bit register with DEBDEB00, folds in each byte with eight shift-and-XOR steps using 10210000, does eight more shifts at the end, and uses the upper 16 bits. Running that against the stock chips gave the values the game expects (3C5C for IC17, 7124 for IC8). The conversion's expected IC17 value, CC74, is stored in IC8's data, which is why the conversion's IC8 already differs from stock.

So the target is CC74, and the cleanest way to hit it without touching IC8 is two bytes at the very end of IC17, in space that was erased (FF FF). Those two bytes, together with the code window, give CC74. That makes 20 changed bytes in IC17 (18 in the code window, 2 at the end), IC8 stays original, and I verified that a dump with the change undone hashes back to the original chip.

I tested the checks both ways. The original self-test routine, run in the emulator, accepts the compensated image. It rejects an image with the code fix but no compensation, and it rejects a deliberately damaged copy. A checksum that passes everything isn't a test, so those two controls mattered to me.

## Proving it without a board

The final image, the same file that would be burned, was loaded into every IC17 mirror in the emulator and compared byte for byte against both the region and the CPU mapping, with IC8 checked unchanged. Then I played it, in one fresh session with the protection-free build:

- A full normal game, win, then a new game.
- A failed escape, then a new game.
- An ordinary game over, then a new game.

The counter was cleared on every start, including the first: 0 to 0 at startup, then 14 to 0 after the win, 13 to 0 after the failed escape, and 3 to 0 after the game over. Every new game went through the normal startup sequence. There were no invalid tokens, no callback writes, no reset or checksum guard failures.

What this does not show: it is one session, not three cold boots. I did not count continues. It is MAME, not a V60 on a real board with real RAM timing. I'm not claiming reliability from it.

## My bench rules for the board work

These are my own rules for this job, written before touching anything. They are not general safety advice, so check your own setup before following them:

1. Power off, unplug and verify unpowered with a meter before handling chips. No hot-swapping.
2. Photograph the board, socket labels, chip markings and orientation first. Stop if 786C and 787C do not match IC8 and IC17.
3. Read the original IC17 twice and require both reads to hash to the baseline. A different baseline means stop, not "patch it anyway". I'm also reading IC8 twice for the records.
4. Keep the original chips unchanged. Never erase or program them. Keep the original IC17 in a labelled rollback bag.
5. No programming until I've seen the device profile (part, package, adapter, pinout, file ordering) and the image identity written out, and I've said go.
6. Blank-check the spare, program, verify, reseat, read back. The full readback has to match the image hash.
7. Don't touch the programmer firmware and don't guess programming voltages.
8. First power-on with a dim-bulb tester in the mains path if I have one.

Acceptance is long on purpose: three independent cold power-ons, one full game from power-on through credits and name entry with no shortcut, then a real new game, three successful and two failed escape cycles in one continuous session with no resets, ordinary continue and declined-continue, and another cold session with extended play. I'll record video with timestamps and check the display for corruption. Any ROM test error, wrong first stage, missing scripted event, freeze, reset or display, input or audio regression is a stop. I record it before clearing anything, then power down and put the original IC17 back.

## How this was done, and who helped

I did the physical work and made the decisions. The analysis was done with Claude Code (Anthropic's coding agent) helping: reading the disassembly, building the instrumented emulator, writing the checksum tooling and the tests, and keeping the run log. I set the rules for the physical phase, and it checks what I tell it against hashes and records instead of trusting either of us. Every claim in this entry traces back to a log, a hash or a test, and the ones that don't are marked as unknowns.

## GATBOX and the burn

The programmer is an XGecu T48 driven through GATBOX, my Raspberry Pi 5 bench deck, which I'm building in public. Burn-safety rules went into its dump tool today: the T48 firmware is pinned, minipro is only given the options the tool needs so it can't update firmware or erase a chip, a burn is refused unless it matches an approved profile and image hash, and every job gets a run folder with its hashes and the bench notes. Two things in that profile are deliberately blank until I've read the original chip: the adapter and the byte order. They come from the dump, not from my guess.

The dump of the original IC17 and the burn of the spare will both be done on GATBOX.

## What I don't know yet

- Whether the board reproduces the bug the way the emulator does.
- Whether my spare chips are the part I think they are. Earlier spare stock was AM27C1024-150DC, and I'm not assuming the new ones match until I've read the markings.
- Whether IC8 on the board is the original conversion chip I expect.
- Anything about the board's behaviour after programming. That's part 3.

## For the next tech

If you are repairing a conversion that removed a protection device, the bug may be a startup instruction that the protection chip used to cover, not a bad ROM. Compare the original startup code with what the conversion calls, line by line. And before you burn any patched ROM for a game that checks itself, find out how the self-test checksum works and whether it's stored in a different chip.
