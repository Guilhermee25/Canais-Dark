# Produz um lote de vídeos pixel art a partir de um JSON de roteiros
# uso: python3 lote.py lote1.json [voz] [slug_inicial_para_retomar]
import json, os, sys, subprocess, re
BATCH = sys.argv[1]; VOICE = sys.argv[2] if len(sys.argv) > 2 else "pf_dora"
ONLY = sys.argv[3] if len(sys.argv) > 3 else None
here = os.path.dirname(os.path.abspath(__file__))
g = {}; exec(open(os.path.join(here, "templates.py")).read().split("# ---------- ícones extras")[0], g)
src = open(os.path.join(here, "templates.py")).read()
DEFAULT_SFX = eval(re.search(r"DEFAULT_SFX = (dict\(.*?\))\n\n", src, re.S).group(1))
videos = json.load(open(BATCH)); outdir = os.path.join(here, "saida", os.path.splitext(os.path.basename(BATCH))[0]); os.makedirs(outdir, exist_ok=True)
TR = ["mosaic", "wipe", "slide", "zoom", "slideup", "flash"]
for vi, v in enumerate(videos):
    if ONLY and v["slug"] < ONLY: continue
    proj = os.path.join(outdir, v["slug"]); os.makedirs(proj, exist_ok=True)
    rot = []
    for k, s in enumerate(v["scenes"]):
        s = dict(s); s.setdefault("sfx", DEFAULT_SFX.get(s["type"], [])); s.setdefault("trp", TR[(k + vi) % len(TR)]); rot.append(s)
    json.dump(rot, open(os.path.join(proj, "roteiro.json"), "w"), ensure_ascii=False, indent=1)
    open(os.path.join(proj, "legenda.txt"), "w").write(v["caption"])
    if v.get("caption_tiktok"): open(os.path.join(proj, "legenda_tiktok.txt"), "w").write(v["caption_tiktok"])
    if os.path.exists(os.path.join(proj, v["slug"] + ".mp4")) and os.environ.get("PULAR_PRONTOS"): print("pulado", v["slug"]); continue
    env = dict(os.environ, SFXLIB="sfx8", MUSG="0.2")
    subprocess.run(["python3", "script.py", proj, VOICE], cwd=here, env=env, check=True, stdout=subprocess.DEVNULL)
    subprocess.run(["python3", "pixel_render.py", proj, v["slug"] + ".mp4"], cwd=here, check=True, stdout=subprocess.DEVNULL)
    print("ok", v["slug"], flush=True)
