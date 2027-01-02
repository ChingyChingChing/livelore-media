"""Live Lore Short 083 (Taylor Swift's surprise New Year's Rockin' Eve message: fans heard an album clue in the word "high";
her 2026 recap video ended on a smirk; fans were right about the orange Eras Tour door, wrong about Reputation.)
Reuses render.py and helper art from render033.
Usage: python3 render083.py OUT.mp4 | python3 render083.py stills t1 t2 ...   (full renders run in 4 parallel chunks)
All visuals drawn in code: generic TV, fireworks, phone, door, record, magnifier, emoji. No footage, photos, album art,
logos or likenesses; names and titles are plain text. Music: none. Tease bar on. Opening: CONTINUOUS. Ending: QUESTION arm.
Voice: bm_george 1.18.
"""

import json, math, os, random, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, punch, paste_center, T, gradient
from render033 import (emoji, pop, punch_in, sparkle, grid_bg, spotlights, calendar, INK_BG, GOLD_BG, NIGHT_BG, TEAL_BG, COBALT_BG,
                       MAGENTA_BG, SUNSET_BG)

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments083.json"))
ST = [s[0] for s in SEG]
MINT, CORAL, ICY = (120, 240, 160), (255, 120, 110), (150, 215, 255)
RED_BG = gradient((150, 28, 40), (24, 4, 10))
PURPLE_BG = gradient((84, 48, 150), (10, 6, 30))
SEA_BG = gradient((24, 96, 150), (2, 12, 30))
SAND_BG = gradient((240, 150, 70), (70, 24, 20))


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


def big(im, s):
    return im.resize((s, int(im.height * s / im.width)), Image.LANCZOS)


def fit(text, size, w, fill=WHITE):
    tx = r.text_img(text, size, fill=fill)
    return tx if tx.width <= w else tx.resize((w, int(tx.height * w / tx.width)), Image.LANCZOS)


ORANGE_BG = gradient((240, 120, 30), (60, 18, 4))
LILAC_BG = gradient((120, 90, 190), (14, 8, 34))
ORANGE, LILAC = (255, 150, 50), (205, 175, 255)
(E_EYES, E_SMIRK, E_CLOWN, E_THINK, E_GLASS, E_LENS, E_PARTY, E_NOTE) = (
    emoji(ch, 170) for ch in ["\U0001F440", "\U0001F60F", "\U0001F921", "\U0001F914", "\U0001F942", "\U0001F50D", "\U0001F389",
                              "\U0001F3B6"])


def layer():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)


def fireworks(d, g, y0=560, y1=1250, seed=5, n=9):
    """Looping bursts behind everything."""
    rnd = random.Random(seed)
    for _ in range(n):
        x, y, ph = rnd.uniform(60, W - 60), rnd.uniform(y0, y1), rnd.uniform(0, 1.6)
        col = rnd.choice([(255, 214, 90), (255, 120, 170), (150, 215, 255), (205, 175, 255)])
        q = ((g + ph) % 1.6) / 1.6
        R, a = 210 * ease(q * 1.3), int(230 * (1 - q))
        for k in range(16):
            t = k * math.tau / 16
            p = (x + math.cos(t) * R, y + math.sin(t) * R + 60 * q * q)
            d.line([(x + math.cos(t) * R * .68, y + math.sin(t) * R * .68 + 40 * q * q), p], fill=col + (a,), width=6)
            d.ellipse([p[0] - 6, p[1] - 6, p[0] + 6, p[1] + 6], fill=(255, 255, 255, a))


def tv(w=860, h=600):
    im = Image.new("RGBA", (w, h + 70), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.polygon([(w * .3, h + 66), (w * .36, h - 10), (w * .64, h - 10), (w * .7, h + 66)], fill=(46, 48, 62, 255))
    d.rounded_rectangle([0, 0, w - 1, h - 1], 40, fill=(28, 30, 42, 255), outline=(120, 124, 150, 255), width=6)
    scr = gradient((70, 40, 130), (16, 8, 40), w - 60, h - 60).convert("RGBA")
    m = Image.new("L", scr.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 61, h - 61], 24, fill=255)
    im.paste(scr, (30, 30), m)
    return im


TV = tv()


def in_tv(c, im, cy, s=1.0, a=1.0):
    paste_center(c, im, W / 2, cy, s, a)


def bubble(text, size, w=720, col=WHITE):
    tx = fit(text, size, w - 70, (24, 18, 40))
    im = Image.new("RGBA", (w, tx.height + 90), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, im.height - 41], 40, fill=col + (255,))
    d.polygon([(w * .2, im.height - 50), (w * .2, im.height - 2), (w * .3, im.height - 50)], fill=col + (255,))
    im.alpha_composite(tx, ((w - tx.width) // 2, (im.height - 40 - tx.height) // 2))
    return im


B_HNY = bubble("HAPPY NEW YEAR!", 96)


def s_open(c, t, g):
    """CONTINUOUS opening: sentences 1+2 share the fireworks backdrop and the TV."""
    but, clue, two, one, high = at(0, 4), at(0, 6), ST[1], at(1, 3), at(1, 4)
    c2 = Image.new("RGBA", (W, H)); c2.paste(LILAC_BG)
    ly, d = layer(); fireworks(d, g); c2.alpha_composite(ly)
    paste_center(c2, TV, W / 2, 985)
    if t < at(0, 3):
        punch(c2, "h1", "TAYLOR SWIFT", 510, 116, t + .3, color=WHITE, stroke=14)
        paste_center(c2, big(E_GLASS, 300), W / 2, 950 + 10 * math.sin(g * 5), *pop(t + .2))
    elif t < but:
        punch(c2, "h1", "TAYLOR SWIFT", 510, 116, t + .3, color=WHITE, stroke=14)
        in_tv(c2, B_HNY, 960, *pop(t - at(0, 3)))
    elif t < clue:
        punch(c2, "h2", "BUT FANS...", 510, 140, t - but, color=CORAL, stroke=14)
        paste_center(c2, big(E_EYES, 340), W / 2, 960 + 10 * math.sin(g * 9), *pop(t - but))
    elif t < two:
        punch(c2, "h3", "ALBUM CLUE?!", 510, 118, t - clue, color=GOLD, stroke=14)
        paste_center(c2, big(E_LENS, 340).rotate(10 * math.sin(g * 6), resample=Image.BICUBIC), W / 2, 960, *pop(t - clue))
    elif t < one:
        punch(c2, "h4", "LISTEN AGAIN", 590, 126, t - two, color=WHITE, stroke=14)
        for k in range(17):   # sound wave on the TV
            hh = 30 + 130 * abs(math.sin(g * 7 + k * .8)) * (1 - abs(k - 8) / 11)
            ImageDraw.Draw(c2).rounded_rectangle([222 + k * 38, 960 - hh, 244 + k * 38, 960 + hh], 11, fill=LILAC + (255,))
    else:
        punch(c2, "h5", "1 WORD:", 590, 140, t - one, color=WHITE, stroke=14)
        if t >= high:
            s = pop(t - high)[0] * (1 + .04 * math.sin(g * 10))
            paste_center(c2, T("hi", "“HIGH”", 210, fill=GOLD, stroke=16), W / 2, 955, s)
        else:
            paste_center(c2, T("hq", "???", 220, fill=LILAC, stroke=14), W / 2, 955, *pop(t - one))
    k = 1.0 + 0.06 * min(1, t / ST[2])
    b = c2.resize((int(W * k), int(H * k)), Image.BILINEAR)
    ox, oy = (b.width - W) // 2, (b.height - H) // 2
    c.paste(b.crop((ox, oy, ox + W, oy + H)))


def s_recap(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, a=22)
    punch(c, "rc", "CLUE NO. 2", 590, 146, t, color=GOLD, stroke=14)
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([130, 720, 950, 1240], 40, fill=(18, 20, 34, 255), outline=(150, 215, 255, 255), width=8)
    paste_center(c, T("rcy", "2026", 230, fill=WHITE, stroke=10), W / 2, 930, *pop(t - .1))
    p = min(1, .15 + t / (at(2, 3) - ST[2]) * .8)
    d.rounded_rectangle([190, 1140, 890, 1164], 12, fill=(80, 84, 110, 255))
    d.rounded_rectangle([190, 1140, 190 + 700 * p, 1164], 12, fill=CORAL + (255,))
    d.ellipse([190 + 700 * p - 22, 1130, 190 + 700 * p + 22, 1174], fill=WHITE + (255,))


def s_smirk(c, t, g):
    c.paste(MAGENTA_BG); spotlights(c, g)
    punch(c, "sm", "THAT SMIRK", 590, 146, t, color=WHITE, stroke=14)
    paste_center(c, big(E_SMIRK, 520).rotate(6 * math.sin(g * 4), resample=Image.BICUBIC), W / 2, 1000, *pop(t))


def s_susp(c, t, g):
    c.paste(MAGENTA_BG); spotlights(c, g)
    punch(c, "su", "SUSPICIOUS", 590, 146, t, color=GOLD, stroke=14)
    paste_center(c, big(E_SMIRK, 460), W / 2, 1000)
    x, y = W / 2 + 190 * math.cos(g * 3), 1000 + 90 * math.sin(g * 3)
    paste_center(c, big(E_LENS, 360), x, y, *pop(t))


def disc(rad, col, lab=(255, 214, 90), rot=0.0):
    im = Image.new("RGBA", (rad * 2, rad * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([0, 0, rad * 2 - 1, rad * 2 - 1], fill=col + (255,))
    for q in range(5):
        R = rad * (.92 - q * .11)
        d.ellipse([rad - R, rad - R, rad + R, rad + R], outline=tuple(min(255, v + 34) for v in col) + (255,), width=3)
    for s in (0, math.pi):
        a = math.degrees(rot + s)
        d.pieslice([10, 10, rad * 2 - 10, rad * 2 - 10], a, a + 20, fill=(255, 255, 255, 40))
    R = rad * .36
    d.ellipse([rad - R, rad - R, rad + R, rad + R], fill=lab + (255,))
    return im


def s_why(c, t, g):
    c.paste(NIGHT_BG); spotlights(c, g); sparkle(c, g, 90, 40)
    punch(c, "wy", "WHY THE HYPE?", 590, 112, t, color=WHITE, stroke=14)
    for i in range(12):   # 12 albums so far
        x, y = 210 + (i % 4) * 220, 790 + (i // 4) * 190
        paste_center(c, DISCS[i % 4], x, y + 5 * math.sin(g * 5 + i), *pop(t - .05 * i))


DISCS = [disc(82, col) for col in ((60, 90, 170), (150, 50, 110), (40, 120, 110), (170, 90, 40))]


def s_13(c, t, g):
    c.paste(GOLD_BG); spotlights(c, g); sparkle(c, g, 91, 70)
    paste_center(c, disc(370, (26, 24, 36), (44, 40, 60), g * 2.5), W / 2, 930, *pop(t))
    paste_center(c, T("n13", "13", 400, fill=GOLD, stroke=20), W / 2, 920, pop(t)[0] * (1 + .03 * math.sin(g * 8)))


def s_clown(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, a=20)
    punch(c, "cl", "CLOWNING?", 590, 156, t, color=WHITE, stroke=14)
    for i, (x, y, s) in enumerate(((540, 1000, 440), (190, 830, 190), (890, 830, 190), (190, 1200, 190), (890, 1200, 190))):
        paste_center(c, big(E_CLOWN, s).rotate(10 * math.sin(g * 7 + i), resample=Image.BICUBIC), x, y, *pop(t - .08 * i))


def door(c, g, op):
    """Orange door on a dark stage; op 0..1 = how far it is open."""
    d = ImageDraw.Draw(c)
    x0, y0, x1, y1 = 350, 660, 730, 1320
    ly, q = layer()
    q.polygon([(x0, y1), (x1, y1), (x1 + 260 * op, 1560), (x0 - 260 * op, 1560)], fill=(255, 170, 70, int(150 * op)))
    for k in range(10):
        t = k * math.tau / 10 + g * .25
        q.polygon([(540, 980), (540 + math.cos(t) * 1300, 980 + math.sin(t) * 1300),
                   (540 + math.cos(t + .16) * 1300, 980 + math.sin(t + .16) * 1300)], fill=(255, 150, 50, int(46 * op)))
    c.alpha_composite(ly)
    d.rectangle([x0 - 34, y0 - 34, x1 + 34, y1], fill=(110, 44, 10, 255))
    d.rectangle([x0, y0, x1, y1], fill=(255, 236, 190, 255))
    xe = x1 - (x1 - x0) * .78 * op                      # free edge swings toward the hinge on the right
    sk = 60 * op
    d.polygon([(xe, y0 - sk), (x1, y0), (x1, y1), (xe, y1 + sk)], fill=(238, 112, 24, 255), outline=(150, 60, 10, 255))
    for a, b in ((.08, .44), (.54, .92)):
        u, v = xe + (x1 - xe) * .16, x1 - (x1 - xe) * .16
        d.polygon([(u, y0 + (y1 - y0) * a - sk * .6), (v, y0 + (y1 - y0) * a), (v, y0 + (y1 - y0) * b), (u, y0 + (y1 - y0) * b + sk * .3)],
                  outline=(176, 72, 12, 255), width=8)
    kx = xe + (x1 - xe) * .1
    d.ellipse([kx - 4, 985, kx + 26, 1015], fill=(255, 220, 120, 255))


STAGE = gradient((44, 22, 60), (6, 3, 12))


def s_tour(c, t, g):
    c.paste(STAGE); spotlights(c, g); r_ = random.Random(4)
    d = ImageDraw.Draw(c)
    punch(c, "tr", "LAST SHOW", 590, 150, t, color=WHITE, stroke=14)
    d.rectangle([120, 1120, 960, 1180], fill=(120, 80, 170, 255))
    paste_center(c, big(E_NOTE, 300), W / 2, 920 + 14 * math.sin(g * 6), *pop(t))
    for row in range(3):    # generic crowd with lights
        for x in range(30 + 45 * (row % 2), W, 90):
            y = 1230 + row * 80 + 8 * math.sin(g * 8 + x)
            d.ellipse([x - 34, y, x + 34, y + 68], fill=(16 + row * 6, 10 + row * 4, 28 + row * 8, 255))
            if r_.random() < .6:
                d.ellipse([x + 20, y - 40, x + 36, y - 24], fill=r_.choice([GOLD, CORAL, ICY, MINT]) + (255,))


def s_door(c, t, g):
    c.paste(STAGE); door(c, g, .15 + .85 * ease(t / 1.2))
    punch(c, "dr", "ORANGE DOOR", 560, 120, t, color=ORANGE, stroke=14)


def s_called(c, t, g):
    c.paste(STAGE); door(c, g, 1)
    punch(c, "cd", "A CLUE?", 560, 150, t, color=WHITE, stroke=14)
    x, y = W / 2 + 150 * math.cos(g * 3), 1000 + 110 * math.sin(g * 3)
    paste_center(c, big(E_LENS, 340), x, y, *pop(t))


def check(size, col):
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([0, 0, size - 1, size - 1], fill=col + (255,))
    d.line([(size * .25, size * .52), (size * .44, size * .70), (size * .76, size * .32)], fill=WHITE + (255,), width=int(size * .11), joint="curve")
    return im


def cross(size, col):
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([0, 0, size - 1, size - 1], fill=col + (255,))
    for a, b in (((.3, .3), (.7, .7)), ((.7, .3), (.3, .7))):
        d.line([(size * a[0], size * a[1]), (size * b[0], size * b[1])], fill=WHITE + (255,), width=int(size * .11))
    return im


CHK, CRS = check(420, (40, 170, 90)), cross(420, (205, 50, 50))


def s_right(c, t, g):
    c.paste(TEAL_BG); sparkle(c, g, 92, 60)
    punch(c, "rt", "THEY WERE RIGHT", 560, 108, t, color=MINT, stroke=14)
    paste_center(c, CHK, W / 2, 960, *pop(t))


def s_show(c, t, g):
    era = at(5, 7) - at(5, 4)
    c.paste(ORANGE_BG); spotlights(c, g, ((255, 220, 150),) * 3); sparkle(c, g, 93, 60, (255, 240, 200))
    paste_center(c, disc(300, (250, 140, 50), (255, 236, 200), g * 2.5), W / 2, 1010, *pop(t))
    punch(c, "s1", "THE LIFE OF", 486, 90, t, color=WHITE, stroke=12)
    punch(c, "s2", "A SHOWGIRL", 620, 130, t, color=WHITE, stroke=14)
    if t > era:
        punch(c, "s3", "ORANGE ERA", 1010, 140, t - era, color=(255, 214, 120), stroke=16)


def s_wrong(c, t, g):
    c.paste(RED_BG); grid_bg(c, g, (255, 160, 160), 18)
    punch(c, "wr", "ALSO WRONG", 560, 138, t, color=CORAL, stroke=14)
    paste_center(c, CRS, W / 2, 960, *pop(t))


def s_rep(c, t, g):
    c.paste(INK_BG); spotlights(c, g, ((200, 200, 210),) * 3)
    punch(c, "rp", "REPUTATION", 540, 128, t, color=WHITE, stroke=14)
    paste_center(c, disc(320, (24, 24, 28), (150, 150, 160), g * 2.5), W / 2, 970, *pop(t))
    paste_center(c, T("rpq", "NEW VERSION?", 104, fill=GOLD, stroke=14), W / 2, 970, *pop(t - .6))


def s_quarter(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, a=16)
    punch(c, "qu", "NOT EVEN 1/4", 540, 120, t, color=CORAL, stroke=14)
    d = ImageDraw.Draw(c)
    box = [W / 2 - 310, 970 - 310, W / 2 + 310, 970 + 310]
    d.ellipse(box, fill=(50, 52, 66, 255), outline=(150, 154, 176, 255), width=6)
    d.pieslice(box, -90, -90 + 82 * ease(t / .8), fill=CORAL + (255,))
    d.ellipse([W / 2 - 170, 800, W / 2 + 170, 1140], fill=(22, 24, 32, 255))
    paste_center(c, T("q4", "< 25%", 110, fill=WHITE, stroke=8), W / 2, 970, *pop(t - .1))


def s_now(c, t, g):
    c.paste(COBALT_BG); ly, d = layer(); fireworks(d, g, 620, 1200); c.alpha_composite(ly)
    punch(c, "nw", "THIS TIME?", 590, 150, t, color=WHITE, stroke=14)
    paste_center(c, big(E_THINK, 420).rotate(8 * math.sin(g * 7), resample=Image.BICUBIC), W / 2, 980, *pop(t))


def s_none(c, t, g):
    c.paste(NIGHT_BG); grid_bg(c, g, a=18)
    cd = calendar("2027", "???", (110, 70, 180))
    punch(c, "no", "NO ALBUM YET", 560, 112, t, color=CORAL, stroke=14)
    paste_center(c, cd.rotate(3 * math.sin(g * 4), resample=Image.BICUBIC, expand=True), W / 2, 970, *pop(t))


def s_wish(c, t, g):
    c.paste(MAGENTA_BG); ly, d = layer(); fireworks(d, g, 620, 1250, 8); c.alpha_composite(ly)
    punch(c, "ws", "JUST A WISH?", 560, 130, t, color=WHITE, stroke=14)
    paste_center(c, B_HNY, W / 2, 860, *pop(t))
    paste_center(c, big(E_PARTY, 300), W / 2, 1140 + 10 * math.sin(g * 6), *pop(t - .15))


HALF = Image.new("L", (W, H), 0)
ImageDraw.Draw(HALF).polygon([(W / 2 + 60, 0), (W, 0), (W, H), (W / 2 - 60, H)], fill=255)
QA, QB = gradient((200, 140, 30), (34, 16, 4)), gradient((120, 40, 110), (20, 4, 30))


def s_q(c, t, g):
    c.paste(QA); c.paste(QB, (0, 0), HALF)
    punch(c, "qq", "YOUR CALL", 560, 156, t, color=WHITE, stroke=16)
    for i, (x, lb, em) in enumerate(((270, "REAL CLUE", E_LENS), (810, "CLOWNING", E_CLOWN))):
        q = t - (at(8, 1 + 2 * i) - ST[8])
        if q > 0:
            paste_center(c, big(em, 330).rotate(8 * math.sin(g * 6 + i), resample=Image.BICUBIC), x, 940, *pop(q))
            paste_center(c, fit2(lb), x, 1210, *pop(q - .1))
    paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - .4) / .3))


def fit2(lb):
    return T(("qt", lb), lb, 78, fill=WHITE, stroke=12)


# CONTINUOUS opening: sentences 1+2 share s_open, first cut at ST[2].
B = [0.0, ST[2], at(2, 3), at(2, 4), ST[3], at(3, 2), ST[4], at(4, 1), at(4, 3), ST[5], at(5, 2), at(5, 4), ST[6], at(6, 2), at(6, 6),
     ST[7], at(7, 1), at(7, 3), ST[8], DUR + 0.1]
FNS = [s_open, s_recap, punch_in(s_smirk), s_susp, s_why, punch_in(s_13), s_clown, s_tour, punch_in(s_door), s_called, s_right,
       punch_in(s_show), s_wrong, s_rep, punch_in(s_quarter), s_now, punch_in(s_none), s_wish, s_q]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (0.4, at(0, 4) - 0.05, "c1", "NEW YEAR'S EVE ON TV", None),
    (at(0, 6) + 0.2, ST[1] - 0.05, "c1b", "FAN THEORY", None),
    (ST[1] + 0.2, at(1, 3) - 0.05, "c2", "FANS SAY...", None),
    (at(1, 4) + 0.1, ST[2] - 0.05, "c2b", "“HIGH HOPES”", None),
    (ST[2] + 0.2, at(2, 3) - 0.05, "c3", "HER 2026 RECAP", None),
    (at(2, 4) + 0.2, ST[3] - 0.1, "c3b", "FANS NOTICED", None),
    (ST[3] + 0.2, at(3, 2) - 0.05, "c4", "12 ALBUMS SO FAR", None),
    (at(3, 2) + 0.2, ST[4] - 0.1, "c4b", "HER LUCKY NUMBER", None),
    (at(4, 1) + 0.2, at(4, 3) - 0.05, "c5", "ERAS TOUR, DEC 2024", None),
    (at(5, 2) + 0.2, at(5, 4) - 0.05, "c6", "SHE CONFIRMED IT", None),
    (at(5, 4) + 0.2, ST[6] - 0.1, "c7", "ALBUM NO. 12", None),
    (at(6, 2) + 0.2, at(6, 6) - 0.05, "c8", "TAYLOR'S VERSION", None),
    (at(6, 6) + 0.2, ST[7] - 0.1, "c9", "HER LETTER, MAY 2025", None),
    (at(7, 1) + 0.2, at(7, 3) - 0.05, "c10", "AS OF JAN 2", None),
]
r.TEASE = (ST[1], at(5, 2), "WERE FANS EVER RIGHT?")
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
            r.frame(float(s)).save(f"stills/s083_{s}.png")
        sys.exit(0)
    if sys.argv[1] == "chunk":
        sys.exit(chunk(sys.argv[2], int(sys.argv[3]), int(sys.argv[4])))
    n, k = int(round(DUR * FPS)), 4
    cuts = [n * i // k for i in range(k + 1)]
    parts = [f"in/part083_{i}.mp4" for i in range(k)]
    procs = [subprocess.Popen([sys.executable, __file__, "chunk", parts[i], str(cuts[i]), str(cuts[i + 1])]) for i in range(k)]
    assert all([p.wait() == 0 for p in procs]), "a chunk failed"
    open("in/parts083.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
    os.makedirs(os.path.dirname(sys.argv[1]) or ".", exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", "in/parts083.txt", "-i", AUDIO, "-map", "0:v",
                    "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
                    "-movflags", "+faststart", sys.argv[1]], check=True)
    for p in parts + ["in/parts083.txt"]:
        os.remove(p)
