"""Live Lore Short 065 (Jumanji: Open World, in cinemas Dec 25 2026: Spencer's mom is the player inside The Rock's
character; lowest critic score of the franchise, ~50% on Rotten Tomatoes vs 76% and 71% for the last two; the 1995 original
is Rotten too, in the 50s, and made ~$262M; The Rock wears half of the original dice as a Robin Williams tribute.)
Reuses render.py and helper art from render033; parallel chunk rendering copied from render064.
Usage: python3 render065.py OUT.mp4 | python3 render065.py stills t1 t2 ...
All visuals drawn in code: a generic faceless explorer, a generic mom with a gamepad, control strings, jungle leaves, a city,
an ostrich, a plain board game, dice, score bars. No likenesses, footage, posters, logos or the film's board design.
Music: none. Tease bar on. Opening cut test: 65 mod 4 = 1 -> CONTINUOUS (first cut at ST[2]). Voice: bm_george 1.18.
"""

import json, math, os, random, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, punch, paste_center, T, gradient
from render033 import (emoji, stamp, pop, punch_in, sparkle, grid_bg, spotlights, gamepad, DARK, INK_BG, GOLD_BG,
                       TEAL_BG, COBALT_BG, MAGENTA_BG, STAGE_BG, SUNSET_BG)

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments065.json"))
ST = [s[0] for s in SEG]
SOFT_RED = (255, 110, 100)
MINT = (120, 240, 170)
JUNGLE_BG = gradient((30, 110, 60), (3, 18, 12))
E_TOMATO, E_WORRY, E_FIRE, E_LION, E_MONKEY, E_CASH, E_HEART, E_BOOM, E_RHINO = (
    emoji(ch, 150) for ch in ["🍅", "😰", "🔥", "🦁", "🐒", "💵", "❤️", "💥", "🦏"])


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


def big(im, s):
    return im.resize((s, int(im.height * s / im.width)), Image.LANCZOS)


def floaty(c, im, x, y, g, k, t, amp=14):
    paste_center(c, im, x + amp * math.sin(g * 3 + k), y + amp * math.cos(g * 2.5 + k * 1.3), *pop(t))


def explorer(h=620):
    """Generic faceless jungle explorer: wide hat, khaki shirt. Not a likeness of any actor."""
    w = int(h * .7)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    skin, shirt, pants, hat = (196, 138, 98, 255), (206, 176, 116, 255), (92, 74, 50, 255), (128, 84, 44, 255)
    d.rounded_rectangle([w * .29, h * .62, w * .47, h * .97], 14, fill=pants)
    d.rounded_rectangle([w * .53, h * .62, w * .71, h * .97], 14, fill=pants)
    d.rounded_rectangle([w * .25, h * .93, w * .48, h], 10, fill=(50, 36, 26, 255))
    d.rounded_rectangle([w * .52, h * .93, w * .75, h], 10, fill=(50, 36, 26, 255))
    d.rounded_rectangle([w * .03, h * .33, w * .21, h * .63], 34, fill=skin)
    d.rounded_rectangle([w * .79, h * .33, w * .97, h * .63], 34, fill=skin)
    d.rounded_rectangle([w * .03, h * .28, w * .97, h * .44], 50, fill=shirt)
    d.polygon([(w * .16, h * .34), (w * .84, h * .34), (w * .73, h * .66), (w * .27, h * .66)], fill=shirt)
    d.rectangle([w * .27, h * .62, w * .73, h * .66], fill=(60, 40, 26, 255))
    d.polygon([(w * .42, h * .28), (w * .58, h * .28), (w * .5, h * .38)], fill=skin)
    d.rectangle([w * .43, h * .2, w * .57, h * .3], fill=skin)
    d.ellipse([w * .35, h * .06, w * .65, h * .26], fill=skin)
    d.rounded_rectangle([w * .34, h * .0, w * .66, h * .12], 26, fill=hat)
    d.ellipse([w * .18, h * .08, w * .82, h * .145], fill=hat)
    return im


def mom(h=470):
    """Generic faceless mom: bob hair, cardigan, holding a gamepad."""
    w = int(h * .72)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    skin, hair, top = (240, 200, 170, 255), (110, 62, 40, 255), (226, 96, 130, 255)
    d.ellipse([w * .24, 0, w * .76, h * .42], fill=hair)
    d.rounded_rectangle([w * .24, h * .2, w * .76, h * .42], 30, fill=hair)
    d.rectangle([w * .43, h * .34, w * .57, h * .48], fill=skin)
    d.ellipse([w * .32, h * .07, w * .68, h * .38], fill=skin)
    d.pieslice([w * .3, h * .03, w * .7, h * .28], 180, 360, fill=hair)
    d.rounded_rectangle([w * .1, h * .45, w * .9, h], 60, fill=top)
    d.rectangle([w * .44, h * .45, w * .56, h], fill=(250, 240, 230, 255))
    pad = gamepad(int(w * .72))
    im.alpha_composite(pad, (int(w * .14), int(h * .64)))
    d.ellipse([w * .1, h * .72, w * .24, h * .84], fill=skin)
    d.ellipse([w * .76, h * .72, w * .9, h * .84], fill=skin)
    return im


def ostrich(w=380):
    im = Image.new("RGBA", (w, int(w * 1.35)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    h = im.height
    pink, black = (236, 176, 160, 255), (26, 24, 30, 255)
    d.line([(w * .4, h * .55), (w * .28, h * .78), (w * .4, h * .98)], fill=pink, width=16)
    d.line([(w * .52, h * .55), (w * .62, h * .78), (w * .52, h * .98)], fill=pink, width=16)
    d.line([(w * .66, h * .48), (w * .8, h * .3), (w * .78, h * .12)], fill=pink, width=26, joint="curve")
    d.ellipse([w * .68, h * .04, w * .88, h * .16], fill=pink)
    d.polygon([(w * .86, h * .08), (w, h * .115), (w * .86, h * .14)], fill=(240, 170, 60, 255))
    d.ellipse([w * .77, h * .07, w * .82, h * .105], fill=black)
    d.ellipse([w * .14, h * .34, w * .74, h * .64], fill=black)
    for k in range(4):
        d.ellipse([w * (.02 + k * .05), h * (.34 + k * .05), w * (.24 + k * .05), h * (.43 + k * .05)], fill=(245, 245, 245, 255))
    return im


def die(s=300, half=False, col=(250, 240, 214)):
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([4, 4, s - 5, s - 5], s // 6, fill=col + (255,), outline=(150, 120, 70, 255), width=max(4, s // 30))
    for x, y in ((.27, .27), (.73, .27), (.5, .5), (.27, .73), (.73, .73)):
        d.ellipse([s * (x - .08), s * (y - .08), s * (x + .08), s * (y + .08)], fill=(50, 36, 28, 255))
    if half:  # jagged broken edge
        z = [(s * .5 + (s * .05 if k % 2 else -s * .05), s * k / 8) for k in range(9)]
        d.polygon(z + [(s, s), (s, 0)], fill=(0, 0, 0, 0))
        d.line(z, fill=(120, 90, 50, 255), width=max(4, s // 40))
    return im


def board(w=760, h=520):
    """Plain wooden board game with a winding path; own design."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 24, fill=(112, 66, 34, 255), outline=(70, 38, 18, 255), width=14)
    d.rounded_rectangle([34, 34, w - 35, h - 35], 14, fill=(196, 148, 88, 255))
    for k in range(22):
        u = k / 21
        x, y = 90 + (w - 180) * u, h / 2 + 130 * math.sin(u * 4 * math.pi)
        d.rounded_rectangle([x - 24, y - 24, x + 24, y + 24], 8, fill=[(230, 90, 70, 255), (70, 150, 100, 255), (240, 200, 90, 255)][k % 3])
    d.ellipse([w / 2 - 62, h / 2 - 62, w / 2 + 62, h / 2 + 62], fill=(20, 60, 50, 255), outline=(240, 200, 90, 255), width=8)
    return im


def leaves(c, g, y=0, flip=False):
    d = ImageDraw.Draw(c)
    rnd = random.Random(9)
    for k in range(16):
        x = k * 76 - 30
        ln, sw = rnd.uniform(110, 200), 16 * math.sin(g * 1.6 + k)
        col = rnd.choice([(24, 96, 50, 255), (34, 124, 62, 255), (16, 72, 40, 255)])
        s = -1 if flip else 1
        d.polygon([(x - 34, y), (x + 34, y), (x + sw + 24, y + s * ln * .6), (x + sw, y + s * ln), (x + sw - 24, y + s * ln * .6)], fill=col)


def city(c, g, col=(18, 26, 48), base=1340):
    d = ImageDraw.Draw(c)
    rnd = random.Random(12)
    x = -20
    while x < W:
        w, h = rnd.randint(110, 180), rnd.randint(260, 560)
        d.rectangle([x, base - h, x + w, base], fill=col + (255,))
        for wy in range(int(base - h) + 26, base - 40, 56):
            for wx in range(x + 20, x + w - 24, 40):
                if rnd.random() < .5:
                    d.rectangle([wx, wy, wx + 16, wy + 24], fill=(255, 220, 130, 255))
        x += w + 8


HERO, HERO_S, MOM, MOM_L, OST = explorer(), explorer(520), mom(), mom(600), ostrich()
DIE, HALF, BOARD = die(230), die(420, True), board()
SMALL_HALF = die(74, True)


def floor(c, col=(20, 50, 28), y=1340):
    ImageDraw.Draw(c).rectangle([0, y, W, H], fill=col + (255,))


def s_open(c, t, g):
    """One continuous scene for sentences 1 and 2 (opening-cut test), slow push-in only."""
    tm_, s2 = at(0, 4), ST[1]
    c.paste(JUNGLE_BG); sparkle(c, g, 21, 16, (200, 255, 180)); floor(c); leaves(c, g)
    hx = 540 if t < tm_ else 540 + 200 * ease((t - tm_) / .35)
    sway = 0 if t < tm_ else 16 * math.sin(g * 7)
    if t >= tm_:
        mx = 230 - 420 * (1 - ease((t - tm_) / .35))
        d = ImageDraw.Draw(c)
        for ox, oy in ((-205, 850), (205, 850), (0, 740)):  # game cable strings from the pad to the hero
            pts = [(mx + 60 + (hx + ox + sway - mx - 60) * u / 14, 1170 + (oy + 60 - 1170) * u / 14 + 70 * math.sin(math.pi * u / 14)) for u in range(15)]
            d.line(pts, fill=(255, 214, 90, 255), width=7, joint="curve")
        paste_center(c, MOM, mx, 1115 + 5 * math.sin(g * 9))
    paste_center(c, HERO, hx + sway, 1035 + 8 * math.sin(g * 4))
    if t < tm_:
        punch(c, "h1", "THE ROCK IS BACK", 480, 90, t + .3, color=WHITE, stroke=12)
        punch(c, "h2", "IN JUMANJI", 600, 124, t + .25, color=GOLD, stroke=12)
    elif t < s2:
        punch(c, "h3", "CONTROLLED BY", 480, 98, t - tm_, color=WHITE, stroke=12)
        punch(c, "h4", "SOMEBODY'S MOM?!", 600, 84, t - tm_ - .12, color=GOLD, stroke=12)
    else:
        k = at(1, 3)
        punch(c, "h5", "WORST SCORE", 585, 104, t - s2 - .2, color=SOFT_RED, stroke=12)
        if t > k:
            punch(c, "h6", "OF THE FRANCHISE", 695, 82, t - k, color=WHITE, stroke=12)
        for i, (x, y) in enumerate(((120, 850), (960, 820), (520, 1270))):
            floaty(c, E_TOMATO, x, y, g, i, t - s2 - .3 - .25 * i)


def push(fn, rate=.012):
    def wrapped(c, t, g):
        tmp = Image.new("RGBA", (W, H), (0, 0, 0, 255))
        fn(tmp, t, g)
        s = 1 + rate * t
        w, h = int(W * s), int(H * s)
        b = tmp.resize((w, h), Image.BILINEAR)
        c.paste(b.crop(((w - W) // 2, (h - H) // 2, (w - W) // 2 + W, (h - H) // 2 + H)))
    return wrapped


def s_fifty(c, t, g):
    c.paste(MAGENTA_BG); grid_bg(c, g, (255, 170, 200), 20)
    n = int(50 * ease(t / .7))
    paste_center(c, T(("n", n), f"~{n}%", 300, fill=GOLD, stroke=16), W / 2, 800)
    if t > .5:
        paste_center(c, stamp("ROTTEN", 110, SOFT_RED, -7), W / 2, 1080, *pop(t - .5, .15))
    floaty(c, big(E_TOMATO, 180), 170, 1230, g, 1, t - .2); floaty(c, big(E_TOMATO, 180), 910, 1230, g, 3, t - .3)


def bar(c, y, lab, v, txt, col, t):
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([110, y, 970, y + 110], 28, fill=(60, 80, 130, 255))
    w = 860 * v / 100 * ease(t / .6)
    if w > 60:
        d.rounded_rectangle([110, y, 110 + w, y + 110], 28, fill=col + (255,))
    im = T(("bl", lab), lab, 48, fill=WHITE, stroke=8)
    paste_center(c, im, 110 + im.width / 2, y - 40)
    if t > .25:
        paste_center(c, T(("bv", txt), txt, 84, fill=WHITE, stroke=10), 270, y + 55, *pop(t - .25))


def s_bars(c, t, g):
    c.paste(COBALT_BG); sparkle(c, g, 45, 14, (190, 210, 255))
    punch(c, "b1", "THE LAST TWO", 545, 104, t, color=WHITE, stroke=12)
    bar(c, 710, "WELCOME TO THE JUNGLE", 76, "76%", (40, 170, 100), t - .05)
    bar(c, 930, "THE NEXT LEVEL", 71, "71%", (40, 170, 100), t - .2)
    bar(c, 1150, "OPEN WORLD", 50, "~50%", (225, 80, 70), t - .35)


def s_spill(c, t, g):
    c.paste(SUNSET_BG); city(c, g); floor(c, (40, 42, 52))
    punch(c, "sp1", "THE GAME ESCAPES", 565, 84, t, color=WHITE, stroke=12)
    punch(c, "sp2", "INTO THE REAL WORLD", 670, 78, t - .3, color=GOLD, stroke=12)
    for k in range(3):
        x = -260 + (t * 620 - k * 330)
        if x < W + 200:
            paste_center(c, OST, x, 1130 + 26 * abs(math.sin(g * 9 + k)) * -1, .9 - .12 * k)
    floaty(c, big(E_RHINO, 230), 850, 1240, g, 2, t - .35)


def s_mom(c, t, g):
    c.paste(GOLD_BG); spotlights(c, g); floor(c, (54, 34, 10))
    punch(c, "mo1", "SPENCER'S MOM", 560, 106, t, color=WHITE, stroke=12)
    punch(c, "mo2", "GETS DRAGGED IN", 680, 90, t - .3, color=GOLD, stroke=12)
    paste_center(c, MOM_L, W / 2 + 12 * math.sin(g * 20), 1060, *pop(t))
    floaty(c, E_WORRY, 880, 880, g, 1, t - .3)


def s_swap(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (150, 255, 220), 22); floor(c, (8, 50, 52))
    punch(c, "sw1", "NOW SHE'S HIM", 585, 104, t, color=GOLD, stroke=12)
    paste_center(c, MOM, 215, 1080)
    paste_center(c, T("arr", "→", 200, fill=WHITE, stroke=10), 495, 1050, *pop(t - .1))
    paste_center(c, HERO_S, 800, 1060, *pop(t - .15))
    floaty(c, E_WORRY, 960, 800, g, 1, t - .3)


def s_cooked(c, t, g):
    c.paste(STAGE_BG); sparkle(c, g, 47, 26, (255, 170, 90))
    punch(c, "ck1", "THE PLOT IS", 570, 108, t, color=WHITE, stroke=12)
    punch(c, "ck2", "COOKED", 710, 170, t - .12, color=GOLD, stroke=14)
    for k in range(3):
        floaty(c, big(E_FIRE, 260 + 40 * (k == 1)), 230 + k * 310, 1080, g, k, t - .08 * k)


def s_much(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (255, 200, 120), 18)
    punch(c, "tm1", "WAY TOO MUCH", 565, 98, t, color=WHITE, stroke=12)
    punch(c, "tm2", "GOING ON", 680, 120, t - .15, color=SOFT_RED, stroke=12)
    items = [E_LION, E_BOOM, E_MONKEY, E_RHINO, E_FIRE, E_LION, E_BOOM, E_RHINO, E_MONKEY]
    for k, im in enumerate(items):
        floaty(c, big(im, 180), 200 + (k % 3) * 340, 860 + (k // 3) * 190, g * 1.6, k, t - .06 * k, 22)


def s_95(c, t, g):
    c.paste(JUNGLE_BG); leaves(c, g); floor(c)
    punch(c, "n1", "BUT PLOT TWIST", 560, 92, t, color=WHITE, stroke=12)
    punch(c, "n2", "1995", 700, 190, t - .5, color=GOLD, stroke=14)
    paste_center(c, BOARD, W / 2, 1090, *pop(t - .1))
    a = max(0, 1 - t / .9)
    paste_center(c, DIE.rotate(420 * a, expand=True, resample=Image.BICUBIC), 740 + 500 * a, 1180 - 260 * abs(math.sin(a * 6)) * a, .7)


def s_rot2(c, t, g):
    c.paste(MAGENTA_BG); sparkle(c, g, 48, 20)
    punch(c, "r1", "ALSO ROTTEN", 570, 116, t, color=WHITE, stroke=12)
    k = at(5, 4) - at(5, 3)
    paste_center(c, BOARD, W / 2, 930, .95 * pop(t)[0], .45)
    paste_center(c, stamp("ROTTEN", 150, (255, 110, 100), -12), W / 2, 930, *pop(t - .2, .15))
    if t > k:
        punch(c, "r2", "ONLY IN THE 50s", 1255, 88, t - k, color=GOLD, stroke=12)


def s_260(c, t, g):
    c.paste(TEAL_BG)
    rnd = random.Random(4)
    for k in range(16):
        x, sp = rnd.uniform(60, W - 60), rnd.uniform(220, 420)
        paste_center(c, E_CASH, x, 560 + (rnd.uniform(0, 800) + t * sp) % 800, .7, alpha=.75)
    k = at(6, 2) - ST[6]
    punch(c, "m1", "IT STILL MADE", 590, 108, t, color=WHITE, stroke=12)
    n = int(260 * ease((t - k * .6) / 1.0))
    paste_center(c, T(("mm", n), f"${n}M+", 220, fill=GOLD, stroke=16), W / 2, 860)
    if t > k + .6:
        paste_center(c, stamp("WORLDWIDE", 84, WHITE, -5), W / 2, 1120, *pop(t - k - .6, .15))


def s_neck(c, t, g):
    c.paste(COBALT_BG); spotlights(c, g, ((160, 200, 255), (255, 230, 170), (160, 200, 255))); floor(c, (14, 26, 60))
    punch(c, "k1", "LOOK AT", 500, 100, t, color=WHITE, stroke=12)
    punch(c, "k2", "HIS NECK", 620, 124, t - .1, color=GOLD, stroke=12)
    paste_center(c, HERO, W / 2, 1030)
    d = ImageDraw.Draw(c)
    d.line([(505, 905), (540, 960), (575, 905)], fill=(40, 28, 20, 255), width=7)
    paste_center(c, SMALL_HALF, 556, 990)
    rr = 90 + 8 * math.sin(g * 8)
    d.ellipse([540 - rr, 985 - rr, 540 + rr, 985 + rr], outline=GOLD + (255,), width=10)


def s_half(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 50, 30)
    punch(c, "d1", "HALF OF THE", 500, 100, t, color=WHITE, stroke=12)
    punch(c, "d2", "ORIGINAL DICE", 620, 112, t - .1, color=GOLD, stroke=12)
    x = W / 2 + 95
    ImageDraw.Draw(c).line([(200, 760), (x - 120, 900), (880, 760)], fill=(214, 160, 90, 255), width=12, joint="curve")
    paste_center(c, HALF.rotate(6 * math.sin(g * 3), resample=Image.BICUBIC), x, 1080, *pop(t))


def s_robin(c, t, g):
    c.paste(NAVY_BG); sparkle(c, g, 51, 40, (255, 240, 200))
    punch(c, "ro1", "FOR ROBIN", 580, 126, t, color=WHITE, stroke=12)
    punch(c, "ro2", "WILLIAMS", 715, 126, t - .12, color=GOLD, stroke=12)
    paste_center(c, DIE, W / 2 - 170, 1060, *pop(t - .1))
    floaty(c, big(E_HEART, 250), W / 2 + 170, 1060, g, 1, t - .25, 8)


NAVY_BG = gradient((28, 36, 84), (4, 5, 16))


def s_end(c, t, g):
    c.paste(STAGE_BG); spotlights(c, g); floor(c, (50, 12, 16))
    punch(c, "e1", "THE CAST SAYS", 560, 100, t, color=WHITE, stroke=12)
    punch(c, "e2", "THIS IS THE END", 680, 98, t - .3, color=GOLD, stroke=12)
    paste_center(c, HERO_S, W / 2, 1075)


def s_q(c, t, g):
    c.paste(INK_BG)
    d = ImageDraw.Draw(c)
    d.rectangle([0, 0, W / 2, H], fill=(96, 20, 34, 255)); d.rectangle([W / 2, 0, W, H], fill=(16, 84, 52, 255))
    k = at(8, 4) - at(8, 3)
    paste_center(c, T("q1", "CRITICS", 104, fill=WHITE, stroke=12), 270, 640, *pop(t + .1))
    paste_center(c, big(E_TOMATO, 330), 270, 980, *pop(t))
    paste_center(c, T("q2", "THE ROCK", 96, fill=GOLD, stroke=12), 810, 640, *pop(t - k))
    paste_center(c, HERO_S, 810, 1010, *pop(t - k))
    paste_center(c, T("or", "OR", 110, fill=WHITE, stroke=14), W / 2, 800, *pop(t - k * .7))


def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun65", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


# CONTINUOUS arm (65 mod 4 = 1): sentences 1+2 share s_open, first cut at ST[2].
B = [0.0, ST[2], at(2, 1), ST[3], at(3, 3), at(3, 6), ST[4], at(4, 3), ST[5], at(5, 3), ST[6], ST[7], at(7, 1), at(7, 4),
     ST[8], at(8, 3), ST[9], DUR + 0.1]
FNS = [push(s_open), punch_in(s_fifty), s_bars, punch_in(s_spill), s_mom, punch_in(s_swap), s_cooked, punch_in(s_much),
       s_95, punch_in(s_rot2), s_260, s_neck, punch_in(s_half), s_robin, s_end, s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (1.0, at(0, 4) - 0.1, "c1", "NEW MOVIE", None),
    (ST[1] + 0.3, ST[2] - 0.1, "c2", "CRITICS WERE HARSH", None),
    (ST[2] + 0.2, at(2, 1) + 0.0, "c3", "ROTTEN TOMATOES", None),
    (at(2, 1) + 0.3, ST[3] - 0.1, "c4", "ROTTEN TOMATOES CRITICS", None),
    (ST[3] + 0.4, at(3, 3) - 0.05, "c5", "JUMANJI: OPEN WORLD", None),
    (at(3, 6) + 0.2, ST[4] - 0.1, "c6", "WORRIED MOM MODE", None),
    (at(4, 3) + 0.3, ST[5] - 0.1, "c7", "SOME CRITICS SAID", None),
    (at(5, 3) + 0.4, ST[6] - 0.1, "c8", "UNDER 60 = ROTTEN", None),
    (ST[6] + 0.4, ST[7] - 0.1, "c9", "1995 ORIGINAL", None),
    (at(7, 4) + 0.3, ST[8] - 0.1, "c10", "RESPECT", None),
    (at(8, 3) + 0.2, ST[9] - 0.1, "c11", "WHO DO YOU TRUST?", None),
]
r.TEASE = (ST[1], at(5, 3), "WAS THE FIRST ONE ROTTEN?")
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
            r.frame(float(s)).save(f"stills/s065_{s}.png")
        sys.exit(0)
    if sys.argv[1] == "chunk":
        sys.exit(chunk(sys.argv[2], int(sys.argv[3]), int(sys.argv[4])))
    n, k = int(round(DUR * FPS)), 4
    cuts = [n * i // k for i in range(k + 1)]
    parts = [f"in/part065_{i}.mp4" for i in range(k)]
    procs = [subprocess.Popen([sys.executable, __file__, "chunk", parts[i], str(cuts[i]), str(cuts[i + 1])]) for i in range(k)]
    assert all([p.wait() == 0 for p in procs]), "a chunk failed"
    open("in/parts065.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
    os.makedirs(os.path.dirname(sys.argv[1]) or ".", exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", "in/parts065.txt", "-i", AUDIO, "-map", "0:v",
                    "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
                    "-movflags", "+faststart", sys.argv[1]], check=True)
    for p in parts + ["in/parts065.txt"]:
        os.remove(p)
