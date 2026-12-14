+++
title = "T2 capture images, from the raw samples"
date = 2026-12-10
projects = ["gatbox"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "T2 logic upload screenshots" chat.*
- Six images drawn from the Dec 9 `.sr` samples themselves: the whole capture, one burst of four readings, one reading
  with timed edges, each channel labelled with signal and pin.
- The timing matched the record: /INTR falls about 29.6 µs after /WR rises, /RD falls at +76.8 µs, /WR falls at +108.8 µs.
- FOUND: two earlier captures missing from the record (hooks not seated: disregard) and one byte-identical duplicate file.
