"""Live Lore Short 064 (The Further Mis-Adventures of Cliff Booth, on Netflix since Dec 23 2026: Tarantino wrote it for
Brad Pitt but chose not to direct; reportedly ~$200M; he said he would be walking the same ground again and wants
uncharted territory for his last movie; Pitt suggested David Fincher; critics high 70s vs audience reportedly 90.)
Reuses render.py and helper art from render033; parallel chunk rendering copied from render062.
Usage: python3 render064.py OUT.mp4 | python3 render064.py stills t1 t2 ...
All visuals drawn in code: script pages, a director's chair, a generic faceless stuntman, a 1970s-style car, footprints,
a treasure map, chat bubbles, a TV, score meters. No likenesses, footage, posters, logos or the Academy statuette.
Music: none. Tease bar on. Opening cut test: 64 mod 4 = 0 -> CUT at ST[1]. Voice: bm_george 1.18 (mod 4 = 0).
"""

import json, math, os, random, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, punch, paste_center, T, gradient
from render033 import (emoji, stamp, pop, punch_in, sparkle, grid_bg, spotlights, person, DARK, INK_BG, GOLD_BG,
                       TEAL_BG, COBALT_BG, MAGENTA_BG, STAGE_BG, SUNSET_BG)

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments064.json"))
ST = [s[0] for s in SEG]
SOFT_RED = (255, 110, 100)
MINT = (120, 240, 170)
PAPER = (250, 244, 228)
E_POP, E_HEART, E_BULB, E_COOL, E_FIRE, E_CASH, E_SHOE, E_CLAP = (
    emoji(ch, 150) for ch in ["🍿", "❤️", "💡", "😎", "🔥", "💵", "👣", "👏"])


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


def big(im, s):
    return im.resize((s, int(im.height * s / im.width)), Image.LANCZOS)


def floaty(c, im, x, y, g, k, t, amp=14):
    paste_center(c, im, x + amp * math.sin(g * 3 + k), y + amp * math.cos(g * 2.5 + k * 1.3), *pop(t))


def fit(text, size, maxw, col):
    tx = r.text_img(text, size, fill=col, weight="Black")
    return tx if tx.width <= maxw else tx.resize((maxw, int(tx.height * maxw / tx.width)), Image.LANCZOS)


def script_page(w=460, h=590, head="CLIFF BOOTH", sub="A SCREENPLAY"):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 14, fill=PAPER + (255,), outline=(190, 180, 150, 255), width=5)
    for y in (90, h // 2, h - 90):
        d.ellipse([20, y - 11, 42, y + 11], fill=(60, 50, 50, 255))
    hd = fit(head, 60, w - 110, DARK)
    im.alpha_composite(hd, ((w - hd.width) // 2 + 14, 50))
    sb = fit(sub, 30, w - 150, (120, 110, 100))
    im.alpha_composite(sb, ((w - sb.width) // 2 + 14, 125))
    rnd, y = random.Random(5), 205
    while y < h - 40:
        x0 = 70 if rnd.random() < .6 else 140
        d.rounded_rectangle([x0, y, x0 + rnd.randint(90, w - x0 - 50), y + 13], 6, fill=(110, 105, 110, 255))
        y += 36
    return im


def chair(w=460, text="DIRECTOR", col=(30, 34, 48)):
    """Generic folding director's chair with a plain word on the back."""
    h = int(w * 1.25)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    wood, lw = (186, 120, 62, 255), int(w * .05)
    d.line([(w * .14, h * .02), (w * .14, h * .6)], fill=wood, width=lw)
    d.line([(w * .86, h * .02), (w * .86, h * .6)], fill=wood, width=lw)
    d.line([(w * .12, h * .6), (w * .88, h * .97)], fill=wood, width=lw)
    d.line([(w * .88, h * .6), (w * .12, h * .97)], fill=wood, width=lw)
    d.line([(w * .04, h * .97), (w * .96, h * .97)], fill=wood, width=lw)
    d.rounded_rectangle([w * .02, h * .38, w * .24, h * .42], 8, fill=wood)
    d.rounded_rectangle([w * .76, h * .38, w * .98, h * .42], 8, fill=wood)
    d.rounded_rectangle([w * .08, h * .05, w * .92, h * .27], 12, fill=col + (255,))
    d.rounded_rectangle([w * .1, h * .55, w * .9, h * .63], 12, fill=col + (255,))
    tx = fit(text, int(w * .15), int(w * .74), WHITE)
    im.alpha_composite(tx, (int((w - tx.width) / 2), int(h * .16 - tx.height / 2)))
    return im


def stuntman(h=520, shirt=(240, 200, 70)):
    """Generic faceless stuntman: bright shirt, jeans, shades. Not a likeness of any actor."""
    w = int(h * .62)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    skin = (232, 184, 148, 255)
    d.rounded_rectangle([w * .3, h * .6, w * .47, h], 14, fill=(50, 80, 140, 255))
    d.rounded_rectangle([w * .53, h * .6, w * .7, h], 14, fill=(50, 80, 140, 255))
    d.rounded_rectangle([w * .08, h * .3, w * .24, h * .6], 26, fill=skin)
    d.rounded_rectangle([w * .76, h * .3, w * .92, h * .6], 26, fill=skin)
    d.rounded_rectangle([w * .1, h * .27, w * .9, h * .42], 40, fill=shirt + (255,))
    d.rounded_rectangle([w * .25, h * .27, w * .75, h * .65], 26, fill=shirt + (255,))
    d.rectangle([w * .43, h * .2, w * .57, h * .29], fill=skin)
    d.ellipse([w * .33, h * .02, w * .67, h * .24], fill=skin)
    d.pieslice([w * .31, h * .0, w * .69, h * .22], 180, 360, fill=(170, 120, 60, 255))
    d.rounded_rectangle([w * .35, h * .115, w * .49, h * .155], 8, fill=(20, 20, 26, 255))
    d.rounded_rectangle([w * .51, h * .115, w * .65, h * .155], 8, fill=(20, 20, 26, 255))
    return im


def car(w=720, col=(120, 200, 220)):
    """Generic 1970s-style coupe, side view; no badge."""
    h = int(w * .36)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.polygon([(w * .3, h * .42), (w * .4, h * .06), (w * .66, h * .06), (w * .8, h * .42)], fill=col + (255,))
    d.polygon([(w * .35, h * .4), (w * .425, h * .13), (w * .52, h * .13), (w * .52, h * .4)], fill=(30, 40, 60, 255))
    d.polygon([(w * .545, h * .4), (w * .545, h * .13), (w * .64, h * .13), (w * .74, h * .4)], fill=(30, 40, 60, 255))
    d.rounded_rectangle([w * .02, h * .38, w * .98, h * .76], 30, fill=col + (255,))
    d.rectangle([w * .02, h * .54, w * .98, h * .58], fill=(245, 245, 245, 255))
    d.ellipse([w * .02, h * .44, w * .06, h * .54], fill=(255, 240, 170, 255))
    for x in (.22, .78):
        d.ellipse([w * x - h * .22, h * .54, w * x + h * .22, h * .98], fill=(20, 20, 24, 255))
        d.ellipse([w * x - h * .1, h * .66, w * x + h * .1, h * .86], fill=(200, 205, 210, 255))
    return im


def bubble(text, w=760, h=190, col=(245, 246, 250), fg=DARK, left=True):
    im = Image.new("RGBA", (w, h + 50), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h], 60, fill=col + (255,))
    d.polygon([(110, h - 6), (220, h - 6), (90, h + 48)] if left else [(w - 110, h - 6), (w - 220, h - 6), (w - 90, h + 48)],
              fill=col + (255,))
    tx = fit(text, 74, w - 90, fg)
    im.alpha_composite(tx, ((w - tx.width) // 2, (h - tx.height) // 2))
    return im


def treasure_map(w=820, h=560):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 26, fill=(236, 214, 160, 255), outline=(150, 105, 55, 255), width=12)
    d.polygon([(90, 150), (240, 80), (330, 170), (280, 300), (130, 290)], fill=(170, 190, 120, 255))
    d.polygon([(520, 260), (700, 210), (750, 350), (640, 470), (500, 400)], fill=(170, 190, 120, 255))
    return im


def tv(w=800, h=500, scr=(120, 24, 40)):
    im = Image.new("RGBA", (w, h + 50), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h], 34, fill=(18, 18, 26, 255), outline=(150, 150, 170, 255), width=10)
    d.rounded_rectangle([28, 28, w - 29, h - 28], 20, fill=scr + (255,))
    d.rectangle([w * .3, h, w * .7, h + 40], fill=(90, 90, 106, 255))
    return im


PAGE, PAGE_S = script_page(), script_page(330, 430)
CHAIR, CHAIR_L = chair(), chair(560)
STUNT, STUNT_S = stuntman(), stuntman(400)
CAR = car()
BUB1, BUB2 = bubble("WHAT ABOUT FINCHER?"), bubble("TOO COOL!", 560, 190, GOLD, DARK, False)
MAP, TVI = treasure_map(), tv()
DIR = person((60, 70, 110), 430)
AW = r.AWARD.resize((int(r.AWARD.width * 360 / r.AWARD.height), 360))


def floor(c, col=(70, 34, 24), y=1330):
    ImageDraw.Draw(c).rectangle([0, y, W, H], fill=col + (255,))


def s_open(c, t, g):
    lt, no = t + 0.3, at(0, 3)
    c.paste(STAGE_BG); spotlights(c, g); floor(c)
    paste_center(c, CHAIR, 730, 1050)
    if t < no:
        paste_center(c, PAGE, 310, 1030 + 8 * math.sin(g * 4), *pop(lt))
    else:  # the director walks off and leaves the script behind
        paste_center(c, PAGE, 310, 1030)
        paste_center(c, stamp("NOPE", 120, (235, 60, 60), -14), 730, 1090, *pop(t - at(0, 4), 0.15))
    if t < no:
        punch(c, "h1", "TARANTINO WROTE", 490, 88, lt, color=WHITE, stroke=12)
        punch(c, "h2", "A BRAD PITT MOVIE", 600, 86, lt - 0.05, color=GOLD, stroke=12)
    else:
        punch(c, "h3", "BUT WOULDN'T", 480, 112, t - no, color=WHITE, stroke=12)
        punch(c, "h4", "DIRECT IT?!", 610, 124, t - no - 0.12, color=SOFT_RED, stroke=12)


def s_200(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (150, 255, 220), 22)
    rnd = random.Random(4)
    for k in range(16):
        x, sp = rnd.uniform(60, W - 60), rnd.uniform(220, 420)
        paste_center(c, E_CASH, x, 560 + (rnd.uniform(0, 800) + t * sp) % 800, 0.7, alpha=0.75)
    n = int(200 * ease((t - 0.3) / 1.3))
    paste_center(c, T(("n", n), f"${n}M", 225, fill=GOLD, stroke=16), W / 2, 850)
    if t > 1.0:
        paste_center(c, stamp("REPORTED BUDGET", 66, WHITE, -5), W / 2, 1120, *pop(t - 1.0, 0.15))


def s_exp(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 41, 26)
    punch(c, "x1", "HIS PRICIEST", 590, 114, t, color=WHITE, stroke=12)
    punch(c, "x2", "SCRIPT EVER", 720, 118, t - 0.15, color=GOLD, stroke=12)
    paste_center(c, PAGE, W / 2, 1090, 0.92 * pop(t)[0])
    for k, (x, y) in enumerate(((180, 960), (900, 960), (200, 1220), (890, 1220))):
        floaty(c, E_CASH, x, y, g, k, t - 0.1 * k)


def s_booth(c, t, g):
    c.paste(SUNSET_BG); floor(c, (40, 30, 44), 1290)
    d = ImageDraw.Draw(c)
    for k in range(6):
        x = (k * 240 - g * 420) % 1440 - 180
        d.rectangle([x, 1345, x + 120, 1359], fill=(240, 220, 120, 255))
    punch(c, "bo1", "CLIFF BOOTH", 600, 116, t, color=WHITE, stroke=12)
    punch(c, "bo2", "IS BACK", 730, 130, t - 0.2, color=GOLD, stroke=12)
    paste_center(c, CAR, W / 2 - 700 * (1 - ease(t / 0.6)), 1190 + 4 * math.sin(g * 20))


def s_oscar(c, t, g):
    c.paste(MAGENTA_BG); spotlights(c, g); floor(c, (50, 14, 44))
    punch(c, "os1", "THE ROLE THAT WON", 590, 76, t, color=WHITE, stroke=12)
    punch(c, "os2", "PITT AN OSCAR", 695, 104, t - 0.12, color=GOLD, stroke=12)
    paste_center(c, STUNT, 340, 1070 + 5 * math.sin(g * 4))
    floaty(c, AW, 740, 1050, g, 1, t - 0.3, 10)


def s_why(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, (140, 180, 255), 22)
    punch(c, "w1", "SO WHY", 580, 130, t, color=WHITE, stroke=12)
    punch(c, "w2", "SAY NO?", 720, 150, t - 0.12, color=GOLD, stroke=12)
    paste_center(c, CHAIR, W / 2, 1090, *pop(t))


def s_loved(c, t, g):
    c.paste(gradient((170, 40, 80), (24, 6, 20)))
    punch(c, "lv1", "HE LOVED", 560, 124, t, color=WHITE, stroke=12)
    punch(c, "lv2", "THE SCRIPT", 690, 124, t - 0.1, color=GOLD, stroke=12)
    paste_center(c, PAGE, W / 2, 1070, 0.95 * pop(t)[0])
    floaty(c, big(E_HEART, 190), 220, 960, g, 1, t - 0.1); floaty(c, big(E_HEART, 150), 880, 1180, g, 3, t - 0.2)


def s_ground(c, t, g):
    c.paste(gradient((90, 70, 50), (20, 14, 10)))
    punch(c, "gr1", "SAME GROUND", 560, 104, t, color=WHITE, stroke=12)
    punch(c, "gr2", "AGAIN", 690, 130, t - 0.5, color=SOFT_RED, stroke=12)
    for k in range(14):  # footprints going round in a loop
        if t > k * 0.11:
            a = k * 2 * math.pi / 14 - math.pi / 2
            paste_center(c, FEET[k], W / 2 + 330 * math.cos(a), 1050 + 220 * math.sin(a), alpha=ease((t - k * 0.11) / 0.15))
    paste_center(c, PAGE_S, W / 2, 1050, 0.62)


FEET = [big(E_SHOE, 105).rotate(-(k * 360 / 14) - 90, expand=True, resample=Image.BICUBIC) for k in range(14)]


def s_last(c, t, g):
    c.paste(INK_BG); spotlights(c, g, ((160, 180, 255), (255, 230, 170), (160, 180, 255))); floor(c, (26, 26, 36))
    punch(c, "la1", "HIS LAST", 570, 130, t, color=WHITE, stroke=12)
    punch(c, "la2", "MOVIE", 710, 150, t - 0.12, color=GOLD, stroke=12)
    paste_center(c, big(E_CLAP_BOARD, 380), W / 2, 1070, *pop(t - 0.05))


E_CLAP_BOARD = emoji("🎬", 150)


def s_map(c, t, g):
    c.paste(gradient((20, 90, 130), (4, 20, 40)))
    punch(c, "mp1", "UNCHARTED", 550, 120, t, color=WHITE, stroke=12)
    punch(c, "mp2", "TERRITORY", 675, 120, t - 0.12, color=GOLD, stroke=12)
    paste_center(c, MAP, W / 2, 1050, *pop(t))
    d = ImageDraw.Draw(c)
    n = int(14 * ease((t - 0.3) / 1.0))
    for k in range(n):
        u = k / 13
        x, y = 330 + 400 * u, 980 + 130 * u - 90 * math.sin(u * math.pi)
        d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=(150, 40, 40, 255))
    if t > 0.9:
        paste_center(c, T("qm", "?", 190, fill=(200, 40, 40), stroke=8), 760, 1110, *pop(t - 0.9))


def s_pitch(c, t, g):
    c.paste(COBALT_BG); sparkle(c, g, 43, 20, (190, 210, 255))
    punch(c, "pi1", "THEN PITT HAD", 550, 104, t, color=WHITE, stroke=12)
    punch(c, "pi2", "AN IDEA", 670, 130, t - 0.12, color=GOLD, stroke=12)
    paste_center(c, STUNT, W / 2 + 500 * (1 - ease(t / 0.4)), 1090)
    floaty(c, big(E_BULB, 170), 800, 900, g, 1, t - 0.5)


def s_fincher(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (150, 255, 240), 20)
    punch(c, "fi1", "DAVID FINCHER", 560, 108, t, color=WHITE, stroke=12)
    paste_center(c, BUB1, W / 2, 800, *pop(t - 0.1))
    paste_center(c, CH_F, W / 2, 1085, 0.72)
    k = at(5, 4) - at(5, 3)
    if t > k:
        paste_center(c, stamp("FIGHT CLUB DIRECTOR", 62, GOLD, -3), W / 2, 1320, *pop(t - k, 0.15))


def s_cool(c, t, g):
    c.paste(SUNSET_BG); sparkle(c, g, 44, 26)
    punch(c, "tc1", "TARANTINO SAID:", 560, 92, t, color=WHITE, stroke=12)
    paste_center(c, BUB2, W / 2, 800, *pop(t - 0.35))
    floaty(c, big(E_COOL, 330), W / 2, 1120, g, 1, t - 0.45, 10)


def s_netflix(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (255, 120, 130), 18)
    punch(c, "ne1", "NOW ON NETFLIX", 560, 104, t, color=WHITE, stroke=12)
    paste_center(c, TVI, W / 2, 960)
    paste_center(c, CAR.resize((520, int(CAR.height * 520 / CAR.width))), W / 2, 1000 + 4 * math.sin(g * 18), *pop(t - 0.1))
    floaty(c, E_POP, 190, 1270, g, 1, t - 0.2)


def meter(c, y, lab, v, txt, col, t):
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([110, y, 970, y + 120], 30, fill=(255, 255, 255, 60))
    w = 860 * v / 100 * ease(t / 0.8)
    if w > 60:
        d.rounded_rectangle([110, y, 110 + w, y + 120], 30, fill=col + (255,))
    im = T(("ml", lab), lab, 56, fill=WHITE, stroke=8)
    paste_center(c, im, 110 + im.width / 2, y - 50)
    if t > 0.4:
        paste_center(c, T(("mv", txt), txt, 88, fill=WHITE, stroke=10), 470, y + 60, *pop(t - 0.4))


def s_scores(c, t, g):
    c.paste(MAGENTA_BG); sparkle(c, g, 45, 18)
    punch(c, "sc1", "THE SCORES", 540, 112, t, color=WHITE, stroke=12)
    meter(c, 800, "CRITICS", 77, "HIGH 70s", (240, 130, 60), t - 0.1)
    k = at(6, 4) - at(6, 2)
    if t > k:
        meter(c, 1090, "AUDIENCE", 90, "~90 (REPORTED)", (40, 170, 100), t - k)


def s_ate(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 46, 34)
    punch(c, "at1", "THE FANS", 590, 130, t, color=WHITE, stroke=12)
    punch(c, "at2", "ATE", 750, 190, t - 0.1, color=GOLD, stroke=14)
    for k, im in enumerate((E_POP, E_CLAP, E_FIRE)):
        floaty(c, big(im, 230), 250 + k * 290, 1100, g, k, t - 0.08 * k)


def s_q(c, t, g):
    c.paste(STAGE_BG); spotlights(c, g); floor(c)
    k = at(7, 2) - ST[7]
    punch(c, "q1", "FINCHER = W?", 500, 116, t, color=GOLD, stroke=12)
    if t > k:
        punch(c, "q2", "OR TARANTINO?", 630, 104, t - k, color=WHITE, stroke=12)
    paste_center(c, CH_F, 300, 1060, *pop(t))
    if t > k:
        paste_center(c, CH_T, 780, 1060, *pop(t - k))


CH_F, CH_T = chair(400, "FINCHER", (30, 90, 110)), chair(400, "TARANTINO", (140, 40, 40))


def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun64", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


# CUT arm (64 mod 4 = 0): hard cut at ST[1] as house style.
B = [0.0, ST[1], at(1, 3), ST[2], at(2, 3), ST[3], at(3, 2), at(3, 4), ST[4], at(4, 2), ST[5], at(5, 3), at(5, 6), ST[6],
     at(6, 2), at(6, 7), ST[7], ST[8], DUR + 0.1]
FNS = [s_open, punch_in(s_200), s_exp, s_booth, punch_in(s_oscar), s_why, s_loved, punch_in(s_ground), s_last,
       punch_in(s_map), s_pitch, s_fincher, punch_in(s_cool), s_netflix, s_scores, punch_in(s_ate), s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (0.9, ST[1] - 0.1, "c1", "HE WROTE IT!", None),
    (at(1, 3) + 0.4, ST[2] - 0.1, "c2", "PER TARANTINO", None),
    (ST[2] + 0.5, at(2, 3) - 0.05, "c3", "THE STUNTMAN", None),
    (at(2, 3) + 0.4, ST[3] - 0.1, "c4", "ONCE UPON A TIME... IN HOLLYWOOD", None),
    (at(3, 4) + 0.4, ST[4] - 0.1, "c5", "TOO FAMILIAR", None),
    (at(4, 2) + 0.4, ST[5] - 0.1, "c6", "FOR MOVIE NO. 10", None),
    (at(5, 3) + 0.4, at(5, 6) - 0.05, "c7", "4TH MOVIE WITH PITT", None),
    (ST[6] + 0.3, at(6, 2) - 0.05, "c8", "SINCE DEC 23", None),
    (at(6, 2) + 0.4, at(6, 7) - 0.05, "c9", "ROTTEN TOMATOES", None),
]
r.TEASE = (ST[1], at(3, 4), "WHY DID HE SAY NO?")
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
            r.frame(float(s)).save(f"stills/s064_{s}.png")
        sys.exit(0)
    if sys.argv[1] == "chunk":
        sys.exit(chunk(sys.argv[2], int(sys.argv[3]), int(sys.argv[4])))
    n, k = int(round(DUR * FPS)), 4
    cuts = [n * i // k for i in range(k + 1)]
    parts = [f"in/part064_{i}.mp4" for i in range(k)]
    procs = [subprocess.Popen([sys.executable, __file__, "chunk", parts[i], str(cuts[i]), str(cuts[i + 1])]) for i in range(k)]
    assert all([p.wait() == 0 for p in procs]), "a chunk failed"
    open("in/parts064.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
    os.makedirs(os.path.dirname(sys.argv[1]) or ".", exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", "in/parts064.txt", "-i", AUDIO, "-map", "0:v",
                    "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
                    "-movflags", "+faststart", sys.argv[1]], check=True)
    for p in parts + ["in/parts064.txt"]:
        os.remove(p)
