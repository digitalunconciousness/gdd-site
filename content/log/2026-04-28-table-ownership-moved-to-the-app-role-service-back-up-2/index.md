+++
title = "Table ownership moved to the app role, service back up"
date = 2026-04-28
projects = ["tapehouse"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Tapehouse app access issue" (2026-07-13).*
- `ALTER TABLE downloads OWNER TO <app_role>;` returned `ALTER TABLE`.
- `REASSIGN OWNED BY postgres TO <app_role>;` failed with `ERROR: cannot reassign ownership of objects owned by role postgres because they are required by the database system`. The chat put this down to `postgres` being the superuser.
- The same error on `REASSIGN OWNED BY postgres` is in a 2013 pgsql-general thread, so it isn't a 17.x quirk. The PostgreSQL 17 REASSIGN OWNED page doesn't mention this case (checked 2026-12-14).
- Ran `ALTER TABLE <table> OWNER TO <app_role>;` for the other 17 `postgres`-owned tables, one statement each. The psql output for those isn't in the chat.
- `systemctl restart tapehouse`, then `journalctl -u tapehouse -f`. Started 03:01:35 UTC. In order: sqlx notice `relation "_sqlx_migrations" already exists, skipping`, then `Listening on http://0.0.0.0:3000`, then `vhs_scanner complete`, `arr_poller complete`, `jellyfin_sync complete`, three ErsatzTV warnings (next entry), `ersatztv_sync complete`. No migration error.
- I didn't record loading the page in a browser afterward. The listener line is the last evidence in the chat.
- DECIDED: one `ALTER TABLE ... OWNER TO` per table, since `REASSIGN OWNED BY postgres` can't be used.
- NEXT: look at the ErsatzTV guide warnings later.
