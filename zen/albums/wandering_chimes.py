"""Wandering Chimes - eight pieces of generated music: glass, bells, harp,
celesta and music box playing melodies that never loop, over warm pads. No
noise anywhere, because DistroKid takes music and not noise.

Picked 2026-12-24 from two 90-second samples (tracks 1 and 8 here; the user:
"They sound good. You can just create the album"). It runs from bright and
major (1-5) to low and minor (6-8). Every track has its own key, sound, pace
and length, 40:42 in all.

Measured on the final WAVs (percent of energy per band over the WHOLE track:
a 30 s window depends on which phrase it lands on; peak in dBFS):

| # | track          | key, voice             | length | notes | <200 | 200-1k | 1k-4k | >4k | LUFS  | peak |
|---|----------------|------------------------|--------|-------|------|--------|-------|-----|-------|------|
| 1 | Glass Morning  | C major, glass         | 4:50 | 136 | 23.0 | 72.9 | 4.1 | 0 | -18.0 | -3.0 |
| 2 | Paper Lanterns | G major, celesta       | 4:36 | 158 | 41.9 | 56.7 | 1.4 | 0 | -18.0 | -2.9 |
| 3 | Soft Cascade   | D major, harp          | 5:04 | 225 | 37.1 | 60.0 | 2.9 | 0 | -18.0 | -1.8 |
| 4 | Porch Light    | F major, music box     | 4:42 | 140 | 40.5 | 55.3 | 4.2 | 0 | -18.0 | -3.2 |
| 5 | Slow Orchard   | Bb major, harp + glass | 5:12 | 139 | 40.1 | 57.9 | 2.1 | 0 | -18.0 | -2.6 |
| 6 | Blue Hour      | E minor, bells         | 5:06 | 129 | 41.6 | 57.5 | 0.9 | 0 | -18.0 | -3.5 |
| 7 | Far Lighthouse | B minor, low bells     | 5:24 |  95 | 41.0 | 58.6 | 0.4 | 0 | -18.0 | -3.9 |
| 8 | Last Ember     | A minor, low harp      | 5:48 | 127 | 37.9 | 61.5 | 0.7 | 0 | -18.0 | -2.2 |

Nothing above 4 kHz on any track: relaxing music, not a masking album, and
the store text and the page must say so.
"""

from zen.album import Track
from zen.melody import Melody

TITLE = "Wandering Chimes"
SLUG = "wandering-chimes"
SITE_SLUG = "wandering-chimes"      # /zen/wandering-chimes, public/images/wandering-chimes.jpg

MINOR = (0, 3, 5, 7, 10)
OPEN = (0, 2, 5, 7, 10)             # neither major nor minor: the chords decide

TRACKS = [
    # C major, glass over harp: sample A
    Track(1, "Glass Morning", None, 211, minutes=4 + 50 / 60, melody=Melody()),
    # G major, celesta, light and quick
    Track(2, "Paper Lanterns", None, 307, minutes=4 + 36 / 60, melody=Melody(
        key=43, voice="celesta", arp="glass", pulse=0.60, rest=(2.0, 5.0),
        chords=((0, 7, 12, 16, 19), (5, 12, 14, 19, 21), (-3, 9, 12, 16, 19), (7, 12, 14, 19)),
        chord_s=(12.0, 18.0), low=71, top=88, melody_db=8.0)),
    # D major, harp, the most notes
    Track(3, "Soft Cascade", None, 401, minutes=5 + 4 / 60, melody=Melody(
        key=50, voice="harp", arp="harp", pulse=0.48, rest=(1.5, 4.0),
        chords=((0, 4, 7, 14), (-3, 4, 7, 12), (-7, 0, 5, 9), (-5, 2, 7, 12)),
        chord_s=(12.0, 17.0), low=66, top=86)),
    # F major, music box
    Track(4, "Porch Light", None, 503, minutes=4 + 42 / 60, melody=Melody(
        key=41, voice="musicbox", arp="harp", pulse=0.68, rest=(2.5, 5.5),
        chords=((0, 7, 12, 16, 21), (-3, 9, 12, 16, 19), (2, 9, 14, 17, 21), (-5, 7, 12, 14, 19)),
        low=65, top=84)),
    # B flat major, harp with glass answering
    Track(5, "Slow Orchard", None, 601, minutes=5 + 12 / 60, melody=Melody(
        key=46, voice="harp", reply="glass", arp="glass", pulse=0.76, rest=(2.5, 6.0),
        chords=((0, 7, 12, 16, 19), (-7, 5, 9, 12, 16), (-3, 4, 9, 12, 16), (2, 9, 12, 17)),
        low=65, top=84)),
    # E minor, bells: the turn
    Track(6, "Blue Hour", None, 701, minutes=5 + 6 / 60, melody=Melody(
        key=40, scale=OPEN, voice="bell", arp="glass", pulse=0.80, rest=(3.0, 7.0),
        chords=((0, 12, 15, 19, 22), (-2, 10, 14, 17, 22), (3, 10, 15, 19, 22), (5, 12, 15, 20)),
        chord_s=(16.0, 24.0), low=62, top=83, melody_db=8.0)),
    # B minor, low bells, long gaps
    Track(7, "Far Lighthouse", None, 809, minutes=5 + 24 / 60, melody=Melody(
        key=47, scale=MINOR, voice="bell", arp="glass", pulse=0.82, rest=(6.0, 12.0),
        chords=((0, 7, 12, 15, 19), (-4, 3, 8, 12, 15), (-7, 5, 8, 12, 15), (-2, 5, 10, 12)),
        chord_s=(18.0, 26.0), low=59, top=76, melody_db=8.0, arp_db=0.0, wet=0.65)),
    # A minor, low harp, the slowest pulse: sample B
    Track(8, "Last Ember", None, 223, minutes=5 + 48 / 60, melody=Melody(
        key=45, scale=MINOR, voice="harp", arp="glass", pulse=0.86, rest=(3.5, 7.5),
        chords=((0, 7, 12, 15, 19), (-4, 3, 8, 12, 15), (3, 7, 10, 15, 19), (-2, 5, 10, 12, 17)),
        chord_s=(16.0, 24.0), low=62, top=82)),
]
