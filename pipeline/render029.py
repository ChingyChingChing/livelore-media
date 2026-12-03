"""Live Lore Short 029 (Spotify Wrapped 2026, Dec 2: most-streamed song globally is Djo's End of Beginning, from Sept 2022;
Djo is Joe Keery (Steve in Stranger Things); No. 2 Dominic Fike's Babydoll, No. 3 sombr's back to friends; top artist Bad
Bunny, 19.5B+ streams, a record 5th time; Michael Jackson's Billie Jean No. 9 globally.)
Reuses render.py. Usage: python3 render029.py OUT.mp4 [start end]  |  python3 render029.py stills t1 t2 ...
All visuals drawn in code (generic phone/app card, podium, vinyl, cassette, light-up floor, emoji, names as plain text;
no logos, app UI copies, cover art or photos of real people). Own palette (violet, coral, mint), not Spotify's.
Music: lofi from music.py (strategy.md music test: 29 mod 4 is 1).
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
SEG = json.load(open("segments029.json"))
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


# ---------- Short 029 art ----------
VIOLET_BG = gradient((70, 30, 130), (8, 4, 18))
CORAL_BG = gradient((150, 50, 60), (14, 4, 8))
MINT_BG = gradient((20, 110, 100), (2, 10, 10))
INK_BG = gradient((20, 22, 30), (2, 2, 4))
NIGHT_BG = gradient((14, 20, 44), (2, 3, 8))
GOLD_BG = gradient((110, 72, 12), (10, 6, 2))
PINK = (255, 110, 170)
E_HEAD, E_TV, E_BUNNY, E_CROWN, E_NOTE, E_CASSETTE, E_PHONE2, E_TROPHY, E_DANCE, E_GLOVE = (emoji(ch, 150) for ch in
    ["🎧", "📺", "🐰", "👑", "🎵", "📼", "📱", "🏆", "🕺", "🧤"])

def eq_bars(c, g, y=1340, n=18, col=(255, 255, 255), a=90, hmax=260):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    bw = W / n
    for i in range(n):
        hh = hmax * (0.25 + 0.75 * abs(math.sin(g * (2.1 + i * 0.37) + i)))
        d.rounded_rectangle([i * bw + 8, y - hh, (i + 1) * bw - 8, y], 10, fill=col + (a,))
    c.alpha_composite(layer)

def vinyl(size, ang, label_col=PINK):
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([0, 0, size, size], fill=(16, 16, 20, 255))
    for k in range(6, 46, 6):
        rr = size / 2 * k / 50
        d.ellipse([size / 2 - rr, size / 2 - rr, size / 2 + rr, size / 2 + rr], outline=(50, 50, 58, 255), width=2)
    lr = size * 0.17
    d.ellipse([size / 2 - lr, size / 2 - lr, size / 2 + lr, size / 2 + lr], fill=label_col + (255,))
    d.pieslice([size / 2 - lr, size / 2 - lr, size / 2 + lr, size / 2 + lr], 0, 60, fill=(255, 255, 255, 120))
    d.ellipse([size / 2 - 10, size / 2 - 10, size / 2 + 10, size / 2 + 10], fill=(16, 16, 20, 255))
    return im.rotate(ang, resample=Image.BICUBIC)

def phone_card(lines, w=560, h=1000, t=1.0, top_col=PINK, bot_col=(90, 40, 200)):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w, h], 70, fill=(12, 12, 16, 255))
    scr = gradient(top_col, bot_col, w - 40, h - 60).convert("RGBA")
    m = Image.new("L", (w - 40, h - 60), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 40, h - 60], 52, fill=255)
    im.paste(scr, (20, 30), m)
    d.rounded_rectangle([w / 2 - 70, 46, w / 2 + 70, 74], 14, fill=(12, 12, 16, 255))
    y = 200
    for i, (txt, sz, col) in enumerate(lines):
        tx = r.text_img(txt, sz, fill=col, weight="Black")
        if tx.width > w - 100:
            tx = tx.resize((w - 100, int(tx.height * (w - 100) / tx.width)))
        a = ease((t - i * 0.12) / 0.2)
        if a > 0:
            tl = tx.copy()
            tl.putalpha(tl.getchannel("A").point(lambda v: int(v * a)))
            im.alpha_composite(tl, ((w - tx.width) // 2, y))
        y += tx.height + 40
    return im

def podium(c, t, names, base=1250):
    d = ImageDraw.Draw(c)
    spec = [(1, W / 2, 430, GOLD), (2, W / 2 - 330, 300, (200, 205, 215)), (3, W / 2 + 330, 220, (205, 130, 70))]
    for k, (rank, x, hh, col) in enumerate(spec):
        a = ease((t - k * 0.15) / 0.35)
        top = base - hh * a
        d.rounded_rectangle([x - 150, top, x + 150, base], 18, fill=col + (255,))
        if a > 0.3:
            paste_center(c, T(("rk", rank), str(rank), 120, fill=DARK, weight="Black"), x, top + 90)
            nm = names[k]
            ls = nm.split("\n")
            yy = top - 40 - 60 * (len(ls) - 1)
            for ln in ls:
                tx = T(("pn", ln), ln, 46, fill=WHITE, weight="ExtraBold", stroke=5)
                if tx.width > 300:
                    tx = tx.resize((300, int(tx.height * 300 / tx.width)))
                paste_center(c, tx, x, yy, alpha=ease((t - k * 0.15 - 0.25) / 0.2))
                yy += 60

def disco_floor(c, g, top=900):
    d = ImageDraw.Draw(c)
    n, rows = 5, 4
    cw = W / n
    rh = (H - 520 - top) / rows
    for j in range(rows):
        for i in range(n):
            lit = (i + j + int(g * 3)) % 3 == 0
            col = [(255, 240, 200), (255, 110, 170), (120, 220, 255)][(i * 2 + j) % 3] if lit else (40, 40, 50)
            d.rectangle([i * cw + 6, top + j * rh + 6, (i + 1) * cw - 6, top + (j + 1) * rh - 6], fill=col + (255,))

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

# ---------- scenes ----------
def s_hook(c, t, g):
    c.paste(VIOLET_BG); eq_bars(c, g)
    lt = t + 0.3  # fully visible on frame 0 (mute-proof hook)
    punch(c, "h1", "NO. 1 SONG", 520, 130, lt, color=WHITE, stroke=10)
    punch(c, "h2", "ON EARTH", 680, 120, lt, color=GOLD, stroke=10)
    punch(c, "h3", "IN 2026?", 830, 120, lt, color=GOLD, stroke=10)
    paste_center(c, E_HEAD.resize((260, 260)), W / 2, 1110 + 10 * math.sin(g * 4), *pop(lt))

def s_2022(c, t, g):
    c.paste(CORAL_BG); sparkle(c, g, 2, 24)
    paste_center(c, calendar("RELEASED", "2022", (90, 40, 200)), W / 2, 880, *pop(t))
    label(c, "4 YEARS OLD", 1260, 70, WHITE, t - 0.15)

def s_tvstar(c, t, g):
    c.paste(NIGHT_BG); sparkle(c, g, 3, 40, (255, 120, 120))
    paste_center(c, E_TV.resize((380, 380)), W / 2, 900, *pop(t))
    paste_center(c, E_MIC.resize((180, 180)), W / 2 + 260, 1060 + 8 * math.sin(g * 5), *pop(t - 0.12))
    punch(c, "tv", "SUNG BY A TV STAR", 480, 80, t, color=GOLD, stroke=8)

def s_wrapped(c, t, g):
    c.paste(VIOLET_BG); spotlights(c, g, ((255, 120, 190), (160, 120, 255), (120, 220, 255)))
    ph = phone_card([("YOUR", 80, WHITE), ("2026", 170, WHITE), ("WRAPPED", 96, GOLD), ("IS HERE", 64, WHITE)], t=t)
    paste_center(c, ph.rotate(-4, expand=True, resample=Image.BICUBIC), W / 2, 960, *pop(t))

def s_no1(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 4, 30)
    paste_center(c, vinyl(520, -g * 90), W / 2, 700)
    paste_center(c, E_TROPHY.resize((150, 150)), W / 2 + 300, 500, *pop(t - 0.1))
    paste_center(c, card("NO. 1 WORLDWIDE", "END OF BEGINNING", (90, 40, 200), sub="DJO", w=900, h=500), W / 2, 1110, *pop(t))

def s_keery(c, t, g):
    c.paste(CORAL_BG); spotlights(c, g, ((255, 220, 170), (255, 255, 255), (255, 220, 170)))
    paste_center(c, name_tag("DJO =\nJOE KEERY", col=(90, 40, 200)), W / 2, 820, *pop(t))
    label(c, "AKA STEVE IN STRANGER THINGS", 1200, 50, WHITE, t - 0.2)

def s_top3(c, t, g):
    c.paste(INK_BG); sparkle(c, g, 5, 30)
    punch(c, "t3", "GLOBAL TOP 3", 440, 110, t, color=GOLD, stroke=8)
    podium(c, t, ["END OF\nBEGINNING", "BABYDOLL", "BACK TO\nFRIENDS"])
    paste_center(c, T("pa", "DJO  ·  DOMINIC FIKE  ·  SOMBR", 40, fill=WHITE, weight="Bold"), W / 2, 1300)

def s_artist(c, t, g):
    c.paste(MINT_BG); eq_bars(c, g, col=(200, 255, 230))
    paste_center(c, E_BUNNY.resize((340, 340)), W / 2, 870 + 10 * math.sin(g * 5), *pop(t))
    punch(c, "ta", "TOP ARTIST", 500, 130, t, color=WHITE, stroke=10)
    label(c, "BAD BUNNY", 1170, 90, GOLD, t - 0.2)

def s_streams(c, t, g):
    c.paste(VIOLET_BG); eq_bars(c, g, hmax=380, a=70)
    v = 19.5 * ease(t / 1.0)
    txt = f"{v:.1f}B"
    paste_center(c, T(("sb", txt), txt, 300, fill=GOLD, stroke=12), W / 2, 760)
    label(c, "STREAMS IN 2026", 1000, 80, WHITE, t - 0.2)

def s_crowns(c, t, g):
    c.paste(GOLD_BG); spotlights(c, g)
    punch(c, "cr", "5TH TIME", 560, 150, t, color=WHITE, stroke=10)
    for i in range(5):
        x = W / 2 + (i - 2) * 190
        paste_center(c, E_CROWN.resize((160, 160)), x, 860 + 14 * math.sin(g * 4 + i), *pop(t - 0.1 - i * 0.12))
    label(c, "NO ONE ELSE HAS DONE IT", 1150, 60, WHITE, t - 0.6)

def s_billie(c, t, g):
    c.paste(INK_BG)
    disco_floor(c, g, 980)
    paste_center(c, E_GLOVE.resize((200, 200)), W / 2 - 250, 840 + 10 * math.sin(g * 6), *pop(t - 0.1))
    paste_center(c, E_DANCE.resize((260, 260)), W / 2 + 200, 830, *pop(t))
    punch(c, "bj", "BILLIE JEAN", 560, 130, t, color=GOLD, stroke=10)
    label(c, "FROM THE 80S", 690, 64, WHITE, t - 0.15)

def s_old(c, t, g):
    c.paste(CORAL_BG); sparkle(c, g, 6, 30)
    paste_center(c, E_CASSETTE.resize((300, 300)), W / 2 - 200, 900, *pop(t))
    paste_center(c, vinyl(340, -g * 120, (120, 220, 255)), W / 2 + 200, 900, *pop(t - 0.1))
    punch(c, "ol", "OLD SONGS ATE", 520, 120, t, color=WHITE, stroke=10)

def s_q(c, t, g):
    c.paste(VIOLET_BG); eq_bars(c, g)
    paste_center(c, E_PHONE2.resize((260, 260)), W / 2, 880, *pop(t))
    punch(c, "q1", "YOUR", 500, 120, t, color=WHITE, stroke=10)
    punch(c, "q2", "NO. 1?", 650, 150, t - 0.08, color=GOLD, stroke=10)

def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun29", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))

def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot

B = [0.0, at(0, 5), ST[1], ST[2], at(2, 4), ST[3], at(3, 5), ST[4], at(4, 2), at(4, 5), ST[5], ST[6], ST[7], ST[8], DUR + 0.1]
FNS = [s_hook, s_2022, punch_in(s_tvstar), s_wrapped, s_no1, s_keery, s_top3, s_artist, s_streams, s_crowns, s_billie,
       s_old, s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (ST[2] + 0.05, at(2, 4) - 0.1, "c1", "SPOTIFY WRAPPED, DEC. 2", None),
    (at(2, 4) + 0.05, ST[3] - 0.1, "c2", "OUT SEPT. 2022", None),
    (at(4, 5) + 0.05, ST[5] - 0.1, "c3", "A SPOTIFY RECORD", None),
    (ST[5] + 0.05, ST[6] - 0.1, "c4", "NO. 9 GLOBALLY", None),
]
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s029_{s}.png")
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
