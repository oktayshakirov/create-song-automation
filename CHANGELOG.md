# Changelog

## 0.4.0

2026-12-24: generated melodies for zen albums.

- `zen.melody`: bells, glass, harp and celesta playing a 1/f melody that
  never loops, over a slow pad progression with a chord arpeggio and a hall
  reverb. No noise in it: DistroKid takes music, not noise.
- `zen.album` tracks take `melody=` and their own `minutes=`, render four at
  a time, and `--only 7,8` re-renders single tracks.
- Wandering Chimes: the first album built on it.

## 0.3.0

2026-11-22: chimes for zen albums.

- `zen.chime`: a soft struck-bar chime synth and a breathing-pattern
  scheduler (high strike on the inhale, lower on the exhale, holds silent).
  `zen.album` tracks take `chimes=`, `--variant` reaches chime fields, and
  chime tracks report whole breaths and the bed's own bands.
- `zen.cover` falls back to a 3:2 crop of the square when there is no
  landscape image.
- `zen.cover` no longer adds the `www.tinnitushelp.me` bar: stores reject
  artwork with a URL. The cover is the picture alone.
- `zen.catalogue` no longer counts a page's tracks twice when it carries a
  band table.
- Album spec: `zen/albums/breath_and_bell.py`.

## 0.2.0

2026-11-18: one repo for songs and zen albums.

- Merged the local-only `song-automation` repo in, with its history: the
  ACE-Step client (`engine`, `new`, `plan`, `render`, `cover`, `repaint`),
  its docs (`engine`, `prompting`, `lyrics`, `tasks`) and tests. One CLI now
  covers the lyric sheet and the render file. Render files
  (`projects/<slug>.md`) stay git-ignored.
- `/create-song` is one skill: write, check, render, fix, video, release.
- `/create-zen` and `zen/`: sound-therapy albums for tinnitushelp.me.
  `zen.noise` (white, pink, brown, green and grey beds, notch, tilt, slow
  drift, band energy), `zen.album` (previews, -18 LUFS masters under a
  -1.5 dBFS peak ceiling, measurements), `zen.cover` (the tinnitushelp.me
  bar, matched to an existing cover, and the 1200x800 site image),
  `zen.catalogue`. First album spec: `zen/albums/colors_of_calm.py`.
  Rules and backlog in `docs/zen.md`.

## 0.1.0

Repo scaffolded on 2026-11-02, before the first song.

- Lyric sheet format: fields above `---`, `[Section]` tags below. Empty
  repeats copy the first occurrence, so the hook is written once and cannot
  drift. Ad-libs go in parentheses, and notes start with `>`.
- `check`: a missing hook, a hook heard once, an empty first section, lines
  far longer than their section's median, long hook lines, digits, em dashes
  and curly quotes, `Banned:` phrases, and style and lyric length.
- `flow`: syllables per line in play order. A heuristic counter, plus
  overrides for the words that matter.
- `export`: a Suno-style title, style, exclude and tagged lyrics, written to
  `out/<song>/suno.txt`. The form limits are assumed, not yet verified.
- `/create-song` skill, plus the workflow, hooks, trap, sourcing, originality
  and engines docs.
- First project, `projects/usage-limit/`: the topic is picked and the facts
  are gathered at snippet status.
