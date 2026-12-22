+++
title = "ErsatzTV mid-roll needs chapter markers, Kdenlive won't write them"
date = 2026-07-13
projects = ["tapehouse"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Adding chapters to VHS digitization in kdenlive" (2026-07-13).*
*Dated from the chat's last update.*
- Goal: mid-roll ad breaks inside digitized VHS played through ErsatzTV. I thought ErsatzTV used chapters for this and asked for it to be checked.
- Found (web search in the chat, sources not kept): ErsatzTV mid-roll filler plays at chapter points inside a file. More chapters means more breaks; the chat's example was Emby auto-chapters every 5 minutes. A filler preset expression such as `last_mid_filler >= 900` only lets a break fire 15 minutes or more after the last one.
- Found: Kdenlive Guides mark the timeline but don't end up as chapter metadata in the render.
- Plan from the chat: a filler collection of ads in ErsatzTV, a mid-roll filler preset pointing at it, and chapters added to each file after rendering.
- The chat also said ErsatzTV had been archived and was no longer maintained.
- Web check 2026-12-14: the ErsatzTV user guide still says mid-roll filler plays between chapters within each media item. The v0.8.7-beta release notes say content with no chapter markers gets its mid-roll treated as post-roll. `last_mid_filler` isn't on the user guide page I read, but ErsatzTV's own filler preset help text defines it as seconds since the last mid-roll filler.
- Web check 2026-12-14, corrects the chat: ErsatzTV is maintained again. Releases continue from the ErsatzTV/legacy repo (v26.11.4 is the newest I saw) alongside a new "Next" streaming engine, and the notes warn the legacy streaming engine will be removed in 26.12.
- Web check 2026-12-14, may correct the chat: a Kdenlive commit dated 2023-07-28 adds an option to export guides as an FFmpeg chapter file (KDE bug 451936). If my Kdenlive has it, that covers the timecode step. Not tested, and I didn't confirm which release shipped it.
- Decided: add chapters with FFmpeg after the Kdenlive render. Splitting tapes into segments was the other option raised and wasn't picked.
- Next: a script to build the chapter file from a list of timecodes.
