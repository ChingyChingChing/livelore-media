"""Live Lore Short 027 (Red Dead Redemption 2 hit 105,033 concurrent Steam players on Nov 29 2026 per SteamDB, its first time
over 100,000 (old record 99,993, Feb 2025), while GTA VI (launched Nov 19 2026) is on PS5 and Xbox Series X|S only; a Black
Friday Steam discount reportedly helped. Game released Oct 2018.)
Reuses render.py. Usage: python3 render027.py OUT.mp4 [start end]  |  python3 render027.py stills t1 t2 ...
All visuals drawn in code (generic line graph, counters, calendars, price tags, emoji, names as plain text; no game footage,
key art, logos or screenshots).
Music: none (strategy.md music test: 27 mod 4 is 3).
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
SEG = json.load(open("segments027.json"))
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

# ---------- Short 027 art ----------
NAVY_BG = gradient((16, 18, 46), (3, 3, 10))
DESERT_BG = gradient((235, 140, 60), (80, 30, 20))
DUSK_BG = gradient((120, 40, 60), (14, 6, 16))
STEAM_BG = gradient((22, 40, 70), (4, 8, 16))
RED_BG = gradient((130, 16, 24), (10, 2, 3))
GREEN_BG = gradient((20, 90, 50), (2, 10, 5))
PURPLE_BG = gradient((60, 26, 100), (5, 3, 12))
GOLD_BG = gradient((110, 72, 12), (10, 6, 2))
E_HORSE, E_COWBOY, E_PAD, E_PC, E_X, E_CACTUS, E_TAG, E_CAKE, E_HOURGLASS, E_GLOBE2, E_TROPHY, E_RUN, E_SUN = (
    emoji(ch, 150) for ch in ["🐎", "🤠", "🎮", "💻", "❌", "🌵", "🏷️", "🎂", "⏳", "🌎", "🏆", "🏃", "🌅"])

def dunes(c, g, col=(120, 50, 25)):
    d = ImageDraw.Draw(c)
    pts = [(x, 1450 + 40 * math.sin(x / 170 + g * 0.3)) for x in range(0, W + 20, 20)]
    d.polygon(pts + [(W, H), (0, H)], fill=col + (255,))

def people_grid(c, t, n, cols, y0, col=(255, 255, 255), size=70, gap=86):
    fig = person(col, size)
    for i in range(n):
        a = ease((t - i * 0.015) / 0.2)
        if a <= 0:
            continue
        x = W / 2 + (i % cols - (cols - 1) / 2) * gap
        y = y0 + (i // cols) * (size + 20)
        paste_center(c, fig, x, y, alpha=a)

def line_graph(c, t, pts, top=560, bottom=1280, maxv=110, line100=True):
    d = ImageDraw.Draw(c)
    x0, x1 = 120, W - 120
    d.line([(x0, bottom), (x1, bottom)], fill=(255, 255, 255, 160), width=4)
    if line100:
        y = bottom - (bottom - top) * 100 / maxv
        for xx in range(x0, x1, 40):
            d.line([(xx, y), (xx + 22, y)], fill=GOLD + (255,), width=5)
        lab = T(("l100",), "100K", 48, fill=GOLD, weight="ExtraBold")
        c.alpha_composite(lab, (x0, int(y - 70)))
    p = ease(t / 1.2)
    n = len(pts)
    xy = [(x0 + (x1 - x0) * i / (n - 1), bottom - (bottom - top) * v / maxv) for i, v in enumerate(pts)]
    k = p * (n - 1)
    shown = xy[:int(k) + 1]
    if int(k) < n - 1:
        a, b = xy[int(k)], xy[int(k) + 1]
        f = k - int(k)
        shown.append((a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f))
    if len(shown) > 1:
        d.line(shown, fill=(110, 220, 120, 255), width=14, joint="curve")
    ex, ey = shown[-1]
    d.ellipse([ex - 20, ey - 20, ex + 20, ey + 20], fill=WHITE + (255,))

def price_tag(text, sub, col=RED, w=620, h=380):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.polygon([(0, h / 2), (110, 0), (w, 0), (w, h), (110, h)], fill=col + (255,))
    d.ellipse([60, h / 2 - 24, 108, h / 2 + 24], fill=(0, 0, 0, 0))
    tx = r.text_img(text, 110, fill=WHITE, weight="Black")
    if tx.width > w - 180:
        tx = tx.resize((w - 180, int(tx.height * (w - 180) / tx.width)))
    im.alpha_composite(tx, (140 + (w - 160 - tx.width) // 2, 70))
    sb = r.text_img(sub, 56, fill=WHITE, weight="ExtraBold", spacing=4)
    im.alpha_composite(sb, (140 + (w - 160 - sb.width) // 2, 240))
    return im

def console_box(text, ok, w=420, h=300):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w, h], 36, fill=(245, 242, 235, 255))
    tx = r.text_img(text, 90, fill=DARK, weight="Black")
    if tx.width > w - 60:
        tx = tx.resize((w - 60, int(tx.height * (w - 60) / tx.width)))
    im.alpha_composite(tx, ((w - tx.width) // 2, 50))
    mk = r.text_img("✓ YES" if ok else "✗ NO", 64, fill=GREEN if ok else RED, weight="Black")
    im.alpha_composite(mk, ((w - mk.width) // 2, 190))
    return im

# ---------- scenes ----------
def s_hook(c, t, g):
    c.paste(DESERT_BG); dunes(c, g)
    lt = t + 0.3  # fully visible on frame 0 (mute-proof hook)
    paste_center(c, calendar("GAME FROM", "2018", (200, 60, 40)).resize((420, 420)), W / 2, 1040, *pop(lt))
    punch(c, "h1", "105,000", 520, 190, lt, color=GOLD, stroke=12)
    punch(c, "h2", "PLAYERS AT ONCE", 690, 84, lt, color=WHITE, stroke=8)

def s_count(c, t, g):
    c.paste(STEAM_BG)
    v = int(round(105000 * ease(t / 1.0)))
    paste_center(c, T(("cnt", v), f"{v:,}", 200, fill=GOLD, stroke=10), W / 2, 560)
    people_grid(c, t, 40, 8, 760)
    label(c, "PLAYING AT THE SAME TIME", 1300, 52, WHITE, t - 0.2)

def s_biggest(c, t, g):
    c.paste(PURPLE_BG); spotlights(c, g)
    paste_center(c, E_GLOBE2.resize((340, 340)), W / 2, 880 + 10 * math.sin(g * 3), *pop(t))
    punch(c, "bg1", "THE BIGGEST", 500, 120, t, color=WHITE, stroke=10)
    paste_center(c, pill("GAME IN THE WORLD", 76, GOLD), W / 2, 1200, *pop(t - 0.1))

def s_twist(c, t, g):
    c.paste(RED_BG)
    sh = 14 * math.sin(g * 16) * min(1, t / 0.3)
    paste_center(c, E_THINK.resize((300, 300)), W / 2 + sh, 760, *pop(t))
    if t > 0.15:
        paste_center(c, stamp("PLOT TWIST", 130, GOLD, -7), W / 2, 1100, *pop(t - 0.15))

def s_rdr(c, t, g):
    c.paste(DUSK_BG); dunes(c, g, (60, 20, 30))
    paste_center(c, E_SUN.resize((300, 300)), W / 2, 1180 - 60 * ease(t / 1.0))
    paste_center(c, E_HORSE.resize((300, 300)), W / 2 - 160 + 60 * ease(t / 1.2), 1300)
    paste_center(c, E_CACTUS.resize((200, 200)), W / 2 + 330, 1320)
    punch(c, "rd1", "RED DEAD", 480, 150, t, color=WHITE, stroke=10)
    punch(c, "rd2", "REDEMPTION 2", 650, 120, t - 0.08, color=GOLD, stroke=10)

def s_graph(c, t, g):
    c.paste(STEAM_BG)
    punch(c, "gr", "ALL-TIME PEAK", 560, 96, t, color=WHITE, stroke=8)
    line_graph(c, t, [30, 44, 38, 60, 52, 78, 70, 87, 100, 105], top=740, bottom=1300)

def s_first(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 4, 36)
    paste_center(c, E_TROPHY.resize((300, 300)), W / 2, 760, *pop(t))
    if t > 0.15:
        paste_center(c, stamp("FIRST TIME EVER", 104, WHITE, -6), W / 2, 1100, *pop(t - 0.15))

def s_consoles(c, t, g):
    c.paste(NAVY_BG); sparkle(c, g, 5, 20)
    punch(c, "g6", "GTA 6 IS OUT", 570, 120, t, color=GOLD, stroke=10)
    paste_center(c, console_box("PS5", True), W / 2 - 240, 900, *pop(t - 0.1))
    paste_center(c, console_box("XBOX", True), W / 2 + 240, 900, *pop(t - 0.2))
    paste_center(c, E_PAD.resize((160, 160)), W / 2, 1200, *pop(t - 0.3))

def s_nopc(c, t, g):
    c.paste(gradient((40, 40, 50), (4, 4, 6)))
    paste_center(c, E_PC.resize((360, 360)), W / 2, 940, *pop(t))
    if t > 0.2:
        paste_center(c, E_X.resize((300, 300)), W / 2, 940, *pop(t - 0.2))
    punch(c, "np", "NO PC", 580, 160, t - 0.1, color=WHITE, stroke=10)

def s_saddle(c, t, g):
    c.paste(DESERT_BG); dunes(c, g)
    x = -200 + (W + 400) * ease(t / 1.6)
    paste_center(c, E_HORSE.resize((360, 360)).transpose(Image.FLIP_LEFT_RIGHT), x, 1250)
    paste_center(c, E_COWBOY.resize((280, 280)), W / 2, 820, *pop(t))
    punch(c, "sd", "SADDLED UP", 500, 130, t - 0.05, color=WHITE, stroke=10)

def s_flock(c, t, g):
    c.paste(STEAM_BG)
    for i in range(14):
        rnd = random.Random(i)
        y = 680 + (i % 7) * 95
        sx = -100 - rnd.uniform(0, 300)
        x = sx + (W / 2 - 60 - 110 * (i // 7) + rnd.uniform(-80, 80) - sx) * ease((t - i * 0.03) / 0.9)
        paste_center(c, E_RUN.resize((90, 90)).transpose(Image.FLIP_LEFT_RIGHT), x, y)
    paste_center(c, E_COWBOY.resize((260, 260)), W / 2 + 260, 900, *pop(t))
    label(c, "PC PLAYERS", 580, 70, GOLD, t)

def s_sale(c, t, g):
    c.paste(gradient((14, 14, 18), (2, 2, 4))); sparkle(c, g, 6, 30, (255, 120, 120))
    ang = 6 * math.sin(g * 4)
    paste_center(c, price_tag("SALE", "BLACK FRIDAY").rotate(ang, expand=True, resample=Image.BICUBIC), W / 2, 860, *pop(t))
    label(c, "REPORTEDLY HELPED", 1200, 60, WHITE, t - 0.2)

def s_cake(c, t, g):
    c.paste(PURPLE_BG); sparkle(c, g, 7, 40, (210, 180, 255))
    paste_center(c, E_CAKE.resize((320, 320)), W / 2, 1000, *pop(t))
    punch(c, "c8", "8 YEARS OLD", 560, 130, t - 0.05, color=GOLD, stroke=10)

def s_w(c, t, g):
    c.paste(GREEN_BG); spotlights(c, g, ((180, 255, 180), (255, 255, 255), (180, 255, 180)))
    s = 0.6 + 0.4 * ease(t / 0.25)
    paste_center(c, T(("bigw",), "W", 520, fill=GOLD, stroke=14), W / 2, 860, scale=s)
    label(c, "STILL EATING", 1250, 70, WHITE, t - 0.2)

def s_q(c, t, g):
    left = gradient((40, 50, 110), (6, 8, 24), W // 2, H)
    right = gradient((210, 120, 50), (70, 25, 10), W - W // 2, H)
    c.paste(left, (0, 0)); c.paste(right, (W // 2, 0))
    paste_center(c, E_HOURGLASS.resize((220, 220)), W / 4, 900, *pop(t))
    paste_center(c, E_HORSE.resize((240, 240)), 3 * W / 4, 900, *pop(t - 0.1))
    paste_center(c, T("qa", "WAIT", 80, fill=WHITE, stroke=6), W / 4, 1120)
    paste_center(c, T("qb", "RIDE NOW", 72, fill=WHITE, stroke=6), 3 * W / 4, 1120)
    punch(c, "q", "WHICH ONE?", 560, 130, t - 0.15, color=GOLD, stroke=10)

def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun27", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))

def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot

B = [0.0, at(0, 3), ST[1], ST[2], ST[3], at(3, 3), at(3, 5), ST[4], at(4, 3), ST[5], at(5, 4), at(5, 6), ST[6],
     at(6, 3), ST[7], ST[8], DUR + 0.1]
FNS = [s_hook, s_count, punch_in(s_biggest), s_twist, s_rdr, s_graph, s_first, s_consoles, s_nopc, s_saddle, s_flock,
       s_sale, s_cake, s_w, s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (at(3, 3) + 0.05, ST[4] - 0.1, "c1", "105,033 PEAK (STEAMDB)", None),
    (ST[4] + 0.05, ST[5] - 0.1, "c2", "GTA 6: CONSOLE ONLY", None),
    (at(5, 6) + 0.05, ST[6] - 0.1, "c3", "BLACK FRIDAY SALE", None),
    (ST[6] + 0.05, ST[7] - 0.1, "c4", "RELEASED OCT. 2018", None),
]
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s027_{s}.png")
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
