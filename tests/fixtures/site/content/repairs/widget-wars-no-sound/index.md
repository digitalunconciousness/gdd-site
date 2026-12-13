+++
title = "Widget Wars: no sound"
date = 2026-11-20
lastmod = 2026-11-22
status = "fixed"
depth = "full"
from_memory = false
owner_ok = true
draft = false
games = ["Widget Wars"]
makers = ["Example Amusements"]
year = 1990
hardware = ["Example Sound Board"]
boards = ["Sound Board 0000-01"]
chips = ["ADC0844"]
safety = []
symptom = "No sound at all; the attract mode is silent."
root_cause = "A cracked solder joint on the amplifier's supply pin."
fix = "Reflowed the joint."
next_tech = "Check the amplifier's supply before the sound CPU."
tools = ["meter"]
[[parts]]
ref = "U1"
part = "ADC0844CCN"
note = "Synthetic fixture part"
[[sources]]
title = "Example datasheet"
url = "https://example.com/datasheet"
+++
A synthetic fixture. The meter read 0 V on the amplifier's supply pin and 12 V one trace back.
