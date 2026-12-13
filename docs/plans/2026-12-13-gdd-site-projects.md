# GDD site: projects

**GDD · 2026-12-13 · amends `docs/plans/2026-12-13-gdd-site.md`**

Written to be committed beside the plan in the public `gdd-site` repo. The plan covers GATBOX and the repair log. This adds the Arcade Cabinet Fault Simulator, the "Design" in Greybard Diagnostics and Design, as a second project with its own section and log, and decides where the other repositories go.

## Which projects go on the site

| Project | Repository | On the site |
|---|---|---|
| GATBOX | public | `/gatbox/`: overview, build guides, log (the plan, unchanged) |
| Arcade Cabinet Fault Simulator | public | `/simulator/`: overview, faults, log |
| Cabcrawl | public, AGPL-3.0 | a paragraph on `/projects/` linking its wiki |
| ArcadeTech Tracker | public, source for reference, all rights reserved | a paragraph on `/projects/` linking its wiki |
| A multicade build for the barcade | private | log and repair entries only, once the barcade agrees; the repository stays private |
| Two homelab projects (a shift-pay tracker, a media server companion) | one public, one private | not listed: not arcade work |

Cabcrawl and the tracker appear as software only. Nothing from either one's data reaches the site.

## Content model changes

- **`data/projects.toml`:** key, name, repository URL, status (active, paused, done), license line, one-paragraph summary. Keys: `gatbox`, `simulator`, `cabcrawl`, `tracker`.
- **Log entries** gain `projects = [...]`, required, at least one key from that file.
- **`data/modules.toml`:** each module names its project. Module keys stay unique across projects, and the check fails an entry whose module belongs to a project the entry doesn't list.
- **Simulator modules**, from its phases, prefixed so they never collide with GATBOX's:

  | Key | Covers | Phases |
  |---|---|---|
  | `sim-netlist` | fault devices, instrumented netlists, RAM faults | 1, 2, 5, 5.5 |
  | `sim-bus` | cabinet bus, MAME bridge | 3, 3.5 |
  | `sim-peripherals` | PSU, trackball, coin mech, audio | 4, 6 |
  | `sim-crt` | monitor models and CRT effects | 6 |
  | `sim-training` | cabinet UI, board inspector, training mode | 7, 8, 11 |
  | `sim-desktop` | the desktop app and its releases | 9 |
  | `sim-twin` | the 3D cabinet | 10 |
  | `sim-parts` | physical parts and checks against a real cabinet | 12 |

- **`projects` becomes a Hugo taxonomy.** Its list page is the Projects page (paragraphs from `data/projects.toml`), and each term page lists that project's log, with its own feed (`/projects/simulator/index.xml`).
- **Search** gains a project filter.

## The simulator section

- **Overview (`/simulator/`):** what it simulates (a Centipede cabinet: board logic as netlists inside MAME, behavioural models for the PSU, monitor, trackball, coin mech and audio), what it's for (training, and narrowing down a fault on a real cabinet), its status in words, and what the user brings: a Centipede ROM set they own. No ROMs, manuals or board scans ship with it or appear on the site.
- **Faults (`/simulator/faults/`):** one row per fault target, with the symptom on screen, the subsystem, and what a tech checks first. Written by hand from the simulator's `boards/centipede/fault_map.json` at first. This page links the simulator to the repair log: a simulated fault sits beside the real repairs that showed the same symptom.
- **Install:** links to the repository's install doc until a release has been installed from scratch on a clean machine and that run recorded.
- **Developer docs** stay in the simulator's `wiki/` folder (its ADR-0001: prose changes in the same commit as the code). The site links to them and doesn't copy them.
- **Log:** one catch-up entry, dated the day it's written, with the phase table and the status of each phase. No backdated entry per phase: the wiki's phase pages were all added on 2026-04-30 and 2026-05-01, so the history can't date each phase. From then on, one log entry per milestone, as for GATBOX.
- **Build guides:** phase 12 (physical parts, checks against a real cabinet) is the simulator's first hardware. It gets a guide with the GATBOX levels once it exists.

## Before the site links the simulator

The site and the posts send people to the repository and its releases, so these come first. Each is a change made in the simulator's own repository.

Done on 2026-12-13 and merged (the simulator's PR #1):

- **MAME is pinned.** `patches/MAME_BASE` names one upstream commit (mame0289), `tools/fetch-mame.sh` fetches it and applies the patches, and every release's notes name that commit. Releases ship MAME's plugins folder, with the simulator's plugin patched in, but no MAME binary, and the notes now say so.
- **Home paths are out of the docs, and the patches carry the noreply author.**
- **Generated files are out of git:** the server binary in `dist/`, the `graphify-out/` caches and saved CI runs.

Still to do:

- **The plugin the app talks to.** The desktop app sends MAME commands (CRT effects, DIP switches) that the plugin in `patches/` doesn't have. That newer plugin code exists only in the owner's local MAME tree, so releases ship an older plugin than the app expects. It gets exported into `patches/`.
- **The privacy check and a license.** Both are in GATBOX's family-standards plan (`docs/plans/2026-12-13-family-standards.md`, phase F2), which starts after the site's S4.
- **A recorded run.** The wiki marks phase 9 complete, but a later commit says the desktop app wasn't showing MAME's output. A run from a fresh checkout, with its record kept, comes before any page or post says it works.

## Socials

- **Bio:** `Arcade board repair, written up for the next tech. Building GATBOX, a Pi 5 diagnostic deck, and a cabinet fault simulator, in public.`
- **New post type, "Diagnose this":** a simulated fault, symptom only (a clip of the screen or a probe reading). The answer goes in a reply the next day, with the real repair that showed the same symptom if there is one. It fits Threads, which is built around replies.
- **Reels:** inject a fault and show the cabinet's reaction, with the broken screen in the first two seconds.
- **Footage:** Centipede's graphics and sound belong to Atari. Whether posts show gameplay, or only the schematic, probe and waveform views, is the owner's call.

## Changes to the plan, the prompt and the seed

- **Plan:** "What's on the site" adds the Simulator section and the Projects table above. The content model adds `projects` and the module-to-project link. Search adds the project filter.
- **Prompt:** the session reads the GATBOX and simulator repositories as well as this one. S2 adds the simulator's catch-up log entry. S3 adds a draft of the simulator overview and its faults page.
- **Seed log entry (2026-12-13):** add `- The site covers the cabinet fault simulator too: an overview, its faults beside the real repairs, and its own log.`

## Open

- The simulator's license.
- Whether the two homelab projects appear at all.
- The barcade's OK for the multicade entries, along with its machines in the repair log.
