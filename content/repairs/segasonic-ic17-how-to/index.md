+++
title = "SegaSonic the Hedgehog, IC17: how to install the new-game patch"
date = 2026-12-29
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
safety = ["mains"]
symptom = "After an ending, the next game starts on an incorrect level, or the game freezes."
root_cause = "The converted program does not set the count of completed levels to zero when a new game starts."
fix = "Program a new 27C1024 chip with the patched file and install it in the IC17 socket. Status: **the patched chip operates in our board. The public test is not completed.**"
next_tech = "Before you program a chip, compare the hash of your IC17 dump with Table 1. The patch is only for the converted program."
tools = ["XGecu T48", "minipro 0.7.4", "GATBOX (Raspberry Pi 5)", "Rom Patcher JS", "MAME 0.289"]
related = ["repairs/segasonic-ic17-part-1-the-diagnosis", "repairs/segasonic-ic17-part-2-the-burn"]
[[parts]]
ref = "IC17"
part = "27C1024"
note = "One new chip, 40 pins, 16 bits. We used an AMD AM27C1024-150DC. Keep the original chip as a backup."
[[parts]]
ref = "IC8"
part = "786C"
note = "No change. Install the original chip again."
[[sources]]
title = "The patch file: segasonic-ic17-fix, release v1, on GitHub"
url = "https://github.com/digitalunconciousness/segasonic-ic17-fix/releases/tag/v1"
[[sources]]
title = "Rom Patcher JS, by Marc Robledo"
url = "https://www.marcrobledo.com/RomPatcher.js/"
+++

This page tells you how to install the new-game patch in a SegaSonic the Hedgehog board. The patch changes 20 bytes in one chip, IC17.

**The patch file is on GitHub: [segasonic-ic17-fix, release v1](https://github.com/digitalunconciousness/segasonic-ic17-fix/releases/tag/v1).** We do not supply ROM files. You make the patched file from the dump of your own IC17.

[Part 1](/repairs/segasonic-ic17-part-1-the-diagnosis/) tells you why the problem occurs. [Part 2](/repairs/segasonic-ic17-part-2-the-burn/) tells you how we programmed our chip.

The procedure has seven parts:

- [1. Remove IC8 and IC17](#1-remove-ic8-and-ic17)
- [2. Read the two chips](#2-read-the-two-chips)
- [3. Apply the patch](#3-apply-the-patch)
- [4. Program the new chip](#4-program-the-new-chip)
- [5. Make sure that the new chip is correct](#5-make-sure-that-the-new-chip-is-correct)
- [6. Install the new chip](#6-install-the-new-chip)
- [7. Do a test of the board](#7-do-a-test-of-the-board)

## Boards for this patch

Use this patch only on a converted board. A converted board does not have the FD1149 protection chip, and its IC8 and IC17 contain the converted program.

The label on a chip does not show you if the program is converted. Our chips had labels with Sega part numbers, but they contained the converted program. The hash of the dump gives you the answer.

We installed this patch in one board, a Japan Rev.C. We played to the good ending one time and to the bad ending three times. We also had a small number of game overs. After each of these, the new game started at level 1 and did not freeze.

## Words on this page

| Word | Definition |
|---|---|
| Dump | A file that contains the data from a chip. |
| Hash | A number that a program calculates from a file. If two files have the same SHA-256 hash, the files are the same. |
| Program a chip | To write a file into a chip. Many people say "burn a chip". |
| Blank chip | A chip that does not contain a program. Each byte is FF. |
| Read-back | A file that you read from the new chip after you program it. |

## Necessary items

| Tool or material | Use |
|---|---|
| Programmer for 40-pin 27C1024 chips | To read and program the chips. We used an XGecu T48 with minipro 0.7.4. An adapter was not necessary. |
| Computer with a web browser | To apply the patch and calculate the hashes. |
| Chip extraction tool | To remove the chips from their sockets. |
| Multimeter | To make sure that the board has no voltage. |
| ESD wrist strap and ESD mat | To prevent damage from static electricity. |
| Camera | To record the position of each chip. |
| One 27C1024 chip | The new IC17. It has 40 pins and 16 bits. We used an AMD AM27C1024-150DC. |
| UV eraser | Necessary only if the new chip is not blank. |
| One opaque label | To put on the window of the new chip. |
| One ESD bag | To keep the original IC17. |

You also use three files:

- The patch file, `segasonic-ic17-fixup-a-v1.bps`. Its size is 52 bytes.
- The dump of your IC17. You make this file in the procedure.
- The dump of your IC8. You make this file to make sure that your board is correct for the patch.

## 1. Remove IC8 and IC17

**WARNING: Disconnect the cabinet from the wall outlet before you touch the board. Mains voltage can cause death or injury.**

**WARNING: Do not touch the monitor or its wires. The monitor tube can hold a dangerous charge after the power is off.**

**CAUTION: Put on an ESD wrist strap before you touch a chip. Static electricity can cause damage to the chips.**

1. Set the power switch of the cabinet to OFF.
2. Disconnect the cabinet from the wall outlet.
3. Use the multimeter to make sure that the board has no voltage.
4. Find IC8 and IC17. The board shows the name of each chip near its socket.
5. Photograph the two chips in their sockets. Make sure that the photograph shows the labels and the notches.
6. Write `IC8` and `IC17` on two small labels. Put the correct label on each chip.
7. Lift one end of IC17 a small distance with the extraction tool. Then lift the other end the same distance.
8. Do step 7 again until the chip comes out of the socket.
9. Do steps 7 and 8 again for IC8.
10. Examine the pins of the two chips. If a pin is bent, carefully make it straight.

The two chips have the same size, and each chip can go into the incorrect socket. This occurred one time with our chips. The labels and the photograph prevent this.

## 2. Read the two chips

1. Put the original IC17 in the programmer. Obey the programmer instructions for the position of the chip.
2. Select the device name of your chip. Our original chips are ST chips, and the name in minipro is `M27C1024@DIP40`.
3. Read the chip to a file with the name `ic17-read1.bin`.
4. Remove the chip from the programmer. Then put it in the programmer again.
5. Read the chip to a second file with the name `ic17-read2.bin`.
6. Calculate the SHA-256 hash of each file. Refer to [How to calculate a hash](#how-to-calculate-a-hash).
7. Make sure that the two files have the same hash.
8. Make sure that this hash is the same as the IC17 hash in Table 1.
9. Do steps 1 to 8 again for IC8. Use the names `ic8-read1.bin` and `ic8-read2.bin`, and the IC8 hash.
10. Keep a copy of the four files in a safe location.

If a hash is different from Table 1, do not apply the patch. Refer to Table 2.

**Table 1: The correct dumps before the patch.** The size of each file is 131072 bytes.

| Hash | Original IC17 | IC8 |
|---|---|---|
| CRC32 | `CA8A12CF` | `FC4B7A25` |
| MD5 | `0ce22af38935c042b796270a50945dd4` | `84f6da4c3b3362f4c7e2f6b55f5424e9` |
| SHA-1 | `9171a01adbd0154c581ba1a65be51d85418f9781` | `9449a728173ee2ba3648e80f6eab9961a123a735` |
| SHA-256 | `7c6eb3acd5f821829877ae5ad229f9469c00e125a95179296d801f01dd2a190b` | `a2933f98d4869b349ec813af9c07646c614bb5ab429bf81f80aa5c40476e09ea` |

**Table 2: Other results for the IC17 dump.**

| CRC32 of the dump | Cause and correction |
|---|---|
| `E351F984` | The dump is correct, but the two bytes in each pair are in the opposite order. Change the byte order of the dump before you apply the patch. Change the byte order of the patched file before you program the chip. |
| `FC4B7A25` | This is the dump of IC8. Read the other chip. |
| `25E3C27E` | This is the original Sega program. Stop. This patch is not for your board. |
| `154803CC` | Each byte in the dump is FF. The programmer did not read the data, or the chip is blank. Make sure that the chip is correctly in the programmer. Read the chip again. |
| A different result each time | It is possible that a pin does not touch its contact correctly. Clean the pins. Read the chip again. |
| The same unknown result each time | The program is different, or the chip has damage. Stop. Do not apply the patch. |

On Linux and macOS, this command changes the byte order of a file:

```
dd if=ic17-read1.bin of=ic17-swapped.bin conv=swab
```

Then use `ic17-swapped.bin` as the dump. After you apply the patch, use the same command to change the patched file.

## 3. Apply the patch

1. Download [`segasonic-ic17-fixup-a-v1.bps`](https://github.com/digitalunconciousness/segasonic-ic17-fix/releases/download/v1/segasonic-ic17-fixup-a-v1.bps) from GitHub.
2. Open [Rom Patcher JS](https://www.marcrobledo.com/RomPatcher.js/) in a web browser.
3. For `ROM file`, select `ic17-read1.bin`.
4. Make sure that the page shows the CRC32 `ca8a12cf`.
5. For `Patch file`, select the `.bps` file.
6. Click `Apply patch`. The browser saves a new file with `(patched)` in its name.
7. For `ROM file`, select the new file. The page then shows the hashes of the new file.
8. Make sure that these hashes are the same as in Table 3.

If a hash is different, do not program the chip. Do this procedure again from step 1.

**Table 3: The correct patched file and the correct new chip.** The size of the file is 131072 bytes.

| Hash | New IC17 |
|---|---|
| CRC32 | `82B00210` |
| MD5 | `c30e130bfb959698103ab89983f57b98` |
| SHA-1 | `c71928edd48841cac601ff9d32df519a80d5b686` |
| SHA-256 | `2850d4f23d0ade3104a7a82e3b412752f7d542f190e52816b4d42a54818c1a2b` |

## 4. Program the new chip

**CAUTION: Do not erase or program the original IC17. It is your backup if the new chip does not operate correctly.**

**CAUTION: Select the device name of the new chip, not the name of the original chip. An incorrect program voltage can cause damage to the chip.**

1. Put the new chip in the programmer.
2. Select the device name of the new chip. Our new chip is an AMD chip, and the name in minipro is `AM27C1024@DIP40`.
3. Do a blank check of the chip.
4. If the chip is not blank, erase it. Refer to the instructions that follow this procedure.
5. Program the chip with the patched file. Do not change the byte order.
6. Do a verification with the programmer. minipro does this automatically after it programs a chip.

These are the minipro commands for our chips. Use the device names of your own chips.

```
# Read the original chip
minipro -p M27C1024@DIP40 -r ic17-read1.bin

# Do a blank check of the new chip
minipro -p AM27C1024@DIP40 -b

# Program the new chip and do the verification
minipro -p AM27C1024@DIP40 -w "ic17-read1 (patched).bin"

# Make the read-back
minipro -p AM27C1024@DIP40 -r ic17-new.bin
```

### If the new chip is not blank

**WARNING: Do not look at the light of the UV eraser. UV light can cause injury to your eyes and skin.**

1. Remove the label from the window of the new chip.
2. Erase the chip in the UV eraser. Obey the instructions of the eraser.
3. Do the blank check again.

## 5. Make sure that the new chip is correct

This procedure tells you if the burn was good. You remove the chip, read it again, and compare the hashes. The verification in the programmer does not do this.

1. Remove the new chip from the programmer. Then put it in the programmer again.
2. Read the chip to a file with the name `ic17-new.bin`. This is the read-back.
3. Calculate the SHA-256 hash of `ic17-new.bin`.
4. Compare this hash with Table 3.
5. If the hash is different, do not install the chip. Refer to Table 4.
6. If the hash is the same, put the opaque label on the window. Light can slowly erase the chip.
7. Write `IC17 patch v1`, the date and `82B00210` on the label.

If the SHA-256 hash is the same, the new chip contains the same data as our chip.

**Table 4: The CRC32 of the read-back.**

| CRC32 of the read-back | Result and correction |
|---|---|
| `82B00210` | The new chip is correct. Install the chip. |
| `CA8A12CF` | The chip contains the program without the patch. Erase the chip. Program it with the patched file. |
| `84D29408` | The two bytes in each pair are in the opposite order. Make sure that the programmer does not change the byte order. Erase the chip. Program it again. |
| `154803CC` | The chip is blank. Program the chip. |
| A different value | The data is not correct. Read the chip again. If the result is the same, erase the chip and program it again. |

If your first dump was `E351F984`, your programmer reads the bytes in the opposite order. For this programmer, `84D29408` is the correct result, and you do not erase the chip.

### How to calculate a hash

| Computer | Command or tool |
|---|---|
| Windows, in PowerShell | `Get-FileHash ic17-new.bin -Algorithm SHA256` |
| macOS | `shasum -a 256 ic17-new.bin` |
| Linux | `sha256sum ic17-new.bin` |
| Web browser | Select the file as the `ROM file` in Rom Patcher JS. The page shows the CRC32, MD5 and SHA-1. |

Uppercase and lowercase letters are equal in a hash.

## 6. Install the new chip

**WARNING: Make sure that the cabinet is disconnected from the wall outlet. Mains voltage can cause death or injury.**

**CAUTION: Do not install a chip with its notch in the opposite direction. This can cause damage to the chip and the board.**

1. Put on the ESD wrist strap.
2. Hold the new chip above the IC17 socket. Turn the notch to the same direction as in your photograph.
3. Align the 40 pins with the socket.
4. Carefully push the two ends of the chip into the socket at the same time.
5. Examine the 40 pins. Make sure that each pin is in the socket and is not bent.
6. Do steps 2 to 5 again with the original IC8 and the IC8 socket.
7. Compare the board with your photograph. Make sure that each notch is in the correct direction.
8. Make sure that the new chip is in the IC17 socket and that IC8 is in the IC8 socket.
9. If you disconnected other connectors, connect them again.
10. Put the original IC17 in the ESD bag. Write `IC17 ORIGINAL, DO NOT ERASE` on the bag.

## 7. Do a test of the board

### Picture, sound and memory

1. Connect the cabinet to the wall outlet.
2. Set the power switch to ON.
3. Make sure that the monitor shows a picture and that you hear the sound.
4. Push the TEST button. The `TEST MODE` menu comes into view.
5. Push the SERVICE button until the arrow is at `MEMORY TEST`. Then push the TEST button.
6. Wait until you see `PUSH TEST BUTTON TO EXIT`. In MAME, this test is approximately 16 seconds long.
7. Make sure that each result is `GOOD`.
8. Push the TEST button. The menu comes into view again.
9. Push the SERVICE button until the arrow is at `EXIT`. Then push the TEST button.

A satisfactory result looks like this:

```
          MEMORY TEST
 (ROM)
 IC8   GOOD     IC9   GOOD
 IC17  GOOD     IC18  GOOD
 (RAM)          IC16  GOOD
 IC36  GOOD     IC37  GOOD
 ...
    PUSH TEST BUTTON TO EXIT
```

**The names IC8 and IC17 are in the opposite positions on this screen.** `IC8` on the screen is the chip in the IC17 socket. `IC17` on the screen is the chip in the IC8 socket. If you see `IC8 BAD`, examine your new chip.

We found this in MAME with a damaged copy of each file. We did not do the memory test on our board.

### The new game after an ending

The problem occurs in the game that comes after an ending. If the first game after you set the power to ON is correct, this does not show that the patch operates.

1. Play one game until its ending. You can use the good ending or the bad ending.
2. Keep the power switch at ON. Do not push the TEST button.
3. Start a new game.
4. Make sure that the game starts at level 1. After the short training area, the first level is Volcanic Vault.
5. Make sure that the game does not freeze.
6. Do this test again after a game over.

If the results are satisfactory, the procedure is completed.

## If there is a problem

1. Photograph the screen before you set the power switch to OFF.
2. Set the power switch to OFF. Then disconnect the cabinet from the wall outlet.
3. Remove the new chip from the IC17 socket.
4. Install the original IC17.
5. Do the test of the picture and the sound again.

If the problem continues with the original IC17, the new chip is not the cause.

**Table 5: Problems and causes.**

| Problem | Cause and correction |
|---|---|
| You hear the sound, but there is no picture. | It is possible that the video connector is not correctly connected. Examine the sync wire. On our cabinet, the sync connector was in the incorrect position by one pin. |
| The game does not start. | It is possible that IC8 and IC17 are in the incorrect sockets. It is also possible that a pin is bent, or that a notch is in the opposite direction. Compare the board with your photograph. |
| The memory test shows `IC8 BAD`. | The new chip in the IC17 socket is not correct. Do [procedure 5](#5-make-sure-that-the-new-chip-is-correct) again. |
| The memory test shows `IC17 BAD`. | The chip in the IC8 socket is not correct. Make sure that the original IC8 is in the IC8 socket. |
| A new game starts on an incorrect level, or it freezes. | We do not know the cause. Install the original IC17. Then send us a report. |

## Send us a report

We installed this patch in only one board, and your result will help us. Open an issue on [GitHub](https://github.com/digitalunconciousness/segasonic-ic17-fix/issues). Give the CRC32 of your IC8 and IC17 dumps and the result of each test. Do not attach ROM files.

## Credits

Apocalypse made the conversion that this patch changes. DogP found that the count of completed levels causes the problem. Claude, the AI agent of Anthropic, made the patch with us and wrote this page. We did the work on the board.
