+++
title = "A video-editing skill for Reels"
date = 2026-12-12
projects = ["gatbox"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "Ffmpeg-skill repo for video editing" chat. Whether it was installed isn't recorded.*
- Reviewed `kajisho5/ffmpeg-skill` for editing the no-face Reels (hands, boards, analyzer and 7" screen footage,
  on-screen text) on the Arch desktop.
- It works on the Pro plan as a local Claude Code skill: a SKILL.md plus 41 stdlib Python scripts around ffmpeg and
  ffprobe, with a one-command Reels render from a clip and a cue file. The scripts and installer were read for network
  calls and shell use first.
- Decided: the skill, not its MCP server (about 19k tokens of tool definitions per session). Captions need whisper.cpp
  and a model.
