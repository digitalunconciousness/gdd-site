+++
title = "ASK: an offline assistant on the Pi, planned"
date = 2026-09-30
projects = ["gatbox"]
modules = ["manuals", "ask"]
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "Local chatbot for machine troubleshooting" chat and `claude/gatbox-ask-plan.md`.*
- Wanted: an assistant on GATBOX that answers from the machines' manuals with no network, e.g. "R34 reads 10 V instead
  of 5".
- DECIDED: retrieval, not training: a small model answers only from pages looked up at question time, with citations.
- Phases A0-A6: a runtime bake-off on the Pi, OCR of the scanned manuals, SQLite FTS5, an evidence panel that needs no
  model, the local model as a capped background service, confirmed board notes, and an optional online tier (later
  ask-hub).
- Figures used (Gemma 4 E2B on a Pi 5): LiteRT-LM about 99 tok/s prefill, 9 tok/s decode, 1.4 GB peak; llama.cpp Q4_0
  about 24 / 4 tok/s, 4.4 GB.
- Open: runtime, model, where OCR runs, the online tier, and her review of the fault playbook. Rules kept: no pip/venv
  without her OK, the logger always works, spec numbers only from cited manuals, banners from code, no manual text in git.
