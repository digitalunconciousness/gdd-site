+++
title = "Repo review: most faults never reached the running game"
date = 2026-11-09
projects = ["simulator"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Arcade cabinet simulator planning" (2026-11-09).*
- Came back after about 6 months. I'd been spinning my wheels with the previous agent, and the injected faults never really did anything to the game. Asked for a plan from where the repo actually stands. Nothing was run; this comes from the repo's wiki, README and notes, and two pages didn't load.
- Wiki marks Phases 0-9 complete: fault buffer, sync generator, address decoder, cell-level bad RAM, PSU/CRT/trackball/audio models, board inspector, training mode. Phase 10 (3D digital twin) was next. 11 fault targets exist.
- Phase 9 desktop app: Tauri starts a hidden Xvfb display, launches MAME, starts a PyInstaller Flask sidecar and shows an MJPEG stream in a WebView. Linux only.
- Root cause, per the repo's Phase 3.5 notes: Centipede doesn't use MAME's netlist solver, so hooking a netlist into `centiped` was deferred. The `FAULT_BUFFER` pin faults (sync generator, address decoder) and `BAD_RAM_CELL` only ran in standalone `nltool` harnesses. The UI could show a changed waveform while the game played on untouched.
- What did reach the game: `stuck_byte` (a Lua plugin command that arms a stuck RAM cell). `set_crt_fault` is a visual overlay with no effect on game logic. PSU, trackball, audio and coin models: unverified.
- Also found: the MAME plugin reported 0.287; root-level `run_*.json` and `run_status*.json`, `GEMINI.md`, `graphify-out/`, and a README still calling `ui/` a placeholder.
- Corrects the 2026-07-13 entries: the July plans assumed MAME already runs part of Centipede (the audio board) as a netlist, and that faults would go in through the netlist. Checked 2026-12-14: the visible part of MAME's `centiped.cpp` uses POKEY for sound and has no netlist references. The machine-config section didn't load, so that check is partial.
- Decided: Windows is required, not just Linux. Move off the web-page-in-an-app wrapper to an all-in-one app that launches like a game. Build it so other people can contribute other games' cabinets, since a whole machine is too much time for me alone. Long term: a full 3D model with boards and wires, and simulated troubleshooting and repairs that show their effect on the game.
- Next: a plan and a kickoff prompt for Claude Code.
