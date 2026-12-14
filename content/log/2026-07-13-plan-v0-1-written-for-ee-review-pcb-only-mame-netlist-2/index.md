+++
title = "Plan v0.1 written for EE review (PCB-only, MAME netlist)"
date = 2026-07-13
projects = ["simulator"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Arcade board fault simulation program" (2026-07-13).*
*Dated from the chat's last update.*
- Took the question to a bigger model: upload or build a schematic, run the ROM, break a pin (my example: E7 pin 7 disconnected) and see it in gameplay. I can code it and may have an EE to help.
- Feasibility read (Claude): don't write a circuit simulator. Build on MAME's netlist engine (`src/lib/netlist`), which converts KiCad netlists with `nltool -c convert` (KiCad `.cir` in, MAME netlist `.cpp` out) and has a `MAME.kib` symbol library. The chat stated MAME already netlists Centipede's audio board. Rough scope: 6 to 18 months of evenings for one board; any-board support is multi-year.
- Had Claude write `arcade_fault_simulator_plan.md`, "Project Plan v0.1", stamped April 2026. Three decoupled parts: MAME built from source with a patch set, a Lua control bridge (JSON over TCP), and a separate web or Electron UI.
- Fault device sketch: a `FAULT_BUFFER` netlist device on every instrumented pin, MODE 0 normal, 1 stuck high, 2 stuck low, 3 open (hi-Z). `FAULT_SHORT` only between physically adjacent pins. A Python preprocessor rewrites the `NET_C(...)` lines and emits a `.manifest.json` mapping (refdes, pin) to fault device. Bridge ops: `inject`, `clear`, `probe`, `list_faults`.
- v1 netlist targets: A, sync generator (sheets 4-5, 74161 counter chain), 2-4 weekends. B, address decoder (sheet 2, 74139/74138), 2 weekends. C, working RAM (sheet 3, the 2114s, address mux, bus buffers), 3-4 weekends. The 6502, POKEY and the Atari motion-object and playfield generators stay functional and get faulted at their bus pins. Sheet numbers are as the chat gave them, not checked against the schematic set.
- Phases 0-5, about 6-9 months of evenings. Tests: the instrumented build must play the same as upstream with every fault at NORMAL; golden screenshots in attract mode; 5-10 cataloged symptoms per target.
- Biggest risk named: whether the solver tolerates thousands of inserted buffers. Fallback: hand-instrument only the pins that matter.
- Five review questions for the EE: fault primitives, realism of clean digital faults, the real fault distribution (caps and RAM vs pin faults), the custom-chip strategy, and what's missing.
- DECIDED (from the project doc): build on MAME's netlist library rather than write a simulator. v1 goals: sync generator, address decoder and main RAM; stuck-at-0, stuck-at-1, pin-open and pin-to-pin short; click a chip or pin to fault it, live probe on any net. v1 non-goals: any-board support, analog fault realism, gate-level 6502 or POKEY. v0.1 sent to my EE collaborator.
- NEXT: Phase 0 (build MAME from source, run Centipede, read the netlist code) and the EE review. No result recorded.
