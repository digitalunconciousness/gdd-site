+++
title = "The heater can't hold PETG temperature"
date = 2026-10-16
projects = ["gatbox"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "LED controller and 3D printer hot ends" chat and
`claude/ender-push-claude-code-prompt.md`. Whether the cartridge was bought isn't recorded.*
- Background: a thermal runaway (Marlin's 40 s / 4 °C) at 235 °C, 20-25% into a long PETG print. The logs showed the
  heater needed about @96/127 just to hold 235 in a cold room: heater capacity. Since then, "low and slow": 228 °C,
  5 mm³/s max volumetric, fan 15-35%.
- A cold-room PETG log in an earlier chat averaged 122.8/127 power and sagged to 231.5-232 °C several times, close to
  the runaway trip.
- Recommended: a 24 V 60 W 6×20 mm cartridge for the existing hotend block (Trianglelab TRI0151, 1 m lead). After
  fitting: check about 9.6 Ω, re-run PID (`M303`, `M500`), expect about 80/127 at 235.
