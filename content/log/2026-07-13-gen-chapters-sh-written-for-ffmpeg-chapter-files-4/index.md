+++
title = "gen-chapters.sh written for FFmpeg chapter files"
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
- Usage: `./gen-chapters.sh <output_file> <timecode> [timecode ...]`. Timecodes are break points in `MM:SS` or `HH:MM:SS`.
- It converts each timecode to milliseconds, `(h*3600 + m*60 + s) * 1000`, sorts them, and writes an `;FFMETADATA1` file: one `[CHAPTER]` block per segment, `TIMEBASE=1/1000`, titles `Act 1`, `Act 2` and so on. The last chapter's END is `99999999`. It prints the mux command when done.
- Mux, stream copy so no re-encode: `ffmpeg -i input.mkv -i chapters.txt -map_metadata 1 -codec copy output.mkv`. Check with `ffprobe output.mkv`.
- Example from the chat: `./gen-chapters.sh chapters.txt 15:00 30:00 45:00` gives breaks at 900000, 1800000 and 2700000 ms, 4 chapters.
- The chat says FFmpeg clamps the `99999999` end to the file's real duration. Not tested. For an exact end it suggested reading the duration with `ffprobe -show_entries format=duration`.
- DECIDED: use the script (I asked for it).
- NEXT: run it on a real tape and check where the breaks land in ErsatzTV.
- No result recorded.
