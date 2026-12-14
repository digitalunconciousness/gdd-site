+++
title = "ShiftLedger: households, paychecks, employers, tip calculator"
date = 2026-03-24
projects = ["shiftledger"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the shiftledger repository's commit history.*
- 03-23/24: password change and admin reset with an audit log; user profiles; **households** (shared views, with an
  invitation system); paycheck entry that works out actual tax rates and withholding. A migration guard for legacy
  rows with no user.
- 03-24: **employers** (with no-tax analytics), a **tip calculator** for multi-employee tip-outs that can save the
  signed-in user's shift, and **fixed recurring income** (weekly to custom schedules) in the dashboard and reports.
- The wiki was rewritten for the current state, and a workflow syncs `docs/wiki` to the GitHub wiki on every push.
- 05-04: Copilot instructions updated and a mobile app feature-gap doc added. No commits since.
