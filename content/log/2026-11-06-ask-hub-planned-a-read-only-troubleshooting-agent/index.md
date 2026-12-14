+++
title = "ask-hub planned: a read-only troubleshooting agent"
date = 2026-11-06
projects = ["gatbox"]
modules = ["ask", "hub"]
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "RAG agent for machine maintenance" chat, `claude/ask-hub-plan.md` and
its Claude Code prompt.*
- Wanted: a Claude agent for troubleshooting and maintenance that can read the procedures, records and readings from
  both places she works, plus the archive of manuals and images.
- DECIDED: **ask-hub**, a read-only service on the homelab. The archive gets hybrid search (full text, trigram and
  vector embeddings); the two systems of record are queried through read-only tools over allow-listed views, not
  poured into one vector index.
- DECIDED: the Anthropic Messages API (documented native citations) over the Agent SDK; a hard wall between the two
  businesses' data; no tool with a side effect (a proposed order comes back as a draft); specialisation through the
  system prompt and an evaluation set, not fine-tuning.
- A redaction layer keeps customer names, contacts, addresses, prices, payments and technician names from the model, and
  a test with a synthetic customer has to prove it. Safety banners, the citation check and the number check are code.
- Stack: Python 3.13 on a Debian 13 LXC, FastAPI and uvicorn, Postgres with pgvector and pg_trgm, phases R0-R7, a
  private repo. GATBOX's on-Pi ASK assistant (its phase A6) will call it.
- CORRECTED mid-plan: whether the 16-machine ID mismatch was already fixed isn't known, so the build checks it.
- NEXT: R0 needs an Anthropic API key (ideally in its own workspace with a spend limit) and an embeddings key.
