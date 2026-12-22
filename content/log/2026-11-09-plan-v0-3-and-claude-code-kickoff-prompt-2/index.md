+++
title = "Plan v0.3 and Claude Code kickoff prompt"
date = 2026-11-09
projects = ["simulator"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Arcade cabinet simulator planning" (2026-11-09).*
- Had Claude write "Arcade Cabinet Simulator, Plan v0.3 + Claude Code Kickoff" as a Claude doc, to be exported and committed as `docs/PLAN_v3.md`. The kickoff prompt tells Claude Code to tag current main `legacy-tauri`, do Stage 0 and Stage 1, then stop and report; start each stage in plan mode; stop after about two hours on a blocked spike.
- Core rule: a fault counts only when a headless test shows it changes the running game's output (frame hash, RAM, audio or input) and matches the expected symptom. Every fault carries a tier: A (applied to an emulated bus or device), B (hand-authored effect such as a CRT shader), C (cosmetic).
- Fault engine moves into the MAME plugin at the emulated interfaces: `data_bit_stuck`, `addr_line_stuck`, `cs_dead`/`cs_stuck`, `ram_cell_stuck` (replaces `stuck_byte`), `rom_bit_flip`/`rom_dead`, `reg_read_override`, `irq_missing`/`irq_stuck`/`clock_scale`, `input_*`, `sync_timing`, `video_channel_stuck`, `power_rail_scale`, `audio_*`, `crt_*`. Physical faults (refdes, pin, type) lower to primitives through a pin map in the pack. Netlists become the net map and the source for lowering.
- App: native Godot 4.7 app for Windows and Linux. Game frames go to a texture on the 3D monitor mesh; CRT effects become Godot shaders; MAME runs as a child process; Sim Control Protocol v1 replaces Flask. Frame transport is picked by a Stage 2 spike against 60 fps, under 8 ms added latency and under 15% CPU on Windows. Candidates: frames over the socket, a small C++ shared-memory or pipe patch, or libretro's MAME core in-process. MAME version pinned.
- Cabinet pack per game: `pack.toml`, `parts.yaml`, `board/`, `model/cabinet.glb` (node names equal part IDs), `faults/`, `scenarios/`, `tests/`, `SOURCES.md`. A `cabsim` CLI scaffolds, validates and tests packs. No ROMs, manuals or schematic scans in the repo.
- Golden symptoms: 32V sync line stuck (sliced screen), bad ROM (no boot), failing POKEY (mushrooms on one side). The POKEY case is a hypothesis (random-number register reads) to check against the game source before building it.
- Stages: 0 truth audit and cleanup; 1 fault engine on Centipede (at least 10 Tier A faults, each with an effect test); 2 native shell spike; 3 cabinet pack v1; 4 3D cabinet slice; 5 training loop; 6 a second game added by someone else. Not scheduled: harness faults, a PSU rail model, a live netlist sync generator, audio into Godot, intermittent and thermal faults, parity checks against a real cabinet.
- Retired: Xvfb, the MJPEG stream, Flask, the PyInstaller sidecar and the Tauri WebView.
- Nothing decided on record. I asked for the plan and prompt to hand to Claude Code; whether v0.3 was adopted isn't recorded. The doc's six open questions (licenses, schematic handling, second game, a Windows test machine, golden-symptom captures, monorepo or split) were still unchecked when I looked on 2026-12-14.
- Next: Stage 0 and Stage 1 in Claude Code. No result recorded.
- Checked 2026-12-14: the plan called Godot 4.7.1 the current stable, but 4.7.2 shipped on 2026-08-18, before this chat. Godot 4.8 went stable on 2026-12-10. The repo now pins MAME 0.289 (commit dated 2026-12-13), and mamedev.org lists 0.289 (31 Jul 2026) as its newest release.
