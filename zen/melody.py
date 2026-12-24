"""Generated melodies on bells, glass and harp over warm pads: music, not noise.

Built for the wandering-chimes album (2026-12). DistroKid does not distribute
noise, and chimes laid over a noise bed were rejected as "not music"
(docs/zen.md, "Distribution"), so nothing here uses `zen/noise.py`. A track is
three layers in one key:

- **pads**: a slow chord progression, each chord 14-24 s, crossfaded;
- **arpeggio**: the chord played once, upward and quiet, as it arrives;
- **melody**: phrases of 4 to 7 notes with rests between them.

The melody's contour is 1/f ("fractal") noise, the Voss method: several random
values, each refreshed half as often as the one before, summed. Nearby notes
stay close and the line still wanders over minutes, so it never loops and
never sounds random. A phrase starts and ends on a note of the chord under it,
and about one phrase in three answers the last one with the same rhythm and
shape, which is what makes it a tune and not a wind chime.

High bright accents irritate some listeners, so the melody stays under
`top` (MIDI 88, 1319 Hz) and every voice is lowpassed.

**Nothing here is a treatment**, and no track is a masker: measure with
`noise.band_energy` before describing one.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy.signal import butter, fftconvolve, sosfilt

from zen.noise import SR

# voice: ((frequency ratio, amplitude, decay as a fraction of ring), ...),
#        ring in seconds at MIDI 72, attack in seconds, lowpass in Hz
VOICES = {
    # struck bar, the partials of zen/chime.py
    "bell":  (((1.0, 1.0, 1.0), (2.0, 0.18, 0.6), (2.76, 0.26, 0.4), (5.40, 0.05, 0.2)),
              5.0, 0.008, 4500.0),
    # rubbed or softly struck glass: almost a sine, slow to speak
    "glass": (((1.0, 1.0, 1.0), (2.0, 0.10, 0.7), (3.0, 0.05, 0.4), (4.2, 0.03, 0.2)),
              6.0, 0.035, 4000.0),
    # plucked string: harmonic, the upper ones gone quickly
    "harp":  (tuple((float(k), 1.0 / k ** 1.5, 1.0 / k ** 0.8) for k in range(1, 9)),
              3.2, 0.004, 4500.0),
    # celesta or music box: a clear octave-and-a-fifth above the note
    "celesta": (((1.0, 1.0, 1.0), (2.0, 0.08, 0.5), (3.0, 0.16, 0.35), (4.0, 0.12, 0.3)),
                3.0, 0.005, 4500.0),
    # plucked steel tine: a pure note with a tiny high tick at its start
    "musicbox": (((1.0, 1.0, 1.0), (2.0, 0.12, 0.5), (6.27, 0.12, 0.12)),
                 2.6, 0.004, 4500.0),
}


def midi_hz(m: float) -> float:
    return 440.0 * 2 ** ((m - 69) / 12)


@dataclass(frozen=True)
class Melody:
    """One track.

    key        MIDI note of the tonic, in the pad's octave (48 = C3)
    scale      semitones the melody may use; a pentatonic never clashes with
               the chords below
    chords     progression, each a tuple of semitones above `key`; the first
               note is doubled an octave down as the bass
    voice      the melody's sound, `arp` the arpeggio's (None for no arpeggio)
    reply      a second voice for the phrases that answer the last one (None
               keeps them on `voice`)
    pulse      seconds per step; a note lasts 1 to 3 steps
    rest       (shortest, longest) silence between phrases, seconds
    chord_s    (shortest, longest) length of a chord, seconds
    low, top   MIDI range of the melody
    melody_db  melody note peak against the pads' RMS
    arp_db     the same for the arpeggio
    wet        reverb amount against the dry signal
    """
    key: int = 48
    scale: tuple[int, ...] = (0, 2, 4, 7, 9)
    chords: tuple[tuple[int, ...], ...] = ((0, 7, 12, 14, 16), (-3, 4, 9, 12, 16),
                                           (-7, 5, 9, 12, 16), (-5, 7, 12, 14, 19))
    voice: str = "glass"
    arp: str | None = "harp"
    reply: str | None = None
    pulse: float = 0.72
    rest: tuple[float, float] = (2.5, 6.0)
    chord_s: tuple[float, float] = (14.0, 22.0)
    low: int = 67
    top: int = 88
    melody_db: float = 9.0
    arp_db: float = 2.0
    wet: float = 0.5


def note(voice: str, m: int, seed: int) -> np.ndarray:
    """One struck or plucked note, stereo, peak 1.0. Lower notes ring longer.
    The channels differ by a 0.3 cent detune and their partial phases."""
    partials, ring, attack, lowpass = VOICES[voice]
    ring *= 2 ** ((72 - m) / 24)
    n = int(ring * 1.1 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed + m)
    att = int(attack * SR)
    env = np.ones(n)
    env[:att] = 0.5 - 0.5 * np.cos(np.pi * np.arange(att) / att)
    sos = butter(2, lowpass, btype="low", fs=SR, output="sos")
    chans = []
    for cents in (-0.15, 0.15):
        f0 = midi_hz(m) * 2 ** (cents / 1200)
        x = np.zeros(n)
        for ratio, amp, dec in partials:
            if f0 * ratio < 9000:
                x += (amp * np.exp(-t * 6.91 / (ring * dec))
                      * np.sin(2 * np.pi * f0 * ratio * t + rng.uniform(0, 2 * np.pi)))
        chans.append(sosfilt(sos, x * env))
    x = np.stack(chans, axis=1)
    k = int(0.2 * SR)
    x[-k:] *= np.linspace(1, 0, k)[:, None]
    return (x / np.max(np.abs(x))).astype(np.float32)


def _wavetable(size: int = 4096) -> np.ndarray:
    """One warm cycle: eight harmonics falling fast."""
    p = 2 * np.pi * np.arange(size + 1) / size
    return sum(np.sin(k * p) / k ** 1.9 for k in range(1, 9)).astype(np.float32)


def _pad_chord(notes: list[int], length: float, attack: float, release: float,
               rng: np.random.Generator) -> np.ndarray:
    """One held chord. Every note is three slightly detuned copies a side,
    swelling on its own slow cycle so the chord is never still."""
    n = int(length * SR)
    t = np.arange(n, dtype=np.float64) / SR
    table = _wavetable()
    size = len(table) - 1
    out = np.zeros((n, 2), dtype=np.float32)
    for j, m in enumerate(notes):
        amp = 1.0 if j == 0 else 0.75 * 2 ** (-(m - 48) / 24)
        swell = 1 + 0.25 * np.sin(2 * np.pi * rng.uniform(0.05, 0.12) * t
                                  + rng.uniform(0, 2 * np.pi))
        for ch in range(2):
            v = np.zeros(n, dtype=np.float32)
            for cents in (-5.0, 0.5, 5.5):
                f = midi_hz(m) * 2 ** ((cents + rng.uniform(-1, 1)) / 1200)
                ph = (f * t + rng.uniform()) % 1.0 * size
                i = ph.astype(np.int32)
                fr = (ph - i).astype(np.float32)
                v += table[i] * (1 - fr) + table[i + 1] * fr
            out[:, ch] += (amp * swell).astype(np.float32) * v
    a, r = int(attack * SR), int(release * SR)
    out[:a] *= (np.sin(np.linspace(0, np.pi / 2, a)) ** 2)[:, None].astype(np.float32)
    out[-r:] *= (np.cos(np.linspace(0, np.pi / 2, r)) ** 2)[:, None].astype(np.float32)
    return out


def _reverb_ir(seed: int, t60: float = 4.5) -> np.ndarray:
    """A dark hall: decaying noise in three bands, the high one gone first."""
    n = int(t60 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed + 9000)
    ir = np.zeros((n, 2))
    for lo, hi, frac, amp in ((150, 700, 1.0, 1.0), (700, 2500, 0.7, 0.7),
                              (2500, 6000, 0.35, 0.35)):
        sos = butter(2, [lo, hi], btype="band", fs=SR, output="sos")
        for ch in range(2):
            ir[:, ch] += amp * sosfilt(sos, rng.normal(0, 1, n)) * np.exp(-6.91 * t / (t60 * frac))
    pre = int(0.025 * SR)
    ir = np.vstack([np.zeros((pre, 2)), ir])
    return ir / np.sqrt(np.sum(ir ** 2, axis=0))


class _Fractal:
    """Voss 1/f values around 0, about -1 to 1."""

    def __init__(self, rng: np.random.Generator, layers: int = 5):
        self.rng, self.k = rng, 0
        self.v = rng.uniform(-1, 1, layers)

    def next(self) -> float:
        self.k += 1
        for i in range(len(self.v)):
            if self.k % (2 ** i) == 0:
                self.v[i] = self.rng.uniform(-1, 1)
        return float(np.sum(self.v) / np.sqrt(len(self.v)))


def compose(duration: float, m: Melody, seed: int) -> dict:
    """The score: chords as (start, length, notes), melody and arpeggio as
    (time, midi, velocity, voice). The last chord is the first one, so it
    ends home."""
    rng = np.random.default_rng(seed)
    chords, t, i = [], 0.0, 0
    while t < duration:
        length = float(rng.uniform(*m.chord_s))
        last = t + length + m.chord_s[0] > duration
        c = m.chords[0] if last else m.chords[i % len(m.chords)]
        if last:
            length = duration - t
        chords.append((t, length, [m.key + s for s in c]))
        t, i = t + length, i + 1
        if last:
            break

    def chord_at(x: float) -> list[int]:
        return next((c[2] for c in reversed(chords) if c[0] <= x), chords[0][2])

    pool = [p for p in range(m.low, m.top + 1) if (p - m.key) % 12 in m.scale]
    mid, half = (len(pool) - 1) / 2, (len(pool) - 1) / 2

    def snap(p: int, x: float) -> int:
        tones = {c % 12 for c in chord_at(x)}
        return min((q for q in pool if q % 12 in tones), key=lambda q: (abs(q - p), q))

    frac = _Fractal(rng)
    melody: list[tuple[float, int, float, str]] = []
    prev: tuple[list[int], list[int]] | None = None
    t = 5.0
    while True:
        voice = m.voice
        if prev and rng.random() < 0.35:                    # answer the last phrase
            voice = m.reply or m.voice
            steps, shape = prev
            shift = int(rng.choice([-2, -1, 1, 2]))
            idx = [int(np.clip(s + shift, 0, len(pool) - 1)) for s in shape]
        else:
            count = int(rng.integers(4, 8))
            steps = [int(s) for s in rng.choice([1, 1, 2, 2, 3], count)]
            idx = [int(np.clip(round(mid + half * 0.95 * frac.next()), 0, len(pool) - 1))
                   for _ in range(count)]
        prev = (steps, idx)
        while steps and t + sum(steps) * m.pulse > duration - 8.0:
            steps, idx = steps[:-1], idx[:-1]               # shorten the last phrase to fit
        if len(steps) < 3:
            break
        for k, (s, j) in enumerate(zip(steps, idx)):
            p = pool[j]
            if k in (0, len(idx) - 1):
                p = snap(p, t)
            swell = 0.75 + 0.25 * np.sin(np.pi * (k + 0.5) / len(idx))
            melody.append((t + float(rng.normal(0, 0.012)), p,
                           swell * float(rng.uniform(0.85, 1)), voice))
            t += s * m.pulse
        t += float(rng.uniform(*m.rest))

    arp = []
    if m.arp:
        for start, length, notes in chords:
            if length < 8:
                continue
            for k, p in enumerate(sorted(notes)[1:]):
                arp.append((start + 1.5 + k * m.pulse / 2 + float(rng.normal(0, 0.01)),
                            p + 12, 0.7 + 0.08 * k, m.arp))
    return {"chords": chords, "melody": melody, "arp": arp}


def render_melody(duration: float, m: Melody, seed: int, fade: float = 4.0
                  ) -> tuple[np.ndarray, dict]:
    """Stereo float32 at SR, peak 0.9, and what was played."""
    n = int(duration * SR)
    score = compose(duration, m, seed)
    rng = np.random.default_rng(seed + 1)

    pads = np.zeros((n, 2), dtype=np.float32)
    attack, release = 4.0, 6.0
    for start, length, notes in score["chords"]:
        voiced = [notes[0] - 12 if notes[0] - 12 >= 31 else notes[0], *notes]
        c = _pad_chord(voiced, length + release, attack, release, rng)
        i = int(start * SR)
        c = c[: n - i]
        pads[i:i + len(c)] += c
    pads = sosfilt(butter(2, [38.0, 1800.0], btype="band", fs=SR, output="sos"),
                   pads, axis=0).astype(np.float32)
    k = min(n // 4, 10 * SR)
    rms = float(np.sqrt(np.mean(pads[k:-k] ** 2)))

    dry = np.zeros((n, 2), dtype=np.float32)
    cache: dict[tuple[str, int], np.ndarray] = {}
    for notes, db in ((score["melody"], m.melody_db), (score["arp"], m.arp_db)):
        for at, p, vel, voice in notes:
            if (voice, p) not in cache:
                cache[(voice, p)] = note(voice, p, seed)
            x = cache[(voice, p)]
            i = int(at * SR)
            pan = 0.5 + 0.22 * np.sin(p * 1.7)               # each pitch keeps its place
            g = vel * rms * 10 ** (db / 20)
            seg = x[: n - i] * np.array([np.cos(pan * np.pi / 2), np.sin(pan * np.pi / 2)],
                                        dtype=np.float32) * np.float32(np.sqrt(2) * g)
            dry[i:i + len(seg)] += seg

    ir = _reverb_ir(seed)
    send = dry + 0.35 * pads
    wet = np.stack([fftconvolve(send[:, c], ir[:, c])[:n] for c in range(2)], axis=1)
    x = pads + dry + m.wet * wet.astype(np.float32)

    f = int(fade * SR)
    ramp = (np.sin(np.linspace(0, np.pi / 2, f)) ** 2).astype(np.float32)
    x[:f] *= ramp[:, None]
    x[-f:] *= ramp[::-1][:, None]
    info = {"chords": len(score["chords"]), "melody_notes": len(score["melody"]),
            "pitches": len({p for _, p, *_ in score["melody"]})}
    return (x / np.max(np.abs(x)) * 0.9).astype(np.float32), info
