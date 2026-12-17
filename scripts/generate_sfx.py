#!/usr/bin/env python3
"""
V3 Sound-Design-Pack für Conrad KI Faceless Studio:
- tech_pulse.wav  (Subtiler, treibender 116-BPM Tech-Pulse — hält Energie & Tempo hoch!)
- sub_hit.wav     (Kino-Sub-Bass-Impact für Hook & Stempel)
- tick.wav        (Crisp UI-Click für Schalter, Klick-Kette & Checkmarks)
- pop.wav         (Weicher UI-Pop für fliegende Elemente)
"""
from pathlib import Path
import numpy as np
import soundfile as sf

SR = 48000
OUT = Path(__file__).resolve().parent.parent / "public" / "sfx"
OUT.mkdir(parents=True, exist_ok=True)


def make_sub_hit():
    dur = 0.55
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    freq = 38.0 + 95.0 * np.exp(-t * 12.0)
    phase = 2 * np.pi * np.cumsum(freq) / SR
    env = np.minimum(1.0, t / 0.005) * np.exp(-t * 5.8)
    sig = np.tanh((np.sin(phase) * env + 0.3 * np.sin(2 * phase) * np.exp(-t * 18.0)) * 1.5) * 0.72
    sf.write(OUT / "sub_hit.wav", sig.astype(np.float32), SR)


def make_tick():
    dur = 0.055
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    env = np.exp(-t * 115.0)
    sig = (np.sin(2 * np.pi * 1850 * t) * 0.6 + np.sin(2 * np.pi * 3400 * t) * 0.4) * env * 0.52
    sf.write(OUT / "tick.wav", sig.astype(np.float32), SR)


def make_pop():
    dur = 0.09
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    freq = 320.0 + 520.0 * np.exp(-t * 35.0)
    phase = 2 * np.pi * np.cumsum(freq) / SR
    env = np.minimum(1.0, t / 0.004) * np.exp(-t * 38.0)
    sf.write(OUT / "pop.wav", (np.sin(phase) * env * 0.45).astype(np.float32), SR)


def make_tech_pulse():
    """Subtiler, moderner 116-BPM Minimal-Tech-Pulse (treibt vorwärts ohne zu nerven)."""
    dur = 50.0
    n = int(SR * dur)
    t = np.linspace(0, dur, n, endpoint=False)
    bpm = 116.0
    beat_sec = 60.0 / bpm
    sig = np.zeros(n, dtype=np.float64)

    # Warmer Sub-Pad in D-Moll
    for f, a in [(73.42, 0.20), (146.83, 0.12), (220.0, 0.06)]:
        sig += a * np.sin(2 * np.pi * f * t)

    # Treibender, sehr weicher 8tel-Pulse + gedämpfter Kick auf 1 und 3
    step_sec = beat_sec / 2.0
    num_steps = int(dur / step_sec)
    for s in range(num_steps):
        start = int(s * step_sec * SR)
        # Weicher Kick alle 2 Beats
        if s % 4 == 0:
            kd = int(0.14 * SR)
            if start + kd < n:
                kt = np.linspace(0, 0.14, kd, endpoint=False)
                kf = 48.0 + 62.0 * np.exp(-kt * 28.0)
                kp = 2 * np.pi * np.cumsum(kf) / SR
                sig[start:start + kd] += 0.36 * np.sin(kp) * np.exp(-kt * 20.0)
        # Subtiler Hi-Tick auf Off-Beats (erzeugt Tempo-Gefühl!)
        td = int(0.03 * SR)
        if start + td < n:
            tt = np.linspace(0, 0.03, td, endpoint=False)
            amp = 0.09 if (s % 2 == 1) else 0.04
            sig[start:start + td] += amp * np.sin(2 * np.pi * (920 if s % 2 == 1 else 620) * tt) * np.exp(-tt * 95.0)

    fade = np.minimum(1.0, t / 0.4) * np.minimum(1.0, (dur - t) / 1.0)
    sig = (sig / (np.max(np.abs(sig)) + 1e-8)) * 0.24 * fade
    sf.write(OUT / "ambient_bed.wav", sig.astype(np.float32), SR)


if __name__ == "__main__":
    make_sub_hit()
    make_tick()
    make_pop()
    make_tech_pulse()
    print(f"[SFX V3] Treibender Tech-Pulse + Impacts erstellt in {OUT}")
