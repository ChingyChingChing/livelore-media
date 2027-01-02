"""Live Lore Short 084 (Bruno Mars' I Just Might: 49 weeks at No. 1 on Billboard's Hot R&B Songs, passing The Weeknd's Blinding
Lights (48); Drake and Don Toliver's Solar Eclipse interrupted it for one week; on the Hot 100 The Weeknd still leads 4-3.)
Reuses render.py and helper art from render033.
Usage: python3 render084.py OUT.mp4 | python3 render084.py stills t1 t2 ...   (full renders run in 4 parallel chunks)
All visuals drawn in code: generic records, chart rows, blocks, eclipse, emoji. No footage, photos, album art, logos or
likenesses; names and titles are plain text. Music: none. Tease bar on. Opening: CONTINUOUS. Ending: QUESTION arm.
Voice: bm_george 1.18.
"""

import json, math, os, random, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, punch, paste_center, T, gradient
from render033 import (emoji, pop, punch_in, sparkle, pill, grid_bg, spotlights, calendar, INK_BG, GOLD_BG, NIGHT_BG, TEAL_BG, COBALT_BG,
                       MAGENTA_BG, SUNSET_BG)

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments084.json"))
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


AMBER_BG = gradient((215, 120, 30), (44, 14, 4))
LILAC = (205, 175, 255)
(E_EYES, E_TROPHY, E_CROWN, E_MIC, E_FIRE, E_SHOCK, E_THINK, E_NOTE) = (
    emoji(ch, 170) for ch in ["\U0001F440", "\U0001F3C6", "\U0001F451", "\U0001F3A4", "\U0001F525", "\U0001F631", "\U0001F914",
                              "\U0001F3B6"])


def layer():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)


def disc(rad, col, lab, rot=0.0):
    """Generic vinyl record."""
    im = Image.new("RGBA", (rad * 2, rad * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([0, 0, rad * 2 - 1, rad * 2 - 1], fill=col + (255,))
    for q in range(6):
        R = rad * (.93 - q * .09)
        d.ellipse([rad - R, rad - R, rad + R, rad + R], outline=tuple(min(255, v + 34) for v in col) + (255,), width=3)
    for s in (0, math.pi):
        a = math.degrees(rot + s)
        d.pieslice([10, 10, rad * 2 - 10, rad * 2 - 10], a, a + 22, fill=(255, 255, 255, 46))
    R = rad * .38
    d.ellipse([rad - R, rad - R, rad + R, rad + R], fill=lab + (255,))
    d.ellipse([rad - 10, rad - 10, rad + 10, rad + 10], fill=(12, 12, 18, 255))
    return im


GOLDV, REDV = (255, 190, 70), (225, 50, 60)


def name(c, key, text, size, x, y, t, col=WHITE):
    paste_center(c, T(("nm", key), text, size, fill=col, stroke=12), x, y, *pop(t))


def slab(d, x0, x1, top, bot, col):
    d.rounded_rectangle([x0, top, x1, bot + 30], 22, fill=col + (255,), outline=(255, 255, 255, 120), width=5)


def s_open(c, t, g):
    """CONTINUOUS opening: sentences 1+2 share the stage and the two records."""
    weeknd, rec, drake, two, beat, by = at(0, 2), at(0, 4), at(0, 5), ST[1], at(1, 1), at(1, 2)
    c2 = Image.new("RGBA", (W, H)); c2.paste(PURPLE_BG); spotlights(c2, g); sparkle(c2, g, 41, 40)
    if t < drake:
        both = t >= weeknd
        q = ease((t - weeknd) / .3) if both else 0
        xb = W / 2 - 250 * q
        paste_center(c2, disc(int(330 - 90 * q), (30, 26, 36), GOLDV, g * 3), xb, 990, 1)
        if both:
            s, a = pop(t - weeknd)
            ang = 24 * ease((t - rec) / .25) if t >= rec else 0
            paste_center(c2, disc(240, (40, 16, 22), REDV, g * 1.5).rotate(-ang), W / 2 + 250, 990 + 120 * ease((t - rec) / .4) * (t >= rec), s, a)
            name(c2, "bm", "BRUNO", 92, xb, 1260, t - weeknd, GOLD)
            name(c2, "wk", "THE WEEKND", 74, W / 2 + 250, 1260, t - weeknd, CORAL)
            paste_center(c2, big(E_CROWN, 200), xb, 700 + 8 * math.sin(g * 6), *pop(t - rec))
        punch(c2, "h1b" if both else "h1", "BRUNO MARS" if not both else "RECORD BROKEN", 510, 130 if not both else 106, t + .3 if not both else t - weeknd,
              color=WHITE, stroke=14)
        if not both:
            paste_center(c2, big(E_MIC, 240).rotate(8 * math.sin(g * 6), resample=Image.BICUBIC), W / 2 + 280, 1180, *pop(t + .2))
    elif t < two:
        punch(c2, "h2", "BUT DRAKE...", 510, 134, t - drake, color=CORAL, stroke=14)
        paste_center(c2, disc(250, (30, 26, 36), GOLDV, g), 300, 1000)
        x = 1180 - 440 * ease((t - drake) / .5)
        paste_center(c2, disc(290, (24, 44, 84), ICY, -g * 4), x, 1000)
        paste_center(c2, big(E_SHOCK, 210), 300, 1000, *pop(t - drake - .2))
        name(c2, "dk", "DRAKE", 110, x, 1000, t - drake)
    else:
        punch(c2, "h3", "49 vs 48", 590, 150, t - two, color=WHITE, stroke=14)
        d = ImageDraw.Draw(c2); p = ease((t - two) / .7)
        slab(d, 190, 490, 1270 - 470 * p, 1270, (236, 160, 40)); slab(d, 590, 890, 1270 - 410 * p, 1270, (190, 40, 54))
        name(c2, "b49", "49", 170, 340, 1080, t - two - .15); name(c2, "b48", "48", 170, 740, 1080, t - two - .15)
        name(c2, "bb", "BRUNO", 66, 340, 1222, t - two - .2); name(c2, "bw", "WEEKND", 62, 740, 1222, t - two - .2)
        if t >= by:
            paste_center(c2, pill2("+1 WEEK", 84, MINT), 740, 760, *pop(t - by))
    k = 1.0 + 0.06 * min(1, t / ST[2])
    b = c2.resize((int(W * k), int(H * k)), Image.BILINEAR)
    ox, oy = (b.width - W) // 2, (b.height - H) // 2
    c.paste(b.crop((ox, oy, ox + W, oy + H)))


def pill2(text, size, col):
    return pill(text, size, col)


def s_song(c, t, g):
    c.paste(AMBER_BG); spotlights(c, g)
    punch(c, "sg", "I JUST MIGHT", 590, 128, t, color=WHITE, stroke=14)
    paste_center(c, disc(310, (30, 26, 36), GOLDV, g * 3), W / 2, 990, *pop(t))
    paste_center(c, big(E_NOTE, 170), 850, 790 + 16 * math.sin(g * 6), *pop(t - .15))


def s_49(c, t, g):
    """A year of weeks: 49 cells fill up."""
    c.paste(GOLD_BG); sparkle(c, g, 42, 60); d = ImageDraw.Draw(c)
    n = int(49 * min(1, .1 + t / 1.1))
    for i in range(49):
        x, y = 176 + (i % 7) * 106, 700 + (i // 7) * 92
        on = i < n
        d.rounded_rectangle([x, y, x + 92, y + 78], 14, fill=(255, 205, 90, 255) if on else (70, 50, 20, 255))
    punch(c, "f9", "49 WEEKS", 590, 150, t, color=WHITE, stroke=14)
    paste_center(c, T(("n49", n), str(n), 330, fill=WHITE, stroke=22), W / 2, 1015)


def chart(c, rows, t, y0=730, hi=0):
    """Generic song chart rows: (text, colour)."""
    d = ImageDraw.Draw(c)
    for i, (tx, col) in enumerate(rows):
        q = ease((t - .1 * i) / .25)
        x = -900 * (1 - q)
        y = y0 + i * 170
        d.rounded_rectangle([110 + x, y, 970 + x, y + 146], 26, fill=col + (255,), outline=(WHITE if i == hi else (120, 124, 150)) + (255,), width=6)
        if q > .3:
            paste_center(c, T(("rk", i), str(i + 1), 100, fill=WHITE, stroke=8), 190 + x, y + 70)
            im = fit(tx, 64, 640)
            paste_center(c, im, 600 + x, y + 72)


GREY = (52, 54, 78)


def s_chart(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, a=22)
    punch(c, "ch", "HOT R&B SONGS", 590, 112, t, color=GOLD, stroke=14)
    chart(c, [("I JUST MIGHT", (214, 130, 30)), ("...", GREY), ("...", GREY)], t)
    paste_center(c, big(E_CROWN, 150), 900, 720 + 8 * math.sin(g * 6), *pop(t - .3))


def s_48(c, t, g):
    c.paste(RED_BG); spotlights(c, g, ((255, 140, 140),) * 3)
    punch(c, "b8", "BLINDING LIGHTS", 590, 104, t, color=WHITE, stroke=14)
    ly, d = layer()     # headlight glow
    for x in (270, 810):
        for k in range(6):
            R = 250 - k * 36
            d.ellipse([x - R, 980 - R, x + R, 980 + R], fill=(255, 220 - k * 4, 160 + k * 15, 40 + k * 22))
    c.alpha_composite(ly)
    paste_center(c, T("n48", "48", 420, fill=WHITE, stroke=24), W / 2, 980, *pop(t))


def s_what(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, a=20)
    punch(c, "wd", "WHAT DID", 590, 130, t, color=WHITE, stroke=14)
    punch(c, "wd2", "DRAKE DO?", 740, 150, t, color=GOLD, stroke=14)
    paste_center(c, big(E_EYES, 380), W / 2, 1040 + 10 * math.sin(g * 8), *pop(t))


def s_team(c, t, g):
    c.paste(COBALT_BG); spotlights(c, g)
    punch(c, "tm", "NEW SONG", 590, 146, t, color=WHITE, stroke=14)
    for i, (x, lb, col) in enumerate(((290, "DRAKE", (24, 44, 84)), (790, "DON TOLIVER", (70, 30, 96)))):
        q = t if i == 0 else t - (at(4, 4) - at(4, 2))
        paste_center(c, disc(225, col, ICY if i == 0 else LILAC, g * (3 if i else -3)), x, 960, *pop(q))
        name(c, lb, lb, 92 if i == 0 else 64, x, 1240, q)
    name(c, "plus", "+", 170, W / 2, 960, t - .1, GOLD)


STARS = [(random.Random(i).randint(0, W), random.Random(i + 900).randint(0, 1500)) for i in range(90)]


def s_eclipse(c, t, g):
    c.paste(gradient((14, 12, 40), (2, 2, 8))); d = ImageDraw.Draw(c)
    for i, (x, y) in enumerate(STARS):
        k = 2 + (i % 3)
        d.ellipse([x - k, y - k, x + k, y + k], fill=(255, 255, 255, 255))
    ly, q = layer()
    for k in range(9):
        R = 430 - k * 22 + 8 * math.sin(g * 5 + k)
        q.ellipse([W / 2 - R, 1000 - R, W / 2 + R, 1000 + R], fill=(255, 150 + k * 8, 40 + k * 12, 26 + k * 10))
    c.alpha_composite(ly); d = ImageDraw.Draw(c)
    d.ellipse([W / 2 - 250, 750, W / 2 + 250, 1250], fill=(255, 226, 130, 255))
    o = 420 * (1 - ease(t / .9))
    d.ellipse([W / 2 - 238 + o, 762 - o * .3, W / 2 + 238 + o, 1238 - o * .3], fill=(10, 9, 24, 255))
    punch(c, "ec", "SOLAR ECLIPSE", 560, 116, t, color=GOLD, stroke=14)


def s_debut(c, t, g):
    c.paste(MAGENTA_BG); grid_bg(c, g, a=20)
    punch(c, "db", "STRAIGHT TO NO. 1", 590, 96, t, color=WHITE, stroke=14)
    chart(c, [("SOLAR ECLIPSE", (40, 80, 160)), ("...", GREY), ("...", GREY)], t)


def s_off(c, t, g):
    c.paste(NIGHT_BG); spotlights(c, g); d = ImageDraw.Draw(c)
    punch(c, "of", "GONE FOR...", 560, 130, t, color=CORAL, stroke=14)
    for i in range(7):      # one week of day tiles
        x, y = W / 2 - 3 * 126 + i * 126, 960
        on = t > .12 * i
        d.rounded_rectangle([x - 56, y - 80, x + 56, y + 80], 18, fill=(CORAL if on else (50, 52, 70)) + (255,))
        paste_center(c, T(("dy", i), "MTWTFSS"[i], 74, fill=WHITE, stroke=6), x, y)
    if t >= at(5, 2) - ST[5]:
        name(c, "1w", "1 WEEK", 170, W / 2, 1190, t - (at(5, 2) - ST[5]), GOLD)


def s_back(c, t, g):
    c.paste(TEAL_BG); sparkle(c, g, 43, 60)
    punch(c, "bk", "BACK ON TOP", 590, 124, t, color=MINT, stroke=14)
    chart(c, [("I JUST MIGHT", (214, 130, 30)), ("...", GREY), ("...", GREY)], t)
    paste_center(c, big(E_CROWN, 150), 900, 720 + 8 * math.sin(g * 6), *pop(t - .3))


def s_savage(c, t, g):
    c.paste(AMBER_BG); spotlights(c, g)
    punch(c, "sv", "SAVAGE", 590, 190, t, color=WHITE, stroke=16)
    for i, (x, y, s) in enumerate(((540, 980, 430), (190, 1080, 210), (890, 1080, 210))):
        paste_center(c, big(E_FIRE, s), x, y + 14 * math.sin(g * 9 + i), *pop(t - .06 * i))


def s_twist(c, t, g):
    c.paste(PURPLE_BG); ly, d = layer()
    for k in range(12):
        a = k * math.tau / 12 + g * .5
        d.polygon([(540, 960), (540 + math.cos(a) * 1400, 960 + math.sin(a) * 1400),
                   (540 + math.cos(a + .26) * 1400, 960 + math.sin(a + .26) * 1400)], fill=(205, 175, 255, 40))
    c.alpha_composite(ly)
    punch(c, "tw", "PLOT", 820, 220, t, color=WHITE, stroke=18)
    punch(c, "tw2", "TWIST", 1040, 220, max(0, t - .1), color=GOLD, stroke=18)


def s_hot(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, a=22)
    punch(c, "ht", "THE MAIN CHART", 590, 108, t, color=WHITE, stroke=14)
    if t >= at(6, 4) - at(6, 2):
        name(c, "h100", "HOT", 210, W / 2, 860, t - (at(6, 4) - at(6, 2)), CORAL)
        name(c, "h101", "100", 330, W / 2, 1120, t - (at(6, 4) - at(6, 2)))
    else:
        d = ImageDraw.Draw(c)
        for i in range(7):
            hh = 120 + i * 62 * ease(t / .4) + 16 * math.sin(g * 5 + i)
            d.rounded_rectangle([170 + i * 108, 1290 - hh, 254 + i * 108, 1290], 14, fill=(ICY if i < 6 else GOLD) + (255,))


def s_wins(c, t, g):
    c.paste(RED_BG); spotlights(c, g, ((255, 160, 160),) * 3); sparkle(c, g, 44, 60)
    punch(c, "wi", "THE WEEKND", 560, 132, t, color=WHITE, stroke=14)
    paste_center(c, big(E_TROPHY, 480).rotate(5 * math.sin(g * 5), resample=Image.BICUBIC), W / 2, 980, *pop(t))


def s_43(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, a=18); d = ImageDraw.Draw(c)
    punch(c, "wk1", "WEEKS AT NO. 1", 560, 106, t, color=WHITE, stroke=14)
    br = at(7, 4) - ST[7]
    for i, (x, n, lb, col, t0) in enumerate(((330, 4, "WEEKND", (200, 44, 58), 0), (750, 3, "BRUNO", (236, 160, 40), br))):
        for k in range(n):
            q = t - t0 - .12 * k
            if q > 0:
                y = 1210 - k * 138 - 60 * (1 - ease(q / .2))
                d.rounded_rectangle([x - 150, y - 122, x + 150, y], 20, fill=col + (255,), outline=(255, 255, 255, 130), width=5)
                paste_center(c, T(("sk", k), str(k + 1), 84, fill=WHITE, stroke=8), x, y - 62)
        if t > t0:
            name(c, "s" + lb, lb, 76, x, 1275, t - t0)


def s_again(c, t, g):
    c.paste(TEAL_BG); sparkle(c, g, 45, 60)
    punch(c, "ag", "1 WEEK. AGAIN.", 560, 102, t, color=GOLD, stroke=14)
    for i, (y, lb, col) in enumerate(((820, "R&B: BRUNO +1", GOLDV), (1060, "HOT 100: WEEKND +1", CORAL))):
        im = pill(lb, 76, col)
        if im.width > 940:
            im = im.resize((940, int(im.height * 940 / im.width)), Image.LANCZOS)
        paste_center(c, im, W / 2, y, *pop(t - .2 * i))


HALF = Image.new("L", (W, H), 0)
ImageDraw.Draw(HALF).polygon([(W / 2 + 60, 0), (W, 0), (W, H), (W / 2 - 60, H)], fill=255)
QA, QB = gradient((200, 130, 30), (34, 16, 4)), gradient((150, 28, 40), (24, 4, 10))


def s_q(c, t, g):
    c.paste(QA); c.paste(QB, (0, 0), HALF)
    punch(c, "qq", "WHO WINS?", 560, 156, t, color=WHITE, stroke=16)
    for i, (x, lb, lab) in enumerate(((270, "BRUNO", GOLDV), (810, "WEEKND", REDV))):
        q = t - (at(8, 2 + 2 * i) - ST[8])
        if q > 0:
            paste_center(c, disc(215, (26, 22, 32), lab, g * 3), x, 940, *pop(q))
            name(c, "q" + lb, lb, 92, x, 1230, q)
    if t < at(8, 2) - ST[8]:
        paste_center(c, big(E_THINK, 340).rotate(8 * math.sin(g * 7), resample=Image.BICUBIC), W / 2, 960, *pop(t))
    paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - .4) / .3))


# CONTINUOUS opening: sentences 1+2 share s_open, first cut at ST[2].
B = [0.0, ST[2], at(2, 2), at(2, 4), ST[3], ST[4], at(4, 2), at(4, 6), at(4, 7), ST[5], at(5, 4), at(5, 7), ST[6], at(6, 2), at(6, 5),
     ST[7], at(7, 6), ST[8], DUR + 0.1]
FNS = [s_open, s_song, punch_in(s_49), s_chart, punch_in(s_48), s_what, s_team, punch_in(s_eclipse), s_debut, s_off, s_back,
       punch_in(s_savage), s_twist, s_hot, punch_in(s_wins), s_43, punch_in(s_again), s_q]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (0.4, at(0, 2) - 0.05, "c1", "I JUST MIGHT", None),
    (at(0, 2) + 0.2, at(0, 5) - 0.05, "c1b", "R&B CHART RECORD", None),
    (at(0, 5) + 0.2, ST[1] - 0.05, "c1c", "1 BIG PROBLEM", None),
    (ST[1] + 0.2, ST[2] - 0.05, "c2", "WEEKS AT NO. 1", None),
    (at(2, 2) + 0.2, at(2, 4) - 0.05, "c3", "NEW RECORD", None),
    (at(2, 4) + 0.2, ST[3] - 0.1, "c3b", "CHART DATED JAN 2", None),
    (ST[3] + 0.2, ST[4] - 0.1, "c4", "OLD RECORD, 2020-21", None),
    (at(4, 2) + 0.2, at(4, 6) - 0.05, "c5", "OCTOBER 2026", None),
    (at(4, 7) + 0.1, ST[5] - 0.05, "c5b", "CHART DATED OCT 17", None),
    (ST[5] + 0.2, at(5, 4) - 0.05, "c6", "OFF THE TOP", None),
    (at(5, 4) + 0.2, at(5, 7) - 0.05, "c6b", "THE VERY NEXT CHART", None),
    (at(6, 5) + 0.2, ST[7] - 0.1, "c7", "STILL WINS HERE", None),
    (ST[7] + 0.2, at(7, 6) - 0.05, "c8", "BILLBOARD HOT 100", None),
]
r.TEASE = (ST[1], at(4, 2), "WHAT DID DRAKE DO?")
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
            r.frame(float(s)).save(f"stills/s084_{s}.png")
        sys.exit(0)
    if sys.argv[1] == "chunk":
        sys.exit(chunk(sys.argv[2], int(sys.argv[3]), int(sys.argv[4])))
    n, k = int(round(DUR * FPS)), 4
    cuts = [n * i // k for i in range(k + 1)]
    parts = [f"in/part084_{i}.mp4" for i in range(k)]
    procs = [subprocess.Popen([sys.executable, __file__, "chunk", parts[i], str(cuts[i]), str(cuts[i + 1])]) for i in range(k)]
    assert all([p.wait() == 0 for p in procs]), "a chunk failed"
    open("in/parts084.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
    os.makedirs(os.path.dirname(sys.argv[1]) or ".", exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", "in/parts084.txt", "-i", AUDIO, "-map", "0:v",
                    "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
                    "-movflags", "+faststart", sys.argv[1]], check=True)
    for p in parts + ["in/parts084.txt"]:
        os.remove(p)
