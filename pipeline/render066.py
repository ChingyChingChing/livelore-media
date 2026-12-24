"""Live Lore Short 066 (Home Alone sequel: Macaulay Culkin back as Kevin, in development at Disney/20th Century with Seth
Rogen and Evan Goldberg, first reported Nov 20 2026; original director Chris Columbus told Variety minutes before the news
that it "can't happen" without the late Catherine O'Hara; Culkin's own older pitch: Kevin locked out by his son.)
Reuses render.py and helper art from render033.
Usage: python3 render066.py OUT.mp4 | python3 render066.py stills t1 t2 ...   (full renders run in 4 parallel chunks)
All visuals drawn in code: a generic snowy house, faceless figures, paint cans, clapperboard, emoji. No film footage,
stills, posters, logos or likenesses; names are text. Music: none. Tease bar on. Opening: CONTINUOUS (house style from 66).
Ending: FOLLOW arm (66 mod 4 = 2). Voice: bm_george 1.26 (mod 4 = 2).
"""

import json, math, os, random, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw, ImageFilter
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, punch, paste_center, T, gradient
from render033 import (emoji, stamp, pop, punch_in, sparkle, grid_bg, calendar, spotlights, person, book, curtains, glow,
                       DARK, INK_BG, GOLD_BG, NIGHT_BG, TEAL_BG, COBALT_BG, MAGENTA_BG, PINK_BG, STAGE_BG, SUNSET_BG)

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments066.json"))
ST = [s[0] for s in SEG]
RED_BG = gradient((150, 28, 40), (24, 4, 10))
GREEN_BG = gradient((16, 96, 66), (2, 14, 10))
DUSK = gradient((18, 26, 70), (70, 60, 120))
SOFT_RED = (255, 110, 110)
E_CLAP, E_CLOCK, E_NEWS, E_CANDLE, E_ZIP, E_KEY, E_BULB, E_CHECK, E_POP, E_PHONE, E_LOCK, E_MOON, E_SUN, E_TREE, E_HEART = (
    emoji(ch, 150) for ch in ["🎬", "⏰", "📰", "🕯️", "🤐", "🔑", "💡", "✅", "🍿", "📵", "🔒", "🌙", "☀️", "🎄", "🤍"])


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


def big(im, s):
    return im.resize((s, int(im.height * s / im.width)), Image.LANCZOS)


def floaty(c, im, x, y, g, k, t, amp=14):
    paste_center(c, im, x + amp * math.sin(g * 3 + k), y + amp * math.cos(g * 2.5 + k * 1.3), *pop(t))


def end_card(text="THE END", w=620, h=300, col=WHITE, fg=DARK):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 30, fill=col + (255,), outline=GOLD + (255,), width=12)
    tx = r.text_img(text, 130, fill=fg, weight="Black")
    if tx.width > w - 70:
        tx = tx.resize((w - 70, int(tx.height * (w - 70) / tx.width)), Image.LANCZOS)
    im.alpha_composite(tx, ((w - tx.width) // 2, (h - tx.height) // 2))
    return im



def snow(c, g, n=70, seed=5, col=WHITE):
    d = ImageDraw.Draw(c)
    rnd = random.Random(seed)
    for _ in range(n):
        x, y, s, v = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(3, 9), rnd.uniform(90, 240)
        yy = (y + g * v) % H
        xx = x + 26 * math.sin(g * 1.3 + y)
        d.ellipse([xx - s, yy - s, xx + s, yy + s], fill=col + (200,))


def house(w=820):
    """Generic snowy brick house with lit windows and string lights (not modelled on any real or film house)."""
    h = int(w * .82)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    top = h * .40
    d.rectangle([w * .72, h * .06, w * .80, h * .34], fill=(120, 54, 44, 255))
    d.rectangle([w * .705, h * .03, w * .815, h * .08], fill=WHITE + (255,))
    d.rectangle([w * .08, top, w * .92, h], fill=(150, 62, 50, 255))
    for k, y in enumerate(range(int(top), h, 26)):
        d.line([(w * .08, y), (w * .92, y)], fill=(120, 46, 38, 255), width=3)
        for x in range(int(w * .08) + (k % 2) * 30, int(w * .92), 60):
            d.line([(x, y), (x, min(h, y + 26))], fill=(120, 46, 38, 255), width=3)
    d.polygon([(0, top + 8), (w * .5, 0), (w, top + 8)], fill=(56, 48, 66, 255))
    d.polygon([(0, top + 8), (w * .5, 0), (w, top + 8), (w * .93, top + 8), (w * .5, h * .085), (w * .07, top + 8)],
              fill=WHITE + (255,))
    for x, y in ((.15, .50), (.67, .50), (.15, .74), (.67, .74), (.41, .46)):
        d.rectangle([w * x, h * y, w * (x + .18), h * (y + .16)], fill=(255, 214, 110, 255), outline=WHITE + (255,), width=8)
        d.line([(w * (x + .09), h * y), (w * (x + .09), h * (y + .16))], fill=WHITE + (255,), width=6)
        d.line([(w * x, h * (y + .08)), (w * (x + .18), h * (y + .08))], fill=WHITE + (255,), width=6)
    d.rounded_rectangle([w * .42, h * .70, w * .58, h], 10, fill=(28, 92, 62, 255), outline=WHITE + (255,), width=8)
    d.ellipse([w * .455, h * .745, w * .545, h * .745 + w * .09], outline=(60, 170, 90, 255), width=14)
    d.ellipse([w * .55, h * .87, w * .565, h * .89], fill=GOLD + (255,))
    return im


def lights(c, cx, cy, w, g):
    """Blinking bulbs along the eaves of house(w) centred at cx, cy."""
    h = w * .82
    d = ImageDraw.Draw(c)
    for i in range(15):
        x = cx - w * .42 + w * .84 * i / 14
        y = cy - h / 2 + h * .43 + 8 * math.sin(i * 1.3)
        on = (int(g * 4) + i) % 3
        col = [(255, 80, 80), (90, 230, 120), (255, 220, 90)][i % 3]
        s = 13 if on else 8
        d.ellipse([x - s, y - s, x + s, y + s], fill=col + (255 if on else 120,))


def yard(c, g, cy=1040, w=820, bg=None):
    c.paste(bg or DUSK)
    d = ImageDraw.Draw(c)
    base = int(cy + w * .41)
    paste_center(c, HOUSE if w == 820 else big(HOUSE, w), W / 2, cy)
    lights(c, W / 2, cy, w, g)
    d.rectangle([0, base - 6, W, H], fill=(226, 234, 250))
    d.ellipse([-200, base - 40, 500, base + 90], fill=(226, 234, 250))
    d.ellipse([640, base - 34, 1300, base + 90], fill=(236, 242, 255))


def face(p, skin=(250, 205, 175)):
    w = p.width
    ImageDraw.Draw(p).ellipse([w * .28, 6, w * .72, 6 + w * .44], fill=skin + (255,))
    return p


def beanie(p, col=(200, 40, 50)):
    """Adds a plain knit hat to a person() figure."""
    w, out = p.width, Image.new("RGBA", (p.width, p.height + 50), (0, 0, 0, 0))
    out.alpha_composite(p, (0, 50))
    d = ImageDraw.Draw(out)
    d.pieslice([w * .25, 22, w * .75, 22 + w * .52], 180, 360, fill=col + (255,))
    d.rounded_rectangle([w * .23, 14 + w * .24, w * .77, 14 + w * .34], 10, fill=WHITE + (255,))
    d.ellipse([w * .44, 4, w * .56, 4 + w * .12], fill=WHITE + (255,))
    return out


def bubble(text, w=560, h=230, col=WHITE, fg=DARK):
    im = Image.new("RGBA", (w, h + 60), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h], 50, fill=col + (255,))
    d.polygon([(w * .25, h - 6), (w * .42, h - 6), (w * .24, h + 58)], fill=col + (255,))
    tx = r.text_img(text, 130, fill=fg)
    if tx.width > w - 70:
        tx = tx.resize((w - 70, int(tx.height * (w - 70) / tx.width)), Image.LANCZOS)
    im.alpha_composite(tx, ((w - tx.width) // 2, (h - tx.height) // 2))
    return im


def can(col, s=150):
    im = Image.new("RGBA", (s, int(s * 1.25)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.arc([s * .1, 0, s * .9, s * .7], 180, 360, fill=(180, 184, 196, 255), width=7)
    d.rounded_rectangle([s * .06, s * .32, s * .94, s * 1.22], 12, fill=(170, 176, 190, 255))
    d.rectangle([s * .06, s * .5, s * .94, s * 1.02], fill=col + (255,))
    d.ellipse([s * .06, s * .22, s * .94, s * .44], fill=(210, 214, 224, 255))
    return im


def front(col, sub, h=560, w=780):
    """Generic newspaper front page, text only."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w, h], fill=(246, 242, 230, 255))
    for i, (s, size, y) in enumerate(((col, 96, 40), (sub, 74, 170))):
        tx = r.text_img(s, size, fill=DARK)
        if tx.width > w - 60:
            tx = tx.resize((w - 60, int(tx.height * (w - 60) / tx.width)), Image.LANCZOS)
        im.alpha_composite(tx, ((w - tx.width) // 2, y))
    for k in range(8):
        d.rectangle([40, 300 + k * 30, w / 2 - 20, 312 + k * 30], fill=(190, 186, 176, 255))
    d.rectangle([w / 2 + 10, 296, w - 40, h - 30], fill=(150, 170, 200, 255))
    im.alpha_composite(big(HOUSE, 240), (int(w * .60), 312))
    return im


HOUSE = house()
KEVIN = beanie(face(person((40, 90, 170), 440)))
KID = beanie(face(person((230, 150, 40), 270)), (60, 160, 90))
DIR = face(person((90, 60, 130), 440))
def nope():
    st = stamp("CAN'T HAPPEN", 104, (200, 30, 40), 0)
    bg = Image.new("RGBA", st.size, (0, 0, 0, 0))
    ImageDraw.Draw(bg).rounded_rectangle([0, 0, bg.width - 1, bg.height - 1], 20, fill=(255, 244, 214, 255))
    bg.alpha_composite(st)
    return bg.rotate(-6, expand=True, resample=Image.BICUBIC)


NOPE = nope()
CANS = [can(cl) for cl in ((220, 60, 60), (70, 130, 230), (240, 180, 50))]
PAPER1 = front("HOME ALONE", "NEW SEQUEL IN THE WORKS").rotate(-4, expand=True, resample=Image.BICUBIC)


def s_open(c, t, g):
    """CONTINUOUS opening: sentences 1 and 2 share the same snowy house; words and props change, slow push-in."""
    lt, s1 = t + 0.3, ST[1]
    tmp = Image.new("RGBA", (W, H))
    yard(tmp, g)
    but, cant, mins = at(0, 2), at(0, 5), at(1, 2)
    if t > but and t < s1:
        paste_center(tmp, DIR, 250, 1200 + 5 * math.sin(g * 5), *pop(t - but))
        paste_center(tmp, big(E_CLAP, 170), 420, 1290, *pop(t - but - 0.15))
    if cant < t < s1:
        paste_center(tmp, NOPE, W / 2, 960, *pop(t - cant, 0.15))
    if t >= s1:
        paste_center(tmp, DIR, 250, 1200 + 5 * math.sin(g * 5))
        if t < mins:
            paste_center(tmp, bubble("NOPE!", 420, 190), 530, 960, *pop(t - s1 - 0.4))
        else:
            paste_center(tmp, big(E_CLOCK, 330), 740, 1080, *pop(t - mins))
    snow(tmp, g)
    k = 1.0 + 0.07 * min(1, t / ST[2])
    b = tmp.resize((int(W * k), int(H * k)), Image.BILINEAR)
    ox, oy = (b.width - W) // 2, (b.height - H) // 2
    c.paste(b.crop((ox, oy, ox + W, oy + H)))
    if t < but:
        punch(c, "h1", "HOME ALONE", 480, 130, lt, color=WHITE, stroke=12)
        punch(c, "h2", "IS COMING BACK", 620, 100, t - at(0, 1) + 0.5, color=GOLD, stroke=12)
    elif t < s1:
        punch(c, "h3", "ITS OWN DIRECTOR:", 480, 92, t - but, color=WHITE, stroke=12)
        if t > cant:
            punch(c, "h4", "NO WAY?!", 620, 130, t - cant, color=SOFT_RED, stroke=12)
    elif t < mins:
        punch(c, "o1", "HE SAID IT...", 600, 116, t - s1, color=WHITE, stroke=12)
    else:
        punch(c, "o2", "MINUTES", 590, 130, t - mins, color=GOLD, stroke=12)
        punch(c, "o3", "BEFORE THE NEWS", 710, 92, t - mins - 0.2, color=WHITE, stroke=12)


def s_culkin(c, t, g):
    c.paste(RED_BG); snow(c, g, 50, 7); spotlights(c, g)
    punch(c, "cu1", "MACAULAY CULKIN", 590, 100, t, color=WHITE, stroke=12)
    punch(c, "cu2", "IS IN", 730, 150, t - 0.5, color=GOLD, stroke=12)
    paste_center(c, KEVIN, W / 2, 1080 + 300 * (1 - ease(t / 0.35)))


def s_kevin(c, t, g):
    yard(c, g, 1060); snow(c, g)
    paste_center(c, KEVIN, -150 + 500 * ease(t / 0.8), 1210 + 9 * abs(math.sin(g * 9)), 0.9)
    punch(c, "kv1", "KEVIN'S BACK", 600, 116, t, color=GOLD, stroke=12)


def s_columbus(c, t, g):
    c.paste(COBALT_BG); spotlights(c, g)
    punch(c, "cc1", "CHRIS COLUMBUS", 590, 104, t, color=WHITE, stroke=12)
    punch(c, "cc2", "DIRECTED 1 & 2", 710, 86, t - 0.3, color=GOLD, stroke=12)
    paste_center(c, DIR, 380, 1090 + 5 * math.sin(g * 4))
    paste_center(c, big(E_CLAP, 260), 740, 1080, *pop(t - 0.2))


def s_ohara(c, t, g):
    c.paste(NIGHT_BG); sparkle(c, g, 71, 34, (255, 225, 170))
    punch(c, "oh1", "CATHERINE O'HARA", 600, 90, t, color=WHITE, stroke=12)
    punch(c, "oh2", "KEVIN'S MOM", 730, 90, t - 0.5, color=GOLD, stroke=12)
    paste_center(c, big(E_HEART, 330), W / 2, 1050 + 8 * math.sin(g * 2), *pop(t - 0.2))


def s_fifty(c, t, g):
    c.paste(GREEN_BG); snow(c, g, 40, 9)
    p = ease(t / 0.7)
    paste_center(c, big(HOUSE, 700), W / 2, 1080, alpha=0.28)
    half = big(HOUSE, 700).crop((0, 0, int(700 * (1 - 0.5 * p)), 574))
    c.alpha_composite(half, (W // 2 - 350, 1080 - 287))
    punch(c, "ff1", "50%", 610, 200, t, color=GOLD, stroke=14)


def s_jan(c, t, g):
    c.paste(NIGHT_BG); snow(c, g, 40, 11, (200, 215, 255))
    flick = 1 + 0.03 * math.sin(g * 11)
    halo = Image.new("RGBA", (W // 4, H // 4), (0, 0, 0, 0))
    ImageDraw.Draw(halo).ellipse([75, 195, 195, 315], fill=(255, 190, 90, 90))
    c.alpha_composite(halo.filter(ImageFilter.GaussianBlur(16)).resize((W, H)))
    paste_center(c, big(E_CANDLE, 220), W / 2, 1100, flick)
    paste_center(c, T("j1", "CATHERINE O'HARA", 88, fill=WHITE, stroke=8), W / 2, 610, alpha=ease(t / 0.3))
    paste_center(c, T("j2", "1954 - 2026", 84, fill=GOLD, stroke=8), W / 2, 730, alpha=ease((t - 0.3) / 0.3))


def s_cantwork(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (200, 210, 255), 16)
    punch(c, "cw1", "NO SEQUEL", 600, 124, t, color=WHITE, stroke=12)
    punch(c, "cw2", "WITHOUT HER", 730, 110, t - 0.25, color=GOLD, stroke=12)
    paste_center(c, DIR, W / 2, 1090 + 4 * math.sin(g * 3))


def s_news(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g)
    rot = (1 - ease(t / 0.45)) * 300
    im = PAPER1 if rot < 1 else PAPER1.rotate(rot, expand=True, resample=Image.BILINEAR)
    paste_center(c, im, W / 2, 1010, 0.3 + 0.7 * ease(t / 0.45))
    punch(c, "nw1", "SAME DAY:", 600, 124, t - 0.1, color=GOLD, stroke=12)


def s_disney(c, t, g):
    c.paste(MAGENTA_BG); spotlights(c, g)
    punch(c, "ds1", "DISNEY", 610, 140, t, color=WHITE, stroke=12)
    punch(c, "ds2", "IS WORKING ON IT", 740, 88, t - 0.3, color=GOLD, stroke=12)
    floaty(c, big(E_CLAP, 380), W / 2, 1080, g, 1, t - 0.1)


def s_rogen(c, t, g):
    c.paste(SUNSET_BG); sparkle(c, g, 73, 30)
    punch(c, "sr1", "SETH ROGEN", 600, 126, t, color=WHITE, stroke=12)
    punch(c, "sr2", "+ EVAN GOLDBERG", 730, 84, t - 0.3, color=GOLD, stroke=12)
    A, B_ = face(person((60, 140, 90), 430)), face(person((190, 90, 60), 430))
    paste_center(c, A, 370, 1110 + 6 * math.sin(g * 5)); paste_center(c, B_, 710, 1110 + 6 * math.cos(g * 5))


def s_untold(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (170, 255, 240), 18)
    punch(c, "un1", "NOBODY TOLD", 600, 116, t - 0.3, color=WHITE, stroke=12)
    punch(c, "un2", "THE DIRECTOR?!", 730, 100, t - 0.8, color=GOLD, stroke=12)
    paste_center(c, DIR, 340, 1100 + 4 * math.sin(g * 4))
    paste_center(c, big(E_PHONE, 320), 740, 1090, *pop(t - 0.4))


def s_true(c, t, g):
    c.paste(RED_BG); snow(c, g, 50, 13); spotlights(c, g)
    tr = at(6, 3) - ST[6]
    paste_center(c, KEVIN, 330, 1100 + 8 * abs(math.sin(g * 7)))
    if t < tr:
        punch(c, "tr1", "THEN CULKIN", 600, 116, t, color=WHITE, stroke=12)
        punch(c, "tr1b", "SPOKE UP", 730, 116, t - 0.25, color=GOLD, stroke=12)
    else:
        punch(c, "tr2", "CONFIRMED", 620, 140, t - tr, color=GOLD, stroke=12)
    if t > tr:
        paste_center(c, bubble("IT'S TRUE!", 520, 220), 730, 910, *pop(t - tr))


def s_secret(c, t, g):
    c.paste(INK_BG); sparkle(c, g, 75, 30, (200, 200, 255))
    punch(c, "se1", "PLOT: SECRET", 600, 116, t, color=WHITE, stroke=12)
    paste_center(c, big(E_ZIP, 380), W / 2, 1040, *pop(t))


def s_pitch(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 76, 34)
    punch(c, "pi1", "CULKIN'S OLD", 600, 110, t, color=WHITE, stroke=12)
    punch(c, "pi2", "PITCH", 735, 150, t - 0.15, color=GOLD, stroke=12)
    floaty(c, big(E_BULB, 330), W / 2, 1090, g, 1, t - 0.1)


def s_dad(c, t, g):
    c.paste(GREEN_BG); snow(c, g, 40, 15)
    punch(c, "da1", "KEVIN'S A DAD", 600, 112, t, color=WHITE, stroke=12)
    paste_center(c, KEVIN, 400, 1080 + 5 * math.sin(g * 5)); paste_center(c, KID, 720, 1185 + 8 * abs(math.sin(g * 8)), *pop(t - 0.2))


def s_locked(c, t, g):
    yard(c, g, 1060); snow(c, g)
    paste_center(c, KEVIN, W / 2 + 10 * math.sin(g * 22), 1260, 0.75)
    paste_center(c, big(E_LOCK, 200), 820, 1180, *pop(t - 0.2))
    punch(c, "lo1", "LOCKED OUT", 570, 130, t, color=GOLD, stroke=12)


def s_traps(c, t, g):
    c.paste(RED_BG); snow(c, g, 30, 17)
    d = ImageDraw.Draw(c)
    for i, im in enumerate(CANS):
        a = 0.55 * math.sin(g * 3.4 + i * 0.9)
        x0, L_ = 250 + i * 290, 500
        x, y = x0 + L_ * math.sin(a), 480 + L_ * math.cos(a)
        d.line([(x0, 420), (x, y)], fill=(230, 220, 200), width=8)
        paste_center(c, im, x, y + 70)
    paste_center(c, KID, W / 2, 1250 + 8 * abs(math.sin(g * 9)), 1.0)
    punch(c, "tp1", "THE KID SETS", 540, 100, t, color=WHITE, stroke=12)
    punch(c, "tp2", "THE TRAPS", 660, 124, t - 0.2, color=GOLD, stroke=12)


def s_date(c, t, g):
    c.paste(INK_BG); snow(c, g, 50, 19)
    punch(c, "dt1", "RELEASE DATE?", 540, 108, t, color=WHITE, stroke=12)
    paste_center(c, calendar("SOMEDAY", "?", (190, 40, 50)), W / 2, 980, *pop(t))


def s_q(c, t, g):
    yard(c, g, 1060); snow(c, g)
    alone = at(9, 3) - ST[9]
    punch(c, "qq1", "NEW HOME ALONE = W?", 480, 74, t, color=GOLD, stroke=12)
    if t > alone:
        punch(c, "qq2", "OR LEAVE IT ALONE?", 610, 86, t - alone, color=WHITE, stroke=12)
    paste_center(c, KEVIN, 270, 1230 + 6 * math.sin(g * 4), 0.85)
    paste_center(c, big(E_POP, 200), 820, 1240, *pop(t - 0.1))


def s_outro(c, t, g):
    c.paste(r.NIGHT); snow(c, g, 40, 21)
    punch(c, "fo1", "FOLLOW", 660, 170, t, color=GOLD, stroke=12)
    if t > at(10, 1) - ST[10]:
        punch(c, "fo2", "2 STORIES A DAY", 840, 96, t - at(10, 1) + ST[10], color=WHITE, stroke=12)
    paste_center(c, big(E_SUN, 200), 370, 1120, *pop(t - at(10, 3) + ST[10]))
    paste_center(c, big(E_MOON, 190), 710, 1120, *pop(t - at(10, 4) + ST[10]))
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


# CONTINUOUS opening: sentences 1+2 share s_open, first cut at ST[2].
B = [0.0, ST[2], at(2, 2), ST[3], at(3, 3), at(3, 5), ST[4], at(4, 2), ST[5], at(5, 3), at(5, 6), at(5, 7), ST[6], ST[7],
     at(7, 2), at(7, 4), at(7, 5), at(7, 7), ST[8], ST[9], ST[10], DUR + 0.1]
FNS = [s_open, s_culkin, punch_in(s_kevin), s_columbus, s_ohara, punch_in(s_fifty), s_jan, s_cantwork, s_news,
       punch_in(s_disney), s_rogen, punch_in(s_untold), s_true, s_secret, punch_in(s_pitch), s_dad, punch_in(s_locked),
       s_traps, s_date, s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (at(0, 1) + 0.1, at(0, 2) - 0.05, "c1", "NEW SEQUEL", None),
    (at(1, 2) + 0.2, ST[2] - 0.1, "c2", "TALK ABOUT TIMING", None),
    (at(2, 2) + 0.2, ST[3] - 0.1, "c3", "ALL GROWN UP", None),
    (at(3, 5) + 0.2, ST[4] - 0.1, "c4", "\u201c50% OF HOME ALONE\u201d", None),
    (at(5, 3) + 0.2, at(5, 6) - 0.05, "c5", "EARLY DEVELOPMENT", None),
    (at(5, 7) + 0.3, ST[6] - 0.1, "c6", "REPORTEDLY", None),
    (at(6, 3) + 0.1, ST[7] - 0.1, "c7", "STRAIGHT FROM HIM", None),
    (at(7, 2) + 0.3, at(7, 4) - 0.05, "c8", "JUST HIS IDEA, NOT THE PLOT", None),
    (at(7, 5) + 0.1, at(7, 7) - 0.05, "c9", "BY HIS OWN SON", None),
]
r.TEASE = (ST[1], ST[6], "WHAT DID CULKIN SAY?")
assert r.TEASE[1] - r.TEASE[0] <= 25, r.TEASE
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58

ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-maxrate", "10M", "-bufsize", "20M", "-pix_fmt", "yuv420p"]


def chunk(path, a, b):
    """Render frames a..b-1 (video only)."""
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", *ENC, "-threads", "1", path], stdin=subprocess.PIPE)
    for i in range(a, b):
        p.stdin.write(r.frame(i / FPS).tobytes())
    p.stdin.close()
    return p.wait()


if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s066_{s}.png")
        sys.exit(0)
    if sys.argv[1] == "chunk":
        sys.exit(chunk(sys.argv[2], int(sys.argv[3]), int(sys.argv[4])))
    n, k = int(round(DUR * FPS)), 4
    cuts = [n * i // k for i in range(k + 1)]
    parts = [f"in/part066_{i}.mp4" for i in range(k)]
    procs = [subprocess.Popen([sys.executable, __file__, "chunk", parts[i], str(cuts[i]), str(cuts[i + 1])]) for i in range(k)]
    assert all([p.wait() == 0 for p in procs]), "a chunk failed"
    open("in/parts066.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
    os.makedirs(os.path.dirname(sys.argv[1]) or ".", exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", "in/parts066.txt", "-i", AUDIO, "-map", "0:v",
                    "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
                    "-movflags", "+faststart", sys.argv[1]], check=True)
    for p in parts + ["in/parts066.txt"]:
        os.remove(p)
