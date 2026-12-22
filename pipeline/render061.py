"""Live Lore Short 061 (Emily in Paris: the sixth and final season reaches Netflix Dec 24 2026, 10 episodes, Greece and
Monaco; French critics slammed the show's cliches in 2020; President Macron told Variety in Oct 2024 "we will fight
hard" when it headed to Rome, Rome's mayor answered; Brigitte Macron cameo in season 4; CNC study on tourism.)
Reuses render.py and helper art from render033.
Usage: python3 render061.py OUT.mp4 [start end] | python3 render061.py stills t1 t2 ...
All visuals drawn in code: a generic iron-tower skyline, faceless figures, a beret, a TV, a letter, a scale, flags and
emoji. No show footage, logos, posters, photos or likenesses; names are text.
Music: none. Tease bar on. Opening cut test: 61 mod 4 = 1 -> CONTINUOUS. Voice: bm_george 1.18 (mod 4 = 1).
"""

import json, math, random, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, punch, paste_center, T, gradient
from render033 import (emoji, stamp, pop, punch_in, sparkle, grid_bg, calendar, counter, spotlights, paper, person,
                       RED, DARK, INK_BG, GOLD_BG, NIGHT_BG, TEAL_BG, COBALT_BG, MAGENTA_BG, PINK_BG, SEA_BG,
                       SUNSET_BG)

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments061.json"))
ST = [s[0] for s in SEG]
DUSK_BG = gradient((90, 60, 150), (250, 140, 130))
WINE_BG = gradient((130, 20, 50), (18, 2, 8))
PINK = (255, 150, 200)
SOFT_RED = (255, 130, 130)
E_CROI, E_BAG, E_WINE, E_FR, E_IT, E_GR, E_MC, E_GLOVE, E_SELFIE, E_TEMPLE, E_HEART, E_PLANE, E_CASE, E_TICKET, E_TOMATO = (
    emoji(ch, 150) for ch in ["🥐", "🥖", "🍷", "🇫🇷", "🇮🇹", "🇬🇷", "🇲🇨", "🥊", "🤳", "🏛️", "💔", "✈️", "🧳", "🎟️", "🍅"])


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


def big(im, s):
    return im.resize((s, int(im.height * s / im.width)), Image.LANCZOS)


def floaty(c, im, x, y, g, k, t, amp=14):
    paste_center(c, im, x + amp * math.sin(g * 3 + k), y + amp * math.cos(g * 2.5 + k * 1.3), *pop(t))


def iron_tower(h=900, col=(28, 20, 50)):
    """Generic lattice tower: curved legs, three decks, cross-bracing."""
    w = int(h * 0.5)
    im = Image.new("RGBA", (w * 2, h * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cx, S = w, 2

    def half(y):  # half-width at height fraction y (0 top, 1 bottom)
        return (0.012 + 0.23 * y ** 2.6 + 0.035 * y) * h

    def inner(y):
        return max(0.0, half(y) - (0.016 + 0.052 * y) * h)
    n = 60
    for side in (-1, 1):
        pts = [(cx + side * half(i / n) * S * 0.95, (0.06 + 0.94 * i / n) * h * S) for i in range(n + 1)]
        ins = [(cx + side * (inner(i / n) if i / n > 0.45 else 0) * S * 0.95, (0.06 + 0.94 * i / n) * h * S)
               for i in range(n, -1, -1)]
        d.polygon(pts + ins, fill=col + (255,))
    d.line([(cx, 0), (cx, 0.1 * h * S)], fill=col + (255,), width=10)
    for y, ex in ((0.30, 0.012), (0.60, 0.022), (0.80, 0.028)):
        hw = (half(y) + ex * h) * S * 0.95
        yy = (0.06 + 0.94 * y) * h * S
        d.rectangle([cx - hw, yy - 12, cx + hw, yy + 14], fill=col + (255,))
    ya = (0.06 + 0.94 * 0.80) * h * S  # arch under the first deck
    aw = inner(0.92) * S * 0.95
    d.arc([cx - aw, ya + 10, cx + aw, ya + 10 + 2 * aw], 180, 360, fill=col + (255,), width=16)
    return im.resize((w, h), Image.LANCZOS)


TOWER = iron_tower(900)
TOWER_LIT = iron_tower(700, (255, 205, 110))


def roofs(c, col=(20, 14, 38), base=1560, seed=4):
    d = ImageDraw.Draw(c)
    rnd = random.Random(seed)
    x = -20
    while x < W:
        w, h = rnd.randint(110, 190), rnd.randint(110, 230)
        y = base - h
        d.rectangle([x, y, x + w, H], fill=col)
        d.polygon([(x - 6, y), (x + 18, y - 60), (x + w - 18, y - 60), (x + w + 6, y)], fill=col)
        d.rectangle([x + w * 0.65, y - 110, x + w * 0.65 + 24, y - 50], fill=col)
        for k in range(2):
            wx = x + 24 + k * (w * 0.45)
            d.rectangle([wx, y + 34, wx + 26, y + 78], fill=(255, 205, 120))
        x += w


def beret_girl(h=440, col=(235, 60, 120)):
    """Faceless figure in a beret (generic, no likeness)."""
    p = person(col, h)
    im = Image.new("RGBA", (p.width + 80, h + 50), (0, 0, 0, 0))
    im.alpha_composite(p, (40, 50))
    d = ImageDraw.Draw(im)
    cx, w = im.width / 2, p.width
    d.ellipse([cx - w * .22, 56, cx + w * .22, 56 + w * .44], fill=(250, 205, 175, 255))
    d.ellipse([cx - w * .36, 24, cx + w * .30, 24 + w * .26], fill=(200, 25, 45, 255))
    d.rectangle([cx - w * .04, 10, cx - w * .01, 30], fill=(200, 25, 45, 255))
    return im


def suit(h=460, tie=(40, 70, 200)):
    """Faceless figure in a dark suit (generic, no likeness)."""
    im = person((30, 34, 56), h)
    d = ImageDraw.Draw(im)
    w = im.width
    d.ellipse([w * .28, 6, w * .72, 6 + w * .44], fill=(250, 205, 175, 255))
    d.polygon([(w * .34, h * .36), (w * .66, h * .36), (w * .5, h * .62)], fill=(245, 245, 250, 255))
    d.polygon([(w * .46, h * .37), (w * .54, h * .37), (w * .57, h * .56), (w * .5, h * .62), (w * .43, h * .56)],
              fill=tie + (255,))
    return im


def bubble(text, col=WHITE, w=700, h=230, size=84, tail=-1):
    im = Image.new("RGBA", (w, h + 60), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h], 50, fill=col + (255,))
    x = w * (0.3 if tail < 0 else 0.7)
    d.polygon([(x - 30, h - 4), (x + 40, h - 4), (x + tail * 50, h + 56)], fill=col + (255,))
    tx = r.text_img(text, size, fill=DARK, weight="Black")
    if tx.width > w - 60:
        tx = tx.resize((w - 60, int(tx.height * (w - 60) / tx.width)))
    im.alpha_composite(tx, ((w - tx.width) // 2, (h - tx.height) // 2))
    return im


EMILY, SUIT, MAYOR = beret_girl(), suit(), suit(460, (190, 30, 40))
LADY = person((70, 110, 200), 440)
ImageDraw.Draw(LADY).ellipse([LADY.width * .28, 6, LADY.width * .72, 6 + LADY.width * .44], fill=(250, 205, 175, 255))
LETTER = paper([(None, 0), ("I QUIT", 130), (None, 0)], 520, 600, "DEAR BOSS,")
B_FIGHT = bubble("“WE WILL FIGHT HARD”", WHITE, 860, 210, 84)
B_CHOOSE = bubble("LET HER CHOOSE!", WHITE, 760, 210, 90, 1)


def s_open(c, t, g):
    """CONTINUOUS opening: sentences 1 and 2 share this dusk skyline; only words and props change."""
    lt, s1 = t + 0.3, ST[1]
    tmp = Image.new("RGBA", (W, H))
    tmp.paste(DUSK_BG)
    paste_center(tmp, TOWER, 830, 1120)
    roofs(tmp)
    pres, quits = at(0, 3), at(1, 4)
    if t < s1:
        paste_center(tmp, EMILY, 330, 1130 + 8 * math.sin(g * 4))
        if t < pres:
            for i in range(5):  # tomatoes thrown at the poster-girl
                p = ((g * 0.9 + i * 0.21) % 1.0)
                x = W + 60 - p * (W - 330)
                y = 900 + 60 * i - 260 * math.sin(math.pi * p)
                paste_center(tmp, E_TOMATO, x, y, 0.75)
        else:
            l2 = t - pres
            paste_center(tmp, SUIT, 760 + 300 * (1 - ease(l2 / 0.35)), 1130)
            paste_center(tmp, E_GLOVE, 590 + 30 * math.sin(g * 12), 1010, *pop(l2 - 0.3))
            paste_center(tmp, E_FR, 940, 900, *pop(l2 - 0.15))
    else:
        x = 330 - (0 if t < quits else 60)
        paste_center(tmp, EMILY, x, 1130 + 6 * math.sin(g * 4))
        if t >= quits:
            paste_center(tmp, LETTER, 720, 1080, pop(t - quits)[0] * 0.85, pop(t - quits)[1])
        elif t > at(1, 1):
            paste_center(tmp, big(E_HEART, 230), 640, 1040, *pop(t - at(1, 1)))
    if t > s1:
        k = 1.0 + 0.05 * ease((t - s1) / 5.0)
        b = tmp.resize((int(W * k), int(H * k)), Image.BILINEAR)
        ox, oy = (b.width - W) // 2, (b.height - H) // 2
        tmp = b.crop((ox, oy, ox + W, oy + H))
    c.paste(tmp)
    if t < s1:
        if t < pres:
            punch(c, "h1", "FRANCE ROASTED", 520, 104, lt, color=WHITE, stroke=12)
            punch(c, "h2", "EMILY IN PARIS", 645, 112, lt - 0.05, color=PINK, stroke=12)
        else:
            punch(c, "h3", "THE PRESIDENT", 520, 108, t - pres, color=WHITE, stroke=12)
            punch(c, "h4", "FOUGHT FOR IT", 645, 112, t - pres - 0.1, color=GOLD, stroke=12)
    elif t < quits:
        punch(c, "o1", "NOW IT'S", 570, 110, t - s1, color=WHITE, stroke=12)
        if t > at(1, 1):
            punch(c, "o2", "ENDING", 700, 140, t - at(1, 1), color=SOFT_RED, stroke=12)
    else:
        punch(c, "o3", "EMILY QUITS", 610, 126, t - quits, color=GOLD, stroke=12)


def s_critics(c, t, g):
    c.paste(WINE_BG); sparkle(c, g, 61, 24, (255, 190, 190))
    punch(c, "cr1", "FRENCH CRITICS", 580, 104, t, color=WHITE, stroke=12)
    for i, e in enumerate((E_CROI, E_BAG, E_WINE)):
        floaty(c, big(e, 230), 230 + i * 310, 960, g, i, t - 0.1 - 0.15 * i)


def s_cliche(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (255, 170, 190), 20)
    for i, e in enumerate((E_CROI, E_BAG, E_WINE, E_CROI, E_BAG, E_WINE)):
        paste_center(c, big(e, 190), 230 + (i % 3) * 310, 850 + (i // 3) * 260)
    paste_center(c, stamp("CLICHÉ", 190, (255, 80, 80), -10), W / 2, 980, *pop(t, 0.15))


def s_rome(c, t, g):
    c.paste(SUNSET_BG); grid_bg(c, g, (255, 220, 180), 16)
    punch(c, "ro1", "NEXT STOP: ROME", 570, 98, t, color=WHITE, stroke=12)
    d = ImageDraw.Draw(c)
    p = ease(t / 1.6)
    for i in range(14):
        q = i / 13
        if q < p:
            x, y = 230 + 620 * q, 1050 - 220 * math.sin(math.pi * q)
            d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=WHITE)
    paste_center(c, E_PLANE, 230 + 620 * p, 1050 - 220 * math.sin(math.pi * p))
    paste_center(c, E_FR, 210, 1170, 1.2); paste_center(c, E_IT, 870, 1170, 1.2)


def s_macron(c, t, g):
    c.paste(COBALT_BG); spotlights(c, g, ((120, 160, 255), (255, 255, 255), (255, 120, 120)))
    paste_center(c, SUIT, W / 2 - 180, 1130 + 5 * math.sin(g * 4), 1.05)
    paste_center(c, big(E_FR, 260), W / 2 + 230, 1150, *pop(t - 0.1))
    tq = at(3, 5) - at(3, 3)
    if t < tq:
        punch(c, "ma1", "MACRON", 640, 150, t, color=WHITE, stroke=12)
    else:
        paste_center(c, B_FIGHT, W / 2, 700, *pop(t - tq))


def s_keep(c, t, g):
    c.paste(NIGHT_BG); sparkle(c, g, 62, 40, (255, 230, 160))
    paste_center(c, TOWER_LIT, W / 2 + 230, 1010)
    paste_center(c, EMILY, W / 2 - 220, 1120, *pop(t))
    punch(c, "ke1", "KEEP HER HERE", 570, 108, t, color=GOLD, stroke=12)


def s_mayor(c, t, g):
    c.paste(SUNSET_BG); sparkle(c, g, 63, 24, (255, 240, 200))
    punch(c, "my1", "ROME'S MAYOR", 560, 110, t, color=WHITE, stroke=12)
    paste_center(c, MAYOR, W / 2 + 170, 1150, 0.95)
    paste_center(c, big(E_IT, 230), W / 2 - 240, 1170, *pop(t - 0.1))
    if t > at(4, 2) - ST[4]:
        paste_center(c, B_CHOOSE, W / 2, 790, *pop(t - (at(4, 2) - ST[4])))


def s_wife(c, t, g):
    c.paste(MAGENTA_BG); spotlights(c, g)
    punch(c, "wi1", "MACRON'S WIFE", 570, 104, t, color=WHITE, stroke=12)
    punch(c, "wi2", "WAS ON THE SHOW", 700, 92, t - 0.5, color=GOLD, stroke=12)
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([190, 800, 890, 1300], 34, fill=(18, 18, 26), outline=(110, 110, 130), width=12)
    d.rounded_rectangle([220, 830, 860, 1270], 20, fill=(200, 90, 150))
    paste_center(c, LADY, W / 2, 1070 + 5 * math.sin(g * 4), 0.86)


def s_selfie(c, t, g):
    c.paste(PINK_BG); sparkle(c, g, 64, 30, (255, 230, 250))
    fl = t - 1.3
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([200, 700, 880, 1330], 60, fill=(16, 16, 22), outline=(235, 235, 245), width=10)
    d.rounded_rectangle([232, 740, 848, 1290], 36, fill=(110, 170, 230))
    paste_center(c, EMILY, W / 2 - 145, 1050, 0.95)
    paste_center(c, LADY, W / 2 + 150, 1070, 0.95)
    if 0 < fl < 0.35:
        ov = Image.new("RGBA", (616, 550), (255, 255, 255, int(230 * (1 - fl / 0.35))))
        c.alpha_composite(ov, (232, 740))
    punch(c, "se1", "FIRST LADY SELFIE", 580, 90, t, color=WHITE, stroke=12)
    floaty(c, big(E_SELFIE, 170), 910, 1230, g, 1, t - 0.4, 8)


def s_study(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (170, 255, 240), 18)
    punch(c, "st1", "A FRENCH STUDY", 560, 100, t, color=WHITE, stroke=12)
    im = paper([(None, 0), ("SHOW → TOURISTS".replace("→", "="), 74), (None, 0)], 620, 640, "FINDINGS")
    paste_center(c, im, W / 2, 1010, *pop(t - 0.1))


def s_tourists(c, t, g):
    c.paste(DUSK_BG)
    paste_center(c, TOWER, W / 2, 1080)
    roofs(c, seed=9)
    punch(c, "to1", "TOURISTS CAME", 570, 104, t, color=GOLD, stroke=12)
    for i in range(6):
        x = -120 + ((g * 210 + i * 230) % (W + 260))
        paste_center(c, E_CASE, x, 1300 + 12 * math.sin(g * 9 + i), 0.95)


def s_last(c, t, g):
    c.paste(WINE_BG); sparkle(c, g, 65, 30, (255, 210, 210))
    punch(c, "la1", "THE LAST", 580, 110, t, color=WHITE, stroke=12)
    paste_center(c, T("ten", "10", 420, fill=GOLD, stroke=16), W / 2, 900, *pop(t - 0.1))
    punch(c, "la2", "EPISODES", 1200, 120, t - 0.25, color=WHITE, stroke=12)


def s_date(c, t, g):
    c.paste(INK_BG); sparkle(c, g, 66, 40, WHITE)
    punch(c, "da1", "FINAL SEASON", 560, 112, t, color=WHITE, stroke=12)
    paste_center(c, calendar("DECEMBER", "24", (200, 30, 60)), W / 2, 1000, *pop(t - 0.05))


def s_stops(c, t, g):
    c.paste(SEA_BG); grid_bg(c, g, (190, 230, 255), 18)
    punch(c, "sp1", "GREECE", 640, 130, t, color=WHITE, stroke=12)
    paste_center(c, big(E_GR, 300), W / 2 - 220, 1010, *pop(t))
    tm_ = at(7, 6) - at(7, 4)
    if t > tm_:
        punch(c, "sp2", "+ MONACO", 780, 120, t - tm_, color=GOLD, stroke=12)
        paste_center(c, big(E_MC, 300), W / 2 + 220, 1010, *pop(t - tm_))
    floaty(c, big(E_PLANE, 170), W / 2, 1250, g, 1, t - 0.2)


def s_q(c, t, g):
    c.paste(NIGHT_BG); sparkle(c, g, 67, 40, (255, 230, 160))
    paste_center(c, TOWER_LIT, W / 2 + 230, 1010)
    paste_center(c, EMILY, W / 2 - 220, 1120 + 6 * math.sin(g * 4))
    floaty(c, E_CASE, W / 2 - 20, 1280, g, 1, t - 0.3, 5)
    punch(c, "qq1", "STAY IN PARIS,", 520, 108, t, color=WHITE, stroke=12)
    punch(c, "qq2", "OR NAH?", 645, 126, t - 0.1, color=GOLD, stroke=12)


def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun61", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


# CONTINUOUS arm (61 mod 4 = 1): no scene boundary at ST[1]; first cut at ST[2].
B = [0.0, ST[2], at(2, 1), ST[3], at(3, 3), at(3, 7), ST[4], ST[5], at(5, 4), ST[6], at(6, 3), ST[7], at(7, 2), at(7, 4),
     ST[8], ST[9], DUR + 0.1]
FNS = [s_open, s_critics, punch_in(s_cliche), s_rome, punch_in(s_macron), s_keep, s_mayor, s_wife, punch_in(s_selfie),
       s_study, punch_in(s_tourists), s_last, punch_in(s_date), s_stops, s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (1.0, ST[1] - 0.1, "c1", "THE NETFLIX HIT", None),
    (ST[1] + 1.0, ST[2] - 0.1, "c2", "SEASON 6 IS THE LAST", None),
    (ST[2] + 0.6, ST[3] - 0.1, "c3", "FRENCH REVIEWS, 2020", None),
    (ST[3] + 0.8, ST[4] - 0.1, "c4", "MACRON TO VARIETY, OCT 2024", None),
    (ST[5] + 0.6, ST[6] - 0.1, "c5", "BRIGITTE MACRON, SEASON 4", None),
    (ST[6] + 0.6, ST[7] - 0.1, "c6", "CNC STUDY, JAN 2024", None),
    (ST[7] + 0.5, ST[8] - 0.1, "c7", "ALL AT ONCE ON NETFLIX", None),
]
r.TEASE = (ST[1], ST[5], "WHICH MACRON WAS IN IT?")
assert r.TEASE[1] - r.TEASE[0] <= 25
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s061_{s}.png")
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
