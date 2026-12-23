import numpy as np
SR = 24000
def bgm(dur, seed=5):
    N = int(dur * SR); out = np.zeros(N); rng = np.random.default_rng(seed)
    def add(t, sig, g):
        i = int(t * SR); j = min(N, i + len(sig))
        if i < N: out[i:j] += sig[:j - i] * g
    def lp(x, k): return np.convolve(x, np.ones(k) / k, 'same')
    def pulse(f, d=0.5):
        n = int(d * SR); x = np.arange(n) / SR
        return np.sin(2 * np.pi * f * x * (1 + 0.5 * np.exp(-x / 0.03))) * np.exp(-x / 0.16) * np.minimum(1, x / 0.004)
    def pad(fs, d):
        n = int(d * SR); x = np.arange(n) / SR
        e = np.minimum(1, x / 1.5) * np.minimum(1, (d - x) / 1.5)
        s = sum(np.sin(2 * np.pi * f * x + 0.3 * np.sin(2 * np.pi * 0.2 * x + i)) for i, f in enumerate(fs))
        return lp(s * e / len(fs), 6)
    def pluck(f, d=2.5):
        n = int(d * SR); x = np.arange(n) / SR
        return (np.sin(2 * np.pi * f * x) + 0.2 * np.sin(4 * np.pi * f * x)) * np.exp(-x / 0.7) * np.minimum(1, x / 0.003)
    BAR = 60 / 66 * 4
    chords = [(73.4, [146.8, 174.6, 220.0]), (58.3, [116.5, 174.6, 233.1]), (65.4, [130.8, 196.0, 261.6]), (55.0, [110.0, 164.8, 220.0])]
    mel = [[(1.0, 587.3), (2.5, 440.0)], [(1.5, 466.2)], [(0.5, 523.3), (2.0, 392.0)], [(1.0, 440.0), (3.0, 329.6)]]
    t = 0.0; k = 0
    while t < dur:
        root, fs = chords[k % 4]; b = BAR / 4
        add(t, pad(fs, BAR + 1.5), 0.10)
        for i in (0, 0.5, 2, 2.5): add(t + i * b, pulse(root), 0.22)
        for (bt, f) in mel[k % 4]: add(t + bt * b, pluck(f), 0.05)
        t += BAR; k += 1
    d0 = int(0.31 * SR); out[d0:] += out[:-d0] * 0.25
    return out
