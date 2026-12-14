+++
title = "Product renders and a 9:16 short"
date = 2026-09-28
projects = ["gatbox"]
modules = ["enclosure"]
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "GATBOX design concepts" chat and the `claude/render/` files.*
- Built a Blender EEVEE render pipeline for social posts: `render-parts.scad` exports per-material meshes from the
  Monolith blockout, `render_scene.py` and `caption.py` composite product shots, `anim_scene.py` and `anim_post.py`
  make an animated 9:16 short.
