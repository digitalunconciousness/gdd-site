+++
title = "Faults in the netlist test harness"
draft = true
+++
The pin faults in the simulator's fault map (`boards/centipede/fault_map.json`): ten, all on the
timing chain and the address decoder, each a stuck-high, stuck-low or open pin.

**None of these reach the running game yet.** MAME's Centipede driver doesn't use the netlist
solver, so these faults run only in the simulator's standalone netlist test harness. The symptoms
below are what that harness models, not what a running Centipede shows. Plan v0.3 moves faults into
the running game, each proven by a test; this page changes when that happens.

The names here (CLK, H_LO, H_HI, V_LO, ADDR_CTR) are the simulator's names for the counters and
signals, not the part numbers printed on a real Centipede board.

No real repair in the [repair log](/repairs/) has shown one of these symptoms yet. When one does,
it gets linked from its row.

| Signal | Part of the board | What the screen does | Probe first |
|---|---|---|---|
| CLK_Q | timing chain | Every counter freezes or loses its rising edges: all sync is gone, and the picture rolls or goes blank | the master clock at CLK, pin Q |
| H_CARRY_LO | timing chain | H_HI and V_LO never start counting: no sync at all | H_LO's carry out (RC) |
| H_CARRY_HI | timing chain | Stuck low or open: V_LO never counts, VSYNC never fires, the picture collapses vertically. Stuck high: VSYNC fires too often and the picture rolls | H_HI's carry out (RC) |
| HSYNC_DEC_A | timing chain | Stuck high: a wider HSYNC pulse, ghosting. Stuck low or open: HSYNC never fires, the picture collapses horizontally | H_HI bit 3 (QD) into the HSYNC NAND |
| HSYNC_DEC_B | timing chain | The same as HSYNC_DEC_A, on the NAND's second input | H_HI bit 2 (QC) |
| HSYNC_DEC_C | timing chain | The same, on the NAND's third input | H_HI bit 1 (QB) |
| VSYNC_DEC_A | timing chain | Stuck low or open: no VSYNC, vertical collapse. Stuck high: VSYNC fires at the next bit's rate, the picture rolls | V_LO bit 3 (QD) into the VSYNC NAND |
| VSYNC_DEC_B | timing chain | The same as VSYNC_DEC_A, on the NAND's second input | V_LO bit 2 (QC) |
| ADDR_A0 | address decoder | Chip selects for A0 and A2 alias: the ROM and the POKEY answer at the wrong addresses | address bit A0 (ADDR_CTR, QA) |
| ADDR_A1 | address decoder | Chip selects for A1 and A3 alias: RAM and the EAROM answer at the wrong addresses | address bit A1 (ADDR_CTR, QB) |
