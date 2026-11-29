"""Live Lore Short 025 (The Further Mis-Adventures of Cliff Booth: Netflix's Brad Pitt film, written by Quentin Tarantino
and directed by David Fincher, opened Nov 25 2026 in a two-week IMAX-only run on ~250 US screens before streaming on
Netflix Dec 23; Regal and Cinemark declined it over the short window; reportedly ~$5M over the 5-day Thanksgiving frame,
roughly $20K per screen).
Reuses render.py. Usage: python3 render025.py OUT.mp4 [start end]  |  python3 render025.py stills t1 t2 ...
All visuals drawn in code (generic cinema screens, theater buildings, TVs, calendars, a typed script page, a clapperboard,
emoji, names/titles as plain text; no posters, footage, stills, logos or celebrity likenesses).
Music: lofi from music.py (strategy.md music test: 25 mod 4 is 1).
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
SEG = json.load(open("segments025.json"))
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

# ---------- Short 025 art ----------
RED_BG = gradient((120, 14, 22), (10, 2, 3))
NAVY_BG = gradient((16, 18, 46), (3, 3, 10))
GOLD_BG = gradient((100, 66, 10), (10, 6, 2))
STEEL_BG = gradient((40, 48, 60), (5, 6, 9))
TEAL_BG = gradient((10, 60, 90), (2, 6, 12))
PURPLE_BG = gradient((60, 26, 100), (5, 3, 12))
SUNSET_BG = gradient((235, 120, 60), (70, 20, 60))
GREEN_BG = gradient((20, 80, 40), (2, 8, 4))
E_POPCORN, E_TV, E_COUCH, E_MONEY, E_NO, E_CLAP, E_FILM, E_TURKEY, E_PEN, E_SWORDS = (
    emoji(ch, 150) for ch in ["🍿", "📺", "🛋️", "💸", "🙅", "🎬", "🎞️", "🦃", "✍️", "⚔️"])

def cinema_screen(c, cy, text, t, w=900, h=480, fill=(200, 220, 255), tcol=DARK, size=100):
    d = ImageDraw.Draw(c)
    s = 0.85 + 0.15 * ease(t / 0.3)
    ww, hh = int(w * s), int(h * s)
    x0, y0 = (W - ww) // 2, int(cy - hh / 2)
    d.rounded_rectangle([x0 - 16, y0 - 16, x0 + ww + 16, y0 + hh + 16], 20, fill=(20, 20, 26, 255))
    d.rectangle([x0, y0, x0 + ww, y0 + hh], fill=fill + (255,))
    if text:
        paste_center(c, T(("cs", text, size), text, size, fill=tcol), W / 2, cy, scale=s)

def seats(c, y=1180, col=(10, 10, 14)):
    d = ImageDraw.Draw(c)
    for k in range(9):
        x = 140 + k * 100
        d.ellipse([x - 34, y, x + 34, y + 68], fill=col + (255,))
        d.rectangle([x - 40, y + 45, x + 40, y + 140], fill=col + (255,))

def theater(label_text, col, w=400, h=460):
    """Generic cinema building with a marquee (no real chain branding, just the name as text)."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([20, 120, w - 20, h], fill=col + (255,))
    d.polygon([(0, 130), (w / 2, 20), (w, 130)], fill=tuple(max(0, v - 40) for v in col) + (255,))
    d.rounded_rectangle([40, 150, w - 40, 250], 14, fill=(250, 240, 210, 255))
    for k in range(9):
        x = 55 + k * (w - 110) / 8
        d.ellipse([x - 7, 140, x + 7, 154], fill=(255, 220, 120, 255))
    tx = r.text_img(label_text, 54, fill=DARK, weight="Black")
    if tx.width > w - 100:
        tx = tx.resize((w - 100, int(tx.height * (w - 100) / tx.width)))
    im.alpha_composite(tx, ((w - tx.width) // 2, 200 - tx.height // 2))
    d.rectangle([w / 2 - 70, h - 170, w / 2 + 70, h], fill=(30, 24, 20, 255))
    return im

def tv(text, w=620, col=(30, 30, 36)):
    h = int(w * 0.62)
    im = Image.new("RGBA", (w, h + 70), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w, h], 30, fill=col + (255,))
    d.rounded_rectangle([24, 24, w - 24, h - 24], 18, fill=(150, 20, 30, 255))
    d.polygon([(w / 2 - 50, h / 2 - 60), (w / 2 - 50, h / 2 + 60), (w / 2 + 65, h / 2)], fill=WHITE + (255,))
    d.rectangle([w / 2 - 20, h, w / 2 + 20, h + 40], fill=col + (255,))
    d.rounded_rectangle([w / 2 - 140, h + 40, w / 2 + 140, h + 64], 10, fill=col + (255,))
    if text:
        tx = r.text_img(text, 56, fill=WHITE, weight="Black")
        im.alpha_composite(tx, ((w - tx.width) // 2, h - 24 - tx.height - 14))
    return im

def script_page(w=560, h=720):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w, h], fill=PAPER + (255,))
    rnd = random.Random(5)
    y = 120
    while y < h - 40:
        x0 = 60 if rnd.random() < 0.6 else 160
        d.rounded_rectangle([x0, y, x0 + rnd.randint(180, w - x0 - 50), y + 14], 6, fill=(70, 70, 80, 255))
        y += 38
    hd = r.text_img("CLIFF BOOTH", 50, fill=DARK, weight="Black")
    im.alpha_composite(hd, ((w - hd.width) // 2, 40))
    return im

def clapper(w=520):
    h = int(w * 0.8)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([0, h * 0.25, w, h], fill=(25, 25, 30, 255))
    d.rectangle([0, h * 0.05, w, h * 0.22], fill=(25, 25, 30, 255))
    for k in range(6):
        x = k * w / 5.5
        d.polygon([(x, h * 0.05), (x + w / 11, h * 0.05), (x + w / 11 + 30, h * 0.22), (x + 30, h * 0.22)], fill=WHITE + (255,))
    for k in range(3):
        d.line([(30, h * (0.45 + k * 0.17)), (w - 30, h * (0.45 + k * 0.17))], fill=(200, 200, 210, 255), width=4)
    return im.rotate(6, expand=True, resample=Image.BICUBIC)

def screen_grid(c, t, n_on, cols=10, rows=5, y0=600):
    d = ImageDraw.Draw(c)
    cw, ch, gap = 76, 46, 18
    x0 = (W - (cols * cw + (cols - 1) * gap)) // 2
    k_on = int(n_on * ease(t / 0.9))
    for i in range(cols * rows):
        x = x0 + (i % cols) * (cw + gap)
        y = y0 + (i // cols) * (ch + gap + 26)
        col = (120, 200, 255, 255) if i < k_on else (60, 60, 70, 255)
        d.rectangle([x, y, x + cw, y + ch], fill=col)

def counter_m(c, t, val, cy, size, col=GOLD, d=1.0):
    v = val * ease(t / d)
    txt = f"${v:.1f}M" if v < val else f"${val:g}M"
    paste_center(c, T(("cm", txt, size, col), txt, size, fill=col, stroke=8), W / 2, cy)

# ---------- scenes ----------
def s_hook(c, t, g):
    c.paste(RED_BG); sparkle(c, g, 1, 30)
    lt = t + 0.3  # fully visible on frame 0 (mute-proof hook)
    cinema_screen(c, 800, "", lt, w=820, h=360, fill=(240, 230, 210))
    paste_center(c, E_POPCORN.resize((200, 200)), W / 2, 800, *pop(lt))
    seats(c, 1060)
    punch(c, "bp", "BRAD PITT'S NEW MOVIE", 470, 70, lt, color=WHITE, stroke=8)
    punch(c, "ref", "2 CHAINS SAID NO", 1290 - 40, 96, lt, color=GOLD, stroke=8)

def s_refused(c, t, g):
    c.paste(NAVY_BG)
    a = theater("CHAIN A", (170, 60, 60)); b = theater("CHAIN B", (60, 90, 170))
    paste_center(c, a, W / 2 - 240, 880 - 30 * (1 - ease(t / 0.3)))
    paste_center(c, b, W / 2 + 240, 880 - 30 * (1 - ease(t / 0.3)))
    if t > 0.25:
        paste_center(c, stamp("REFUSED", 150, RED, -9), W / 2, 880, *pop(t - 0.25))

def s_netflix(c, t, g):
    c.paste(gradient((30, 4, 8), (2, 1, 2)))
    paste_center(c, tv("NETFLIX"), W / 2, 900, *pop(t))
    paste_center(c, pill("IN UNDER A MONTH", 84, GOLD), W / 2, 520, *pop(t, 0.2))

def s_title(c, t, g):
    c.paste(SUNSET_BG); sparkle(c, g, 3, 30)
    punch(c, "tf", "THE FURTHER", 620, 90, t, color=WHITE, stroke=8)
    punch(c, "ma", "MIS-ADVENTURES", 770, 100, t - 0.1, color=GOLD, stroke=10)
    punch(c, "of", "OF CLIFF BOOTH", 930, 110, t - 0.2, color=WHITE, stroke=10)
    label(c, "SEQUEL TO", 1080, 40, WHITE, t - 0.4)
    label(c, "ONCE UPON A TIME IN HOLLYWOOD", 1140, 40, WHITE, t - 0.4)

def s_writer(c, t, g):
    c.paste(gradient((235, 225, 200), (150, 130, 100)))
    paste_center(c, script_page(), W / 2 - 160, 900, *pop(t))
    paste_center(c, E_PEN.resize((200, 200)), W / 2 + 280, 760 + 10 * math.sin(g * 6), *pop(t - 0.15))
    punch(c, "wr", "WRITTEN BY TARANTINO", 480, 78, t - 0.1, color=DARK)

def s_director(c, t, g):
    c.paste(STEEL_BG); spotlights(c, g)
    paste_center(c, clapper(), W / 2, 900, *pop(t))
    punch(c, "dr", "DIRECTED BY FINCHER", 480, 80, t - 0.1, color=GOLD, stroke=8)

def s_2weeks(c, t, g):
    c.paste(PURPLE_BG); sparkle(c, g, 4, 40, (210, 180, 255))
    paste_center(c, calendar("WEEKS", "2", (150, 90, 230)), W / 2, 900, *pop(t))
    paste_center(c, pill("THAT'S IT", 84, GOLD), W / 2, 520, *pop(t, 0.2))

def s_250(c, t, g):
    c.paste(gradient((8, 8, 14), (1, 1, 3)))
    screen_grid(c, t, 50, y0=660)
    punch(c, "n250", "~250", 520, 180, t, color=GOLD, stroke=10)
    label(c, "IMAX SCREENS ONLY (US)", 1150, 56, WHITE, t - 0.2)

def s_no(c, t, g):
    c.paste(gradient((20, 20, 24), (2, 2, 4)))
    paste_center(c, theater("REGAL", (170, 60, 60), 380, 440), W / 2 - 230, 860)
    paste_center(c, theater("CINEMARK", (60, 90, 170), 380, 440), W / 2 + 230, 860)
    for i, x in enumerate((W / 2 - 230, W / 2 + 230)):
        if t > 0.2 + 0.15 * i:
            paste_center(c, stamp("NO", 140, RED, -10 + 20 * i), x, 1010, *pop(t - 0.2 - 0.15 * i))

def s_dec23(c, t, g):
    c.paste(TEAL_BG)
    paste_center(c, calendar("DEC", "23", RED), W / 2 - 150, 900, *pop(t))
    paste_center(c, tv("", 300).resize((300, 230)), W / 2 + 300, 1080, *pop(t - 0.2))
    punch(c, "st", "STREAMING DAY", 500, 96, t - 0.1, color=GOLD, stroke=8)

def s_5m(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 6, 40)
    paste_center(c, E_TURKEY.resize((200, 200)), W / 2, 580, *pop(t))
    counter_m(c, t, 5, 860, 300, WHITE, 0.9)
    label(c, "5-DAY THANKSGIVING (REPORTED)", 1080, 50, WHITE, t - 0.2)

def s_20k(c, t, g):
    c.paste(GREEN_BG)
    cinema_screen(c, 760, "$20K", t, w=760, h=380, fill=(250, 240, 200), tcol=(20, 90, 40), size=200)
    seats(c, 1010, (5, 30, 12))
    punch(c, "ps", "PER SCREEN", 1250 - 20, 96, t - 0.2, color=GOLD, stroke=8)
    label(c, "ROUGHLY", 500, 56, WHITE, t)

def s_test(c, t, g):
    left = gradient((150, 20, 30), (15, 2, 3), W // 2, H)
    right = gradient((30, 40, 80), (3, 4, 10), W - W // 2, H)
    c.paste(left, (0, 0)); c.paste(right, (W // 2, 0))
    sh = 30 * math.sin(g * 9) * min(1, t / 0.3)
    paste_center(c, tv("", 380), W / 4 + sh, 900)
    paste_center(c, theater("CINEMAS", (190, 150, 60), 360, 420), 3 * W / 4 + sh, 880)
    paste_center(c, E_SWORDS.resize((190, 190)), W / 2, 900, *pop(t - 0.1))
    punch(c, "vs", "NETFLIX VS. CINEMAS", 500, 76, t, color=WHITE, stroke=8)

def s_nope(c, t, g):
    c.paste(gradient((40, 30, 60), (4, 3, 8))); spotlights(c, g)
    paste_center(c, theater("CINEMAS", (190, 150, 60), 520, 600), W / 2, 900, scale=1.0 + 0.04 * ease(t / 0.3))
    paste_center(c, E_NO.resize((220, 220)), W / 2 + 300, 640, *pop(t - 0.1))
    if t > 0.25:
        paste_center(c, stamp("NOT HAVING IT", 100, RED, 6), W / 2, 1200, *pop(t - 0.25))

def s_q(c, t, g):
    left = gradient((10, 40, 90), (2, 4, 10), W // 2, H)
    right = gradient((120, 20, 30), (12, 2, 3), W - W // 2, H)
    c.paste(left, (0, 0)); c.paste(right, (W // 2, 0))
    paste_center(c, E_POPCORN.resize((240, 240)), W / 4, 900, *pop(t))
    paste_center(c, E_COUCH.resize((260, 200)), 3 * W / 4, 900, *pop(t - 0.1))
    paste_center(c, T("qa", "IMAX", 80, fill=WHITE, stroke=6), W / 4, 1120)
    paste_center(c, T("qb", "WAIT", 80, fill=WHITE, stroke=6), 3 * W / 4, 1120)
    punch(c, "q", "WHICH ONE?", 560, 140, t - 0.15, color=GOLD, stroke=10)

def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun25", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))

def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot

B = [0.0, at(0, 3), ST[1], ST[2], at(2, 3), at(2, 5), ST[3], at(3, 4), ST[4], at(4, 3), ST[5], at(5, 3), ST[6],
     at(6, 3), ST[7], ST[8], DUR + 0.1]
FNS = [s_hook, s_refused, punch_in(s_netflix), s_title, s_writer, s_director, s_2weeks, s_250, s_no, s_dec23, s_5m,
       s_20k, s_test, s_nope, s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (at(0, 3) + 0.05, ST[1] - 0.1, "c1", "BRAD PITT x FINCHER x TARANTINO", None),
    (ST[3] + 0.05, ST[4] - 0.1, "c2", "IMAX ONLY • 2 WEEKS", None),
    (at(4, 3) + 0.05, ST[5] - 0.1, "c3", "ON NETFLIX DEC 23", None),
    (ST[5] + 0.05, ST[6] - 0.1, "c4", "~$5M IN 5 DAYS (REPORTED)", None),
]
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s025_{s}.png")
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
