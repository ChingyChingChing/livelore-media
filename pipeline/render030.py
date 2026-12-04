"""Live Lore Short 030 (Guinness World Records, Dec 3 2026 - PlayStation's 32nd anniversary - names PlayStation the
best-selling home video game console brand: an estimated ~561 million home consoles (VGChartz data to Sept 25 2026,
sell-in, handhelds excluded). First PlayStation: Japan, Dec 3 1994. PS2 160M+ (Sony). Record first held in 2019.)
Reuses render.py. Usage: python3 render030.py OUT.mp4 [start end]  |  python3 render030.py stills t1 t2 ...
All visuals drawn in code: generic grey console boxes and a generic gamepad with plain dots (no PlayStation logo,
no face-button symbols, no Guinness logo, no product photos). Console names appear only as plain text.
Own palette (cobalt, teal, magenta). Music: lofi from music.py (strategy.md music test: 30 mod 4 is 2).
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
SEG = json.load(open("segments030.json"))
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

# ---------- scenes ----------
def s_hook(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g)
    lt = t + 0.3  # fully visible on frame 0 (mute-proof hook)
    punch(c, "h1", "561 MILLION", 540, 135, lt, color=GOLD, stroke=12)
    punch(c, "h2", "CONSOLES", 700, 120, lt, color=WHITE, stroke=10)
    paste_center(c, gamepad(560), W / 2, 1050 + 12 * math.sin(g * 3), *pop(lt))

def s_record(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 2, 30)
    paste_center(c, E_TROPHY.resize((360, 360)), W / 2, 820 + 10 * math.sin(g * 4), *pop(t))
    punch(c, "wr", "WORLD RECORD", 500, 110, t, color=WHITE, stroke=10)
    label(c, "PLAYSTATION", 1110, 90, GOLD, t - 0.2)

def s_crowd(c, t, g):
    c.paste(INK_BG)
    punch(c, "mc", "MORE CONSOLES", 470, 96, t, color=GOLD, stroke=8)
    punch(c, "tp", "THAN PEOPLE...", 610, 100, t - 0.1, color=WHITE, stroke=8)
    crowd(c, t - 0.2)

def s_flags(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (150, 255, 240), 30)
    paste_center(c, E_US.resize((200, 150)), W / 2 - 170, 470, *pop(t))
    paste_center(c, E_JP.resize((200, 150)), W / 2 + 170, 470, *pop(t - 0.1))
    paste_center(c, T("plus", "+", 120, fill=WHITE, stroke=8), W / 2, 470)
    d = ImageDraw.Draw(c)
    for i, (lab, v, col, txt) in enumerate([("CONSOLES", 561, GOLD, "~561M"), ("PEOPLE, US + JAPAN", 465, (120, 200, 255), "~465M")]):
        y = 680 + i * 280
        a = ease((t - i * 0.2) / 0.5)
        paste_center(c, T(("hl", lab), lab, 52, fill=WHITE, weight="Black"), W / 2, y)
        ww = 860 * v / 561 * a
        d.rounded_rectangle([110, y + 50, 110 + max(ww, 1), y + 170], 20, fill=col + (255,))
        paste_center(c, T(("hv", txt), txt, 70, fill=DARK, weight="Black"), 110 + max(ww, 200) / 2, y + 110,
                     alpha=ease((t - i * 0.2 - 0.3) / 0.2))

def s_mvp_tease(c, t, g):
    c.paste(MAGENTA_BG); sparkle(c, g, 3, 40, (255, 160, 230))
    paste_center(c, E_BOX.resize((360, 360)), W / 2, 880 + 8 * math.sin(g * 6), *pop(t))
    punch(c, "mv", "THE REAL MVP?", 500, 120, t, color=WHITE, stroke=10)
    punch(c, "y2k", "FROM 2000", 1170, 110, t - 0.6, color=GOLD, stroke=10)

def s_cert(c, t, g):
    c.paste(GOLD_BG); spotlights(c, g)
    cert = certificate([("OFFICIAL RECORD", 50, (150, 110, 20)), ("BEST-SELLING", 96, DARK), ("HOME CONSOLE", 96, DARK),
                        ("BRAND EVER", 80, RED)], t=t)
    paste_center(c, cert, W / 2, 860, *pop(t))

def s_cake(c, t, g):
    c.paste(MAGENTA_BG); sparkle(c, g, 4, 40)
    paste_center(c, E_CAKE.resize((380, 380)), W / 2, 900, *pop(t))
    punch(c, "bd", "32ND BIRTHDAY", 520, 120, t, color=GOLD, stroke=10)
    label(c, "DEC. 3", 1180, 90, WHITE, t - 0.2)

def s_1994(c, t, g):
    c.paste(NIGHT_BG); sparkle(c, g, 5, 30, (255, 150, 150))
    paste_center(c, calendar("DEC. 3", "1994"), W / 2, 820, *pop(t))
    paste_center(c, E_JP.resize((240, 180)), W / 2, 1200, *pop(t - 0.15))

def s_five(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g)
    punch(c, "5c", "5 HOME CONSOLES", 470, 100, t, color=GOLD, stroke=8)
    pos = [(W / 2 - 330, 720), (W / 2, 720), (W / 2 + 330, 720), (W / 2 - 170, 1010), (W / 2 + 170, 1010)]
    for i, (x, y) in enumerate(pos):
        paste_center(c, console_box(f"PS{i + 1}" if i else "PS1", 290, 190, acc=[BLUE, (90, 200, 255), (200, 60, 60),
                     (120, 140, 255), (240, 240, 255)][i]), x, y, *pop(t - i * 0.12))

def s_counter(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (255, 210, 120), 25)
    v = 561 * ease(t / 1.0)
    txt = f"{v:.0f}M"
    paste_center(c, T(("cn", txt), txt, 300, fill=GOLD, stroke=12), W / 2, 760)
    label(c, "ESTIMATED, SHIPPED", 1000, 74, WHITE, t - 0.2)

def handheld(w=520):
    h = int(w * 0.45)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w, h], h // 2, fill=(40, 42, 52, 255))
    d.rounded_rectangle([w * 0.25, h * 0.15, w * 0.75, h * 0.85], 14, fill=(90, 160, 255, 255))
    for x in (w * 0.12, w * 0.88):
        d.ellipse([x - 28, h / 2 - 28, x + 28, h / 2 + 28], fill=(90, 92, 104, 255))
    return im

def s_handheld(c, t, g):
    c.paste(TEAL_BG)
    paste_center(c, handheld(600), W / 2, 860, *pop(t))
    paste_center(c, E_NO.resize((420, 420)), W / 2, 860, *pop(t - 0.25))
    punch(c, "hh", "HANDHELDS", 570, 110, t, color=WHITE, stroke=10)
    label(c, "DON'T COUNT", 1180, 90, GOLD, t - 0.3)

def s_who(c, t, g):
    c.paste(MAGENTA_BG); spotlights(c, g, ((255, 160, 230), (255, 255, 255), (255, 160, 230)))
    punch(c, "wm", "WHO'S THE MVP?", 700, 100, t, color=WHITE, stroke=10)
    paste_center(c, E_CROWN.resize((260, 260)), W / 2, 1000 + 10 * math.sin(g * 5), *pop(t - 0.1))

def s_ps2(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 6, 30)
    paste_center(c, E_CROWN.resize((180, 180)), W / 2, 560 + 8 * math.sin(g * 5), *pop(t - 0.2))
    paste_center(c, console_box("PS2", 520, 300), W / 2, 800, *pop(t))
    v = 160 * ease((t - 0.2) / 1.0)
    txt = f"{max(v, 0):.0f}M+"
    paste_center(c, T(("p2", txt), txt, 220, fill=WHITE, stroke=12), W / 2, 1180)

def s_2019(c, t, g):
    c.paste(NIGHT_BG); grid_bg(c, g, (150, 180, 255), 25)
    paste_center(c, calendar("RECORD", "2019", (60, 90, 200)), W / 2, 840, *pop(t))

def s_ps5(c, t, g):
    c.paste(COBALT_BG); spotlights(c, g, ((200, 220, 255), (255, 255, 255), (200, 220, 255)))
    paste_center(c, console_box("PS5", 460, 280, col=(70, 76, 96), acc=(235, 238, 245)), W / 2 - 60, 880, *pop(t))
    paste_center(c, E_UP.resize((260, 260)), W / 2 + 280, 700 + 10 * math.sin(g * 5), *pop(t - 0.15))
    punch(c, "hi", "EVEN HIGHER", 520, 110, t, color=GOLD, stroke=10)

def s_cook(c, t, g):
    c.paste(MAGENTA_BG); sparkle(c, g, 7, 30, (255, 200, 120))
    paste_center(c, E_PAN.resize((320, 320)), W / 2 - 160, 900, *pop(t))
    paste_center(c, E_FIRE.resize((260, 260)), W / 2 + 200, 880 + 10 * math.sin(g * 7), *pop(t - 0.1))
    punch(c, "ck", "32 YEARS", 500, 140, t, color=GOLD, stroke=10)
    label(c, "OF COOKING", 1180, 80, WHITE, t - 0.2)

def s_q(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (150, 255, 240), 30)
    paste_center(c, gamepad(520), W / 2, 950 + 10 * math.sin(g * 4), *pop(t))
    punch(c, "q1", "YOUR FIRST", 500, 120, t, color=WHITE, stroke=10)
    punch(c, "q2", "PLAYSTATION?", 650, 110, t - 0.08, color=GOLD, stroke=10)

def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun30", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))

def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot

B = [0.0, at(0, 2), ST[1], at(1, 4), ST[2], ST[3], at(3, 6), ST[4], ST[5], at(5, 4), at(5, 6), ST[6], at(6, 2),
     ST[7], at(7, 3), ST[8], ST[9], ST[10], DUR + 0.1]
FNS = [s_hook, s_record, punch_in(s_crowd), s_flags, s_mvp_tease, s_cert, s_cake, s_1994, s_five, s_counter, s_handheld,
       s_who, s_ps2, s_2019, s_ps5, s_cook, s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (ST[3] + 0.05, at(3, 6) - 0.1, "c1", "GUINNESS WORLD RECORDS, DEC. 3", None),
    (at(5, 3) + 0.05, at(5, 6) - 0.1, "c2", "VGCHARTZ ESTIMATE, SEPT. 2026", None),
    (at(5, 6) + 0.05, ST[6] - 0.1, "c3", "PSP & VITA EXCLUDED", None),
    (at(6, 2) + 0.05, ST[7] - 0.1, "c4", "PER SONY", None),
]
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s030_{s}.png")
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
