+++
title = "Drive wouldn't boot: a Raspberry Pi image on a PC"
date = 2026-11-27
projects = ["multicade"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Bootable image not booting" (2026-12-02).*
- Put a fresh image on the cab's drive (Seagate ST500LM021, 500 GB). It wouldn't boot in the cab's mini PC or in my laptop.
- lsblk: sdb1 6G vfat BATOCERA, sdb2 512M ext4 SHARE. `sudo file -s /dev/sdb`: DOS/MBR boot sector, partition 1 ID=0xc, no active flag.
- Compared against Batocera's disk layout configs: x86_64 images from v40 to v44 use GPT with the boot partition flagged bootable (and a 10 GB BATOCERA partition in v44); Pi 4/5 images use MBR, FAT32 type 0xC, no boot flag and a 6 GB BATOCERA partition. The drive matched the Pi layout. SHARE was still 512 MB, so the image had never booted and nothing was lost.
- The v44 x86_64 download was still running: Firefox had left a 0-byte file with the final name next to the .part file. An older "v42 image" from KGet turned out to be a folder of torrent metadata. Waited for the download, at about 65 MB a minute over the hotspot.
- Flashed batocera-x86_64-44-20261116.img.gz with `gzip -t <img> && zcat <img> | sudo dd of=/dev/sdb bs=4M status=progress conv=fsync`. It booted.
- DECIDED: none recorded.
- NEXT: network and SSH.
