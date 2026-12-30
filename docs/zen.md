# Zen albums

Sound-therapy albums for [tinnitushelp.me/zen](https://www.tinnitushelp.me/zen),
released through DistroKid to Spotify, Apple Music, YouTube Music, Amazon
Music and Deezer, then given a page on the site. The `/create-zen` skill runs
this. Everything below is a measurement or a decision, dated.

## Who it is for

People with tinnitus, many of them anxious, some with hyperacusis (sound
sensitivity). So:

- **Never promise relief, cure or healing**, in a track title, the store
  description or the page. "Sounds people use to mask tinnitus" is the
  register. The site's own rules forbid inventing a study or a statistic.
- **Measure before describing.** A track's description is its `band_energy`,
  not a mood word. Two older albums were sold "for masking" and measured as
  comfort beds with almost nothing above 1 kHz.
- **High, bright accents irritate some listeners.** Keep them sparse and
  quiet, and point to a plain album on the same page.
- **No long dashes (em or en) and no curly quotes** anywhere: titles,
  descriptions, the page. Plain `-`.

## The catalogue (as of 2026-12-30)

`python -m zen.catalogue --store` prints the live state. Store titles differ
from page names, so search a platform for the store title.

| page | store title | what it is |
|---|---|---|
| `/zen/notched-sounds` | Pitch Perfection | notched noise, 5 to 9 kHz in 1 kHz steps |
| `/zen/white-noise` | Infinite Horizons | white-noise textures (Tranquil Zenith carries ~53 pings/min near 5 kHz) |
| `/zen/nature-sounds` | Earth's Lullaby | waterfall, river, rain, crickets |
| `/zen/water-sounds` | Aqua Rhapsody | streams, waves, lagoon, brook |
| `/zen/bird-sounds` | Feathered Tunes | birdsong |
| `/zen/cat-purr-sounds` | Purrfect Calm | cat purrs |
| `/zen/fire-sounds` | Fireside Comfort | fireplace (one track with a music box) |
| `/zen/morning-sounds` | Morning Unfolding | coffee, shower, hair dryer, laundry |
| `/zen/evening-sounds` | Background Blur | lo-fi, fan, fire with rain, brown noise with pads |
| `/zen/quiet-universe` | Quiet Universe | space ambience |
| `/zen/jungle-stillness` | Jungle Stillness | jungle ambience |
| `/zen/noise-colors` | Colors of Calm | white, pink, grey, green, brown, sleep brown, all drifting (live 2026-11-21) |
| `/zen/between-breaths` (planned) | Between Breaths | six breathing patterns marked by chimes over pink (1-4) and brown (5-6). Built as Breath and Bell, rejected by DistroKid 2026-11-24, renamed and submitted to RouteNote 2026-12-09 (UPC 5064209356486, pending moderation); page when the store links come |
| `/zen/wandering-chimes` | Wandering Chimes | eight generated melodies (glass, celesta, harp, music box, bells) over pads, 40:42, no noise. Submitted to DistroKid 2026-12-25, on all five stores and on the site 2026-12-30 |

**The source files of the older albums are gone from disk.** Recorded sounds
cannot be re-cut; anything new is generated (`zen/noise.py`) or comes from a
file the user supplies.

## The backlog

Offer from here, then add anything the conversation turns up. Mark a row
done when its album ships.

| idea | what | needs | status |
|---|---|---|---|
| Noise colours | pink, brown, green, grey, soft white, sleep brown | nothing | **done: Colors of Calm, 2026-11** |
| Breathing with chimes | noise bed, soft high chime on each inhale, lower one on each exhale, silence on holds. 5-5, 6-6, 4-4-4, 4-4-4-4, 4-8, 4-7-8 | `zen/chime.py` (built 2026-11-22) | **done: Between Breaths (built as Breath and Bell 2026-11-22)**, page after RouteNote |
| Wandering chimes | bells, harp and glass playing generated melodies that never loop, over warm pads, no noise at all. Eight tracks of about 5 minutes, each in its own key | `zen/melody.py` (built 2026-12-24) | **done: Wandering Chimes, finals and cover 2026-12-25**; accepted by DistroKid, page live 2026-12-30 |
| Breathing, volume 2 | the two patterns left out: 6-6-6-6 and the physiological sigh (as short repeated sets with rests), maybe over white or green | nothing (`zen/chime.py`) | open |
| Starlight accents | white or pink noise with sparse, quiet high melodic accents (music box, glass, celesta) at irregular 20-60 s gaps, so nothing sounds looped. Closest to the user's "white noise with little high-pitched melodies" | `zen.chime.strike` plus a random scheduler (and a few more pitches) | open, now cheap: the synth exists |
| Notched, volume 2 | notches at 3, 4, 10, 11 and 12 kHz, plus a notched pink at 6 kHz. Covers 3 to 12 kHz with volume 1 | nothing (`Bed(notch_hz=)`) | open. Same careful framing as volume 1 |
| Focus blocks | 25 min pink or brown, a soft chime at the end, 5 min break tracks between | the chime synth | open |
| Sleep edition | 1-hour versions of the darkest beds, no accents, long fade | check store limits on track length first | open. YouTube may be the better home for 8-10 hours |

Never re-release old audio as a compilation or "best of": duplicate audio is
treated as spam by Spotify and DistroKid.

## Formats

- **Standard album:** 5 to 7 tracks of about 10 minutes. Every noise album.
- **Music album:** 8 tracks of 4:30 to 5:50, each its own length
  (`Track(minutes=)`). Wandering Chimes, 2026-12.
- **Playlist cut:** the same beds at 3 to 4 minutes. Reportedly Spotify pays
  no royalties on noise tracks under 2 minutes and none on any track below
  1,000 streams a year. Verify both against Spotify's current rules before
  choosing this.
- **Session single:** a one-hour video session's audio released as a single
  in the week the video goes up, cross-linked.

## Generating

`zen/noise.py` makes the beds: `Bed(colour, tilt_hz, notch_hz, drift_db)`,
colours white, pink, brown, green and grey. A spec in `zen/albums/<slug>.py`
lists the tracks (`TITLE`, `SLUG`, `SITE_SLUG`, `TRACKS`); copy
`colors_of_calm.py`. Seeds are per track, so a take is reproducible.

Measured on Colors of Calm (percent of energy per band):

| bed | <200 | 200-1k | 1k-4k | 4k-8k | >8k | reads as |
|---|---|---|---|---|---|---|
| white, tilt 12 kHz | 2 | 7 | 25 | 32 | 35 | bright, covers high tinnitus |
| pink | 42 | 20 | 17 | 9 | 13 | balanced |
| grey | 16 | 7 | 8 | 13 | 56 | brighter than the name suggests |
| green | 17 | 56 | 26 | 0.5 | 0 | warm mid, nothing high |
| brown | 87 | 10 | 2 | 0.3 | 0.3 | comfort, not masking |
| brown, tilt 500 Hz | 93 | 8 | 0 | 0 | 0 | sleep |

**Drift:** the user picked a slow random level wander of +-1.5 dB over 30-90
s over a steady bed (2026-11-18). It shows as LRA 1.4-1.8 LU against 0.3 on
an old steady track. Default every new noise album to `drift_db=1.5` unless
the user says otherwise.

## Chimes

`zen/chime.py` (built for Breath and Bell, 2026-11-22): `strike(hz, ring)`
is an additive struck-bar chime (partials 1, 2, 2.76, 5.40, the upper ones
decaying faster, 12 ms raised-cosine attack, 5 kHz lowpass);
`Chimes(Breath(in, hold, out, rest))` schedules it, a high strike (A5, 880
Hz) where each inhale starts and a lower one (D5, 587 Hz) where each exhale
starts, holds silent. A spec adds it as `Track(..., chimes=Chimes(...))`;
`--variant N:field=value` reaches chime fields too (`1:level_db=12`).

- **Level: +6 dB** strike peak over the bed's RMS, the user's pick over 0
  and +12 (2026-11-22). At +6 the chimes add only 1 to 6 points in
  200 Hz-1 kHz and nothing measurable above 4 kHz: sparse strikes barely
  move a 30 s band average, so a chime album is described by its bed.
- **Timing is exact**, only strike loudness varies (+-0.75 dB): it is a
  guide to breathe to. 5 s of bed first, then whole breaths only, the last
  strike ringing out before the fade, so a 10-minute track holds fewer
  breaths than 600 / period (4-7-8: 30, box: 36).
- **Chimes over brown peak higher**: -2.0 dBFS against about -5 over pink.
  The chime is set against the bed's RMS, and LUFS weighs brown's low end
  lightly, so mastering lifts a brown track (and its chimes) more to reach
  -18. Still under the -1.5 ceiling; a louder chime over brown may hit it
  and stop short of -18 LUFS.

## Melodies

`zen/melody.py` (built for Wandering Chimes, 2026-12-24): a 1/f melody over a
slow chord progression, an arpeggio as each chord arrives, and a hall reverb.
A spec adds it as `Track(n, title, None, seed, minutes=, melody=Melody(...))`.
Voices: glass, bell, harp, celesta, musicbox; `reply=` gives the answering
phrases a second voice.

- **The user approved it from two 90 s samples** (the bright end and the dark
  end) and skipped the per-track previews: "They sound good. You can just
  create the album." Two samples at the extremes are enough for a music album.
- **Check chords against the scale.** A melody note a half step above a held
  chord note is harsh, and it only shows up when the random line lands on it:
  -2,5,10,14 under a minor pentatonic did, twice in five minutes, and the
  short sample missed it. `tests/test_zen.py` walks every track of the spec.
- **Measure bands over the whole track**, not 30 s: Soft Cascade read 7.2% in
  1-4 kHz in a 30 s window and 2.9% overall.
- **It is not a masker:** nothing above 4 kHz on any track.
- `--only 7,8` re-renders single tracks; all eight take about 40 s.

## Mastering

`zen.album` does all of this; these are the reasons.

- **-18 LUFS integrated**, matching the catalogue (Cloudscape Serenity
  measured -17.7). Streaming normalises anyway; this keeps an album even
  back to back.
- **Sample peak ceiling -1.5 dBFS.** A track that cannot reach -18 under it
  stops short rather than being limited.
- **Brown is highpassed at 25 Hz.** At 12 Hz both brown tracks peaked at
  +1.6 dBTP at -18 LUFS: LUFS barely counts sub-bass, but it eats headroom.
  At 25 Hz they reach -18 with peaks around -2 dB. Nobody hears below 25 Hz
  on headphones.
- **3 s equal-power fades** at both ends.
- **Final: 44.1 kHz 16-bit WAV**, triangular dither, 10:00 exactly, about
  106 MB a track. Previews: 2-minute 320k MP3.

## Auditioning

Render 2-minute previews of every track and send them with the measured
numbers. For an open choice, render **both** ends (`--variant N:field=value`)
in the same round; the user answers "this one" precisely when both are in
hand. Delete the previews once the choice is made.

## The cover

**Existing covers:** a full-bleed picture (a bird, a cat, fire, a jungle, an
astronaut, a marble swirl, clouds), mostly photographic, **no title or text on
the picture**. Up to Colors of Calm they also carried a black
`www.tinnitushelp.me` bar on top. **No bar from Breath and Bell on
(2026-11-22):** stores reject artwork with a URL and the last album was
rejected for it. Nothing but the picture goes on a cover.

**The user generates the image in ChatGPT.** Write them a prompt that:

- names the album and what it holds, and describes one picture that carries
  the concept (Colors of Calm: dusk hills, one colour per layer, bright at the
  horizon to dark in front);
- asks for a **square 1:1** image, photographic, calm, soft light, no harsh
  contrast and no neon;
- keeps the important detail in the **middle 60%** of the height, so the
  site's 16:9 and 4:3 crops keep it;
- says **no text, letters, numbers, logos, watermarks, people, faces or
  ears** (no ear close-ups is a standing rule on this brand);
- offers two directions (one abstract, one photographic) so they can pick;
- adds a follow-up for the same chat: "Extend this exact image into a 3:2
  landscape version. Keep the scene, colours, lighting and style identical,
  and only add more of the same scene on the left and right. No text."

They save both as `~/Desktop/<SLUG>/cover/square` and `.../landscape` (any
image format; ChatGPT gives 1254x1254 and 1536x1024). Check the folder
first: on Breath and Bell (2026-11-22) only the square came back, saved as
`cover`. Rename it; with no landscape, `zen.cover` centre-crops the square
to 3:2, which works when the subject sits mid-height as the prompt asks. `python -m zen.cover
<spec>` then writes:

| file | size | for |
|---|---|---|
| `~/Desktop/<SLUG>/cover/<SLUG>-cover-3000.jpg` | 3000x3000, q95, no text | DistroKid or RouteNote |
| `~/Coding/tinnitus-blog/public/images/<SITE_SLUG>.jpg` | 1200x800, q80, ~75 KB | the /zen page (shown 16:9 and 4:3 with object-fit cover, and as the share image) |

## Distribution

**DistroKid first, RouteNote as plan B** (the user, 2026-12-04). The user
uploads to both; never upload for them.

- **Why a plan B:** DistroKid rejected Breath and Bell on 2026-11-24 as "not
  music". Its rule excludes white noise, ASMR, nature sounds, sound effects
  and background music. Earlier albums got through, Colors of Calm days
  before, so approval is not predictable.
- **DistroKid's own help page (read through search excerpts 2026-12-24, the
  page itself blocks automated loading):** it does not distribute ASMR, white
  noise, guided meditation or pure spoken word (audiobooks, speeches). So
  every noise-led idea in the backlog (breathing volume 2, notched volume 2,
  sleep edition) goes to RouteNote from the start; only music goes to
  DistroKid. Ambient music has got through (Quiet Universe), no guarantee.
- **AI credits:** the DistroKid upload form asks what AI made (lyrics,
  melody, all or part of the audio). Answer it truthfully. Fully AI-generated
  songs earn nothing from YouTube Premium streams.
- **Make DistroKid albums more complex:** real melodic or harmonic material,
  not a bed with accents. Chimes over noise were not enough.
- **Rejected by DistroKid: upload that album to RouteNote** (free plan, keeps
  85%), not to DistroKid again. Never put an album that is live through one
  on the other: duplicates.
- **RouteNote stores:** untick iTunes/Apple Music, Shazam, Gracenote, Facebook
  and YouTube Content ID, which refuse noise. So no Apple Music link on the
  /zen page. `StreamingPlatforms` in tinnitus-blog always draws all five
  icons: make it skip a missing link before the first such page.
- **RouteNote is slow:** user reviews report 1 to 3 months in moderation.
  Payout minimum is $50. Update this section with how Between Breaths went
  (submitted 2026-12-09).

### RouteNote upload (learned on Between Breaths, 2026-12-09)

- **Audio is MP3 320 or FLAC 44.1 kHz only, no WAV.** Convert the finals:
  `ffmpeg -i NN.wav -c:a flac -sample_fmt s16 NN.flac` into
  `~/Desktop/<SLUG>/flac/`. Noise barely compresses (about 80 MB a track).
- **The user attaches the audio.** Each track is far over the browser
  tool's 10 MB upload limit, and Chrome holds a page's fetch from localhost
  behind its local network permission. Claude fills the rest: album details,
  track rows and titles, cover, stores.
- **Artist SHA Beats, linked to the existing Spotify profile**
  (`0veyQeAcyLxXfbbnZpa3mf`, the same as the DistroKid albums). Pick it from
  the search list; never "Create a new profile". Songwriter, producer: the
  user's legal name. Label and both copyright lines: SHA Beats. Genre New Age
  (no Ambient). Audio language None. A contributor is required.
- **Stores off:** iTunes & Apple Music, Meta, TikTok, YouTube Content ID.
  Shazam and Gracenote are not on the list. Territories blank = worldwide.
- **Smart Review** flagged one chime track as a "karaoke or instrumental
  version" and four common titles as "already used". Both are advisory: keep
  the titles, add a one-line moderator note that it is an original.
- **Final page:** the terms box and "Distribute Free" (85%) are the user's
  clicks. Audio and stores lock after it; metadata stays editable 30 days.

### DistroKid upload (learned on Wandering Chimes, 2026-12-25)

The user asked Claude to fill the form in Chrome (`distrokid.com/new/`).

- **Audio over 10 MB cannot be attached by the browser tool.** Undithered
  16-bit FLAC (`aresample=44100:dither_method=none`) is 2 to 3 MB smaller
  than a dithered one and 95 dB below the finals in difference: six of
  eight 5-minute tracks fit. The user drops the rest in. Share
  `~/Desktop/<SLUG>` with the session first.
- **Upload one file per call**, and set the number of songs before anything
  else: it rebuilds the form.
- **"Copy to all tracks" does nothing for the Apple Music credits.** Set the
  role and name on every track; the badge must read "Complete". Same credits
  as Quiet Universe: Synthesizer and Producer, SHA Beats.
- **AI questions:** artwork Yes (ChatGPT); each song Yes, "Music (composed by
  AI)", applied to all.
- Genre New Age (no Ambient). The plan releases "today", no date to pick.
- **The mandatory checkboxes and the final button need the user's yes**: they
  are statements about rights and the distribution agreement.

### Upload settings (both)

- The six (or so) WAVs plus the 3000 cover (no URL or any text on it:
  stores reject that). Track titles exactly as in the
  spec. Same artist name as the earlier albums (ask if unknown).
- Genre ambient or new age. Instrumental.
- **YouTube Content ID off.** Our own session videos use these beds, and
  YouTube reportedly does not accept noise or nature audio into Content ID
  anyway.
- Approval and store links take days. The site page waits for them.

## The site page

Only once the album is in the stores. **Find the links yourself from the
artist's pages (2026-12-30), the user need not send them.** Artist SHA Beats:

- **Apple Music:** `https://itunes.apple.com/lookup?id=1515376254&entity=album&limit=200`
  (drop the `?uo=4`).
- **Deezer:** `https://api.deezer.com/artist/95925872/albums?limit=100`; the
  album call also gives the track list to check against the spec.
- **Spotify:** `curl` the artist page (`0veyQeAcyLxXfbbnZpa3mf`), take the
  `/album/<id>` values and name each through `open.spotify.com/oembed`.
- **YouTube Music:** `curl` the channel page `UC7x9rkqw1DQ0LxjYnCeSAtg`; the
  `OLAK5uy_...` playlist id follows the album title (decode `\xNN` first).
  Claude in Chrome shows the page but redacts the id.
- **Amazon Music:** Claude cannot open that site. The public
  `https://album.link/s/<spotify album id>` page carries the Amazon link (its
  API is closed).

In `~/Coding/tinnitus-blog`:

- `content/zen/<SITE_SLUG>.mdx`. Copy the structure of the newest page
  (`jungle-stillness.mdx`): frontmatter `title, date, description, image,
  tags: ['sounds']`; an opening `<Blockquote>`, one `<Image>`,
  `<StreamingPlatforms>` with all five links, `###` sections, a track table
  (`| **Track** | description |`, each description true to its measured
  bands), the "How to enjoy" `#### <Highlighter>` list, two `<AdComponent />`
  and a closing `<Blockquote>`. Internal links bold with `/blog/` and `/zen/`
  prefixes.
- The image is already at `public/images/<SITE_SLUG>.jpg`.
- `yarn build` must pass (the site is a static export on Cloudflare
  Workers). Then check the page on the dev server (`npm run start`).
- **Publish the measured band table on the page** (Colors of Calm, the
  first page to do it, 2026-11-21): one row per track, the five bands as
  rounded percentages, plus a "which one for your tinnitus" list that reads
  straight off it. Check every claim in the copy against the numbers before
  commit: the first draft said two tracks were the "only" ones above 4 kHz
  when a third had 22% there.
- A six-column table is fine on a phone: the page wraps tables in a
  horizontally scrolling box, and the page itself does not scroll sideways
  (checked at 375 px).
- The view counter 404s on the dev server (`/api/views/...`); it only
  exists in the production Worker.
- **A push to `main` there is a production deploy** and fires a social
  notification. Commit and push only when the user says so, and never with
  AI attribution.
- Add the album's tracks as unused rows to
  `~/Coding/video-edit-automation/docs/video/projects/tinnitus-sounds.md`, so
  session videos can use them.
