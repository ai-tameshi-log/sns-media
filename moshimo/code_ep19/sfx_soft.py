import numpy as np
SR = 24000
def _env(n, a, d):
    x = np.arange(n) / SR; return np.minimum(1, x / max(a, 1e-4)) * np.exp(-x / d)
def _lp(x, k): return np.convolve(x, np.ones(k) / k, 'same')
def _tone(f, dur, a=0.012, d=0.25, harm=(1, 0.15)):
    n = int(dur * SR); x = np.arange(n) / SR
    s = sum(h * np.sin(2 * np.pi * f * (i + 1) * x) for i, h in enumerate(harm))
    s = s * _env(n, a, d); fade = min(n, int(0.02 * SR)); s[-fade:] *= np.linspace(1, 0, fade); return s
def pon(f=660): return _tone(f, 0.45, 0.012, 0.14)
def coin_soft():
    a = _tone(784, 0.5, 0.01, 0.18); b = _tone(1046.5, 0.6, 0.01, 0.22) * 0.8
    out = np.zeros(int(0.7 * SR)); out[:len(a)] += a; s = int(0.09 * SR); out[s:s + len(b)] += b[:len(out) - s]; return out
def chime_soft(f=659.3):
    a = _tone(f, 1.6, 0.02, 0.6, (1, 0.25, 0.05)); b = _tone(f * 1.5, 1.5, 0.02, 0.55, (1, 0.2)) * 0.6
    out = np.zeros(int(1.8 * SR)); out[:len(a)] += a; s = int(0.14 * SR); out[s:s + len(b)] += b[:len(out) - s]; return out
def tap(): return _tone(440, 0.18, 0.004, 0.04, (1, 0.3))
def low_soft(): return _tone(73, 1.4, 0.06, 0.5, (1, 0.3))
def whoosh_soft(dur=1.2, seed=7):
    rng = np.random.default_rng(seed); n = int(dur * SR)
    s = _lp(rng.standard_normal(n), 30); return s * np.sin(np.pi * np.arange(n) / n) ** 2 * 0.5
def thud_soft(): return _tone(110, 0.4, 0.008, 0.09, (1, 0.4))
