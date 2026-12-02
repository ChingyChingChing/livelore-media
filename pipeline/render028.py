"""Live Lore Short 028 (Sir Michael Caine died Dec 1 2026 at 93, at home in London, per his family; born Maurice Micklewhite
in 1933; took his stage name from a cinema showing The Caine Mutiny, seen from a Leicester Square phone box; 6 Oscar
nominations in 5 decades, 2 wins (Hannah and Her Sisters, The Cider House Rules); Alfred in 8 Christopher Nolan films;
knighted 2000.)
Reuses render.py. Usage: python3 render028.py OUT.mp4 [start end]  |  python3 render028.py stills t1 t2 ...
All visuals drawn in code (generic statuettes, phone box, marquee, name tags, film reels, emoji, names as plain text;
no film footage, posters, logos or photos of real people). Respectful palette (sepia, ink, gold): a death story.
Music: none (strategy.md music test: 28 mod 4 is 0).
"""

import json, math, random, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import render as r
import timing as tm
from render import W, H, FPS, GOLD, ICE, WHITE, ease, label, punch, paste_center, T, gradient
RED, GREEN, DARK = (215, 45, 45), (70, 190, 90), (15, 15, 18)
CYAN, ORANGE, PURPLE = (90, 200, 255), (255, 140, 40), (150, 90, 230)
PAPER = (250, 244, 232)
CJK = "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc"
AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments028.json"))
ST = [s[0] for s in SEG]

def emoji(ch, size):
    f = ImageFont.truetype(r.EMOJI, 109)
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((0, 0), ch, font=f, embedded_color=True)
    im = im.crop(im.getbbox())
    return im.resize((int(size * im.width / im.height), size), Image.LANCZOS)

def pill(text, size, fill, color=DARK):
    img = T(("pill", text, size, color), text, size, fill=color, weight="Black")
    p = Image.new("RGBA", (img.width + 70, img.height + 34), (0, 0, 0, 0))
    ImageDraw.Draw(p).rounded_rectangle([0, 0, p.width, p.height], 26, fill=fill + (255,))
    p.alpha_composite(img, (35, 14))
    return p

def stamp(text, size, col, rot=-8):
    img = T(("st", text, size, col), text, size, fill=col, weight="Black")
    im = Image.new("RGBA", (img.width + 70, img.height + 40), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle([0, 0, im.width - 1, im.height - 1], 20, outline=col + (255,), width=10)
    im.alpha_composite(img, (35, 20))
    return im.rotate(rot, expand=True, resample=Image.BICUBIC)

def pop(lt, d=0.25):
    return 0.6 + 0.4 * ease(lt / d), ease(lt / 0.12)

def cjk(text, size, col=DARK):
    f = ImageFont.truetype(CJK, size)
    bb = f.getbbox(text)
    im = Image.new("RGBA", (bb[2] + 10, bb[3] + 10), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((5, 5), text, font=f, fill=col)
    return im
def date_card2(c, t, big, small, sub, tint, size=300):
    c.paste(gradient(tint, (4, 4, 8)))
    cw, ch = 680, 700
    s = 0.85 + 0.15 * ease(t / 0.3) + 0.02 * t
    cd = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    dd = ImageDraw.Draw(cd)
    dd.rounded_rectangle([0, 0, cw, ch], 36, fill=(250, 244, 236, 255))
    dd.rounded_rectangle([0, 0, cw, 170], 36, fill=RED + (255,))
    dd.rectangle([0, 120, cw, 170], fill=RED + (255,))
    sm = r.text_img(small, 70, fill=WHITE, weight="ExtraBold", spacing=8)
    cd.alpha_composite(sm, ((cw - sm.width) // 2, 40))
    bg_ = r.text_img(big, size, fill=(20, 20, 24))
    cd.alpha_composite(bg_, ((cw - bg_.width) // 2, 250 + (300 - size) // 2))
    paste_center(c, cd, W / 2, 820, scale=s)
    label(c, sub, 1290, 52, WHITE, t - 0.25)

E_EYES, E_THINK, E_GLOBE, E_PLANE, E_HEART, E_CHECK, E_FIRE, E_PIN, E_MIC, E_WAVE, E_SPARK = (emoji(ch, 150) for ch in
    ["👀", "🤔", "🌏", "✈️", "💜", "✅", "🔥", "📍", "🎤", "👋", "✨"])


def spotlights(c, t, cols=((255, 230, 150), (200, 120, 255), (120, 200, 255))):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for i, col in enumerate(cols):
        x0 = (i + 0.5) * W / len(cols)
        a = math.sin(t * 1.4 + i * 2.0) * 260
        d.polygon([(x0, -40), (x0 + a - 230, H * 0.85), (x0 + a + 230, H * 0.85)], fill=col + (46,))
    c.alpha_composite(layer.filter(ImageFilter.GaussianBlur(18)))

def card(head, name, col, sub=None, w=900, h=560):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w, h], 40, fill=(250, 246, 238, 255))
    d.rounded_rectangle([0, 0, w, 140], 40, fill=col + (255,))
    d.rectangle([0, 100, w, 140], fill=col + (255,))
    hs = 58
    hd = r.text_img(head, hs, fill=WHITE, weight="ExtraBold", spacing=4)
    while hd.width > w - 60:
        hs -= 4
        hd = r.text_img(head, hs, fill=WHITE, weight="ExtraBold", spacing=4)
    im.alpha_composite(hd, ((w - hd.width) // 2, (140 - hd.height) // 2 + 4))
    lines = [name] if len(name) <= 12 else [" ".join(name.split()[:len(name.split()) // 2 + (1 if len(name.split()) % 2 else 0)]),
                                               " ".join(name.split()[len(name.split()) // 2 + (1 if len(name.split()) % 2 else 0):])]
    ns = 150 if len(lines) == 1 else 100
    imgs = [r.text_img(l, ns, fill=DARK) for l in lines]
    while max(i.width for i in imgs) > w - 80:
        ns -= 6
        imgs = [r.text_img(l, ns, fill=DARK) for l in lines]
    y = 200 if sub else 240
    if len(lines) == 2:
        y = 165 if sub else 190
    for i in imgs:
        im.alpha_composite(i, ((w - i.width) // 2, y))
        y += int(ns * 1.1)
    if sub:
        sb = r.text_img(sub, 52, fill=(110, 110, 120), weight="Bold", spacing=4)
        im.alpha_composite(sb, ((w - sb.width) // 2, 420))
    return im




def punch_in(fn, amt=0.08, d=0.3):
    """Hard-cut scene with a punch-in (scale 1.0 -> 1+amt over d s), per strategy.md's 5-11 s rule."""
    def wrapped(c, t, g):
        tmp = Image.new("RGBA", (W, H), (0, 0, 0, 255))
        fn(tmp, t, g)
        s = 1.0 + amt * ease(t / d)
        big = tmp.resize((int(W * s), int(H * s)), Image.BILINEAR)
        ox, oy = (big.width - W) // 2, (big.height - H) // 2
        c.paste(big.crop((ox, oy, ox + W, oy + H)))
    return wrapped

def big_num(c, key, text, cy, size, t, col=GOLD):
    punch(c, key, text, cy, size, t, color=col, stroke=8)




def ticket(text, col, w=430, h=230):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w, h], 24, fill=col + (255,))
    for y in (h // 2,):
        d.ellipse([-30, y - 30, 30, y + 30], fill=(0, 0, 0, 0))
        d.ellipse([w - 30, y - 30, w + 30, y + 30], fill=(0, 0, 0, 0))
    for k in range(8):
        d.rectangle([w - 110, 20 + k * 25, w - 104, 32 + k * 25], fill=(255, 255, 255, 140))
    tx = r.text_img(text, 56, fill=WHITE, weight="Black")
    if tx.width > w - 150:
        tx = tx.resize((w - 150, int(tx.height * (w - 150) / tx.width)))
    im.alpha_composite(tx, (30, (h - tx.height) // 2))
    return im
def counter(c, t, val, cy, size, col=GOLD, d=1.0, dec=1):
    v = val * ease(t / d)
    txt = f"${v:.{dec}f}M"
    paste_center(c, T(("ct", txt, size, col), txt, size, fill=col, stroke=8), W / 2, cy)
def bars(c, t, items, top=560, bottom=1300, maxv=None, hl=None):
    d = ImageDraw.Draw(c)
    maxv = maxv or max(v for _, v, _ in items)
    n = len(items)
    bw = 220 if n <= 3 else 180
    gap = (W - n * bw) / (n + 1)
    for i, (lab, v, col) in enumerate(items):
        x = gap + i * (bw + gap)
        hh = (bottom - top - 120) * (v / maxv) * ease((t - i * 0.12) / 0.5)
        d.rounded_rectangle([x, bottom - hh, x + bw, bottom], 18, fill=col + (255,))
        vt = f"${v:g}M"
        paste_center(c, T(("bv", vt), vt, 64, fill=WHITE, stroke=6), x + bw / 2, bottom - hh - 50, alpha=ease((t - i * 0.12 - 0.3) / 0.2))
        lt = T(("bl", lab), lab, 40, fill=WHITE, weight="ExtraBold")
        if lt.width > bw + gap - 10:
            lt = lt.resize((int(bw + gap - 10), int(lt.height * (bw + gap - 10) / lt.width)))
        paste_center(c, lt, x + bw / 2, bottom + 40)
def person(col, h=420):
    w = int(h * 0.55)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    hr = w * 0.22
    d.ellipse([w / 2 - hr, 6, w / 2 + hr, 6 + 2 * hr], fill=col + (255,))
    d.rounded_rectangle([w * 0.08, h * 0.36, w * 0.92, h], int(w * 0.2), fill=col + (255,))
    return im
def sparkle(c, g, seed=3, n=30, col=(255, 230, 160)):
    d = ImageDraw.Draw(c)
    rnd = random.Random(seed)
    for _ in range(n):
        x, y = rnd.uniform(40, W - 40), rnd.uniform(450, 1330)
        a = int(200 * (0.5 + 0.5 * math.sin(g * rnd.uniform(2, 5) + rnd.uniform(0, 6))))
        s = rnd.uniform(4, 10)
        d.ellipse([x - s, y - s, x + s, y + s], fill=col + (a,))
def glow(im, r_=24):
    g = Image.new("RGBA", (im.width + 4 * r_, im.height + 4 * r_), (0, 0, 0, 0))
    g.alpha_composite(im, (2 * r_, 2 * r_))
    out = g.filter(ImageFilter.GaussianBlur(r_))
    out.alpha_composite(g)
    return out


def calendar(month, big, col=RED):
    cw, ch = 560, 560
    cd = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    dd = ImageDraw.Draw(cd)
    dd.rounded_rectangle([0, 0, cw, ch], 36, fill=(250, 244, 236, 255))
    dd.rounded_rectangle([0, 0, cw, 150], 36, fill=col + (255,))
    dd.rectangle([0, 110, cw, 150], fill=col + (255,))
    sm = r.text_img(month, 80, fill=WHITE, weight="ExtraBold", spacing=8)
    cd.alpha_composite(sm, ((cw - sm.width) // 2, 30))
    bg_ = r.text_img(big, 260, fill=(20, 20, 24))
    cd.alpha_composite(bg_, ((cw - bg_.width) // 2, 200))
    return cd

# ---------- Short 028 art ----------
SEPIA_BG = gradient((70, 52, 34), (10, 8, 6))
INK_BG = gradient((20, 22, 30), (2, 2, 4))
NIGHT_BG = gradient((14, 20, 44), (2, 3, 8))
WARM_BG = gradient((120, 70, 30), (14, 8, 4))
WINE_BG = gradient((90, 20, 34), (8, 2, 4))
GOLD_BG = gradient((110, 72, 12), (10, 6, 2))
TEAL_BG = gradient((14, 70, 74), (2, 8, 10))
AWARD = r.AWARD
E_CANDLE, E_HOUSE, E_HEART2, E_PHONE, E_STOP, E_DOG, E_LAUGH, E_FILM, E_REEL, E_APPLE, E_TEA, E_CROWN, E_SWORD, E_CLAP, E_BAT = (
    emoji(ch, 150) for ch in ["🕯️", "🏠", "🤍", "☎️", "⏱️", "🐕", "😂", "🎬", "🎞️", "🍎", "🫖", "👑", "⚔️", "👏", "🦇"])

def bulbs_frame(d, x0, y0, x1, y1, g, step=46, on=(255, 220, 120), off=(110, 80, 40)):
    pts = []
    for x in range(int(x0), int(x1), step):
        pts += [(x, y0), (x, y1)]
    for y in range(int(y0), int(y1), step):
        pts += [(x0, y), (x1, y)]
    for k, (x, y) in enumerate(pts):
        lit = (k + int(g * 8)) % 3 != 0
        col = on if lit else off
        d.ellipse([x - 11, y - 11, x + 11, y + 11], fill=col + (255,))

def marquee(c, g, top, sub, cy=900, w=900, h=520, t=1.0):
    im = Image.new("RGBA", (w + 60, h + 60), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([30, 30, w + 30, h + 30], 30, fill=(30, 18, 12, 255))
    d.rounded_rectangle([80, 140, w - 20, h - 40], 16, fill=(250, 242, 220, 255))
    bulbs_frame(d, 30, 30, w + 30, h + 30, g)
    hd = r.text_img("NOW SHOWING", 54, fill=GOLD, weight="ExtraBold", spacing=10)
    im.alpha_composite(hd, ((w + 60 - hd.width) // 2, 66))
    lines = top.split("\n")
    y = 175 if len(lines) > 1 else 230
    for ln in lines:
        tx = r.text_img(ln, 110, fill=DARK, weight="Black")
        if tx.width > w - 160:
            tx = tx.resize((w - 160, int(tx.height * (w - 160) / tx.width)))
        im.alpha_composite(tx, ((w + 60 - tx.width) // 2, y))
        y += 125
    if sub:
        sb = r.text_img(sub, 48, fill=(120, 90, 60), weight="Bold", spacing=6)
        im.alpha_composite(sb, ((w + 60 - sb.width) // 2, h - 100))
    paste_center(c, im, W / 2, cy, *pop(t))

def phone_box(h=760):
    w = int(h * 0.48)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    red = (196, 30, 36, 255)
    d.rounded_rectangle([w * 0.1, 0, w * 0.9, 70], 30, fill=red)
    d.rectangle([0, 50, w, h], fill=red)
    d.rectangle([w * 0.12, 70, w * 0.88, 130], fill=(20, 20, 20, 255))
    tx = r.text_img("TELEPHONE", 40, fill=WHITE, weight="ExtraBold", spacing=4)
    if tx.width > w * 0.72:
        tx = tx.resize((int(w * 0.72), int(tx.height * w * 0.72 / tx.width)))
    im.alpha_composite(tx, ((w - tx.width) // 2, 100 - tx.height // 2))
    gx0, gx1, gy0, gy1 = w * 0.14, w * 0.86, 160, h - 90
    d.rectangle([gx0, gy0, gx1, gy1], fill=(255, 236, 170, 255))
    for k in range(1, 3):
        x = gx0 + (gx1 - gx0) * k / 3
        d.line([(x, gy0), (x, gy1)], fill=red, width=12)
    for k in range(1, 6):
        y = gy0 + (gy1 - gy0) * k / 6
        d.line([(gx0, y), (gx1, y)], fill=red, width=12)
    d.rectangle([0, h - 40, w, h], fill=(150, 20, 26, 255))
    return im

def name_tag(name, top="HELLO", sub="my name is", w=860, h=520, col=RED):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w, h], 40, fill=col + (255,))
    d.rounded_rectangle([30, 190, w - 30, h - 40], 20, fill=(255, 255, 255, 255))
    t1 = r.text_img(top, 90, fill=WHITE, weight="Black", spacing=10)
    im.alpha_composite(t1, ((w - t1.width) // 2, 22))
    t2 = r.text_img(sub, 44, fill=WHITE, weight="Bold", spacing=4)
    im.alpha_composite(t2, ((w - t2.width) // 2, 128))
    lines = name.split("\n")
    sz = 120 if len(lines) == 1 else 92
    imgs = [r.text_img(l, sz, fill=DARK, weight="Black") for l in lines]
    while max(i.width for i in imgs) > w - 100:
        sz -= 6
        imgs = [r.text_img(l, sz, fill=DARK, weight="Black") for l in lines]
    tot = sum(i.height for i in imgs) + 14 * (len(imgs) - 1)
    y = 190 + (h - 230 - tot) // 2
    for i in imgs:
        im.alpha_composite(i, ((w - i.width) // 2, y))
        y += i.height + 14
    return im

def scribble(c, x0, y0, x1, y1, t, col=RED):
    d = ImageDraw.Draw(c)
    p = ease(t / 0.3)
    d.line([(x0, y0), (x0 + (x1 - x0) * p, y0 + (y1 - y0) * p)], fill=col + (255,), width=22)

def reel(size, ang):
    im = E_REEL.resize((size, size))
    return im.rotate(ang, resample=Image.BICUBIC)

def tray(w=520):
    h = int(w * 0.42)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([0, h * 0.45, w, h], fill=(200, 205, 215, 255))
    d.ellipse([20, h * 0.5, w - 20, h * 0.92], fill=(230, 234, 240, 255))
    d.ellipse([w * 0.3, 0, w * 0.7, h * 0.7], fill=(215, 220, 228, 255))
    d.ellipse([w * 0.47, -10, w * 0.53, 20], fill=(180, 185, 195, 255))
    return im

def bow_tie(w=360):
    h = int(w * 0.45)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.polygon([(0, 0), (w * 0.45, h * 0.4), (w * 0.45, h * 0.6), (0, h)], fill=(20, 20, 24, 255))
    d.polygon([(w, 0), (w * 0.55, h * 0.4), (w * 0.55, h * 0.6), (w, h)], fill=(20, 20, 24, 255))
    d.rounded_rectangle([w * 0.4, h * 0.28, w * 0.6, h * 0.72], 10, fill=(40, 40, 46, 255))
    return im

def film_strip(c, t, n, y, lit_n=None):
    d = ImageDraw.Draw(c)
    fw, gap = 100, 18
    tot = n * fw + (n - 1) * gap
    x0 = (W - tot) / 2
    d.rectangle([x0 - 30, y - 110, x0 + tot + 30, y + 110], fill=(16, 16, 18, 255))
    for k in range(int((tot + 60) / 40)):
        xx = x0 - 20 + k * 40
        d.rectangle([xx, y - 96, xx + 20, y - 80], fill=(220, 220, 220, 255))
        d.rectangle([xx, y + 80, xx + 20, y + 96], fill=(220, 220, 220, 255))
    for i in range(n):
        a = ease((t - i * 0.12) / 0.2)
        col = tuple(int(60 + (GOLD[j] - 60) * a) for j in range(3))
        x = x0 + i * (fw + gap)
        d.rounded_rectangle([x, y - 60, x + fw, y + 60], 10, fill=col + (255,))
        if a > 0.5:
            nt = T(("fs", i), str(i + 1), 56, fill=DARK, weight="Black")
            paste_center(c, nt, x + fw / 2, y)

def decades(c, t, y=930):
    d = ImageDraw.Draw(c)
    labs = ["60s", "70s", "80s", "90s", "00s"]
    noms = [1, 1, 2, 1, 1]  # Alfie; Sleuth; Educating Rita + Hannah; Cider House; The Quiet American
    x0, x1 = 140, W - 140
    d.line([(x0, y), (x0 + (x1 - x0) * ease(t / 0.6), y)], fill=WHITE + (220,), width=8)
    k = 0
    for i, (lab, n) in enumerate(zip(labs, noms)):
        x = x0 + (x1 - x0) * i / 4
        a = ease((t - 0.15 - i * 0.15) / 0.2)
        if a <= 0:
            continue
        d.ellipse([x - 22, y - 22, x + 22, y + 22], fill=GOLD + (255,))
        paste_center(c, T(("dl", lab), lab, 60, fill=WHITE, weight="ExtraBold"), x, y + 80, alpha=a)
        for j in range(n):
            paste_center(c, AWARD.resize((70, int(70 * AWARD.height / AWARD.width))), x, y - 120 - j * 150, *pop(t - 0.2 - i * 0.15))

# ---------- scenes ----------
def s_hook(c, t, g):
    c.paste(SEPIA_BG); spotlights(c, g, ((255, 230, 170), (255, 210, 140), (255, 230, 170)))
    lt = t + 0.3  # fully visible on frame 0 (mute-proof hook)
    punch(c, "h1", "MICHAEL CAINE", 560, 118, lt, color=WHITE, stroke=10)
    punch(c, "h2", "WASN'T HIS", 760, 96, lt, color=GOLD, stroke=8)
    punch(c, "h3", "REAL NAME", 880, 96, lt, color=GOLD, stroke=8)
    paste_center(c, E_FILM.resize((240, 240)), W / 2, 1130, *pop(lt))

def s_tag_q(c, t, g):
    c.paste(INK_BG); sparkle(c, g, 2, 24)
    paste_center(c, name_tag("? ? ?").rotate(4 * math.sin(g * 2), expand=True, resample=Image.BICUBIC), W / 2, 880, *pop(t))
    label(c, "THE NAME WAS A PICK", 1260, 56, WHITE, t - 0.2)

def s_box_hook(c, t, g):
    c.paste(NIGHT_BG); sparkle(c, g, 3, 40, (200, 220, 255))
    paste_center(c, phone_box(720), W / 2 - 120, 930, *pop(t))
    paste_center(c, E_EYES.resize((200, 200)), W / 2 + 270, 760 + 10 * math.sin(g * 4), *pop(t - 0.15))
    punch(c, "bx", "FROM A PHONE BOX", 470, 96, t, color=GOLD, stroke=8)

def s_oscars(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 4, 30)
    aw = AWARD.resize((260, int(260 * AWARD.height / AWARD.width)))
    paste_center(c, aw, W / 2 - 170, 930, *pop(t))
    paste_center(c, aw, W / 2 + 170, 930, *pop(t - 0.12))
    punch(c, "os", "2-TIME OSCAR WINNER", 480, 84, t, color=WHITE, stroke=8)

def s_candle(c, t, g):
    c.paste(gradient((26, 22, 20), (2, 2, 2)))
    gl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(gl).ellipse([W / 2 - 260, 620, W / 2 + 260, 1140], fill=(255, 190, 90, int(70 + 20 * math.sin(g * 6))))
    c.alpha_composite(gl.filter(ImageFilter.GaussianBlur(60)))
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([W / 2 - 70, 860, W / 2 + 70, 1120], 18, fill=(245, 236, 215, 255))
    d.line([(W / 2, 860), (W / 2, 830)], fill=(30, 30, 30, 255), width=6)
    fl = 8 * math.sin(g * 9)
    d.ellipse([W / 2 - 34 + fl / 2, 700, W / 2 + 34 + fl / 2, 840], fill=(255, 190, 70, 255))
    d.ellipse([W / 2 - 16 + fl / 3, 750, W / 2 + 16 + fl / 3, 830], fill=(255, 245, 200, 255))
    punch(c, "yr", "1933 - 2026", 520, 120, t, color=WHITE, stroke=8)
    label(c, "AGED 93", 1200, 70, GOLD, t - 0.25)

def s_home(c, t, g):
    c.paste(WARM_BG)
    paste_center(c, E_HOUSE.resize((360, 360)), W / 2, 880, *pop(t))
    for i in range(5):
        a = ease((t - 0.2 - i * 0.12) / 0.2)
        ang = -math.pi / 2 + (i - 2) * 0.55
        paste_center(c, E_HEART2.resize((90, 90)), W / 2 + 330 * math.cos(ang), 880 + 330 * math.sin(ang) - 6 * math.sin(g * 3 + i), alpha=a)
    label(c, "PEACEFULLY AT HOME", 520, 66, WHITE, t)

def s_maurice(c, t, g):
    c.paste(SEPIA_BG)
    paste_center(c, name_tag("MAURICE\nMICKLEWHITE"), W / 2, 880, *pop(t))
    label(c, "HIS BIRTH NAME", 520, 64, GOLD, t - 0.1)

def s_fast(c, t, g):
    c.paste(WINE_BG)
    sh = 10 * math.sin(g * 18) * min(1, t / 0.3)
    paste_center(c, E_STOP.resize((320, 320)), W / 2 + sh, 900, *pop(t))
    punch(c, "fa", "NEW NAME. FAST.", 520, 110, t, color=WHITE, stroke=10)

def s_leicester(c, t, g):
    c.paste(NIGHT_BG); sparkle(c, g, 5, 50, (255, 230, 170))
    s = 1.0 + 0.04 * t
    paste_center(c, phone_box(780), W / 2, 960, scale=s)
    paste_center(c, E_PHONE.resize((150, 150)), W / 2, 1000, *pop(t - 0.2))
    paste_center(c, pill("LEICESTER SQUARE", 70, GOLD), W / 2, 470, *pop(t - 0.1))

def s_marquee(c, t, g):
    c.paste(INK_BG); spotlights(c, g)
    marquee(c, g, "THE CAINE\nMUTINY", "A 1954 FILM", 880, t=t)

def s_joke(c, t, g):
    c.paste(TEAL_BG)
    paste_center(c, E_LAUGH.resize((300, 300)), W / 2, 820 + 12 * math.sin(g * 6), *pop(t))
    punch(c, "jk", "HIS JOKE:", 500, 120, t, color=GOLD, stroke=10)
    label(c, "\"IF I'D LOOKED THE OTHER WAY...\"", 1150, 50, WHITE, t - 0.2)

def s_dalmatians(c, t, g):
    c.paste(gradient((215, 215, 218), (120, 120, 126)))
    rnd = random.Random(9)
    d = ImageDraw.Draw(c)
    for _ in range(40):
        x, y, s_ = rnd.uniform(0, W), rnd.uniform(380, 1350), rnd.uniform(18, 46)
        d.ellipse([x - s_, y - s_ * 0.8, x + s_, y + s_ * 0.8], fill=(20, 20, 20, 255))
    paste_center(c, name_tag("MICHAEL 101\nDALMATIANS"), W / 2, 820, *pop(t))
    for i in range(3):
        paste_center(c, E_DOG.resize((150, 150)), W / 2 + (i - 1) * 220, 1200, *pop(t - 0.2 - i * 0.1))

def s_films(c, t, g):
    c.paste(INK_BG)
    paste_center(c, reel(300, -g * 120), W / 2 - 230, 980)
    paste_center(c, reel(300, -g * 120 + 40), W / 2 + 230, 980)
    v = int(round(130 * ease(t / 0.9)))
    paste_center(c, T(("fc", v), f"{v}+", 230, fill=GOLD, stroke=10), W / 2, 560)
    label(c, "FILMS", 1250, 80, WHITE, t - 0.1)

def s_decades(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 6, 20)
    punch(c, "dc", "6 NOMINATIONS", 440, 110, t, color=WHITE, stroke=10)
    decades(c, t, 1080)
    label(c, "5 DIFFERENT DECADES", 1270, 56, WHITE, t - 0.6)

def s_win1(c, t, g):
    c.paste(WINE_BG); sparkle(c, g, 7, 30)
    paste_center(c, AWARD.resize((240, int(240 * AWARD.height / AWARD.width))), W / 2, 760, *pop(t))
    paste_center(c, card("WIN NO. 1", "HANNAH AND HER SISTERS", (150, 40, 60), w=900, h=420), W / 2, 1120, *pop(t - 0.1))

def s_win2(c, t, g):
    c.paste(gradient((40, 80, 30), (4, 10, 3))); sparkle(c, g, 8, 30)
    paste_center(c, E_APPLE.resize((200, 200)), W / 2 + 330, 640, *pop(t - 0.15))
    paste_center(c, AWARD.resize((240, int(240 * AWARD.height / AWARD.width))), W / 2, 760, *pop(t))
    paste_center(c, card("WIN NO. 2", "THE CIDER HOUSE RULES", (60, 120, 50), w=900, h=420), W / 2, 1120, *pop(t - 0.1))

def s_alfred(c, t, g):
    c.paste(INK_BG); spotlights(c, g, ((200, 210, 230), (255, 255, 255), (200, 210, 230)))
    paste_center(c, tray(560), W / 2, 1080, *pop(t))
    paste_center(c, E_TEA.resize((170, 170)), W / 2, 1000, *pop(t - 0.1))
    paste_center(c, bow_tie(320), W / 2, 760, *pop(t - 0.05))
    punch(c, "al", "ALFRED", 500, 170, t, color=GOLD, stroke=10)

def s_nolan(c, t, g):
    c.paste(NIGHT_BG)
    punch(c, "nl", "8 FILMS", 520, 160, t, color=GOLD, stroke=10)
    film_strip(c, t, 8, 900)
    label(c, "WITH CHRISTOPHER NOLAN", 1200, 56, WHITE, t - 0.3)

def s_knight(c, t, g):
    c.paste(GOLD_BG); spotlights(c, g)
    paste_center(c, E_CROWN.resize((260, 260)), W / 2, 680 + 8 * math.sin(g * 3), *pop(t))
    paste_center(c, E_SWORD.resize((240, 240)), W / 2, 960, *pop(t - 0.15))
    punch(c, "kn", "SIR MICHAEL", 1200, 120, t - 0.25, color=WHITE, stroke=10)

def s_q(c, t, g):
    c.paste(SEPIA_BG); sparkle(c, g, 10, 30)
    paste_center(c, E_FILM.resize((260, 260)), W / 2, 880, *pop(t))
    punch(c, "q1", "YOUR FAVOURITE", 500, 110, t, color=WHITE, stroke=10)
    punch(c, "q2", "ROLE?", 640, 130, t - 0.08, color=GOLD, stroke=10)

def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun28", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))

def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot

B = [0.0, at(0, 3), ST[1], ST[2], at(2, 4), ST[3], ST[4], at(4, 2), ST[5], at(5, 6), ST[6], at(6, 5), ST[7], at(7, 3),
     ST[8], at(8, 3), ST[9], at(9, 3), ST[10], ST[11], ST[12], DUR + 0.1]
FNS = [s_hook, s_tag_q, punch_in(s_box_hook), s_oscars, s_candle, s_home, s_maurice, s_fast, s_leicester, s_marquee,
       s_joke, s_dalmatians, s_films, s_decades, s_win1, s_win2, s_alfred, s_nolan, s_knight, s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (ST[3] + 0.05, ST[4] - 0.1, "c1", "DIED DEC. 1, 2026", None),
    (at(5, 6) + 0.05, ST[6] - 0.1, "c2", "LEICESTER SQUARE, LONDON", None),
    (ST[8] + 0.05, ST[9] - 0.1, "c3", "2 WINS, 6 NOMINATIONS", None),
    (ST[10] + 0.05, ST[11] - 0.1, "c4", "KNIGHTED IN 2000", None),
]
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s028_{s}.png")
        sys.exit(0)
    out = sys.argv[1]
    t0 = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
    t1 = float(sys.argv[3]) if len(sys.argv) > 3 else DUR
    n = int(round((t1 - t0) * FPS))
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-ss", str(t0), "-t", str(t1 - t0), "-i", AUDIO,
           "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-maxrate", "10M",
           "-bufsize", "20M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
           "-movflags", "+faststart", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(r.frame(t0 + i / FPS).tobytes())
        if i % 300 == 0:
            print(f"frame {i}/{n}", file=sys.stderr)
    p.stdin.close()
    sys.exit(p.wait())
