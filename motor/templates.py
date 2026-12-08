# Cenas-modelo pixel art (executado dentro de pixel_render, com as primitivas já disponíveis)
import math

PAL = dict(green=((40, 120, 90), (120, 205, 160)), orange=((240, 130, 60), (255, 200, 120)), blue=((30, 50, 120), (60, 110, 210)),
           purple=((110, 80, 220), (190, 170, 255)), pink=((255, 200, 220), (255, 150, 190)), gray=((60, 70, 100), (130, 140, 165)),
           red=((150, 30, 50), (230, 90, 100)), gold=((200, 140, 20), (255, 215, 110)), night=((14, 18, 40), (50, 40, 110)),
           sky=((80, 130, 230), (160, 200, 255)), teal=((20, 100, 110), (70, 180, 170)))
GROUND = dict(green=(80, 170, 110), orange=(230, 150, 90), blue=(70, 100, 170), purple=(150, 125, 235), pink=(240, 140, 180), gray=(100, 110, 135),
              red=(170, 60, 70), gold=(220, 170, 70), night=(40, 40, 80), sky=(110, 170, 110), teal=(40, 140, 130))

# ---------- ícones extras ----------
def i_card(d, x, y, s=1):
    d.rectangle((x - 16*s, y - 10*s, x + 16*s, y + 10*s), fill=(40, 150, 120)); d.rectangle((x - 16*s, y + 2*s, x + 16*s, y + 5*s), fill=(250, 190, 50))
    d.rectangle((x - 11*s, y - 6*s, x - 4*s, y - 1*s), fill=(250, 210, 90))
def i_bag(d, x, y, s=1):
    d.rectangle((x - 12*s, y - 8*s, x + 12*s, y + 14*s), fill=(240, 90, 110)); d.arc((x - 7*s, y - 16*s, x + 7*s, y - 2*s), 180, 360, fill=(160, 40, 60), width=2*s)
    d.rectangle((x - 12*s, y - 8*s, x + 12*s, y - 6*s), fill=(255, 140, 160))
def i_gift(d, x, y, s=1):
    d.rectangle((x - 13*s, y - 6*s, x + 13*s, y + 14*s), fill=(220, 50, 70)); d.rectangle((x - 15*s, y - 11*s, x + 15*s, y - 5*s), fill=(240, 70, 90))
    d.rectangle((x - 2*s, y - 11*s, x + 2*s, y + 14*s), fill=(255, 210, 60)); d.ellipse((x - 9*s, y - 17*s, x - 1*s, y - 10*s), outline=(255, 210, 60), width=2*s); d.ellipse((x + 1*s, y - 17*s, x + 9*s, y - 10*s), outline=(255, 210, 60), width=2*s)
def i_cart(d, x, y, s=1):
    d.line((x - 16*s, y - 12*s, x - 11*s, y - 12*s, x - 7*s, y + 6*s, x + 12*s, y + 6*s, x + 15*s, y - 6*s, x - 9*s, y - 6*s), fill=(220, 220, 230), width=2*s)
    d.rectangle((x - 6*s, y - 4*s, x + 11*s, y + 4*s), fill=(250, 190, 60)); d.ellipse((x - 7*s, y + 8*s, x - 3*s, y + 12*s), fill=(40, 40, 50)); d.ellipse((x + 7*s, y + 8*s, x + 11*s, y + 12*s), fill=(40, 40, 50))
def i_tag(d, x, y, s=1, txt="$"):
    d.polygon([(x - 14*s, y - 8*s), (x + 8*s, y - 8*s), (x + 16*s, y), (x + 8*s, y + 8*s), (x - 14*s, y + 8*s)], fill=(255, 210, 60)); d.ellipse((x + 6*s, y - 2*s, x + 9*s, y + 1*s), fill=(140, 90, 0))
    d.text((x - 3*s, y), txt, font=FB, fill=(120, 60, 0), anchor="mm")
def i_house(d, x, y, s=1):
    d.polygon([(x - 18*s, y - 2*s), (x, y - 18*s), (x + 18*s, y - 2*s)], fill=(220, 70, 70)); d.rectangle((x - 13*s, y - 2*s, x + 13*s, y + 16*s), fill=(250, 230, 190))
    d.rectangle((x - 4*s, y + 5*s, x + 4*s, y + 16*s), fill=(140, 90, 50)); d.rectangle((x + 6*s, y + 1*s, x + 11*s, y + 6*s), fill=(140, 200, 255))
def i_car(d, x, y, s=1):
    d.rectangle((x - 20*s, y - 2*s, x + 20*s, y + 8*s), fill=(60, 120, 230)); d.polygon([(x - 11*s, y - 2*s), (x - 6*s, y - 11*s), (x + 8*s, y - 11*s), (x + 13*s, y - 2*s)], fill=(60, 120, 230))
    d.rectangle((x - 5*s, y - 9*s, x + 7*s, y - 3*s), fill=(170, 220, 255)); d.ellipse((x - 15*s, y + 4*s, x - 7*s, y + 12*s), fill=(30, 30, 40)); d.ellipse((x + 7*s, y + 4*s, x + 15*s, y + 12*s), fill=(30, 30, 40))
def i_calendar(d, x, y, s=1, txt=""):
    d.rectangle((x - 15*s, y - 14*s, x + 15*s, y + 15*s), fill=(255, 255, 255)); d.rectangle((x - 15*s, y - 14*s, x + 15*s, y - 6*s), fill=(230, 70, 90))
    if txt: d.text((x, y + 4*s), txt, font=FB, fill=(50, 50, 60), anchor="mm")
    else:
        for j in range(3):
            for i in range(4): d.rectangle((x - 11*s + i * 6*s, y - 3*s + j * 5*s, x - 8*s + i * 6*s, y - 1*s + j * 5*s), fill=(180, 180, 190))
def i_clock(d, x, y, s=1, t=0):
    d.ellipse((x - 15*s, y - 15*s, x + 15*s, y + 15*s), fill=(255, 255, 255), outline=(60, 60, 70), width=2*s)
    a = t * 4; d.line((x, y, x + math.sin(a) * 10*s, y - math.cos(a) * 10*s), fill=(40, 40, 50), width=2); d.line((x, y, x, y - 7*s), fill=(230, 70, 90), width=2)
def i_target(d, x, y, s=1):
    for r, c in ((16, (230, 60, 70)), (11, (255, 255, 255)), (6, (230, 60, 70)), (2, (255, 255, 255))): d.ellipse((x - r*s, y - r*s, x + r*s, y + r*s), fill=c)
def i_fire(d, x, y, s=1, t=0):
    f = int(math.sin(t * 12) * 2)
    d.polygon([(x - 10*s, y + 12*s), (x - 12*s, y - 2*s), (x - 4*s, y - 8*s), (x, y - 18*s + f), (x + 6*s, y - 6*s), (x + 12*s, y - 2*s), (x + 10*s, y + 12*s)], fill=(255, 120, 40))
    d.polygon([(x - 5*s, y + 12*s), (x - 6*s, y + 2*s), (x, y - 6*s + f), (x + 6*s, y + 2*s), (x + 5*s, y + 12*s)], fill=(255, 220, 80))
def i_chart(d, x, y, s=1, up=True):
    d.rectangle((x - 18*s, y - 16*s, x + 18*s, y + 14*s), fill=(255, 255, 255)); c = (60, 190, 110) if up else (230, 70, 90)
    pts = [(x - 14*s, y + 8*s), (x - 6*s, y), (x + 2*s, y + 4*s), (x + 14*s, y - 10*s)] if up else [(x - 14*s, y - 10*s), (x - 6*s, y - 2*s), (x + 2*s, y - 6*s), (x + 14*s, y + 8*s)]
    d.line(pts, fill=c, width=2*s)
def i_lock(d, x, y, s=1):
    d.arc((x - 9*s, y - 18*s, x + 9*s, y), 180, 360, fill=(170, 175, 190), width=3*s); d.rectangle((x - 13*s, y - 8*s, x + 13*s, y + 12*s), fill=(255, 200, 50)); d.rectangle((x - 2*s, y - 1*s, x + 2*s, y + 5*s), fill=(140, 90, 0))
def i_warning(d, x, y, s=1):
    d.polygon([(x, y - 16*s), (x + 17*s, y + 13*s), (x - 17*s, y + 13*s)], fill=(255, 200, 40)); d.rectangle((x - 2*s, y - 6*s, x + 1*s, y + 4*s), fill=(40, 30, 0)); d.rectangle((x - 2*s, y + 7*s, x + 1*s, y + 9*s), fill=(40, 30, 0))
def i_candy(d, x, y, s=1):
    d.ellipse((x - 8*s, y - 8*s, x + 8*s, y + 8*s), fill=(255, 90, 160)); d.polygon([(x - 8*s, y), (x - 16*s, y - 6*s), (x - 16*s, y + 6*s)], fill=(255, 150, 200)); d.polygon([(x + 8*s, y), (x + 16*s, y - 6*s), (x + 16*s, y + 6*s)], fill=(255, 150, 200))
    d.line((x - 4*s, y - 6*s, x + 4*s, y + 6*s), fill=(255, 255, 255), width=2)
def i_tree(d, x, y, s=1, t=0):
    for k, (w, yy) in enumerate(((10, -14), (14, -6), (18, 3))): d.polygon([(x, y + (yy - 10)*s), (x + w*s, y + (yy + 4)*s), (x - w*s, y + (yy + 4)*s)], fill=(40, 150, 70))
    d.rectangle((x - 3*s, y + 7*s, x + 3*s, y + 13*s), fill=(120, 70, 40)); d.text((x, y - 24*s), "*", font=FB, fill=(255, 220, 60), anchor="mm")
    for k in range(5):
        if (int(t * 4) + k) % 2: d.point((x - 8*s + k * 4*s, y + (-6 + (k % 3) * 5)*s), fill=(255, 80, 80) if k % 2 else (80, 180, 255))
def i_coffee(d, x, y, s=1):
    d.rectangle((x - 10*s, y - 8*s, x + 8*s, y + 12*s), fill=(255, 255, 255)); d.arc((x + 4*s, y - 3*s, x + 14*s, y + 7*s), 270, 90, fill=(255, 255, 255), width=2*s); d.rectangle((x - 8*s, y - 6*s, x + 6*s, y - 2*s), fill=(120, 70, 40))
def i_bank(d, x, y, s=1):
    d.polygon([(x - 20*s, y - 6*s), (x, y - 18*s), (x + 20*s, y - 6*s)], fill=(200, 200, 215)); d.rectangle((x - 18*s, y + 12*s, x + 18*s, y + 16*s), fill=(200, 200, 215))
    for i in range(4): d.rectangle((x - 15*s + i * 9*s, y - 4*s, x - 11*s + i * 9*s, y + 11*s), fill=(230, 230, 240))
def i_snowball(d, x, y, s=1): d.ellipse((x - 14*s, y - 14*s, x + 14*s, y + 14*s), fill=(240, 248, 255)); d.arc((x - 9*s, y - 9*s, x + 9*s, y + 9*s), 200, 300, fill=(190, 210, 235), width=2)
def i_bulb(d, x, y, s=1):
    d.ellipse((x - 11*s, y - 16*s, x + 11*s, y + 6*s), fill=(255, 230, 90)); d.rectangle((x - 5*s, y + 5*s, x + 5*s, y + 12*s), fill=(170, 175, 190))
def i_check(d, x, y, s=1): d.ellipse((x - 14*s, y - 14*s, x + 14*s, y + 14*s), fill=(60, 190, 110)); d.line((x - 7*s, y, x - 2*s, y + 6*s, x + 8*s, y - 6*s), fill=(255, 255, 255), width=3*s)
def i_x(d, x, y, s=1): d.ellipse((x - 14*s, y - 14*s, x + 14*s, y + 14*s), fill=(230, 70, 90)); d.line((x - 6*s, y - 6*s, x + 6*s, y + 6*s), fill=(255, 255, 255), width=3*s); d.line((x - 6*s, y + 6*s, x + 6*s, y - 6*s), fill=(255, 255, 255), width=3*s)
def i_dice(d, x, y, s=1):
    d.rectangle((x - 13*s, y - 13*s, x + 13*s, y + 13*s), fill=(255, 255, 255), outline=(60, 60, 70), width=2)
    for px, py in ((-6, -6), (6, 6), (0, 0), (6, -6), (-6, 6)): d.ellipse((x + (px - 2)*s, y + (py - 2)*s, x + (px + 2)*s, y + (py + 2)*s), fill=(230, 60, 70))
def i_people(d, x, y, s=1):
    for k, c in enumerate(((70, 120, 230), (160, 90, 230), (60, 180, 120))):
        xx = x + (k - 1) * 12 * s; d.rectangle((xx - 4*s, y - 2*s, xx + 4*s, y + 12*s), fill=c); d.rectangle((xx - 3*s, y - 10*s, xx + 3*s, y - 4*s), fill=SKIN)

ICONS = dict(coin=lambda d, x, y, s, t: coin(d, x, y, 6 * s), bill=lambda d, x, y, s, t: bill(d, x, y), wallet=lambda d, x, y, s, t: wallet(d, x, y),
             card=lambda d, x, y, s, t: i_card(d, x, y, s), phone=lambda d, x, y, s, t: phone_big(d, x, y), food=lambda d, x, y, s, t: food(d, x, y),
             piggy=lambda d, x, y, s, t: piggy(d, x, y, s), crown=lambda d, x, y, s, t: crown(d, x, y, s=s), brain=lambda d, x, y, s, t: brain(d, x, y, 0, s),
             bag=lambda d, x, y, s, t: i_bag(d, x, y, s), gift=lambda d, x, y, s, t: i_gift(d, x, y, s), cart=lambda d, x, y, s, t: i_cart(d, x, y, s),
             tag=lambda d, x, y, s, t: i_tag(d, x, y, s), house=lambda d, x, y, s, t: i_house(d, x, y, s), car=lambda d, x, y, s, t: i_car(d, x, y, s),
             calendar=lambda d, x, y, s, t: i_calendar(d, x, y, s), clock=lambda d, x, y, s, t: i_clock(d, x, y, s, t), target=lambda d, x, y, s, t: i_target(d, x, y, s),
             fire=lambda d, x, y, s, t: i_fire(d, x, y, s, t), chartup=lambda d, x, y, s, t: i_chart(d, x, y, s, True), chartdown=lambda d, x, y, s, t: i_chart(d, x, y, s, False),
             lock=lambda d, x, y, s, t: i_lock(d, x, y, s), warning=lambda d, x, y, s, t: i_warning(d, x, y, s), candy=lambda d, x, y, s, t: i_candy(d, x, y, s),
             tree=lambda d, x, y, s, t: i_tree(d, x, y, s, t), coffee=lambda d, x, y, s, t: i_coffee(d, x, y, s), bank=lambda d, x, y, s, t: i_bank(d, x, y, s),
             snowball=lambda d, x, y, s, t: i_snowball(d, x, y, s), bulb=lambda d, x, y, s, t: i_bulb(d, x, y, s), check=lambda d, x, y, s, t: i_check(d, x, y, s),
             x=lambda d, x, y, s, t: i_x(d, x, y, s), dice=lambda d, x, y, s, t: i_dice(d, x, y, s), people=lambda d, x, y, s, t: i_people(d, x, y, s),
             heart=lambda d, x, y, s, t: heart(d, x, y, 2 * s), arrow=lambda d, x, y, s, t: arrow_up(d, x, y, (80, 220, 130), s),
             arrowdown=lambda d, x, y, s, t: d.polygon([(x, y + 10*s), (x + 8*s, y + 1*s), (x + 3*s, y + 1*s), (x + 3*s, y - 8*s), (x - 3*s, y - 8*s), (x - 3*s, y + 1*s), (x - 8*s, y + 1*s)], fill=(240, 80, 100)),
             bolt=lambda d, x, y, s, t: d.polygon([(x - 2*s, y - 14*s), (x + 6*s, y - 14*s), (x + 2*s, y - 3*s), (x + 9*s, y - 3*s), (x - 4*s, y + 14*s), (x, y + 1*s), (x - 6*s, y + 1*s)], fill=(255, 215, 60)))

def icon(d, name, x, y, s=1, t=0):
    f = ICONS.get(name)
    if f: f(d, int(x), int(y), s, t)

def bgfill(d, t, p, floor=False):
    c1, c2 = PAL.get(p.get("bg", "blue"), PAL["blue"]); grad(d, c1, c2); stars(d, t)
    if floor: ground(d, GROUND.get(p.get("bg", "blue"), (80, 170, 110)))

def popk(t, dl): return pop_s(t, dl)
_FC = {}
def _font(sz):
    if sz not in _FC: _FC[sz] = ImageFont.truetype(os.path.join(os.path.dirname(__file__) if "__file__" in globals() else ".", "../fonts/SilkscreenBold.ttf"), sz)
    return _FC[sz]
def bigtext(im, txt, cx, cy, size, col=(255, 255, 255), out=(40, 20, 60)):
    f = _font(int(size)); w = int(f.getlength(txt)) + 8; h = int(size * 1.6)
    tmp = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d2 = ImageDraw.Draw(tmp); d2.fontmode = "1"
    sw = max(1, int(size) // 16)
    d2.text((4, h // 2), txt, font=f, fill=col + (255,), anchor="lm", stroke_width=sw, stroke_fill=out + (255,))
    im.paste(tmp, (int(cx - w / 2), int(cy - h / 2)), tmp)
def fit_scale(txt, maxw=168, maxs=4):
    for sz in (56, 48, 40, 32, 24, 16):
        if sz <= 16 * maxs and _font(sz).getlength(txt) + 8 <= maxw: return sz
    return 16
def fmt(v, dec=0):
    s = f"{v:,.{dec}f}".replace(",", "X").replace(".", ",").replace("X", "."); return s

# ---------- tipos ----------
def T_char(d, t, im, p, dur):
    bgfill(d, t, p, True)
    props = p.get("props", [])
    x = 90 if not props else 70
    pose = p.get("pose", "normal")
    la, ra = {"normal": (10, 10), "up": (160, 160), "shrug": (100, 100), "point": (10, 120), "wave": (10, 150), "think": (10, 140)}.get(pose, (10, 10))
    if pose == "wave": ra = 130 + math.sin(t * 10) * 20
    person(d, x, 250, p.get("g", "f"), mood=p.get("mood", "n"), la=la, ra=ra, s=2, phone=p.get("phone", False))
    for k, nm in enumerate(props):
        kk = popk(t, .25 + k * .35)
        if kk > .3:
            px = 128 if len(props) == 1 else 134 - (k % 2) * 6; py = 140 + k * 48 if len(props) > 1 else 160
            icon(d, nm, px, py + math.sin(t * 3 + k) * 2, 2 if len(props) == 1 else 1, t)
    if p.get("q"):
        if t > .6: qmark(d, x + 30, 108, (255, 215, 60))
    if p.get("pill") and t > p.get("pill_t", .8): pill(d, 90, 272, p["pill"], (130, 70, 230))

def T_icon(d, t, im, p, dur):
    bgfill(d, t, p, p.get("floor", False))
    n = p.get("n", 1); nm = p["icon"]
    if n == 1:
        k = popk(t, .05);
        if k > .2: icon(d, nm, 90, 165 + math.sin(t * 3) * 2, p.get("s", 3), t)
    else:
        for i in range(n):
            if t > .1 + i * (min(.25, dur * .5 / n)):
                icon(d, nm, 40 + (i % 3) * 50, 130 + (i // 3) * 55, p.get("s", 1), t)
    if p.get("pill") and t > .5: pill(d, 90, 255, p["pill"], tuple(p.get("pc", (130, 70, 230))))

def T_big(d, t, im, p, dur):
    bgfill(d, t, p)
    k = popk(t, .03)
    if k > .2:
        txt = p["text"]; sc = fit_scale(txt, 168, p.get("max", 4))
        bigtext(im, txt, 90, 160, max(8, int(sc * min(1, k) / 8) * 8), tuple(p.get("color", (255, 255, 255))))
    if p.get("sub") and t > .35: d.text((90, 200), p["sub"], font=FB, fill=(255, 255, 255), anchor="mm")
    if p.get("icon") and t > .5: icon(d, p["icon"], 90, 245, 1, t)

def T_count(d, t, im, p, dur):
    bgfill(d, t, p)
    k = ease(clamp((t - .15) / max(.5, dur * .65)))
    v = lerp(p.get("from", 0), p["to"], k)
    txt = p.get("prefix", "R$ ") + fmt(v, p.get("dec", 0)) + p.get("suffix", "")
    final = p.get("prefix", "R$ ") + fmt(p["to"], p.get("dec", 0)) + p.get("suffix", "")
    sc = fit_scale(final, 168, 3)
    bigtext(im, txt, 90, 165, sc, tuple(p.get("color", (255, 230, 80))))
    if p.get("label"): d.text((90, 205), p["label"], font=FB, fill=(255, 255, 255), anchor="mm")
    if p.get("icon"):
        for i in range(int(k * 6)): icon(d, p["icon"], 30 + i * 24, 245, 1, t)

def T_bars(d, t, im, p, dur):
    bgfill(d, t, p)
    items = p["items"]; n = len(items); mx = max(it[1] for it in items)
    k = ease(clamp((t - .1) / max(.6, dur * .6)))
    bw = 120 // n; d.rectangle((24, 250, 156, 252), fill=(255, 255, 255))
    for i, it in enumerate(items):
        lab, val, col = it[0], it[1], tuple(it[2]) if len(it) > 2 else ((80, 220, 130), (240, 80, 100), (255, 200, 60))[i % 3]
        h = int(130 * val / mx * k); x0 = 30 + i * (bw + 6)
        if h > 0: d.rectangle((x0, 250 - h, x0 + bw - 4, 249), fill=col)
        d.text((x0 + (bw - 4) // 2, 262), lab, font=FB, fill=(255, 255, 255), anchor="mm")
        if len(it) > 3 and k > .95: d.text((x0 + (bw - 4) // 2, 242 - h), it[3], font=FB, fill=(255, 255, 255), anchor="mm")

def T_vs(d, t, im, p, dur):
    bgfill(d, t, p)
    L, R = p["left"], p["right"]
    if popk(t, .05) > .3: icon(d, L["icon"], 48, 165, L.get("s", 2), t)
    if popk(t, .45) > .3: icon(d, R["icon"], 132, 165, R.get("s", 2), t)
    d.text((48, 210), L["label"], font=FB, fill=(255, 255, 255), anchor="mm");
    if t > .45: d.text((132, 210), R["label"], font=FB, fill=(255, 255, 255), anchor="mm")
    if t > .3: bigtext(im, "X", 90, 165, 32, (255, 215, 60))
    w = p.get("win")
    if w and t > dur * .55:
        cx = 48 if w == "left" else 132; d.rectangle((cx - 30, 125, cx + 30, 222), outline=(255, 215, 60), width=2); icon(d, "check", cx, 240, 1, t)
        ox = 132 if w == "left" else 48; icon(d, "x", ox, 240, 1, t)

def T_list(d, t, im, p, dur):
    bgfill(d, t, p)
    items = p["items"]; n = len(items); gap = min(.9, dur * .8 / max(1, n))
    for i, (nm, txt) in enumerate(items):
        if t > .1 + i * gap:
            y = 118 + i * (150 // max(n, 1)) + 10
            icon(d, nm, 34, y, 1, t); d.text((58, y), txt, font=FB, fill=(255, 255, 255), anchor="lm")

def T_stack(d, t, im, p, dur):
    bgfill(d, t, p, True)
    k = ease(clamp(t / max(.6, dur * .8))); cols = p.get("cols", 3)
    for c in range(cols):
        hmax = p.get("h", [6, 10, 14])[c % 3]
        for i in range(int(1 + k * hmax)): coin(d, 50 + c * 40, 246 - i * 6, 8)
    if p.get("label") and k > .9: pill(d, 90, 112, p["label"], (60, 160, 90))

def T_no(d, t, im, p, dur):
    bgfill(d, t, p)
    if popk(t, .05) > .2: icon(d, p["icon"], 90, 165, p.get("s", 3), t)
    k = popk(t, .5)
    if k > .3:
        r = int(48 * min(k, 1.1)); d.ellipse((90 - r, 165 - r, 90 + r, 165 + r), outline=(240, 40, 60), width=6); d.line((90 - r * .7, 165 - r * .7, 90 + r * .7, 165 + r * .7), fill=(240, 40, 60), width=6)
    if p.get("pill") and t > .8: pill(d, 90, 250, p["pill"], (200, 40, 60))

def T_brain(d, t, im, p, dur):
    bgfill(d, t, dict(p, bg=p.get("bg", "pink")))
    g = clamp((t - .3) / .6) * (.7 + .3 * math.sin(t * 8)); brain(d, 90, 165, g, 2)
    if p.get("pill") and t > dur * .5: pill(d, 90, 255, p["pill"])

def T_cta(d, t, im, p, dur):
    bgfill(d, t, dict(p, bg=p.get("bg", "orange")))
    person(d, 64, 215, "m", mood="happy", la=150, ra=40, s=2); person(d, 116, 215, "f", mood="happy", la=40, ra=150, s=2)
    if t > .3: coin(d, 90, 100, 9)

TYPES = dict(char=T_char, icon=T_icon, big=T_big, count=T_count, bars=T_bars, vs=T_vs, list=T_list, stack=T_stack, no=T_no, brain=T_brain, cta=T_cta)
DEFAULT_SFX = dict(big=[["boom", 0.03, 0.7]], count=[["riser", 1.4, 0.4], ["coin", 1.4, 0.5]], bars=[["popsmall", 0.2], ["popsmall", 0.5]],
                   vs=[["pop", 0.05], ["pop", 0.45], ["ding", 1.2, 0.5]], no=[["pop", 0.05], ["buzz", 0.5, 0.6]], stack=[["popsmall", 0.3], ["popsmall", 0.7], ["popsmall", 1.1], ["coin", 1.5, 0.4]],
                   brain=[["sparkle", 0.3]], cta=[["sparkle", 0.3], ["pop", 1.2]], icon=[["pop", 0.05]], char=[["pop", 0.25]], list=[["pop", 0.1], ["pop", 0.9], ["pop", 1.7], ["pop", 2.5]])

def draw_template(d, t, im, sc):
    TYPES[sc["type"]](d, t, im, sc.get("p", {}), sc["dur"])
