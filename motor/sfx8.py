# Efeitos sonoros e música estilo 8-bit (chiptune), mesmos nomes da biblioteca sfx.py
import numpy as np
SR = 44100
rng = np.random.default_rng(5)
def T(d): return np.arange(int(SR * d)) / SR
def sq(f, d, duty=0.5):
    t = T(d)
    ph = (np.cumsum(f) / SR) % 1 if np.ndim(f) else (t * f) % 1
    return np.where(ph < duty, 1.0, -1.0)
def tri(f, d): t = T(d); return 2 * np.abs(2 * ((t * f) % 1) - 1) - 1
def nz(d, step=8): x = rng.choice([-1.0, 1.0], int(SR * d) // step + 1); return np.repeat(x, step)[: int(SR * d)]
def env(d, r=0, a=0.004): t = T(d); return np.minimum(1, t / a) * np.exp(-t * r)
def sweep(f0, f1, d): return np.geomspace(f0, f1, int(SR * d))
def blip(f=880, d=0.05, g=0.5): return sq(f, d) * env(d, 40) * g

def whoosh(): d = .3; return (nz(d, 3) * .5 + sq(sweep(300, 1800, d), d) * .2) * np.sin(np.pi * T(d) / d) * .6
def whooshdown(): d = .3; return (nz(d, 3) * .5 + sq(sweep(1800, 300, d), d) * .2) * np.sin(np.pi * T(d) / d) * .6
def pop(): d = .07; return sq(sweep(900, 1800, d), d, .5) * env(d, 30) * .5
def popsmall(): return blip(1568, .045, .35)
def ding(): return np.concatenate([blip(1319, .06), sq(1760, .35, .5) * env(.35, 9) * .45])
def coin(): return np.concatenate([blip(988, .06), sq(1319, .3, .5) * env(.3, 10) * .45])
def cash(): return np.concatenate([coin(), coin()[: int(SR * .15)]])
def boom(): d = .45; return (sq(sweep(140, 30, d), d) * .6 + nz(d, 20) * .5) * env(d, 7)
def riser(): d = 1.3; return sq(sweep(150, 1500, d), d, .25) * (T(d) / d) ** 2 * .35
def down(): d = .6; return sq(sweep(800, 100, d), d, .5) * env(d, 2) * .4
def buzz(): d = .3; return sq(110, d, .3) * .4
def click(): return nz(.015, 2) * env(.015, 200) * .3
def sparkle(): return np.concatenate([blip(f, .045, .35) for f in (1047, 1319, 1568, 2093, 2637)])
def glitch(): return np.concatenate([sq(rng.uniform(200, 2000), .025, .5) * .3 for _ in range(10)])
LIB = dict(whoosh=whoosh, whooshdown=whooshdown, pop=pop, popsmall=popsmall, ding=ding, coin=coin, cash=cash, boom=boom,
           riser=riser, down=down, buzz=buzz, click=click, sparkle=sparkle, glitch=glitch)

def music(total, bpm=120):
    n = int(SR * total) + SR; out = np.zeros(n)
    def put(x, s):
        i = int(s * SR)
        if i < n: out[i:i + len(x)] += x[: n - i]
    N = lambda m: 440 * 2 ** ((m - 69) / 12)
    step = 60 / bpm / 2
    prog = [(57, [69, 72, 76, 72]), (53, [65, 69, 72, 69]), (55, [67, 71, 74, 71]), (52, [64, 68, 71, 76])]
    mel = [76, None, 74, 72, 74, None, 72, 69, 72, None, 71, 69, 67, None, 69, None]
    for i in range(int(total / step) + 2):
        s = i * step; bass, arp = prog[(i // 8) % 4]
        put(sq(N(arp[i % 4] + 12), step * .8, .125) * env(step * .8, 10) * .05, s)       # arpejo
        if i % 2 == 0: put(tri(N(bass - 12), step * 1.8) * env(step * 1.8, 2) * .3, s)
        if i >= 16 and mel[i % 16]: put(sq(N(mel[i % 16]), step * .9, .25) * env(step * .9, 4) * .07, s)
        put(nz(.025, 2) * env(.025, 150) * .05, s)
        if i % 4 == 0: put(sq(sweep(160, 40, .1), .1) * env(.1, 30) * .25, s)
        if i % 4 == 2: put(nz(.1, 14) * env(.1, 30) * .12, s)
    return out / (np.abs(out).max() + 1e-9)
