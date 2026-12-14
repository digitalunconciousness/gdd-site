+++
title = "Batocera 44 up; monitor settled"
date = 2026-11-27
projects = ["multicade"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Bootable image not booting" (2026-12-02).*
- Batocera banner on the cab: HP ProDesk 600 G1 DM, i3-4130T at 2.9 GHz, 2 cores and 4 threads, AVX2, "Hardware compatible with x64-v3: YES", 8 GB RAM, Xorg with Openbox, VGA-1 at 1600x1200 60 Hz, ext4 data partition with 425 GB free, Batocera 44 build 2026/11/16, kernel 7.2.8. Wi-Fi came up through connman (`connmanctl services`; *AO next to the network means connected and online).
- The monitor is the one that came with the machine, and the bezels fit. So the theme targets 4:3 at 1600x1200 with no pillarboxing.
- The x86-64-v3 image is the same Batocera built for newer CPUs, and it uses Wayland with LabWC instead of Xorg with Openbox. Little gain for MAME and FBNeo on this CPU. In v44, batocera-upgrade can switch between x86_64 and x86-64-v3 in place and keeps /userdata, but it downloads a full boot image. Stayed on plain x86_64.
- Checked 2026-12-14: Batocera 44 (released 2026-11-17 per the release notes) is still the newest release, and the newest release tag in Batocera's repo is batocera-44.
- Set up Claude Code on the laptop for the config work: an SSH alias for the cab with connection multiplexing, a private git repo for the cab's config (cab/ mirrors /userdata paths, plus notes/ and scripts/), the ask-first permission mode, and a phased prompt (survey, repo scaffolding, control panel, restore runbook).
- The chat doesn't time-stamp the Claude Code setup. It came right after this in the same chat and before the 2026-11-30 survey, so I've kept it under this date.
- DECIDED: keep the cab's own 4:3 monitor.
- NEXT: run the survey and rebuild the panel config from the repo.
