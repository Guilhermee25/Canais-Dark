# Renderizador PIXEL ART para o formato explicativo (narração + legenda + efeitos + transições)
# uso: python3 pixel_render.py <projeto> [preview t1,t2,...] | <projeto> <saida.mp4>
import sys, json, math, importlib.util, subprocess, os
from PIL import Image, ImageDraw, ImageFont

W, H, SC, FPS = 180, 320, 6, 30
FB = ImageFont.truetype(os.path.join(os.path.dirname(__file__), "../fonts/SilkscreenBold.ttf"), 8)
FR = ImageFont.truetype(os.path.join(os.path.dirname(__file__), "../fonts/Silkscreen.ttf"), 8)
FBIG = ImageFont.truetype(os.path.join(os.path.dirname(__file__), "../fonts/SilkscreenBold.ttf"), 16)
clamp = lambda x, a=0, b=1: max(a, min(b, x))
ease = lambda x: 1 - (1 - clamp(x)) ** 3
lerp = lambda a, b, k: a + (b - a) * k
def back(x):
    x = clamp(x); c = 1.7; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2

# ---------- primitivas pixel ----------
SKIN, PANTS, SHOE = (236, 180, 140), (40, 52, 84), (28, 28, 36)
def grad(d, c1, c2, y0=0, y1=H, bands=10):
    # degradê em faixas (dithering de banda, estilo 16-bit)
    for i in range(bands):
        k = i / (bands - 1); c = tuple(int(lerp(a, b, k)) for a, b in zip(c1, c2))
        d.rectangle((0, y0 + (y1 - y0) * i // bands, W, y0 + (y1 - y0) * (i + 1) // bands), fill=c)
def ground(d, c, y=250):
    d.rectangle((0, y, W, H), fill=c); dk = tuple(max(0, v - 25) for v in c)
    for x in range(0, W, 6): d.point((x + (x // 6) % 3, y + 2), fill=dk); d.point((x + 3, y + 6), fill=dk)
def stars(d, t, c=(255, 255, 255)):
    for i in range(18):
        x = (i * 53) % W; y = int((i * 97 - t * (6 + i % 4 * 3)) % 220) + 20
        if (int(t * 4) + i) % 5: d.point((x, y), fill=c)
def person(d, x, y, g="m", shirt=None, mood="n", la=0, ra=0, phone=False, walk=0, s=1):
    shirt = shirt or ((70, 120, 230) if g == "m" else (160, 90, 230)); hair = (90, 56, 30) if g == "m" else (40, 28, 24)
    u = s
    # pernas
    o = int(round(math.sin(walk) * 3))
    d.rectangle((x - 5*u, y - 22*u, x - 2*u, y - 2*u + o), fill=PANTS); d.rectangle((x + 2*u, y - 22*u, x + 5*u, y - 2*u - o), fill=PANTS)
    d.rectangle((x - 7*u, y - 2*u + o, x - 2*u, y + o), fill=SHOE); d.rectangle((x + 2*u, y - 2*u - o, x + 7*u, y - o), fill=SHOE)
    # tronco
    d.rectangle((x - 7*u, y - 42*u, x + 7*u, y - 21*u), fill=shirt)
    d.rectangle((x - 7*u, y - 42*u, x + 7*u, y - 41*u), fill=tuple(min(255, v + 30) for v in shirt))
    # braços (ângulo em graus: 0 = para baixo, 90 = horizontal p/ fora, 160 = para cima)
    for side, a in ((-1, la), (1, ra)):
        sx, sy = x + side * 8 * u, y - 40 * u; L = 17 * u; r = math.radians(a)
        ex, ey = sx + side * math.sin(r) * L, sy + math.cos(r) * L
        d.line((sx, sy, ex, ey), fill=shirt, width=3*u); d.rectangle((ex - 1*u, ey - 1*u, ex + 1*u, ey + 1*u), fill=SKIN)
        if phone and side == 1: d.rectangle((ex - 2, ey - 6, ex + 3, ey + 2), fill=(30, 30, 30)); d.rectangle((ex - 1, ey - 5, ex + 2, ey), fill=(120, 210, 255))
    # cabeça
    d.rectangle((x - 2*u, y - 45*u, x + 2*u, y - 42*u), fill=SKIN)
    d.rectangle((x - 6*u, y - 56*u, x + 6*u, y - 45*u), fill=SKIN)
    d.rectangle((x - 6*u, y - 58*u, x + 6*u, y - 54*u), fill=hair)
    if g == "f": d.rectangle((x - 7*u, y - 58*u, x - 5*u, y - 44*u), fill=hair); d.rectangle((x + 5*u, y - 58*u, x + 7*u, y - 44*u), fill=hair)
    else: d.rectangle((x - 6*u, y - 54*u, x - 5*u, y - 51*u), fill=hair)
    d.point((x - 3*u, y - 51*u), fill=(20, 20, 20)); d.point((x + 3*u, y - 51*u), fill=(20, 20, 20))
    if mood == "happy": d.line((x - 2*u, y - 48*u, x + 2*u, y - 48*u), fill=(150, 50, 50)); d.point((x - 3*u, y - 49*u), fill=(150, 50, 50)); d.point((x + 3*u, y - 49*u), fill=(150, 50, 50))
    elif mood == "sad": d.line((x - 2*u, y - 48*u, x + 2*u, y - 48*u), fill=(150, 50, 50)); d.point((x - 3*u, y - 47*u), fill=(150, 50, 50)); d.point((x + 3*u, y - 47*u), fill=(150, 50, 50))
    else: d.line((x - 1*u, y - 48*u, x + 1*u, y - 48*u), fill=(150, 50, 50))
def coin(d, x, y, r=5):
    d.ellipse((x - r, y - r, x + r, y + r), fill=(200, 140, 0)); d.ellipse((x - r + 1, y - r + 1, x + r - 1, y + r - 1), fill=(255, 205, 50))
    d.rectangle((x - 1, y - r + 3, x, y + r - 3), fill=(200, 140, 0))
def bill(d, x, y):
    d.rectangle((x - 9, y - 5, x + 9, y + 5), fill=(70, 170, 100)); d.rectangle((x - 7, y - 3, x + 7, y + 3), outline=(40, 120, 70)); d.point((x, y), fill=(200, 255, 210))
def heart(d, x, y, s=1, c=(255, 70, 100)):
    pts = ["01100110", "11111111", "11111111", "01111110", "00111100", "00011000"]
    for j, row in enumerate(pts):
        for i, ch in enumerate(row):
            if ch == "1": d.rectangle((x + (i - 4) * s, y + (j - 3) * s, x + (i - 3) * s - 1, y + (j - 2) * s - 1), fill=c)
def wallet(d, x, y, open_=0):
    d.rectangle((x - 18, y - 10, x + 18, y + 12), fill=(120, 72, 40)); d.rectangle((x - 18, y - 10 - int(open_ * 6), x + 18, y - 3 - int(open_ * 6)), fill=(150, 95, 55))
    d.rectangle((x + 8, y - 1, x + 18, y + 6), fill=(90, 54, 28)); d.point((x + 13, y + 2), fill=(255, 210, 60))
def phone_big(d, x, y, txt1="", txt2="", c=(120, 210, 255)):
    d.rectangle((x - 16, y - 28, x + 16, y + 28), fill=(30, 30, 36)); d.rectangle((x - 13, y - 24, x + 13, y + 21), fill=c)
    if txt1: d.text((x, y - 10), txt1, font=FB, fill=(255, 255, 255), anchor="mm")
    if txt2: d.text((x, y + 4), txt2, font=FB, fill=(255, 255, 255), anchor="mm")
def food(d, x, y):
    d.polygon([(x - 10, y - 5), (x + 10, y - 5), (x + 8, y + 8), (x - 8, y + 8)], fill=(240, 80, 100)); d.rectangle((x - 11, y - 8, x + 11, y - 5), fill=(200, 60, 80))
    d.rectangle((x - 1, y - 1, x + 1, y + 5), fill=(255, 255, 255)); d.rectangle((x - 3, y + 1, x + 3, y + 3), fill=(255, 255, 255))
def piggy(d, x, y, s=1):
    P = (255, 150, 180); D = (230, 110, 150)
    d.ellipse((x - 18*s, y - 13*s, x + 18*s, y + 13*s), fill=P); d.ellipse((x + 12*s, y - 6*s, x + 22*s, y + 4*s), fill=D)
    d.point((x + 15*s, y - 1*s), fill=(120, 40, 70)); d.point((x + 19*s, y - 1*s), fill=(120, 40, 70)); d.rectangle((x + 8*s, y - 7*s, x + 9*s, y - 6*s), fill=(20, 20, 20))
    d.polygon([(x + 4*s, y - 12*s), (x + 8*s, y - 18*s), (x + 10*s, y - 11*s)], fill=D)
    d.rectangle((x - 12*s, y + 10*s, x - 8*s, y + 17*s), fill=D); d.rectangle((x + 6*s, y + 10*s, x + 10*s, y + 17*s), fill=D)
    d.rectangle((x - 5*s, y - 14*s, x + 5*s, y - 13*s), fill=(120, 40, 70))
def crown(d, x, y, c=(255, 210, 60), o=(200, 140, 0), s=1):
    d.polygon([(x - 14*s, y + 6*s), (x - 14*s, y - 8*s), (x - 7*s, y - 1*s), (x, y - 10*s), (x + 7*s, y - 1*s), (x + 14*s, y - 8*s), (x + 14*s, y + 6*s)], fill=c, outline=o)
def chain(d, x, y):
    for i in range(5): d.ellipse((x - 28 + i * 11, y - 4, x - 18 + i * 11, y + 4), outline=(170, 175, 190), width=2)
def brain(d, x, y, glow=0, s=1):
    if glow > 0:
        for r, a in ((40, 60), (30, 110)): d.ellipse((x - r*s, y - r*s, x + r*s, y + r*s), fill=(255, 250, 220) if a > 80 else (255, 230, 240))
    P, D = (245, 150, 185), (215, 100, 145)
    for cx, cy, r in ((-10, -4, 10), (0, -9, 11), (10, -5, 10), (11, 4, 8), (-9, 5, 9), (1, 4, 10)):
        d.ellipse((x + (cx - r)*s, y + (cy - r)*s, x + (cx + r)*s, y + (cy + r)*s), fill=P)
    d.line((x - 14*s, y - 4*s, x - 4*s, y - 6*s, x + 4*s, y - 2*s), fill=D); d.line((x - 6*s, y + 6*s, x + 12*s, y + 3*s), fill=D)
    d.rectangle((x - 1*s, y + 12*s, x + 3*s, y + 22*s), fill=D)
def arrow_up(d, x, y, c=(80, 230, 130), s=1):
    d.polygon([(x, y - 10*s), (x + 8*s, y - 1*s), (x + 3*s, y - 1*s), (x + 3*s, y + 8*s), (x - 3*s, y + 8*s), (x - 3*s, y - 1*s), (x - 8*s, y - 1*s)], fill=c)
def sun(d, x, y, t):
    r = 18 + int(math.sin(t * 3) * 1.5)
    d.ellipse((x - r - 6, y - r - 6, x + r + 6, y + r + 6), fill=(255, 245, 190)); d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 230, 110))
def pill(d, x, y, s, c=(130, 70, 230)):
    w = int(d.textlength(s, font=FB)); d.rectangle((x - w // 2 - 4, y - 7, x + w // 2 + 3, y + 6), fill=c)
    d.rectangle((x - w // 2 - 4, y - 7, x + w // 2 + 3, y + 6), outline=tuple(min(255, v + 60) for v in c))
    d.text((x, y), s, font=FB, fill=(255, 255, 255), anchor="mm")
def qmark(d, x, y, c): d.text((x, y), "?", font=FBIG, fill=c, anchor="mm")
def pop_s(lt, dl=0, du=0.35): return back((lt - dl) / du)

# ---------- cenas (projeto) ----------
def load_templates():
    g = {k: v for k, v in globals().items() if not k.startswith("__")}
    exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "templates.py")).read(), g)
    return g
def load_scenes(proj):
    if not os.path.exists(os.path.join(proj, "scenes_pixel.py")): return {}
    spec = importlib.util.spec_from_file_location("scenes", os.path.join(proj, "scenes_pixel.py"))
    m = importlib.util.module_from_spec(spec); m.__dict__.update({k: v for k, v in globals().items() if not k.startswith("__")})
    spec.loader.exec_module(m); return m.SCENES

# ---------- transições pixel ----------
def mosaic(im, k):   # k: 0 nítido -> 1 bloco grande
    b = max(1, int(1 + k * 14)); return im.resize((max(1, W // b), max(1, H // b)), Image.NEAREST).resize((W, H), Image.NEAREST)
def zoom(im, z, cx=W/2, cy=H/2):
    if abs(z - 1) < 0.01: return im
    if z > 1:
        w, h = W / z, H / z; x0 = clamp(cx - w / 2, 0, W - w); y0 = clamp(cy - h / 2, 0, H - h)
        return im.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize((W, H), Image.NEAREST)
    small = im.resize((max(1, int(W * z)), max(1, int(H * z))), Image.NEAREST); bg = Image.new("RGB", (W, H), (0, 0, 0)); bg.paste(small, ((W - small.width) // 2, (H - small.height) // 2)); return bg
TR = 0.3
def transition(a, b, k, kind):
    if kind == "mosaic": return mosaic(a, k * 2) if k < .5 else mosaic(b, (1 - k) * 2)
    if kind == "wipe":
        out = a.copy(); x = int(W * ease(k)); step = 6
        for yy in range(0, H, step):
            xx = x + (8 if (yy // step) % 2 else 0); out.paste(b.crop((0, yy, max(0, min(W, xx)), yy + step)), (0, yy))
        return out
    if kind == "slide":
        out = Image.new("RGB", (W, H)); o = int(W * ease(k)); out.paste(a, (-o, 0)); out.paste(b, (W - o, 0)); return out
    if kind == "slideup":
        out = Image.new("RGB", (W, H)); o = int(H * ease(k)); out.paste(a, (0, -o)); out.paste(b, (0, H - o)); return out
    if kind == "zoom": return zoom(a, 1 + 3 * k * 2) if k < .5 else zoom(b, 1 + 3 * (1 - k) * 2)
    if kind == "flash":
        base = a if k < .5 else b; wht = Image.new("RGB", (W, H), (255, 255, 255)); return Image.blend(base, wht, math.sin(k * math.pi) * .85)
    return b
KINDS = ["mosaic", "wipe", "slide", "zoom", "slideup", "flash"]

# ---------- legenda ----------
def chunk(ws, t):
    start = 0
    for j in range(len(ws)):
        if j - start >= 4 or (j > start and ws[j - 1]["w"][-1] in ".,:?" and j - start >= 2):
            if ws[j]["s"] <= t: start = j
            else: break
    end = start
    while end < len(ws) and end - start < 4 and not (end > start and ws[end - 1]["w"][-1] in ".,:?" and end - start >= 2): end += 1
    return ws[start:end]
def captions(dd, ws, t, base=None):
    CW, CH = 90, 60
    layer = Image.new("RGBA", (CW, CH), (0, 0, 0, 0)); d = ImageDraw.Draw(layer); d.fontmode = "1"
    words = chunk(ws, t)
    items = []
    # estado de destaque considerando a frase inteira (destaques com várias palavras)
    state = {}; mode = ""
    for j, o in enumerate(ws):
        w = o["w"]; k = mode
        if w.startswith("*"): k = "y"; mode = "y"
        if w.startswith("["): k = "p"; mode = "p"
        state[j] = k
        if (mode == "y" and w.rstrip(".,:?!").endswith("*")) or (mode == "p" and w.rstrip(".,:?!").endswith("]")): mode = ""
        if w.endswith("*") or w.endswith("]") or w.endswith("*.") or w.endswith("*,"): mode = ""
    for o in words:
        j = ws.index(o); w = o["w"].replace("*", "").replace("[", "").replace("]", "")
        items.append((w.upper(), state.get(j, ""), o["s"]))
    # quebra em linhas de até 160px
    lines, cur, cw = [], [], 0
    for it in items:
        ww = d.textlength(it[0], font=FB) + (8 if it[1] == "p" else 0)
        if cur and cw + ww + 4 > 86: lines.append((cur, cw)); cur, cw = [], 0
        cur.append((it, ww)); cw += ww + (4 if cw else 0)
    if cur: lines.append((cur, cw))
    y = 2
    for line, lw in lines:
        x = (CW - lw) / 2
        for (w, kind, s), ww in line:
            if t >= s:
                dy = -int(3 * math.sin(clamp((t - s) / .18) * math.pi))
                if kind == "p":
                    d.rectangle((x, y - 2 + dy, x + ww, y + 10 + dy), fill=(130, 70, 230)); d.rectangle((x, y - 2 + dy, x + ww, y + 10 + dy), outline=(190, 150, 255))
                    d.text((x + 4, y + dy), w, font=FB, fill=(255, 255, 255))
                else:
                    col = (255, 215, 60) if kind == "y" else (255, 255, 255)
                    d.text((x + 1, y + 1 + dy), w, font=FB, fill=(0, 0, 0)); d.text((x, y + dy), w, font=FB, fill=col)
            x += ww + 4
        y += 14
    big = layer.resize((CW * 2, CH * 2), Image.NEAREST); base.paste(big, (0, 26), big)

def make_frame(TL, SCN, t, handle="@grana8bit"):
    sc_list = TL["scenes"]
    i = next((k for k, s in enumerate(sc_list) if t < s["start"] + s["dur"]), len(sc_list) - 1)
    sc = sc_list[i]; lt = t - sc["start"]
    def draw(idx, tt):
        im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im); d.fontmode = "1"
        scd = sc_list[idx]
        if scd["id"] in SCN: SCN[scd["id"]](d, tt, im)
        else: TPL["draw_template"](d, tt, im, scd)
        return im
    im = draw(i, lt)
    kb = 1 + 0.06 * clamp(lt / sc["dur"])
    im = zoom(im, kb, W / 2, H * 0.55)
    if i > 0 and lt < TR:
        pv = sc_list[i - 1]; a = zoom(draw(i - 1, pv["dur"] + lt), 1.06, W / 2, H * .55)
        kind = sc.get("trp") or KINDS[i % len(KINDS)]
        im = transition(a, im, lt / TR, kind)
    # câmera: punch e shake (inteiros, estilo retrô)
    pu = 0; sh = 0
    for e in TL.get("events", []):
        dt = t - e["t"]
        if e["k"] == "punch" and 0 <= dt < .35: pu = max(pu, (1 - dt / .35) * e["a"])
        if e["k"] == "shake" and 0 <= dt < .4: sh = max(sh, (1 - dt / .4) * e["a"])
    if pu > 0: im = zoom(im, 1 + .08 * pu, W / 2, H * .55)
    if sh > 0:
        ox, oy = int(round(math.sin(t * 80) * 4 * sh)), int(round(math.cos(t * 67) * 3 * sh)); bg = Image.new("RGB", (W, H)); bg.paste(im, (ox, oy)); im = bg
    d = ImageDraw.Draw(im); d.fontmode = "1"
    captions(d, sc["words"], t, im)
    d.text((W // 2, 296), handle, font=FR, fill=(255, 255, 255), anchor="mm")
    if sc["id"] == "cta" and lt > 1.2:
        k = pop_s(lt, 1.2)
        if k > .3:
            d.rectangle((24, 222, 156, 262), fill=(25, 20, 40)); d.rectangle((24, 222, 156, 262), outline=(255, 176, 46), width=2)
            d.text((90, 234), "ME SEGUE E ME CONTA", font=FB, fill=(255, 255, 255), anchor="mm"); d.text((90, 249), "O QUE ACHOU DO VÍDEO", font=FB, fill=(255, 176, 46), anchor="mm")
    return im.resize((W * SC, H * SC), Image.NEAREST)

if __name__ == "__main__":
    proj = os.path.abspath(sys.argv[1]); TPL = load_templates(); TL = json.load(open(os.path.join(proj, "timeline.json"))); SCN = load_scenes(proj)
    if sys.argv[2] == "preview":
        ts = [float(x) for x in sys.argv[3].split(",")]; cols = min(7, len(ts)); rows = (len(ts) + cols - 1) // cols
        sh = Image.new("RGB", (180 * cols, 320 * rows))
        for k, tt in enumerate(ts): sh.paste(make_frame(TL, SCN, tt).resize((180, 320), Image.NEAREST), ((k % cols) * 180, (k // cols) * 320))
        sh.save(os.path.join(proj, "prev_pixel.png")); sys.exit()
    out = os.path.join(proj, sys.argv[2])
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W*SC}x{H*SC}", "-r", str(FPS), "-i", "-",
                           "-i", os.path.join(proj, "audio.wav"), "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "192k", "-af", "loudnorm=I=-14:TP=-1.0", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for k in range(int(TL["total"] * FPS)): ff.stdin.write(make_frame(TL, SCN, k / FPS).tobytes())
    ff.stdin.close(); ff.wait(); print("ok", out)
