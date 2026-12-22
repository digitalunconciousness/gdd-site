+++
title = "ErsatzTV guide sync skips three channels"
date = 2026-04-28
projects = ["tapehouse"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Tapehouse app access issue" (2026-07-13).*
- Same startup. `tapehouse_jobs::ersatztv_sync` logged WARN `ersatztv guide endpoint returned non-JSON; skipping program sync for this channel` for channel 19 (MVTV), 69 (Wrasslin) and 9 (Test).
- The job still logged `ersatztv_sync complete`, so only program guide data for those three channels is skipped. Nothing else was blocked.
- Causes raised in the chat, not tested: an ErsatzTV API change, or no guide data set up on those channels.
- Web check 2026-12-14: ErsatzTV has put out many releases since April (v26.5.1 through v26.11.4 seen), and its notes warn the legacy streaming engine will be removed in 26.12. I didn't find a release note that matches this warning.
- Nothing decided on record. Treated as non-blocking.
- Next: investigate later.
- No result recorded.
