"""Live Lore Short 082 (Spider-Man: Brand New Day was 2026's biggest movie, but Zendaya is in the year's top 2 and in 4 movies with
~$4.8B combined; Tom Holland is in both of the top 2 as well.) Reuses render.py and helper art from render033.
Usage: python3 render082.py OUT.mp4 | python3 render082.py stills t1 t2 ...   (full renders run in 4 parallel chunks)
All visuals drawn in code: generic web, podium, ancient ship, temple, dunes, tickets, bars, emoji. No footage, posters, photos,
logos, costumes or likenesses; names are plain text. Music: none. Tease bar on. Opening: CONTINUOUS. Ending: FOLLOW arm.
Voice: bm_george 1.18.
"""

import json, math, os, random, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, punch, paste_center, T, gradient
from render033 import (emoji, pop, punch_in, sparkle, grid_bg, spotlights, INK_BG, GOLD_BG, NIGHT_BG, TEAL_BG, COBALT_BG,
                       MAGENTA_BG, SUNSET_BG)

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments082.json"))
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


(E_CROWN, E_TROPHY, E_OWL, E_BOLT, E_MASK, E_THINK, E_SUN, E_MOON, E_FIRE, E_POP, E_SPIDER) = (
    emoji(ch, 170) for ch in ["\U0001F451", "\U0001F3C6", "\U0001F989", "\u26A1", "\U0001F3AD", "\U0001F914", "\U0001F31E",
                              "\U0001F31B", "\U0001F525", "\U0001F37F", "\U0001F577"])


def web(d, cx, cy, rad, g=0, a=90, spokes=14, rings=7, w=4):
    """Generic spider web."""
    for k in range(spokes):
        t = k * math.tau / spokes + .1
        d.line([(cx, cy), (cx + math.cos(t) * rad, cy + math.sin(t) * rad)], fill=(255, 255, 255, a), width=w)
    for q in range(1, rings + 1):
        R = rad * q / rings * (1 + .015 * math.sin(g * 4 + q))
        pts = []
        for k in range(spokes):
            t0, t1 = k * math.tau / spokes + .1, (k + 1) * math.tau / spokes + .1
            for m in range(5):
                u = m / 4
                x = math.cos(t0) * (1 - u) + math.cos(t1) * u
                y = math.sin(t0) * (1 - u) + math.sin(t1) * u
                s = R * (1 - .10 * math.sin(u * math.pi))
                pts.append((cx + x * s, cy + y * s))
        d.line(pts + [pts[0]], fill=(255, 255, 255, a), width=w)


def layer():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)


def ticket(title, sub, col, w=400, h=230):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 28, fill=col + (255,), outline=(255, 255, 255, 255), width=6)
    for y in (0, h):
        d.ellipse([w * .74 - 20, y - 20, w * .74 + 20, y + 20], fill=(0, 0, 0, 0))
    for y in range(34, h - 30, 26):
        d.line([(w * .74, y), (w * .74, y + 13)], fill=(255, 255, 255, 190), width=5)
    a = fit(title, 60, int(w * .62)); im.alpha_composite(a, (26, 70 - a.height // 2))
    b = fit(sub, 74, int(w * .62), (255, 236, 150)); im.alpha_composite(b, (26, 155 - b.height // 2))
    return im


C1, C2, C3, C4 = (200, 40, 50), (30, 110, 170), (200, 110, 40), (150, 60, 140)
TK = [ticket("SPIDER-MAN", "$2.5B+", C1), ticket("ODYSSEY", "$1.8B", C2), ticket("DUNE 3", "$340M+", C3), ticket("THE DRAMA", "$100M+", C4)]
TQ = ticket("MOVIE", "???", (70, 74, 100))
POS = [(300, 800), (780, 800), (300, 1080), (780, 1080)]


def podium(c, t1, t2, g, names):
    d = ImageDraw.Draw(c)
    for x, h, lab, col, q in ((540, 330, "1", (236, 180, 50), t1), (250, 230, "2", (170, 180, 205), t2), (830, 150, "3", (176, 112, 66), t2)):
        hh = h * ease(q / .35)
        if hh < 4:
            continue
        d.rounded_rectangle([x - 142, 1330 - hh, x + 142, 1360], 18, fill=col + (255,))
        if hh > h * .8:
            paste_center(c, T(("pd", lab), lab, 130, fill=(30, 26, 40)), x, 1330 - hh + 90)
        if names.get(lab):
            paste_center(c, NAME[names[lab]], x, 1330 - hh - 60 + 6 * math.sin(g * 5 + x), *pop(q - .25))


def tag(text, col, w=280):
    tx = fit(text, 58, w - 30, (20, 18, 30))
    im = Image.new("RGBA", (w, 92), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle([0, 0, w - 1, 91], 24, fill=col + (255,))
    im.alpha_composite(tx, ((w - tx.width) // 2, (92 - tx.height) // 2))
    return im


NAME = {"S": tag("SPIDER-MAN", (255, 255, 255)), "Z": tag("ZENDAYA", (255, 214, 90))}


def s_open(c, t, g):
    """CONTINUOUS opening: sentences 1+2 share the red web backdrop and podium."""
    but, zen, two, half = at(0, 4), at(0, 6), ST[1], at(1, 4)
    c2 = Image.new("RGBA", (W, H)); c2.paste(RED_BG)
    ly, d = layer(); web(d, W / 2, 900, 1150, g, 62); c2.alpha_composite(ly)
    if t < half:
        podium(c2, t + .4, t - .1, g, {"1": "S"} if t < zen else ({"1": "Z"} if t < two else {"1": "Z", "2": "Z"}))
    if t < at(0, 2):
        punch(c2, "h1", "SPIDER-MAN", 520, 140, t + .3, color=WHITE, stroke=14)
    elif t < but:
        punch(c2, "h1b", "#1 OF 2026", 520, 146, t - at(0, 2), color=GOLD, stroke=14)
    elif t < zen:
        punch(c2, "h2", "BUT WAIT...", 520, 140, t - but, color=CORAL, stroke=14)
    elif t < two:
        punch(c2, "h3", "ZENDAYA?!", 520, 156, t - zen, color=GOLD, stroke=14)
        paste_center(c2, big(E_CROWN, 190), W / 2, 770, *pop(t - zen - .1))
    elif t < half:
        punch(c2, "h4", "TOP 2? BOTH.", 600, 122, t - two, color=WHITE, stroke=14)
    else:
        punch(c2, "h5", "ONLY HALF", 600, 140, t - half, color=MINT, stroke=14)
        for i, (x, y) in enumerate(POS):
            paste_center(c2, TK_BLANK[i], x, y + 20 + 6 * math.sin(g * 4 + i), *pop(t - half - .08 * i))
    k = 1.0 + 0.06 * min(1, t / ST[2])
    b = c2.resize((int(W * k), int(H * k)), Image.BILINEAR)
    ox, oy = (b.width - W) // 2, (b.height - H) // 2
    c.paste(b.crop((ox, oy, ox + W, oy + H)))


TK_BLANK = [ticket("SPIDER-MAN", "TOP 2", C1), ticket("ODYSSEY", "TOP 2", C2), TQ, TQ]


def s_no1(c, t, g):
    c.paste(COBALT_BG)
    ly, d = layer(); web(d, W / 2, 980, 560 * (.7 + .3 * ease(t / .4)), g, 200, w=6); c.alpha_composite(ly)
    y = 980 + 30 * math.sin(g * 3)
    ImageDraw.Draw(c).line([(W / 2, 540), (W / 2, y - 100)], fill=WHITE + (255,), width=7)
    paste_center(c, big(E_SPIDER, 300), W / 2, y, *pop(t))
    punch(c, "n1", "NO. 1", 600, 190, t, color=GOLD, stroke=16)


def money(c, t, g, val, lab, col, bg, key):
    c.paste(bg); spotlights(c, g); sparkle(c, g, 82, 50)
    v = val * ease(t / .7)
    im = r.text_img(f"${v:.1f}B", 300, fill=col, stroke=18)
    paste_center(c, im, W / 2, 900, min(1, 960 / im.width) * pop(t)[0], pop(t)[1])
    paste_center(c, T(key, lab, 84, fill=WHITE, stroke=12), W / 2, 1150, *pop(t - .15))


def s_25(c, t, g):
    money(c, t, g, 2.5, "AND A BIT MORE", GOLD, RED_BG, "m1")


def s_18(c, t, g):
    money(c, t, g, 1.8, "FOR A GREEK MYTH", ICY, NIGHT_BG, "m2")


def s_ship(c, t, g):
    c.paste(SEA_BG)
    d = ImageDraw.Draw(c)
    d.ellipse([700, 640, 920, 860], fill=(255, 226, 150, 255))
    x, y, a = W / 2 - 60 + 40 * ease(t / 1.5), 1040 + 14 * math.sin(g * 3), 4 * math.sin(g * 2.4)
    im = Image.new("RGBA", (760, 620), (0, 0, 0, 0)); q = ImageDraw.Draw(im)
    q.rectangle([372, 40, 390, 470], fill=(92, 56, 30, 255))
    q.polygon([(180, 90), (580, 90), (610, 330), (150, 330)], fill=(244, 232, 200, 255))
    for k in range(3):
        q.polygon([(230 + k * 120, 90), (290 + k * 120, 90), (296 + k * 124, 330), (222 + k * 124, 330)], fill=(190, 60, 50, 255))
    q.polygon([(60, 400), (110, 440), (650, 440), (720, 330), (745, 345), (690, 560), (130, 560)], fill=(120, 70, 36, 255))
    for k in range(7):
        q.ellipse([150 + k * 72, 462, 200 + k * 72, 512], fill=(230, 180, 70, 255), outline=(70, 36, 18, 255), width=5)
        q.line([(176 + k * 72, 510), (140 + k * 72 + 22 * math.sin(g * 6), 616)], fill=(84, 48, 24, 255), width=9)
    paste_center(c, im.rotate(a, resample=Image.BICUBIC), x, y)
    for row in range(4):
        pts = [(u, 1270 + row * 90 + 22 * math.sin(u / 90 + g * (3 - row * .3) + row * 2)) for u in range(0, W + 31, 30)]
        d.polygon(pts + [(W, H), (0, H)], fill=(20 - row * 4, 90 - row * 18, 150 - row * 28, 255))
    punch(c, "n2", "NO. 2", 600, 180, t, color=GOLD, stroke=16)


def s_goddess(c, t, g):
    c.paste(PURPLE_BG); spotlights(c, g, ((255, 230, 150), (255, 210, 120), (255, 240, 200))); sparkle(c, g, 83, 50)
    d = ImageDraw.Draw(c)
    M = (236, 230, 214, 255)
    d.polygon([(150, 860), (540, 690), (930, 860)], fill=M); d.rectangle([150, 866, 930, 906], fill=(214, 206, 188, 255))
    for k in range(5):
        x = 200 + k * 170
        d.rectangle([x - 38, 906, x + 38, 1290], fill=M)
        for u in (-18, 0, 18):
            d.line([(x + u, 920), (x + u, 1280)], fill=(196, 186, 166, 255), width=5)
    d.rectangle([120, 1290, 960, 1340], fill=(214, 206, 188, 255))
    paste_center(c, big(E_OWL, 330), W / 2, 1100 + 8 * math.sin(g * 5), *pop(t - .1))
    punch(c, "gd", "A GODDESS", 590, 150, t, color=GOLD, stroke=16)


def s_dune(c, t, g):
    c.paste(SAND_BG)
    d = ImageDraw.Draw(c)
    d.ellipse([650, 720, 890, 960], fill=(255, 236, 180, 255))
    for row, col in enumerate(((206, 120, 58), (170, 88, 44), (120, 56, 36))):
        pts = [(u, 1030 + row * 130 + 80 * math.sin(u / 260 + row * 1.9 + g * .25)) for u in range(0, W + 31, 30)]
        d.polygon(pts + [(W, H), (0, H)], fill=col + (255,))
    punch(c, "du", "+ $340M", 620, 180, t, color=WHITE, stroke=16)


def s_drama(c, t, g):
    c.paste(MAGENTA_BG); spotlights(c, g)
    for x, col in ((0, (150, 20, 40)), (W - 190, (150, 20, 40))):
        ImageDraw.Draw(c).rectangle([x, 0, x + 190, H], fill=col + (255,))
        for k in range(4):
            ImageDraw.Draw(c).line([(x + 24 + k * 46, 0), (x + 24 + k * 46 + 10 * math.sin(g * 3 + k), H)], fill=(104, 10, 28, 255), width=12)
    paste_center(c, big(E_MASK, 460).rotate(8 * math.sin(g * 6), resample=Image.BICUBIC), W / 2, 990, *pop(t))
    punch(c, "dr", "+ $100M", 620, 170, t, color=GOLD, stroke=16)


def s_total(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, a=22)
    punch(c, "to", "4 MOVIES", 590, 150, t, color=WHITE, stroke=14)
    for i, (x, y) in enumerate(POS):
        paste_center(c, TK[i], x, y + 20 + 6 * math.sin(g * 4 + i), *pop(t - .12 * i))


def s_48(c, t, g):
    ate = at(5, 4) - at(5, 2)
    c.paste(GOLD_BG); spotlights(c, g); sparkle(c, g, 84, 70)
    im = r.text_img(f"${4.8 * ease(t / .8):.1f}B", 330, fill=GOLD, stroke=18)
    paste_center(c, im, W / 2, 860, min(1, 980 / im.width) * pop(t)[0], pop(t)[1])
    if t < ate:
        paste_center(c, T("iy", "IN ONE YEAR", 104, fill=WHITE, stroke=12), W / 2, 1130, *pop(t - .2))
    else:
        punch(c, "sa", "SHE ATE", 1130, 150, t - ate, color=MINT, stroke=14)
        paste_center(c, big(E_CROWN, 230), W / 2, 590, *pop(t - ate))


def s_catch(c, t, g):
    c.paste(NIGHT_BG); spotlights(c, g, ((255, 120, 110), (255, 120, 110), (255, 120, 110)))
    punch(c, "ca", "THE CATCH", 600, 150, t, color=CORAL, stroke=14)
    paste_center(c, big(E_THINK, 420).rotate(8 * math.sin(g * 8), resample=Image.BICUBIC), W / 2, 980, *pop(t))


TH = tag("TOM HOLLAND", (150, 215, 255), 400)
ZN = tag("ZENDAYA", (255, 214, 90), 400)


def s_tom(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, a=20)
    punch(c, "tm", "HIM TOO", 590, 160, t, color=ICY, stroke=14)
    for i, x in enumerate((285, 795)):
        q = t - .15 * i
        paste_center(c, TK[i], x, 800, 1.12 * pop(q)[0], pop(q)[1])
        paste_center(c, ZN, x, 1010, *pop(q - .15))
        paste_center(c, TH, x, 1130, *pop(t - (at(6, 2) - at(6, 1)) - .15 * i))


def s_race(c, t, g):
    c.paste(SUNSET_BG); grid_bg(c, g, (255, 200, 160), 16)
    punch(c, "ra", "2ND PLACE?", 590, 142, t, color=WHITE, stroke=14)
    d = ImageDraw.Draw(c)
    for y, lab, val, num, col in ((740, "THE ODYSSEY", 1.81, "$1.81B", (60, 150, 230)), (1030, "AVENGERS: DOOMSDAY", 1.68, "$1.68B", (60, 190, 110))):
        d.rounded_rectangle([90, y + 70, 990, y + 200], 30, fill=(40, 12, 24, 255))
        x1 = 90 + 900 * val / 1.95 * max(.12, ease(t / 1.1))
        d.rounded_rectangle([90, y + 70, x1, y + 200], 30, fill=col + (255,))
        l = T(("rl", lab), lab, 60, fill=WHITE, stroke=8); paste_center(c, l, 90 + l.width / 2, y + 28)
        paste_center(c, T(("rn", num), num, 88, fill=WHITE, stroke=10), 300, y + 135)
    fx = 90 + 900 * 1.68 / 1.95 * max(.12, ease(t / 1.1))
    paste_center(c, big(E_FIRE, 130 + int(10 * math.sin(g * 14))), fx + 20, 1160)


HALF = Image.new("L", (W, H), 0)
ImageDraw.Draw(HALF).polygon([(W / 2 + 60, 0), (W, 0), (W, H), (W / 2 - 60, H)], fill=255)
QA, QB = gradient((200, 140, 30), (34, 16, 4)), gradient((30, 100, 170), (4, 12, 34))


def s_q(c, t, g):
    c.paste(QA); c.paste(QB, (0, 0), HALF)
    punch(c, "qq", "WHO WON?", 600, 160, t, color=WHITE, stroke=16)
    for i, (x, nm, n, lb) in enumerate(((270, "ZENDAYA", "4", "MOVIES"), (810, "TOM", "2", "OF THE TOP 2"))):
        q = t - (at(8, 2 + i) - ST[8])
        if q > 0:
            paste_center(c, T(("qn", nm), nm, 98, fill=WHITE, stroke=12), x, 820, *pop(q))
            paste_center(c, T(("qm", nm), n, 300, fill=GOLD, stroke=16), x, 1030, *pop(q - .1))
            paste_center(c, T(("qt", nm), lb, 64, fill=WHITE, stroke=10), x, 1230, *pop(q - .2))
    paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - .4) / .3))


def s_outro(c, t, g):
    c.paste(r.NIGHT); sparkle(c, g, 81, 40)
    punch(c, "fo1", "FOLLOW", 660, 170, t, color=GOLD, stroke=12)
    if t > at(9, 1) - ST[9]:
        punch(c, "fo2", "2 STORIES A DAY", 840, 96, t - at(9, 1) + ST[9], color=WHITE, stroke=12)
    paste_center(c, big(E_SUN, 200), 370, 1120, *pop(t - at(9, 3) + ST[9]))
    paste_center(c, big(E_MOON, 190), 710, 1120, *pop(t - at(9, 4) + ST[9]))
    paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


# CONTINUOUS opening: sentences 1+2 share s_open, first cut at ST[2].
B = [0.0, ST[2], at(2, 3), ST[3], at(3, 2), at(3, 3), ST[4], at(4, 3), ST[5], at(5, 2), ST[6], at(6, 1), ST[7], ST[8], ST[9], DUR + 0.1]
FNS = [s_open, s_no1, punch_in(s_25), s_ship, punch_in(s_18), s_goddess, punch_in(s_dune), s_drama, punch_in(s_total), s_48, s_catch,
       punch_in(s_tom), s_race, s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (0.4, at(0, 4) - 0.05, "c1", "WORLDWIDE BOX OFFICE", None),
    (at(0, 6) + 0.2, ST[1] - 0.05, "c1b", "THE REAL WINNER", None),
    (ST[1] + 0.2, at(1, 4) - 0.05, "c2", "NO. 1 AND NO. 2", None),
    (at(1, 4) + 0.2, ST[2] - 0.1, "c2b", "2 MORE TO GO", None),
    (ST[2] + 0.2, at(2, 3) - 0.05, "c3", "BRAND NEW DAY", None),
    (at(2, 3) + 0.2, ST[3] - 0.1, "c3b", "WORLDWIDE", None),
    (ST[3] + 0.2, at(3, 2) - 0.05, "c4", "THE ODYSSEY", None),
    (at(3, 3) + 0.2, ST[4] - 0.1, "c5", "SHE PLAYS ATHENA", None),
    (ST[4] + 0.2, at(4, 3) - 0.05, "c6", "DUNE 3: FIRST 10 DAYS", None),
    (at(4, 3) + 0.2, ST[5] - 0.1, "c7", "THE DRAMA", None),
    (at(5, 2) + 0.2, ST[6] - 0.1, "c8", "4 MOVIES ADDED UP", None),
    (at(6, 1) + 0.2, ST[7] - 0.1, "c9", "SAME TOP 2", None),
    (ST[7] + 0.2, ST[8] - 0.1, "c10", "TOTALS AS OF DEC 30", None),
]
r.TEASE = (ST[1], at(5, 2), "HOW MUCH IN TOTAL?")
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
            r.frame(float(s)).save(f"stills/s082_{s}.png")
        sys.exit(0)
    if sys.argv[1] == "chunk":
        sys.exit(chunk(sys.argv[2], int(sys.argv[3]), int(sys.argv[4])))
    n, k = int(round(DUR * FPS)), 4
    cuts = [n * i // k for i in range(k + 1)]
    parts = [f"in/part082_{i}.mp4" for i in range(k)]
    procs = [subprocess.Popen([sys.executable, __file__, "chunk", parts[i], str(cuts[i]), str(cuts[i + 1])]) for i in range(k)]
    assert all([p.wait() == 0 for p in procs]), "a chunk failed"
    open("in/parts082.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
    os.makedirs(os.path.dirname(sys.argv[1]) or ".", exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", "in/parts082.txt", "-i", AUDIO, "-map", "0:v",
                    "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
                    "-movflags", "+faststart", sys.argv[1]], check=True)
    for p in parts + ["in/parts082.txt"]:
        os.remove(p)
