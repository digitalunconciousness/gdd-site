# gdd-site: design direction

The owner's direction for the site, read by agents with antislop's UI, copy and accessibility skills. It
was written from the owner's own sources, not invented: the house tokens in GATBOX's `CLAUDE.md` and
`DESIGN.md`, and the site plan (`docs/plans/2026-12-13-gdd-site.md`).

## Identity

Greybard Diagnostics and Design is one arcade tech's bench, written up in public: repair entries a tech
can search for a chip number, and the build logs of GATBOX and the cabinet fault simulator. It is a
reference and a dev log, not a product page. The reader may be fixing a board tonight with nothing else
to go on.

## Personality

- The facts come first. A repair entry opens with its status as a word, any safety banner, then the
  symptom, the cause, the fix and the tip for the next tech, before the story.
- Colour means status and only status. Lime is fixed; cyan is diagnosed, waiting for parts and partly
  fixed; magenta is open. Red is kept for safety banners. Every status is also a word.
- Anything a tech copies is monospace: part numbers, chip names, readings, hashes.
- Plain words. No marketing language, no em dashes.

## The look: Synthwave, and only Synthwave

The family's house look, deliberate, and the same as the deck's. These are the parts antislop would
otherwise flag as defaults:

- a deep violet gradient ground with a neon palette on it, dark only (the house look has no light theme);
- monospace type for the body, in Share Tech Mono;
- glow only on the brand mark and the current page in the navigation.

Palette: bg `#150a28`, bg2 `#1f0f3d`, panel `#1f1240`, border `#3d1e6b`, magenta (primary) `#ff2e9f`,
cyan (secondary, links) `#7dfaff`, lime (ok) `#5ef2b0`, red (danger) `#ff4d6d`, amber (caution, drafts)
`#ffb74d`, text `#ece3ff`, dim `#9080b0`. The page is `linear-gradient(180deg, bg2, bg)`.

Typography: Chakra Petch (SemiBold) for headings, Share Tech Mono for the body and every number, both
under the SIL Open Font License and served by the site.

## Mood and use

Read on a phone at the cabinet and at a desk. Body text at 17 px, a measure of about 72 characters, touch
targets of at least 44 px. Every page works without JavaScript except search. Nothing loads from another
site.

## Reasons for the main decisions (antislop R-31)

- **Dark only:** it is the house identity, shared with the deck, and the site is read beside a cabinet.
- **Monospace body:** the content is part numbers, readings and pinouts, so text lines up.
- **Lists, not cards:** entries are dated records; a row per entry scans fastest.
- **One accent:** magenta marks where you are and what's open; nothing else uses it.
- **The guided panel on a repair page:** the four facts a tech needs, boxed, so they come before the story.
- **Search uses Pagefind's own interface,** styled through its CSS variables, so it updates with Pagefind.

Dials: ENERGY 2 / RHYTHM 2 / MOTION 1.
