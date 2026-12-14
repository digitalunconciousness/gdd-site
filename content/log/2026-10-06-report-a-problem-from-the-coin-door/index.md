+++
title = "Report a problem from the coin door"
date = 2026-10-06
projects = ["cabcrawl"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the cabcrawl repository's commit history.*
- Anyone at the coin door can report a problem with no login, through a coin-door token that isn't the machine's
  barcode. Reports are rationed per machine and the token stays out of logs.
- FOUND: the route guard had never checked a parameterised route; fixed.
- Coin-door labels get their own sheet and can be retired. One work order can carry several traces.
