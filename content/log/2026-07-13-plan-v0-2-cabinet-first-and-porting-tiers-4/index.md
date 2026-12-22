+++
title = "Plan v0.2 (cabinet-first) and porting tiers"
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
- Had Claude write `arcade_cabinet_fault_simulator_plan.md`, "Project Plan v0.2", also stamped April 2026. Same three-layer split. The bus is probably JSON or msgpack over TCP hosted Lua-side, with peripheral models in a Python or Node process; final choice after Phase 1 timing.
- Effort per component: PSU about 2 weekends; CRT 4-8; trackball 1-2; coin mech, buttons, lights, audio and harness 3-5 combined; 20-30 training scenarios for v1.
- Phases 0-7: MAME bring-up; FAULT_BUFFER and preprocessor; sync generator; bus and Lua bridge with a minimal UI; PSU and simple peripherals; address decoder and RAM; CRT, trackball and audio; cabinet UI and training mode. PCB-only demo at the end of Phase 2 (about 10 weeks), usable cabinet at the end of Phase 4 (about 6 months).
- Porting tiers, evening time per title: Tier 1 same-era Atari (Asteroids, Tempest, Missile Command and similar) 2-4 months; Tier 2 other 8-bit 3-6 months; Tier 3 JAMMA-era 4-8 months; Tier 4 mid-90s 32-bit (Area 51) 6-12 months on top of Centipede; Tier 5 late-90s 3D out of scope.
- Area 51 / CoJag as the plan states it: 68EC020 (or a 33 MHz R3000 on later boards) plus the Jaguar Tom and Jerry ASICs, 4 MB RAM, 64-bit ROM bus. Gate-level netlisting isn't realistic, so faults go at the CPU, custom-chip, RAM, HDD and lightgun interfaces. The built-in self-test reports DRAM failures by bank and bit. A documented case had a bad solder joint on a GAL dropping /UCAS to one DRAM bank (Raymond Jett's CoJag troubleshooting guide). Lightgun timing is coupled to the monitor. These hardware details came from a web search in the chat, not a manual.
- Seven review questions, adding PSU modeling depth, CRT fault categories and lightgun honesty.
- Decided: Centipede first. No decision recorded on a second cabinet; Area 51 was a question, not a choice.
- Next: EE review of the seven questions. No result recorded.
