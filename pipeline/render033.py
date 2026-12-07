"""Live Lore Short 033 (Brad Bird's Ray Gunn: animated retro sci-fi noir he has had in mind for 30+ years (per Netflix
Tudum); begun at Turner Feature Animation in the mid-1990s, shelved when he moved on to The Iron Giant (1999); now made with
Skydance Animation; Sam Rockwell voices private eye Raymond Gunn, Scarlett Johansson pop star Venus Nova; ~90% on Rotten
Tomatoes (as of Dec 6); limited theatrical release from Dec 4, streams on Netflix Dec 18 2026.)
Reuses render.py. Usage: python3 render033.py OUT.mp4 [start end]  |  python3 render033.py stills t1 t2 ...
All visuals drawn in code: retro-future city, generic rocket and ray gun, fedora silhouette, score meter, marquee, calendar,
emoji. No stills, footage, posters, character designs or logos (no Netflix/Rotten Tomatoes/Pixar marks); names are plain text.
Music: original lofi from music.py (strategy.md music test: 33 mod 4 is 1).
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
SEG = json.load(open("segments033.json"))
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
    if bg_.width > cw - 60:
        bg_ = bg_.resize((cw - 60, int(bg_.height * (cw - 60) / bg_.width)))
    cd.alpha_composite(bg_, ((cw - bg_.width) // 2, 200 + (260 - bg_.height) // 2 + 20))
    return cd


# ---------- Short 030 art ----------
COBALT_BG = gradient((20, 50, 140), (3, 6, 20))
TEAL_BG = gradient((10, 100, 110), (2, 10, 12))
MAGENTA_BG = gradient((130, 30, 110), (12, 3, 12))
INK_BG = gradient((20, 22, 30), (2, 2, 4))
GOLD_BG = gradient((110, 72, 12), (10, 6, 2))
NIGHT_BG = gradient((14, 20, 44), (2, 3, 8))
BLUE = (60, 120, 255)
E_PAD, E_TROPHY, E_CAKE, E_JP, E_US, E_CROWN, E_UP, E_FIRE, E_PAN, E_NO, E_PEOPLE, E_BOX = (emoji(ch, 150) for ch in
    ["🎮", "🏆", "🎂", "🇯🇵", "🇺🇸", "👑", "📈", "🔥", "🍳", "🚫", "👥", "📦"])

def grid_bg(c, g, col=(120, 170, 255), a=40):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    off = (g * 60) % 120
    for x in range(-120, W + 120, 120):
        d.line([(x + off, 0), (x + off, H)], fill=col + (a,), width=3)
    for y in range(-120, H + 120, 120):
        d.line([(0, y + off), (W, y + off)], fill=col + (a,), width=3)
    c.alpha_composite(layer)

def console_box(name, w=300, h=200, col=(40, 42, 52), acc=BLUE):
    """Generic console: a rounded slab with a light strip and a plain text name (no logos or real designs)."""
    im = Image.new("RGBA", (w, h + 70), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w, h], 26, fill=col + (255,))
    d.rounded_rectangle([20, h - 46, w - 20, h - 34], 6, fill=acc + (255,))
    d.ellipse([w - 60, 26, w - 30, 56], fill=(90, 92, 104, 255))
    tx = r.text_img(name, 64, fill=WHITE, weight="Black")
    im.alpha_composite(tx, ((w - tx.width) // 2, (h - 46 - tx.height) // 2))
    return im

def gamepad(w=520, col=(235, 238, 245)):
    h = int(w * 0.6)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([w * 0.1, 0, w * 0.9, h * 0.62], int(h * 0.25), fill=col + (255,))
    d.ellipse([0, h * 0.2, w * 0.38, h], fill=col + (255,))
    d.ellipse([w * 0.62, h * 0.2, w, h], fill=col + (255,))
    dk = (50, 54, 66, 255)
    cx, cy, a = w * 0.22, h * 0.38, w * 0.035
    d.rectangle([cx - a * 3, cy - a, cx + a * 3, cy + a], fill=dk)
    d.rectangle([cx - a, cy - a * 3, cx + a, cy + a * 3], fill=dk)
    for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0)):  # plain dots, no symbols
        x, y = w * 0.78 + dx * w * 0.065, h * 0.38 + dy * w * 0.065
        d.ellipse([x - a * 1.2, y - a * 1.2, x + a * 1.2, y + a * 1.2], fill=dk)
    for x in (w * 0.36, w * 0.64):
        d.ellipse([x - w * 0.06, h * 0.55, x + w * 0.06, h * 0.55 + w * 0.12], fill=(90, 96, 110, 255))
    return im

def certificate(lines, w=880, h=640, t=1.0):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w, h], 30, fill=PAPER + (255,))
    d.rounded_rectangle([22, 22, w - 22, h - 22], 22, outline=GOLD + (255,), width=8)
    y = 70
    for i, (txt, sz, col) in enumerate(lines):
        tx = r.text_img(txt, sz, fill=col, weight="Black")
        if tx.width > w - 120:
            tx = tx.resize((w - 120, int(tx.height * (w - 120) / tx.width)))
        im.alpha_composite(tx, ((w - tx.width) // 2, y))
        y += tx.height + 30
    return im

def hbars(c, t, items, top=560, row=200, maxv=None):
    d = ImageDraw.Draw(c)
    maxv = maxv or max(v for _, v, _, _ in items)
    for i, (lab, v, col, txt) in enumerate(items):
        y = top + i * row
        a = ease((t - i * 0.15) / 0.5)
        ww = (W - 380) * (v / maxv) * a
        lt = T(("hl", lab), lab, 60, fill=WHITE, weight="Black")
        paste_center(c, lt, 130, y + 50)
        d.rounded_rectangle([240, y, 240 + max(ww, 1), y + 100], 20, fill=col + (255,))
        if a > 0.5:
            vt = T(("hv", txt), txt, 56, fill=WHITE, stroke=6)
            paste_center(c, vt, min(240 + ww + vt.width / 2 + 20, W - vt.width / 2 - 10), y + 50,
                         alpha=ease((t - i * 0.15 - 0.3) / 0.2))

def crowd(c, t, n_cols=9, n_rows=5, top=820, col=(200, 210, 230)):
    for j in range(n_rows):
        for i in range(n_cols):
            k = j * n_cols + i
            a = ease((t - k * 0.012) / 0.2)
            if a <= 0:
                continue
            p = person(col, 120)
            paste_center(c, p, 110 + i * 107, top + j * 100, alpha=a)

# ---------- Short 031 art ----------
OCEAN_BG = gradient((10, 70, 150), (2, 8, 24))
SUNSET_BG = gradient((190, 80, 40), (30, 8, 20))
E_TV, E_REW, E_CLOCK, E_FIREB, E_TROPH, E_BOOK, E_PANB, E_PLAY, E_GLOBEB, E_BOAT, E_WAVE, E_POP, E_SKULL = (
    emoji(ch, 150) for ch in ["📺", "⏪", "⏰", "🔥", "🏆", "📚", "🍳", "▶️", "🌍", "⛵", "🌊", "🍿", "💀"])

def waves(c, g, col=(120, 200, 255), a=70, base=1330):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for k in range(4):
        y0 = base + k * 70
        pts = [(x, y0 + 22 * math.sin(x / 90 + g * 2.2 + k)) for x in range(-20, W + 40, 20)]
        d.polygon(pts + [(W + 40, H), (-20, H)], fill=col + (a - k * 10,))
    c.alpha_composite(layer)

def tv_tile(n, w=86, col=(40, 44, 60), scr=(90, 160, 255)):
    h = int(w * 0.72)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w, h], 10, fill=col + (255,))
    d.rounded_rectangle([6, 6, w - 6, h - 6], 6, fill=scr + (255,))
    if n is not None:
        tx = r.text_img(str(n), int(h * 0.45), fill=WHITE, weight="Black")
        im.alpha_composite(tx, ((w - tx.width) // 2, (h - tx.height) // 2 - 4))
    return im

def tv_wall(c, t, top=780, rows=7, cols=10, cell=96, speed=0.006):
    k = 0
    for j in range(rows):
        for i in range(cols):
            a = ease((t - k * speed) / 0.15)
            if a > 0:
                scr = [(90, 160, 255), (255, 170, 60), (230, 80, 120), (90, 210, 160)][(i + j) % 4]
                paste_center(c, tv_tile(None, 84, scr=scr), 72 + i * cell + 4, top + j * 76, alpha=a)
            k += 1

def sailboat(w=420, col=(250, 246, 238)):
    h = int(w * 1.0)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.polygon([(w * 0.08, h * 0.72), (w * 0.92, h * 0.72), (w * 0.78, h * 0.92), (w * 0.22, h * 0.92)], fill=(120, 70, 40, 255))
    d.rectangle([w * 0.48, h * 0.08, w * 0.52, h * 0.72], fill=(90, 55, 30, 255))
    d.polygon([(w * 0.53, h * 0.12), (w * 0.53, h * 0.66), (w * 0.9, h * 0.62)], fill=col + (255,))
    d.polygon([(w * 0.47, h * 0.2), (w * 0.47, h * 0.66), (w * 0.14, h * 0.62)], fill=(230, 222, 205, 255))
    return im

def book(col, w=150, h=200):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w, h], 10, fill=col + (255,))
    d.rectangle([0, 0, 18, h], fill=tuple(max(0, x - 50) for x in col) + (255,))
    for y in (50, 80):
        d.rounded_rectangle([40, y, w - 25, y + 12], 5, fill=(255, 255, 255, 170))
    return im

def clock_face(t, w=460):
    im = Image.new("RGBA", (w, w), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([0, 0, w, w], fill=PAPER + (255,), outline=GOLD + (255,), width=14)
    cx = cy = w / 2
    for k in range(12):
        a = k * math.pi / 6
        d.line([(cx + math.sin(a) * w * 0.38, cy - math.cos(a) * w * 0.38),
                (cx + math.sin(a) * w * 0.44, cy - math.cos(a) * w * 0.44)], fill=DARK + (255,), width=8)
    a = 5 * 2 * math.pi * min(1, ease(t / 1.2)) / 12  # hour hand sweeps 5 hours
    d.line([(cx, cy), (cx + math.sin(a) * w * 0.25, cy - math.cos(a) * w * 0.25)], fill=RED + (255,), width=16)
    m = 2 * math.pi * 5 * min(1, ease(t / 1.2))
    d.line([(cx, cy), (cx + math.sin(m) * w * 0.36, cy - math.cos(m) * w * 0.36)], fill=DARK + (255,), width=9)
    d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=DARK + (255,))
    return im


# ---------- Short 032 art ----------
PINK_BG = gradient((200, 60, 140), (24, 4, 18))
STAGE_BG = gradient((120, 20, 30), (12, 2, 4))
SEA_BG = gradient((20, 120, 190), (2, 14, 30))
E_CLAP, E_MIC2, E_NO2, E_CROWN2, E_NAIL, E_SCREAM, E_TAPE, E_PAGE, E_ZIP, E_NOTES, E_SPARK2, E_MUSCLE, E_POP2, E_PEN, E_X = (
    emoji(ch, 150) for ch in ["🎬", "🎤", "🚫", "👑", "💅", "😱", "📼", "📄", "🤐", "🎶", "✨", "💪", "🍿", "✍️", "❌"])

def curtains(c, g, col=(170, 20, 35)):
    d = ImageDraw.Draw(c)
    for side in (0, 1):
        for k in range(6):
            x0 = k * 46 if side == 0 else W - (k + 1) * 46
            sh = 20 * math.sin(g * 1.5 + k)
            d.rectangle([x0, 0, x0 + 46, H], fill=tuple(max(0, v - (k % 2) * 40) for v in col) + (255,))
        # valance
    d.rectangle([0, 0, W, 90], fill=(110, 10, 20, 255))
    for k in range(0, W, 90):
        d.ellipse([k - 10, 50, k + 100, 140], fill=(110, 10, 20, 255))

def on_air(t, g, w=760, h=300):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    lit = 0.75 + 0.25 * math.sin(g * 8)
    d.rounded_rectangle([0, 0, w, h], 40, fill=(30, 30, 34, 255))
    d.rounded_rectangle([20, 20, w - 20, h - 20], 30, fill=(int(230 * lit), int(30 * lit), int(40 * lit), 255))
    tx = r.text_img("ON AIR", 150, fill=WHITE, weight="Black")
    im.alpha_composite(tx, ((w - tx.width) // 2, (h - tx.height) // 2))
    return glow(im, 20)

def cassette(w=700):
    h = int(w * 0.62)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w, h], 30, fill=(40, 40, 48, 255))
    d.rounded_rectangle([40, 30, w - 40, h * 0.62], 18, fill=PAPER + (255,))
    for x in (w * 0.33, w * 0.67):
        d.ellipse([x - 60, h * 0.6 - 60, x + 60, h * 0.6 + 60], fill=(20, 20, 24, 255))
        d.ellipse([x - 22, h * 0.6 - 22, x + 22, h * 0.6 + 22], fill=(200, 200, 210, 255))
    tx = r.text_img("SATURDAY NIGHT TAPED", 44, fill=DARK, weight="Black")
    im.alpha_composite(tx, ((w - tx.width) // 2, 50))
    return im

def paper(lines, w=760, h=860, title=None, tcol=RED):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w, h], 24, fill=PAPER + (255,))
    y = 60
    if title:
        tt = r.text_img(title, 76, fill=tcol, weight="Black")
        im.alpha_composite(tt, ((w - tt.width) // 2, y)); y += tt.height + 50
    for txt, sz in lines:
        if txt is None:
            for k in range(3):
                d.rounded_rectangle([70, y + k * 44, w - 70 - (k * 90), y + k * 44 + 16], 8, fill=(200, 194, 182, 255))
            y += 150; continue
        tx = r.text_img(txt, sz, fill=DARK, weight="Black")
        if tx.width > w - 100:
            tx = tx.resize((w - 100, int(tx.height * (w - 100) / tx.width)))
        im.alpha_composite(tx, ((w - tx.width) // 2, y)); y += tx.height + 34
    return im

def film_tile(n, crossed, w=330):
    h = int(w * 1.2)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w, h], 24, fill=(30, 34, 46, 255))
    for y in range(20, h - 20, 50):
        d.rectangle([14, y, 34, y + 26], fill=(220, 220, 230, 255)); d.rectangle([w - 34, y, w - 14, y + 26], fill=(220, 220, 230, 255))
    d.rounded_rectangle([50, 40, w - 50, h - 40], 14, fill=(40, 150, 220, 255))
    tx = r.text_img(f"FILM {n}", 70, fill=WHITE, weight="Black")
    im.alpha_composite(tx, ((w - tx.width) // 2, h // 2 - tx.height // 2 - 50))
    if crossed:
        im.alpha_composite(E_X.resize((150, 150)), ((w - 150) // 2, h // 2 + 10))
    return im


# ---------- Short 033 art ----------
NOIR_BG = gradient((40, 20, 80), (4, 2, 12))
NEON_BG = gradient((10, 90, 120), (2, 6, 16))
RETRO_BG = gradient((230, 110, 60), (40, 10, 50))
MINT = (110, 240, 200)
E_CLAPB, E_ROCKET, E_STAR, E_SPY, E_POPC, E_CAL, E_HOURG, E_EYESB, E_FIREC, E_MICB, E_TICKET = (emoji(ch, 150) for ch in
    ["🎬", "🚀", "⭐", "🕵️", "🍿", "📅", "⏳", "👀", "🔥", "🎤", "🎟️"])

def retro_city(c, g, col=(20, 10, 40), base=1340, seed=5):
    """Generic googie-style skyline: towers with round tops and antennas, drawn in code."""
    d = ImageDraw.Draw(c)
    rnd = random.Random(seed)
    x = -40
    while x < W + 40:
        w = rnd.randint(70, 150); h = rnd.randint(250, 620)
        d.rectangle([x, base - h, x + w, base + 400], fill=col + (255,))
        if rnd.random() < 0.5:
            d.ellipse([x - 15, base - h - 50, x + w + 15, base - h + 30], fill=col + (255,))
            d.line([(x + w / 2, base - h - 50), (x + w / 2, base - h - 140)], fill=col + (255,), width=6)
            d.ellipse([x + w / 2 - 9, base - h - 150, x + w / 2 + 9, base - h - 132],
                      fill=(255, 90, 140, int(160 + 90 * math.sin(g * 4 + x))))
        for wy in range(base - h + 40, base, 60):
            for wx in range(x + 14, x + w - 20, 34):
                if rnd.random() < 0.45:
                    d.rectangle([wx, wy, wx + 14, wy + 22], fill=(255, 220, 140, 200))
        x += w + rnd.randint(4, 30)

def saucer(w=360):
    h = int(w * 0.5)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([w * 0.3, 0, w * 0.7, h * 0.6], fill=(150, 230, 255, 220))
    d.ellipse([0, h * 0.35, w, h * 0.8], fill=(200, 205, 220, 255))
    for k in range(5):
        x = w * (0.15 + k * 0.175)
        d.ellipse([x - 10, h * 0.55 - 10, x + 10, h * 0.55 + 10], fill=(255, 220, 90, 255))
    return im

def raygun(w=520, col=(220, 60, 70)):
    """Generic toy ray gun: fins, rings and a bulb, not any film's prop."""
    h = int(w * 0.6)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([w * 0.1, h * 0.55, w * 0.32, h], 20, fill=(70, 50, 40, 255))
    d.ellipse([w * 0.05, h * 0.15, w * 0.55, h * 0.7], fill=col + (255,))
    d.polygon([(w * 0.45, h * 0.3), (w * 0.85, h * 0.36), (w * 0.85, h * 0.5), (w * 0.45, h * 0.56)], fill=(200, 200, 210, 255))
    for k in range(3):
        x = w * (0.55 + k * 0.1)
        d.rectangle([x, h * 0.26, x + 16, h * 0.6], fill=GOLD + (255,))
    d.ellipse([w * 0.82, h * 0.3, w * 0.98, h * 0.56], fill=MINT + (255,))
    d.polygon([(w * 0.15, h * 0.2), (w * 0.05, 0), (w * 0.3, h * 0.17)], fill=GOLD + (255,))
    return im

def fedora_man(h=620, col=(10, 8, 18)):
    w = int(h * 0.6)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([w * 0.3, h * 0.12, w * 0.7, h * 0.36], fill=col + (255,))
    d.ellipse([w * 0.12, h * 0.13, w * 0.88, h * 0.2], fill=col + (255,))
    d.rounded_rectangle([w * 0.3, h * 0.02, w * 0.7, h * 0.17], 18, fill=col + (255,))
    d.rectangle([w * 0.3, h * 0.12, w * 0.7, h * 0.15], fill=(120, 40, 60, 255))
    d.polygon([(w * 0.2, h * 0.4), (w * 0.8, h * 0.4), (w * 0.95, h), (w * 0.05, h)], fill=col + (255,))
    d.polygon([(w * 0.35, h * 0.4), (w * 0.5, h * 0.62), (w * 0.65, h * 0.4)], fill=(60, 50, 70, 255))
    return im

def meter(t, val=90, w=860, h=120):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w, h], h // 2, fill=(40, 40, 52, 255))
    fw = (w - 20) * val / 100 * ease(t / 1.0)
    if fw > h:
        d.rounded_rectangle([10, 10, 10 + fw, h - 10], (h - 20) // 2, fill=(70, 200, 110, 255))
    return im

def marquee(g, w=880, h=420, text="RAY GUNN"):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w, h], 30, fill=(160, 30, 40, 255))
    d.rounded_rectangle([40, 70, w - 40, h - 70], 14, fill=PAPER + (255,))
    for k in range(22):
        x = 20 + k * (w - 40) / 21
        on = (k + int(g * 8)) % 3 != 0
        for y in (35, h - 35):
            d.ellipse([x - 10, y - 10, x + 10, y + 10], fill=(255, 230, 120, 255) if on else (120, 90, 50, 255))
    sm = r.text_img("NOW SHOWING", 50, fill=(160, 30, 40), weight="Black", spacing=6)
    im.alpha_composite(sm, ((w - sm.width) // 2, 95))
    tx = r.text_img(text, 130, fill=DARK, weight="Black")
    im.alpha_composite(tx, ((w - tx.width) // 2, 175))
    return im

# ---------- scenes ----------
def s_hook(c, t, g):
    c.paste(NOIR_BG); retro_city(c, g)
    lt = t + 0.3  # mute-proof: hook on frame 0
    punch(c, "h1", "30+ YEARS", 460, 170, lt, color=GOLD, stroke=12)
    punch(c, "h2", "TO MAKE 1 MOVIE", 630, 96, lt - 0.05, color=WHITE, stroke=10)
    paste_center(c, E_HOURG.resize((280, 280)), W / 2, 930 + 8 * math.sin(g * 4), *pop(lt))

def s_years(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (180, 140, 255), 30)
    yr = int(1995 + 31 * ease(t / 1.4))
    paste_center(c, T(("yr", yr), str(yr), 260, fill=GOLD, stroke=12), W / 2, 760)
    label(c, "STILL WAITING...", 980, 70, WHITE, t - 0.2)
    paste_center(c, clock_face(t, 300), W / 2, 1180, *pop(t))

def s_shelved(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 4, 20)
    paste_center(c, paper([("RAY GUNN", 100), (None, 0), ("STORYBOARDED", 70), (None, 0)], title="SCRIPT"), W / 2, 880, *pop(t))
    if t > 0.35:
        paste_center(c, stamp("SHELVED", 120, RED, -12), W / 2, 900, *pop(t - 0.35, 0.15))

def s_giant(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (150, 255, 240), 30)
    paste_center(c, card("HE MADE INSTEAD", "THE IRON GIANT", (30, 120, 130), sub="1999"), W / 2, 780, *pop(t))
    label(c, "PLOT TWIST", 1170, 80, GOLD, t - 0.25)

def s_finally(c, t, g):
    c.paste(RETRO_BG); retro_city(c, g, (40, 10, 40), 1380, 9)
    punch(c, "fi1", "FINALLY", 470, 180, t, color=WHITE, stroke=12)
    punch(c, "fi2", "OUT", 650, 200, t - 0.08, color=GOLD, stroke=14)
    paste_center(c, saucer(380), W / 2 + 40 * math.sin(g * 2), 900 + 15 * math.sin(g * 3), *pop(t - 0.1))

def s_critics(c, t, g):
    c.paste(INK_BG); spotlights(c, g)
    punch(c, "cr1", "CRITICS", 480, 150, t, color=WHITE, stroke=12)
    punch(c, "cr2", "LOWKEY LOVE IT", 640, 100, t - 0.08, color=GOLD, stroke=10)
    for i in range(5):
        paste_center(c, E_STAR.resize((140, 140)), 180 + i * 180, 960 + 15 * math.sin(g * 4 + i), *pop(t - 0.1 - i * 0.08))

def s_title(c, t, g):
    c.paste(NEON_BG); retro_city(c, g, (6, 20, 34), 1400, 12)
    title = glow(T("rg", "RAY GUNN", 160, fill=MINT, stroke=10), 22)
    paste_center(c, title, W / 2, 560, *pop(t))
    paste_center(c, saucer(300), 260 + 30 * math.sin(g * 1.5), 860, *pop(t - 0.2))

def s_retro(c, t, g):
    c.paste(NOIR_BG); grid_bg(c, g, (255, 120, 200), 30)
    paste_center(c, raygun(560), W / 2, 760 + 10 * math.sin(g * 3), *pop(t))
    label(c, "RETRO SCI-FI", 1040, 80, GOLD, t - 0.15)
    label(c, "DETECTIVE STORY", 1140, 70, WHITE, t - 0.3)

def s_eye(c, t, g):
    c.paste(NOIR_BG); spotlights(c, g, ((255, 220, 150), (160, 140, 255)))
    paste_center(c, fedora_man(620), W / 2 - 230, 980, *pop(t))
    paste_center(c, card("SAM ROCKWELL", "PRIVATE EYE", (90, 60, 160), w=600, h=420), W / 2 + 180, 700, *pop(t - 0.15))

def s_star(c, t, g):
    c.paste(PINK_BG); sparkle(c, g, 6, 50, (255, 200, 240))
    paste_center(c, card("SCARLETT JOHANSSON", "VENUS NOVA", (200, 50, 130), sub="A POP STAR"), W / 2, 740, *pop(t))
    paste_center(c, E_MICB.resize((240, 240)), W / 2, 1150 + 10 * math.sin(g * 4), *pop(t - 0.2))

def s_score(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (120, 255, 160), 25)
    v = int(round(90 * ease(t / 1.0)))
    punch(c, "sc1", "CRITICS SCORE", 480, 96, t, color=WHITE, stroke=10)
    paste_center(c, T(("sc", v), f"~{v}%", 260, fill=GOLD, stroke=12), W / 2, 760)
    paste_center(c, meter(t), W / 2, 1040)

def s_reviews(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 13, 40)
    punch(c, "rv1", "FROM 100+", 520, 150, t, color=WHITE, stroke=12)
    punch(c, "rv2", "REVIEWS", 690, 150, t - 0.08, color=GOLD, stroke=12)
    paste_center(c, E_FIREC.resize((280, 280)), W / 2, 1020 + 10 * math.sin(g * 5), *pop(t - 0.15))

def s_theaters(c, t, g):
    c.paste(NIGHT_BG); sparkle(c, g, 14, 25, (255, 230, 160))
    paste_center(c, marquee(g), W / 2, 760, *pop(t))
    label(c, "IN SELECT THEATERS", 1100, 64, GOLD, t - 0.25)

def s_dec18(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g)
    paste_center(c, calendar("DEC", "18"), W / 2, 820, *pop(t))
    label(c, "ON NETFLIX", 1200, 86, WHITE, t - 0.2)

def s_cook(c, t, g):
    c.paste(RETRO_BG); sparkle(c, g, 15, 30)
    punch(c, "ck1", "30 YEARS", 480, 160, t, color=WHITE, stroke=12)
    punch(c, "ck2", "OF COOKING", 650, 120, t - 0.08, color=GOLD, stroke=10)
    paste_center(c, E_PAN.resize((320, 320)), W / 2, 1010 + 10 * math.sin(g * 6), *pop(t - 0.1))

def s_w(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 16, 60, (255, 240, 170))
    paste_center(c, glow(T("bigw", "W", 520, fill=GOLD, stroke=16), 30), W / 2, 820, *pop(t, 0.2))

def s_q(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (150, 255, 240), 30)
    paste_center(c, E_POPC.resize((300, 300)), W / 2 - 180, 1000 + 10 * math.sin(g * 4), *pop(t))
    paste_center(c, E_TICKET.resize((300, 300)), W / 2 + 180, 1000 + 10 * math.sin(g * 4 + 1), *pop(t - 0.1))
    punch(c, "q1", "WOULD YOU", 470, 110, t, color=WHITE, stroke=10)
    punch(c, "q2", "WATCH IT?", 620, 130, t - 0.08, color=GOLD, stroke=10)

def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun33", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))

def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot

B = [0.0, at(0, 3), ST[1], at(1, 3), ST[2], at(2, 3), ST[3], at(3, 2), ST[4], at(4, 3), ST[5], at(5, 3), ST[6], at(6, 3),
     ST[7], at(7, 2), ST[8], ST[9], DUR + 0.1]
FNS = [s_hook, s_years, punch_in(s_shelved), s_giant, s_finally, s_critics, s_title, s_retro, s_eye, s_star, s_score,
       s_reviews, s_theaters, s_dec18, s_cook, s_w, s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (at(0, 3) + 0.05, ST[1] - 0.1, "c1", "PER NETFLIX: IN HIS MIND 30+ YEARS", None),
    (at(1, 1) + 0.05, at(1, 3) - 0.1, "c2", "BEGUN AT TURNER, MID-1990s", None),
    (at(3, 2) + 0.05, ST[4] - 0.1, "c3", "DIRECTED BY BRAD BIRD", None),
    (ST[5] + 0.05, ST[6] - 0.1, "c4", "ROTTEN TOMATOES, AS OF DEC 6", None),
]
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s033_{s}.png")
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
