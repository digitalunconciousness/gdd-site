+++
title = "Early background measured; right-column layout proposed"
date = 2026-12-02
projects = ["multicade"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Bootable image not booting" (2026-12-02).*
- The coworker's early background: a 640x480 JPEG, exactly 4:3. The maze covers x 0.05 to 0.62, and everything right of 0.62 is black (JPEG noise up to about 58/255). The logo sits at x 0.07 to 0.50, y 0.66 to 0.85, over the maze. Maze pink #FFB5AC, logo purple #BA00A3.
- Proposed layout at 1600x1200: a Lanczos upscale (2.5x) as a working copy, with x 0.62 and up forced to pure black; all UI in the right column, with the video panel at 0.65,0.06 and maxSize 0.32x0.40 (fits 4:3 and 3:4 snaps) and the game list at 0.65,0.50, size 0.32x0.44; Press Start 2P; list text #FFB5AC; the selected row on a #BA00A3 bar with white text. The source art stays untouched in the repo.
- This differs from the July 640x480 XML, where the video box sat on the left over the maze area.
- DECIDED: none recorded.
- NEXT: first theme pass on the real monitor, using v44's bundled themes as the format reference. For the final version, ask for a 1600x1200 render and a vector logo. No result recorded.
