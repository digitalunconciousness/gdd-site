+++
title = "Self-hosted video downloaders and the Hermes API"
date = 2026-07-13
projects = ["tapehouse"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Self-hosted video downloader options" (2026-07-13).*
*Dated from the chat's last update.*
- Wanted a self-hosted way to pull web video straight into `/tank` for the GreybardTV channels. archive.org and YouTube were the examples.
- Options covered: MeTube, YoutubeDL-Material, Hermes (TechSquidTV) and Pinchflat (built for YouTube channel archiving).
- Hermes, from its GitHub page as read in the chat: 1,000+ sites, started with `docker compose -f docker-compose.example.yml up -d`, web UI on port 3000, first signup becomes admin, built-in Caddy reverse proxy, last updated November 2025.
- Hermes API, from the chat: REST under `/api/v1/`, Swagger UI at `/api/v1/docs`, JWT auth, Python back end, TypeScript/React front end. The GitHub docs didn't list every endpoint; the Swagger page on a running instance is the full list.
- Web check 2026-12-14 (README, stored copy dated 2026-11-23): repo not archived, AGPL-3.0, web app still on 3000, Swagger at `/api/v1/docs` plus ReDoc at `/api/v1/redoc`, first account becomes admin and public signup is off after that unless an admin turns it on. That README doesn't mention Caddy; it points to a general reverse proxy guide, so the Caddy line above may be out of date. No releases listed on the repo page.
- Hermes and TapeHouse both default to port 3000. Fine in separate containers, a clash if they ever share one.
- DECIDED: none recorded.
- NEXT: the chat suggested standing Hermes up and reading its Swagger page. No reply recorded.
- No result recorded.
