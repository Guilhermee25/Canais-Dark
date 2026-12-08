# Gera narração + efeitos + música e timeline.json
# uso: python3 script.py <projeto> [voz]
import json, re, sys, numpy as np, soundfile as sf
from scipy.signal import resample_poly
from kokoro_onnx import Kokoro
import os, importlib
sfx = importlib.import_module(os.environ.get('SFXLIB', 'sfx8'))

PROJ = sys.argv[1]
VOICE = sys.argv[2] if len(sys.argv) > 2 else "pm_alex"
SPEED = 1.05
SR = sfx.SR
SCENES = json.load(open(f"{PROJ}/roteiro.json"))

def clean(t): return re.sub(r"[\*\[\]]", "", t)

k = Kokoro("kokoro.onnx" if __import__('os').path.exists("kokoro.onnx") else "../kokoro.onnx",
           "voices.bin" if __import__('os').path.exists("voices.bin") else "../voices.bin")
parts, t0 = [], 0.0
events, sfx_ev = [], []   # events: visuais (shake/punch); sfx_ev: (tempo, nome, ganho)
for i, s in enumerate(SCENES):
    a, sr = k.create(clean(s.get("say", s["cap"])), voice=VOICE, speed=SPEED, lang="pt-br")
    a = resample_poly(a, SR, sr)
    nz = np.where(np.abs(a) > 0.01)[0]
    a = a[: nz[-1] + 1] if len(nz) else a
    lead = 0.12 if i > 0 else 0.0                     # respiro para a transição
    gap = 0.18 if s["id"] != "cta" else 1.8
    speak = len(a) / SR
    a = np.concatenate([np.zeros(int(SR * lead)), a, np.zeros(int(SR * gap))])
    parts.append(a)
    toks = s["cap"].split(); lens = [len(clean(w)) + 1.5 for w in toks]
    tot = sum(lens); cur = t0 + lead + 0.03; words = []
    for w, L in zip(toks, lens):
        d = speak * L / tot
        words.append(dict(w=w, s=round(cur, 3), e=round(cur + d, 3)))
        if w.startswith('['):                          # palavra-etiqueta: pop + zoom de impacto
            sfx_ev.append((cur, 'pop', 0.7)); events.append(dict(k='punch', t=round(cur, 3), a=1))
        elif w.startswith('*'):
            sfx_ev.append((cur, 'popsmall', 0.45)); events.append(dict(k='punch', t=round(cur, 3), a=0.5))
        cur += d
    s.update(start=round(t0, 3), dur=round(len(a) / SR, 3), words=words)
    if i > 0: sfx_ev.append((t0 - 0.12, 'whoosh', 0.8))
    for name, at, *g in s.get("sfx", []):
        tt = t0 + at
        if name == 'riser': tt -= 1.3
        sfx_ev.append((tt, name, g[0] if g else 0.8))
        if name in ('boom',): events.append(dict(k='shake', t=round(t0 + at, 3), a=1))
        if name in ('buzz', 'glitch'): events.append(dict(k='shake', t=round(t0 + at, 3), a=0.5))
    t0 += len(a) / SR

voice = np.concatenate(parts); n = len(voice); total = n / SR
fx = np.zeros(n + SR * 2)
cache = {}
for tt, name, g in sfx_ev:
    if name not in cache: cache[name] = sfx.LIB[name]()
    x = cache[name]; i0 = max(0, int(tt * SR))
    fx[i0:i0+len(x)] += x[: len(fx) - i0] * g
fx = fx[:n]
mus = sfx.music(total)[:n]
MUSG = float(os.environ.get('MUSG', '0.16'))
# ducking: música abaixa quando a voz fala
env = np.convolve(np.abs(voice), np.ones(int(SR*0.15))/int(SR*0.15), 'same')
env = env / (env.max() + 1e-9)
duck = 1 - 0.65 * np.clip(env * 4, 0, 1)
mix = _v = voice / (np.abs(voice).max() + 1e-9) * 0.9 + fx * 0.55 + mus * MUSG * duck
mix = np.tanh(mix * 1.1) * 0.95                       # limitador suave
sf.write(f"{PROJ}/audio.wav", mix.astype(np.float32), SR)
json.dump(dict(total=round(total, 3), scenes=SCENES, events=events), open(f"{PROJ}/timeline.json", "w"), ensure_ascii=False, indent=1)
print("total", round(total, 1), "sfx", len(sfx_ev))
