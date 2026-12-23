"""Live Lore Short 063 (Clint Eastwood died Dec 22 2026 at 96, at his ranch in Carmel, per his family; Universal
dropped him in the 1950s, over his Adam's apple according to Burt Reynolds; Rawhide; A Fistful of Dollars for $15,000;
four Oscars; oldest Best Director winner at 74; directed Juror #2 at 94.)
Reuses render.py and helper art from render033; clapboard/rim copied from render059.
Usage: python3 render063.py OUT.mp4 [start end] | python3 render063.py stills t1 t2 ...
All visuals drawn in code: generic cowboy silhouette (no face, no likeness, no weapon), desert, ranch, studio gate, TV,
clapboard, generic star awards (not the Academy statuette), jury chairs. No photos, posters, logos or footage.
Music: none. Tease bar on. Opening cut test: 63 mod 4 = 3 -> CUT at ST[1]. Voice: bm_george 1.26 (mod 4 = 3).
Tone: a death, so respectful: no jokes or party emoji on the memorial scenes.
"""

import json, math, random, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, punch, paste_center, T, gradient
from render033 import (emoji, stamp, pop, punch_in, sparkle, grid_bg, spotlights, RED, INK_BG, GOLD_BG, NIGHT_BG,
                       TEAL_BG, COBALT_BG, STAGE_BG)

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments063.json"))
ST = [s[0] for s in SEG]
DUSK_BG = gradient((90, 30, 70), (240, 120, 50))
DAY_BG = gradient((60, 130, 170), (240, 200, 130))
MEM_BG = gradient((22, 24, 40), (90, 50, 50))
E_TV, E_MONEY, E_GLOBE, E_CLOCK, E_SCALE, E_Q, E_DOWN = (
    emoji(ch, 150) for ch in ["📺", "💵", "🌍", "⏰", "⚖️", "❓", "👇"])
INKY = (14, 8, 12)


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


def floaty(c, im, x, y, g, k, t, amp=14):
    paste_center(c, im, x + amp * math.sin(g * 3 + k), y + amp * math.cos(g * 2.5 + k * 1.3), *pop(t))


def cowboy(h=620, col=INKY, band=(150, 80, 40), poncho=True):
    """Generic cowboy silhouette from behind/front: wide hat, shoulders, poncho. No face, no weapon."""
    w = int(h * 0.8)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = col + (255,)
    d.ellipse([w * 0.37, h * 0.1, w * 0.63, h * 0.37], fill=f)                       # head
    d.rectangle([w * 0.43, h * 0.32, w * 0.57, h * 0.44], fill=f)                    # neck
    d.ellipse([w * 0.12, h * 0.13, w * 0.88, h * 0.21], fill=f)                      # brim
    d.polygon([(w * 0.33, h * 0.17), (w * 0.37, h * 0.01), (w * 0.46, h * 0.035), (w * 0.54, h * 0.035),
               (w * 0.63, h * 0.01), (w * 0.67, h * 0.17)], fill=f)                  # crown
    d.rectangle([w * 0.345, h * 0.125, w * 0.655, h * 0.15], fill=band + (255,))
    d.polygon([(w * 0.42, h * 0.38), (w * 0.58, h * 0.38), (w * 0.88, h * 0.5), (w * 0.98, h), (w * 0.02, h),
               (w * 0.12, h * 0.5)], fill=f)                                         # body
    if poncho:
        for k in range(3):
            y = h * (0.66 + k * 0.1)
            d.line([(w * (0.12 - k * 0.02), y), (w * 0.5, y + h * 0.05), (w * (0.88 + k * 0.02), y)],
                   fill=band + (255,), width=max(3, int(h * 0.012)))
    return im


def profile(h=620, col=(24, 20, 34)):
    """Generic side-on head and neck (no likeness) with a cartoonishly large Adam's apple."""
    w = h
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = col + (255,)
    d.ellipse([w * 0.24, h * 0.02, w * 0.68, h * 0.5], fill=f)
    d.polygon([(w * 0.64, h * 0.2), (w * 0.76, h * 0.32), (w * 0.65, h * 0.35)], fill=f)
    d.rounded_rectangle([w * 0.42, h * 0.3, w * 0.68, h * 0.53], int(w * 0.05), fill=f)
    d.polygon([(w * 0.3, h * 0.38), (w * 0.57, h * 0.45), (w * 0.57, h * 0.84), (w * 0.27, h * 0.84)], fill=f)
    d.polygon([(w * 0.05, h), (w * 0.14, h * 0.84), (w * 0.27, h * 0.77), (w * 0.57, h * 0.77), (w * 0.78, h * 0.88),
               (w * 0.86, h)], fill=f)
    d.ellipse([w * 0.5, h * 0.59, w * 0.65, h * 0.71], fill=GOLD + (255,))
    return im


def rim(im, col, a=150):
    """Coloured glow behind a silhouette so it reads on dark backgrounds."""
    from PIL import ImageFilter
    m = im.split()[3].filter(ImageFilter.GaussianBlur(18))
    g = Image.new("RGBA", im.size, col + (0,))
    g.putalpha(m.point(lambda v: min(255, int(v * a / 100))))
    out = Image.new("RGBA", im.size, (0, 0, 0, 0))
    out.alpha_composite(g)
    out.alpha_composite(im)
    return out


def clapboard(w=420, txt="BOND 26"):
    h = int(w * 0.85)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([0, h * 0.25, w, h], fill=(25, 25, 30, 255))
    d.rectangle([0, 0, w, h * 0.2], fill=(240, 240, 240, 255))
    for i in range(6):
        x = i * w / 5
        d.polygon([(x, 0), (x + w * 0.1, 0), (x + w * 0.02, h * 0.2), (x - w * 0.08, h * 0.2)], fill=(25, 25, 30, 255))
    for k in range(3):
        y = h * (0.42 + k * 0.18)
        d.line([(w * 0.06, y), (w * 0.94, y)], fill=(200, 200, 210, 255), width=4)
    tx = r.text_img(txt, int(w * 0.09), fill=WHITE, weight="ExtraBold")
    im.alpha_composite(tx, (int((w - tx.width) / 2), int(h * 0.27)))
    return im




def desert(c, g, col=(60, 24, 30), base=1230, sun=True):
    d = ImageDraw.Draw(c)
    if sun:
        d.ellipse([W / 2 - 250, base - 420, W / 2 + 250, base + 80], fill=(255, 205, 110, 255))
    d.polygon([(0, base), (60, base - 170), (250, base - 170), (310, base)], fill=(110, 42, 44, 255))
    d.polygon([(780, base), (830, base - 230), (1010, base - 230), (1080, base)], fill=(110, 42, 44, 255))
    d.rectangle([0, base, W, H], fill=col + (255,))
    for x, s in ((150, 1.0), (930, 0.8)):
        y = base + 60
        d.rounded_rectangle([x - 14 * s, y - 170 * s, x + 14 * s, y], 12, fill=INKY + (255,))
        d.rounded_rectangle([x - 60 * s, y - 120 * s, x - 38 * s, y - 60 * s], 9, fill=INKY + (255,))
        d.rectangle([x - 50 * s, y - 80 * s, x, y - 60 * s], fill=INKY + (255,))
        d.rounded_rectangle([x + 38 * s, y - 145 * s, x + 60 * s, y - 85 * s], 9, fill=INKY + (255,))
        d.rectangle([x, y - 105 * s, x + 50 * s, y - 85 * s], fill=INKY + (255,))


def tv_set(w=720):
    h = int(w * 0.72)
    im = Image.new("RGBA", (w, h + 60), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.line([(w * 0.25, h), (w * 0.18, h + 58)], fill=(60, 36, 22, 255), width=18)
    d.line([(w * 0.75, h), (w * 0.82, h + 58)], fill=(60, 36, 22, 255), width=18)
    d.rounded_rectangle([0, 0, w, h], 40, fill=(110, 68, 40, 255))
    d.rounded_rectangle([w * 0.05, h * 0.07, w * 0.78, h * 0.93], 50, fill=(196, 200, 205, 255))
    d.rectangle([w * 0.06, h * 0.72, w * 0.77, h * 0.86], fill=(130, 134, 140, 255))
    for k in range(2):
        d.ellipse([w * 0.84, h * (0.15 + k * 0.2), w * 0.94, h * (0.15 + k * 0.2) + w * 0.1], fill=(230, 200, 150, 255))
    for k in range(5):
        d.line([(w * 0.83, h * (0.62 + k * 0.06)), (w * 0.95, h * (0.62 + k * 0.06))], fill=(60, 36, 22, 255), width=6)
    cb = cowboy(int(h * 0.68), (40, 42, 48), (120, 124, 130), False)
    im.alpha_composite(cb, (int(w * 0.415 - cb.width / 2), int(h * 0.18)))
    return im


def star_award(h=300):
    a = r.AWARD
    return a.resize((int(a.width * h / a.height), h))


CB = cowboy(640)
CB_S = rim(cowboy(430), GOLD)
PROF = rim(profile(600), (255, 220, 150))
TV = tv_set()
CLAP = clapboard(420, "DIRECTOR")
AW = star_award(300)


def s_open(c, t, g):
    lt = t + 0.3  # hook text on frame 0 (mute-proof)
    c.paste(DUSK_BG); desert(c, g)
    paste_center(c, CB, W / 2, 1090 - 6 * t)
    punch(c, "h1", "CLINT EASTWOOD", 560, 94, lt, color=WHITE, stroke=12)
    b = at(0, 3)
    if t < b:
        punch(c, "h2", "HOLLYWOOD LEGEND", 690, 84, lt - 0.05, color=GOLD, stroke=12)
    else:
        punch(c, "h3", "DROPPED BY A STUDIO", 690, 78, t - b, color=(255, 110, 90), stroke=12)
    if t > at(0, 5):
        paste_center(c, stamp("BUT WHY?!", 100, GOLD), W / 2, 1240, *pop(t - at(0, 5), 0.15))


def s_burt(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, (120, 200, 255), 24)
    punch(c, "b1", "BURT REYNOLDS", 640, 104, t, color=WHITE, stroke=12)
    punch(c, "b2", "TOLD THE STORY", 760, 84, t - 0.05, color=GOLD, stroke=12)
    s, a = pop(t - 0.2)
    if a > 0:
        b = Image.new("RGBA", (800, 380), (0, 0, 0, 0))
        d = ImageDraw.Draw(b)
        d.rounded_rectangle([0, 0, 800, 300], 60, fill=(245, 246, 250, 255))
        d.polygon([(150, 290), (290, 290), (150, 378)], fill=(245, 246, 250, 255))
        for k in range(3):
            y = 150 + 18 * math.sin(g * 7 - k * 0.8)
            d.ellipse([270 + k * 110, y - 28, 326 + k * 110, y + 28], fill=(40, 60, 120, 255))
        paste_center(c, b, W / 2, 1060, s, a)


def s_apple(c, t, g):
    c.paste(TEAL_BG); sparkle(c, g, 6, 20, (160, 255, 240))
    punch(c, "a1", "HIS ADAM'S APPLE", 620, 86, t, color=WHITE, stroke=12)
    paste_center(c, PROF, W / 2 - 60, 1010, *pop(t))
    if t > 0.5:
        k = 14 * math.sin(g * 8)
        d = ImageDraw.Draw(c)
        x, y = 640 + k, 1100
        d.line([(x + 60, y), (x + 250, y)], fill=(255, 100, 90, 255), width=22)
        d.polygon([(x, y), (x + 80, y - 48), (x + 80, y + 48)], fill=(255, 100, 90, 255))
    if t > 1.2:
        paste_center(c, stamp("TOO FAR OUT?!", 76, (255, 110, 90)), W / 2, 1290, *pop(t - 1.2, 0.15))


def s_mem(c, t, g):
    c.paste(MEM_BG); sparkle(c, g, 11, 26, (255, 230, 190))
    punch(c, "m1", "CLINT EASTWOOD", 620, 104, t, color=WHITE, stroke=10)
    punch(c, "m2", "1930 - 2026", 750, 96, t - 0.1, color=GOLD, stroke=10)
    paste_center(c, CB_S, W / 2, 1090, alpha=ease(t / 0.4))


def s_ranch(c, t, g):
    c.paste(DUSK_BG)
    d = ImageDraw.Draw(c)
    d.ellipse([380, 800, 700, 1120], fill=(255, 214, 140, 255))
    d.polygon([(0, 1130), (260, 980), (560, 1090), (820, 960), (W, 1090), (W, H), (0, H)], fill=(96, 44, 56, 255))
    d.rectangle([0, 1180, W, H], fill=(48, 24, 30, 255))
    d.rectangle([330, 1050, 750, 1200], fill=INKY + (255,))
    d.polygon([(290, 1060), (400, 950), (680, 950), (790, 1060)], fill=(30, 16, 22, 255))
    for x in (390, 500, 640):
        d.rectangle([x, 1090, x + 50, 1140], fill=(255, 200, 100, 255))
    for x in range(0, W + 1, 120):
        d.rectangle([x - 8, 1190, x + 8, 1300], fill=(90, 56, 44, 255))
    for y in (1215, 1260):
        d.rectangle([0, y, W, y + 12], fill=(90, 56, 44, 255))
    punch(c, "r1", "PEACEFULLY,", 600, 100, t, color=WHITE, stroke=12)
    punch(c, "r2", "AT HIS RANCH", 720, 100, t - 0.05, color=GOLD, stroke=12)


def s_studio(c, t, g):
    c.paste(INK_BG); spotlights(c, t, ((255, 230, 150),))
    d = ImageDraw.Draw(c)
    k = ease((t - 0.2) / 0.7)
    d.rectangle([190, 850, 890, 1330], fill=(255, 226, 160, 255))
    cb = CB_S.resize((230, 288))
    paste_center(c, cb, W / 2, 1180)
    for s in (0, 1):
        x0 = 190 - 350 * (1 - k) if s == 0 else 540 + 350 * (1 - k)
        d.rectangle([max(0, x0), 850, min(W, x0 + 350), 1330], fill=(84, 92, 116, 255), outline=(30, 34, 46, 255), width=8)
    d.rectangle([140, 800, 940, 860], fill=(130, 140, 170, 255))
    d.rectangle([130, 800, 190, 1330], fill=(130, 140, 170, 255))
    d.rectangle([890, 800, 950, 1330], fill=(130, 140, 170, 255))
    punch(c, "s1", "THE STUDIO", 580, 100, t, color=WHITE, stroke=12)
    punch(c, "s2", "LET HIM GO", 700, 100, t - 0.05, color=(255, 110, 90), stroke=12)


def s_raw(c, t, g):
    c.paste(GOLD_BG); grid_bg(c, g, (255, 220, 150), 20)
    punch(c, "w1", "RAWHIDE", 630, 140, t, color=WHITE, stroke=14)
    paste_center(c, TV, W / 2, 1050 + 5 * math.sin(g * 2), *pop(t - 0.1))


def s_europe(c, t, g):
    c.paste(DAY_BG); desert(c, g, (176, 112, 60), 1230)
    punch(c, "e1", "A FISTFUL", 590, 112, t, color=WHITE, stroke=14)
    punch(c, "e2", "OF DOLLARS", 720, 112, t - 0.05, color=GOLD, stroke=14)
    paste_center(c, cowboy_small, W / 2 - 40, 1120, *pop(t - 0.1))
    floaty(c, E_GLOBE, W - 210, 940, g, 1, t - 0.3, 10)


def s_15k(c, t, g):
    c.paste(TEAL_BG); sparkle(c, g, 5, 26, (170, 255, 200))
    punch(c, "k1", "HIS PAY", 640, 100, t, color=WHITE, stroke=12)
    v = f"${int(15000 * ease(t / 0.7)):,}"
    paste_center(c, T(("cnt", v), v, 220, fill=GOLD, stroke=14), W / 2, 860)
    for k in range(4):
        floaty(c, E_MONEY, 200 + k * 225, 1130 + 50 * (k % 2), g, k, t - 0.2 - 0.08 * k, 12)


def s_star(c, t, g):
    c.paste(STAGE_BG); spotlights(c, t); sparkle(c, g, 9, 30)
    punch(c, "st1", "MOVIE STAR", 640, 128, t, color=GOLD, stroke=14)
    paste_center(c, CB_S, W / 2, 1050, *pop(t - 0.05))


def s_dir(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, (120, 200, 255), 24)
    punch(c, "d1", "THEN HE DIRECTED", 640, 88, t, color=WHITE, stroke=12)
    paste_center(c, CLAP, W / 2, 1010 + 6 * math.sin(g * 2), *pop(t))


def s_osc(c, t, g):
    c.paste(NIGHT_BG); sparkle(c, g, 12, 30)
    punch(c, "o1", "4 OSCARS", 640, 150, t, color=GOLD, stroke=14)
    for k in range(4):
        paste_center(c, AW, 165 + k * 250, 1030 + 8 * math.sin(g * 3 + k), *pop(t - 0.1 - 0.12 * k))


def s_74(c, t, g):
    c.paste(STAGE_BG); sparkle(c, g, 14, 26)
    punch(c, "n1", "74", 780, 340, t, color=GOLD, stroke=18)
    punch(c, "n2", "YEARS OLD", 1010, 100, t - 0.1, color=WHITE, stroke=12)
    paste_center(c, AW.resize((200, 246)), W / 2, 1210, *pop(t - 0.2))


def s_oldest(c, t, g):
    c.paste(GOLD_BG); spotlights(c, t, ((255, 230, 150), (255, 200, 120)))
    punch(c, "q1", "OLDEST EVER", 620, 124, t, color=WHITE, stroke=14)
    punch(c, "q2", "BEST DIRECTOR WINNER", 750, 66, t - 0.05, color=GOLD, stroke=12)
    paste_center(c, r.AWARD.resize((380, 468)), W / 2, 1060 + 6 * math.sin(g * 2), *pop(t - 0.1))


def s_94(c, t, g):
    c.paste(INK_BG); sparkle(c, g, 21, 26, (160, 200, 255))
    punch(c, "f1", "94", 800, 360, t, color=GOLD, stroke=18)
    punch(c, "f2", "STILL DIRECTING", 1050, 96, t - 0.1, color=WHITE, stroke=12)


def s_juror(c, t, g):
    c.paste(COBALT_BG)
    punch(c, "j1", "JUROR #2", 640, 140, t, color=WHITE, stroke=14)
    d = ImageDraw.Draw(c)
    for k in range(12):
        x, y = 165 + (k % 6) * 150, 900 + (k // 6) * 190
        col = GOLD if k == 1 else (110, 120, 160)
        d.rounded_rectangle([x - 50, y - 60, x + 50, y + 50], 20, fill=col + (255,))
        d.rounded_rectangle([x - 60, y + 30, x + 60, y + 70], 14, fill=tuple(int(v * 0.75) for v in col) + (255,))
    paste_center(c, T("two", "2", 80, fill=(20, 20, 30)), 315, 893)
    floaty(c, E_SCALE, W / 2, 1255, g, 1, t - 0.1, 6)


def s_q(c, t, g):
    c.paste(DUSK_BG); desert(c, g)
    paste_center(c, CB_S, W / 2, 1130)
    punch(c, "qq1", "YOUR FAVOURITE", 580, 100, t, color=WHITE, stroke=12)
    punch(c, "qq2", "EASTWOOD MOVIE?", 700, 86, t - 0.05, color=GOLD, stroke=12)
    floaty(c, E_DOWN, W - 190, 960, g, 1, t - 0.2, 14)


def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun63", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


cowboy_small = cowboy(440)
# CUT arm (63 mod 4 = 3): hard cut at ST[1] as house style.
B = [0.0, ST[1], at(1, 4), ST[2], at(2, 3), ST[3], at(3, 2), ST[4], at(4, 3), at(4, 4), ST[5], at(5, 2), at(5, 3),
     at(5, 5), ST[6], at(6, 2), ST[7], ST[8], DUR + 0.1]
FNS = [s_open, s_burt, punch_in(s_apple), s_mem, s_ranch, s_studio, punch_in(s_raw), s_europe, punch_in(s_15k), s_star,
       s_dir, punch_in(s_osc), s_74, punch_in(s_oldest), s_94, punch_in(s_juror), s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (1.2, ST[1] - 0.1, "c1", "UNIVERSAL, 1950s", None),
    (ST[1] + 1.2, ST[2] - 0.1, "c2", "ACCORDING TO REYNOLDS", None),
    (ST[2] + 1.0, ST[3] - 0.1, "c3", "DEC 22, 2026", None),
    (at(3, 2) + 0.4, ST[4] - 0.1, "c4", "ON TV FROM 1959", None),
    (ST[4] + 1.0, ST[5] - 0.1, "c5", "DIR. SERGIO LEONE, 1964", None),
    (at(5, 3) + 0.4, ST[6] - 0.1, "c6", "MILLION DOLLAR BABY, 2005", None),
    (at(6, 2) + 0.3, ST[7] - 0.1, "c7", "RELEASED IN 2024", None),
]
r.TEASE = (ST[1], at(5, 5), "WHICH RECORD DID HE SET?")
assert r.TEASE[1] - r.TEASE[0] <= 25.5
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s063_{s}.png")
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
