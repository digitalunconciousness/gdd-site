+++
title = "About"
description = "Greybard Diagnostic and Design (GDD) is a two-person arcade repair business. We repair and restore arcade games and write up every fix, and I build the bench tools and software we use."
+++
Greybard Diagnostic and Design (GDD) is a two-person arcade repair business. We repair and restore
arcade games, from the boards to the monitors and the controls, and write up every fix so the next
tech can find it. I build the bench tools and software we use, and their build journals live here
too.

The people who know how to fix these boards are getting harder to find. The techs who fixed them
when they were new are retiring, parts get scarcer every year, and most of what those techs knew
never got written down anywhere. So we write it down. Every repair goes in as a record somebody else
can search, and every project's build goes in as it happened, wrong turns included.

## What's on the site

- **[Repairs](/repairs/):** one entry per fault. Each opens with the symptom, the cause, the fix and
  a tip for the next tech, then the diagnosis in the order it happened. Bigger jobs run to several
  parts, like the SegaSonic fix below and the Terminator 2 guns. The smaller one-off fixes are in
  there too.
- **[Log](/log/):** the build journal, one dated entry per page, written on the day and left that
  way, wrong guesses and all.
- **[GATBOX](/gatbox/)** and **[Simulator](/simulator/):** the two projects with their own sections.
- **[Projects](/projects/):** every project with its status, its licence, its log and its source
  code.
- **[Search](/search/):** every entry on the site. It's the one page that needs JavaScript.

## The SegaSonic the Hedgehog fix

SegaSonic the Hedgehog is Sega's 1993 game on the System 32 board. The board we worked on runs
Apocalypse's 2018 System 32 desuicide, a conversion that lets the game run without its original
security chip. The conversion leaves out one step: when a new game starts, it never sets the count of
cleared levels back to zero. So after an ending, the next game starts in the wrong state, or the game
freezes.

Our fix puts that step back. It changes 20 bytes in one chip, IC17. On Dec 28 our board got its
first full clear, and the new game after the ending started with no freeze. A public test comes
before we call it fixed.

- [Part 1: the diagnosis](/repairs/segasonic-ic17-part-1-the-diagnosis/)
- [Part 2: the burn](/repairs/segasonic-ic17-part-2-the-burn/)
- [Part 3: the board test](/repairs/segasonic-ic17-part-3-the-board-test/)
- [How to install the patch](/repairs/segasonic-ic17-how-to/), with the patch file on
  [GitHub](https://github.com/digitalunconciousness/segasonic-ic17-fix/releases/tag/v1)
- [Everything on SegaSonic](/projects/segasonic/), log entries included

Apocalypse made the conversion. DogP found that the cleared-levels count causes the problem. Claude,
Anthropic's AI agent, made the patch with us, and we did the work on the board.

## The projects

- **[GATBOX](/gatbox/):** a Raspberry Pi 5 diagnostic deck with a 7-inch touch screen that I leave
  inside a cabinet. It logs the supply rails, dumps and burns EPROMs, captures logic signals and
  images the drives some games boot from, all offline.
- **[Arcade Cabinet Fault Simulator](/simulator/):** Centipede in MAME with faults you can inject,
  for training and for reproducing a real cabinet's fault. Most of its faults don't reach the running
  game yet, and the plan to fix that is written.
- **[Cabcrawl](/projects/cabcrawl/):** runs an arcade floor from a phone: where every machine is,
  what's broken and who's fixing it, which parts are on the shelf, and what each cabinet earns.
  Anyone at the coin door can report a problem.
- **[ArcadeTech Tracker](/projects/tracker/):** the records for a repair business like ours:
  customers and their machines, estimates, work orders, invoices, stock and the year-end numbers.
- **[Barcade multicade](/projects/multicade/):** a donated 1900-in-1 cabinet rebuilt on Batocera 44
  with an I-PAC2 panel.
- **[ShiftLedger](/projects/shiftledger/):** a self-hosted tracker for shift pay and tips. Paused for
  now.
- **[TapeHouse](/projects/tapehouse/):** a self-hosted dashboard over my media server, TV channels
  and VHS digitizing. The code is private.

GATBOX, Cabcrawl and the tracker are open source under the AGPL, version 3 or later, and every copy
keeps the credit.

## Follow GDD

New repairs and builds also go up on YouTube, Facebook, Instagram, Threads, Bluesky and TikTok, and
the Discord is the place to ask a question. The links are at the bottom of every page.

## How the site works

We don't name a machine or a customer without the owner's OK. You won't find a ROM, a dump, a disk
image or a scanned manual here, now or later.

The site is plain HTML, built with Hugo from [its public repository](https://github.com/digitalunconciousness/gdd-site).
It sets no cookies, stores nothing in your browser, and loads nothing from anyone else's server.
Every page works with JavaScript off, except search, which needs it.

I count visits with my own copy of [Umami](https://umami.is/), running on my own server. For each
visit it keeps the page, the site that sent you, your browser, operating system, device type, screen
size and language, and roughly where you are: the country, sometimes the state or city. It keeps no IP
address.
It spots a repeat visit in the same month by a scrambled code that it starts over every month, and
nothing follows you to other sites. None of it is sold or shared. If your browser sends Do Not Track,
you aren't counted at all.
