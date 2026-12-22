+++
title = "An EPROM that matches nothing: 1943's 14D"
date = 2026-09-30
projects = ["gatbox"]
modules = ["t48"]
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "NEC D27C512D chip dump" chat.*
- A 1943 board's BMU03C chip is the main CPU ROM at 14D of the US Rev C set (`1943u`), on an NEC µPD27C512D-15. In minipro
  it's picked as UPD27C512 or a generic 27C512; "PGM@12.5V" is the programming voltage, not a read setting.
- Fixed: the machine entry pointed at the Euro set; now `1943u`. (Rev C differs from the parent in three ROMs, 12D, 13D
  and 14D, not one.)
- Two reads agree, CRC32 `aef86e34`, but it matches no known 14D (Rev C `3f0ee26c`, Euro `835822c2`, US `9e7c07f7`,
  Mark II `159ea771`, Japan `300ec713`).
- Next: `mame -romident` on the dump and a byte diff against the known ROMs: another revision, a bootleg, or bit rot.
