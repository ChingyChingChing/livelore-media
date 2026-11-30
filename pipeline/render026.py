"""Live Lore Short 026 (Ella Langley's "Choosin' Texas": 29 weeks at No. 1 on the Billboard Hot 100 as of the chart dated
Nov 28 2026, the longest No. 1 run in the chart's history; it passed the 22-week record of Mariah Carey's "All I Want for
Christmas Is You" in September and tied Drake's 29 weeks at No. 1 in calendar 2018 (three songs); on the Nov 28 chart Mariah's
song jumped No. 18 -> No. 4 with Wham!'s "Last Christmas" at No. 5).
Reuses render.py. Usage: python3 render026.py OUT.mp4 [start end]  |  python3 render026.py stills t1 t2 ...
All visuals drawn in code (generic chart rows, vinyl records, calendars, bars, emoji, names/titles as plain text; no cover
art, logos, photos or celebrity likenesses).
Music: lofi from music.py (strategy.md music test: 26 mod 4 is 2).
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
SEG = json.load(open("segments026.json"))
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

# ---------- Short 026 art ----------
RED_BG = gradient((120, 14, 22), (10, 2, 3))
NAVY_BG = gradient((16, 18, 46), (3, 3, 10))
GOLD_BG = gradient((100, 66, 10), (10, 6, 2))
TEAL_BG = gradient((10, 60, 90), (2, 6, 12))
PURPLE_BG = gradient((60, 26, 100), (5, 3, 12))
SUNSET_BG = gradient((235, 120, 60), (70, 20, 60))
GREEN_BG = gradient((20, 80, 40), (2, 8, 4))
DESERT_BG = gradient((230, 150, 70), (90, 40, 20))
XMAS_BG = gradient((150, 20, 30), (20, 40, 25))
ICE_BG = gradient((40, 80, 140), (6, 10, 24))
E_CROWN, E_COWBOY, E_GUITAR, E_TREE, E_GIFT, E_SNOW, E_LOCK, E_TROPHY, E_SANTA, E_BELL, E_NOTE, E_CHART, E_DISC, E_ROCKET = (
    emoji(ch, 150) for ch in ["👑", "🤠", "🎸", "🎄", "🎁", "❄️", "🔒", "🏆", "🎅", "🔔", "🎵", "📈", "💿", "🚀"])

def snow(c, g, seed=2, n=60):
    d = ImageDraw.Draw(c)
    rnd = random.Random(seed)
    for _ in range(n):
        x0, sp, s = rnd.uniform(0, W), rnd.uniform(60, 160), rnd.uniform(4, 11)
        y = (rnd.uniform(0, H) + g * sp) % H
        x = x0 + 20 * math.sin(g * 1.5 + x0)
        d.ellipse([x - s, y - s, x + s, y + s], fill=(255, 255, 255, 190))

def vinyl(label_text, col, size=520):
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([0, 0, size, size], fill=(14, 14, 16, 255))
    for k in range(6):
        m = size * (0.06 + k * 0.05)
        d.ellipse([m, m, size - m, size - m], outline=(40, 40, 46, 255), width=3)
    lr = size * 0.22
    d.ellipse([size / 2 - lr, size / 2 - lr, size / 2 + lr, size / 2 + lr], fill=col + (255,))
    d.ellipse([size / 2 - 10, size / 2 - 10, size / 2 + 10, size / 2 + 10], fill=(14, 14, 16, 255))
    if label_text:
        tx = r.text_img(label_text, 40, fill=WHITE, weight="Black")
        if tx.width > lr * 1.7:
            tx = tx.resize((int(lr * 1.7), int(tx.height * lr * 1.7 / tx.width)))
        im.alpha_composite(tx, (int(size / 2 - tx.width / 2), int(size / 2 - lr * 0.75)))
    return im

def chart_rows(c, t, rows, y0=560, hl=None, row_h=130):
    """Generic chart list (rank + title as plain text), drawn in code."""
    d = ImageDraw.Draw(c)
    for i, (rank, title, col) in enumerate(rows):
        a = ease((t - i * 0.1) / 0.25)
        if a <= 0:
            continue
        y = y0 + i * row_h
        x0 = 90 + int(60 * (1 - a))
        fill = (255, 214, 90, 255) if hl == i else (245, 242, 235, 235)
        d.rounded_rectangle([x0, y, x0 + 900, y + row_h - 22], 22, fill=fill)
        d.rounded_rectangle([x0, y, x0 + 140, y + row_h - 22], 22, fill=col + (255,))
        rk = T(("rk", rank), rank, 64, fill=WHITE, weight="Black")
        c.alpha_composite(rk, (int(x0 + 70 - rk.width / 2), int(y + (row_h - 22 - rk.height) / 2)))
        tt = T(("rt", title), title, 52, fill=DARK, weight="ExtraBold")
        if tt.width > 720:
            tt = tt.resize((720, int(tt.height * 720 / tt.width)))
        c.alpha_composite(tt, (x0 + 170, int(y + (row_h - 22 - tt.height) / 2)))

def week_bars(c, t, items, top=600, bottom=1260, maxv=30):
    d = ImageDraw.Draw(c)
    n = len(items)
    bw = 260
    gap = (W - n * bw) / (n + 1)
    for i, (lab, v, col) in enumerate(items):
        x = gap + i * (bw + gap)
        hh = (bottom - top - 80) * (v / maxv) * ease((t - i * 0.15) / 0.5)
        d.rounded_rectangle([x, bottom - hh, x + bw, bottom], 18, fill=col + (255,))
        vt = f"{v}"
        paste_center(c, T(("wv", vt), vt, 96, fill=WHITE, stroke=6), x + bw / 2, bottom - hh - 60,
                     alpha=ease((t - i * 0.15 - 0.3) / 0.2))
        lt = T(("wl", lab), lab, 44, fill=WHITE, weight="ExtraBold")
        if lt.width > bw + gap - 10:
            lt = lt.resize((int(bw + gap - 10), int(lt.height * (bw + gap - 10) / lt.width)))
        paste_center(c, lt, x + bw / 2, bottom + 44)

# ---------- scenes ----------
def s_hook(c, t, g):
    c.paste(NAVY_BG); sparkle(c, g, 1, 34)
    lt = t + 0.3  # fully visible on frame 0 (mute-proof hook)
    paste_center(c, E_TROPHY.resize((260, 260)), W / 2, 830, *pop(lt))
    punch(c, "h1", "LONGEST-RUNNING", 520, 92, lt, color=WHITE, stroke=8)
    punch(c, "h2", "NO. 1 EVER?", 650, 120, lt, color=GOLD, stroke=10)
    paste_center(c, pill("IT'S NOT MARIAH", 80, GOLD), W / 2, 1150, *pop(lt))

def s_notmariah(c, t, g):
    c.paste(XMAS_BG); snow(c, g, 3)
    paste_center(c, E_TREE.resize((300, 300)), W / 2, 1060, *pop(t))
    if t > 0.2:
        paste_center(c, stamp("NOT HER", 150, WHITE, -9), W / 2, 700, *pop(t - 0.2))

def s_comeback(c, t, g):
    c.paste(ICE_BG); snow(c, g, 4, 80)
    paste_center(c, E_BELL.resize((220, 220)), W / 2 - 220, 900 + 12 * math.sin(g * 7), *pop(t))
    paste_center(c, E_GIFT.resize((220, 220)), W / 2 + 220, 900 - 12 * math.sin(g * 7), *pop(t - 0.1))
    punch(c, "cb", "MARIAH'S BACK", 560, 110, t, color=WHITE, stroke=8)

def s_crown(c, t, g):
    c.paste(GOLD_BG); spotlights(c, g)
    paste_center(c, E_CROWN.resize((360, 300)), W / 2, 840 - 20 * ease(t / 0.4), *pop(t))
    paste_center(c, pill("COMING FOR THE CROWN", 62, GOLD), W / 2, 1150, *pop(t - 0.1, 0.2))

def s_song(c, t, g):
    c.paste(DESERT_BG); sparkle(c, g, 5, 24)
    rot = vinyl("CHOOSIN' TEXAS", (200, 60, 40)).rotate(-g * 90, resample=Image.BICUBIC)
    paste_center(c, rot, W / 2, 900, *pop(t))
    punch(c, "ct", "CHOOSIN' TEXAS", 520, 110, t - 0.05, color=WHITE, stroke=10)

def s_singer(c, t, g):
    c.paste(gradient((90, 50, 20), (12, 6, 2))); spotlights(c, g, ((255, 220, 150), (255, 170, 90), (255, 240, 200)))
    paste_center(c, E_GUITAR.resize((260, 260)), W / 2 - 200, 900, *pop(t))
    paste_center(c, E_COWBOY.resize((240, 240)), W / 2 + 200, 900, *pop(t - 0.12))
    punch(c, "el", "ELLA LANGLEY", 560, 120, t - 0.1, color=GOLD, stroke=10)
    label(c, "COUNTRY SINGER", 1150, 60, WHITE, t - 0.3)

def s_hot100(c, t, g):
    c.paste(gradient((14, 14, 22), (2, 2, 4)))
    punch(c, "h100", "HOT 100", 470, 100, t, color=WHITE, stroke=8)
    chart_rows(c, t, [("1", "CHOOSIN' TEXAS", (200, 60, 40)), ("2", "• • •", (80, 80, 90)),
                      ("3", "• • •", (80, 80, 90)), ("4", "• • •", (80, 80, 90)), ("5", "• • •", (80, 80, 90))], y0=600, hl=0)

def s_29(c, t, g):
    c.paste(PURPLE_BG); sparkle(c, g, 6, 40, (210, 180, 255))
    v = int(round(29 * ease(t / 0.8)))
    paste_center(c, T(("n29", v), str(v), 380, fill=GOLD, stroke=10), W / 2, 820)
    label(c, "WEEKS AT NO. 1", 1080, 70, WHITE, t - 0.2)

def s_record(c, t, g):
    c.paste(RED_BG); spotlights(c, g)
    paste_center(c, E_TROPHY.resize((280, 280)), W / 2, 760, *pop(t))
    if t > 0.2:
        paste_center(c, stamp("ALL-TIME RECORD", 96, GOLD, -6), W / 2, 1080, *pop(t - 0.2))

def s_sep(c, t, g):
    c.paste(TEAL_BG)
    paste_center(c, calendar("2026", "SEP", (200, 60, 40)).resize((560, 560)), W / 2, 880, *pop(t))
    punch(c, "rb", "RECORD BROKEN", 480, 96, t - 0.1, color=GOLD, stroke=8)

def s_22v29(c, t, g):
    c.paste(gradient((10, 30, 20), (2, 4, 3)))
    week_bars(c, t, [("OLD RECORD", 22, (60, 160, 90)), ("TEXAS", 29, (200, 60, 40))])
    label(c, "WEEKS AT NO. 1", 480, 56, GOLD, t)

def s_aiwfciy(c, t, g):
    c.paste(XMAS_BG); snow(c, g, 7, 70)
    paste_center(c, E_TREE.resize((240, 240)), W / 2 - 230, 1000, *pop(t))
    paste_center(c, E_GIFT.resize((200, 200)), W / 2 + 230, 1020, *pop(t - 0.1))
    punch(c, "a1", "ALL I WANT", 560, 110, t, color=WHITE, stroke=10)
    punch(c, "a2", "FOR CHRISTMAS IS YOU", 700, 76, t - 0.1, color=GOLD, stroke=8)

def s_drake(c, t, g):
    c.paste(gradient((30, 30, 40), (4, 4, 6))); spotlights(c, g, ((200, 200, 255), (255, 255, 255), (200, 200, 255)))
    week_bars(c, t, [("DRAKE 2018", 29, (110, 110, 130)), ("TEXAS", 29, (200, 60, 40))])
    paste_center(c, pill("TIED", 90, GOLD), W / 2, 500, *pop(t - 0.3))

def s_3songs(c, t, g):
    c.paste(NAVY_BG); sparkle(c, g, 8, 28)
    for i, x in enumerate((W / 2 - 290, W / 2, W / 2 + 290)):
        paste_center(c, vinyl("", (110, 110, 130), 260).rotate(-g * 120, resample=Image.BICUBIC), x, 760, *pop(t - i * 0.1))
    paste_center(c, vinyl("", (200, 60, 40), 300).rotate(-g * 120, resample=Image.BICUBIC), W / 2, 1100, *pop(t - 0.35))
    label(c, "DRAKE: 3 SONGS", 580, 56, WHITE, t)
    label(c, "TEXAS: 1 SONG", 1290, 56, GOLD, t - 0.35)

def s_dec(c, t, g):
    c.paste(ICE_BG); snow(c, g, 9, 100)
    paste_center(c, calendar("2026", "DEC", RED).resize((560, 560)), W / 2, 880, *pop(t))
    punch(c, "xm", "CHRISTMAS SEASON", 480, 90, t - 0.1, color=WHITE, stroke=8)

def s_climb(c, t, g):
    c.paste(gradient((110, 20, 40), (12, 3, 6))); snow(c, g, 10, 40)
    p = ease(t / 0.9)
    v = int(round(18 - 14 * p))
    paste_center(c, T(("cl", v), f"#{v}", 300, fill=GOLD, stroke=10), W / 2 - 120, 1050 - 380 * p)
    paste_center(c, E_ROCKET.resize((220, 220)), W / 2 + 260, 1100 - 400 * p)
    label(c, "MARIAH: #18 → #4", 1240, 60, WHITE, t)

def s_chart2(c, t, g):
    c.paste(gradient((14, 14, 22), (2, 2, 4))); snow(c, g, 11, 30)
    punch(c, "nov28", "CHART DATED NOV. 28", 470, 76, t, color=WHITE, stroke=8)
    chart_rows(c, t, [("1", "CHOOSIN' TEXAS", (200, 60, 40)), ("2", "• • •", (80, 80, 90)), ("3", "• • •", (80, 80, 90)),
                      ("4", "ALL I WANT FOR CHRISTMAS", (40, 120, 60)), ("5", "LAST CHRISTMAS", (40, 120, 60))], y0=580, hl=3)

def s_locked(c, t, g):
    c.paste(DESERT_BG)
    paste_center(c, E_COWBOY.resize((260, 260)), W / 2 - 180, 880, *pop(t))
    paste_center(c, E_LOCK.resize((240, 240)), W / 2 + 200, 880, *pop(t - 0.15))
    punch(c, "li", "LOCKED IN", 540, 130, t - 0.05, color=WHITE, stroke=10)

def s_unfair(c, t, g):
    c.paste(XMAS_BG); snow(c, g, 12, 90)
    sh = 18 * math.sin(g * 14) * min(1, t / 0.3)
    paste_center(c, E_SANTA.resize((300, 300)), W / 2 + sh, 820, *pop(t))
    if t > 0.2:
        paste_center(c, stamp("UNFAIR", 150, GOLD, 8), W / 2, 1110, *pop(t - 0.2))

def s_q(c, t, g):
    left = gradient((200, 110, 50), (60, 20, 10), W // 2, H)
    right = gradient((30, 110, 60), (4, 20, 10), W - W // 2, H)
    c.paste(left, (0, 0)); c.paste(right, (W // 2, 0))
    paste_center(c, E_COWBOY.resize((240, 240)), W / 4, 900, *pop(t))
    paste_center(c, E_TREE.resize((240, 240)), 3 * W / 4, 900, *pop(t - 0.1))
    paste_center(c, T("qa", "TEXAS", 80, fill=WHITE, stroke=6), W / 4, 1120)
    paste_center(c, T("qb", "MARIAH", 80, fill=WHITE, stroke=6), 3 * W / 4, 1120)
    punch(c, "q", "WHO WINS?", 560, 140, t - 0.15, color=GOLD, stroke=10)

def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun26", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))

def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot

B = [0.0, at(0, 3), ST[1], at(1, 2), ST[2], at(2, 2), ST[3], at(3, 2), at(3, 5), ST[4], at(4, 4), at(4, 6), ST[5],
     at(5, 5), ST[6], at(6, 4), at(6, 8), ST[7], at(7, 3), ST[8], ST[9], DUR + 0.1]
FNS = [s_hook, s_notmariah, s_comeback, punch_in(s_crown), s_song, s_singer, s_hot100, s_29, s_record, s_sep, s_22v29,
       s_aiwfciy, s_drake, s_3songs, s_dec, s_climb, s_chart2, s_locked, s_unfair, s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (ST[3] + 0.05, at(3, 5) - 0.1, "c1", "29 WEEKS AT NO. 1", None),
    (at(4, 4) + 0.05, ST[5] - 0.1, "c2", "BEAT MARIAH'S 22-WEEK RECORD", None),
    (ST[5] + 0.05, ST[6] - 0.1, "c3", "TIED DRAKE'S 2018 MARK", None),
    (at(6, 4) + 0.05, ST[7] - 0.1, "c4", "MARIAH #18 → #4", None),
]
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s026_{s}.png")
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
