"""Live Lore Short 078 (BTS's Jungkook is the first K-pop soloist with 12 billion Spotify streams, faster than BTS.)
Reuses render.py and helper art from render033. Structure copied from render077.
Usage: python3 render078.py OUT.mp4 | python3 render078.py stills t1 t2 ...   (full renders run in 4 parallel chunks)
All visuals drawn in code: vinyl records, equaliser, stick figures, bars, calendar, emoji. No photos, likenesses, logos or
cover art; names are plain text. Music: none. Tease bar on. Opening: CONTINUOUS. Ending: FOLLOW arm (78 mod 4 = 2).
Voice: bm_george 1.26 (mod 4 = 2).
"""

import json, math, os, random, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw, ImageFilter
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, punch, paste_center, T, gradient
from render033 import (emoji, stamp, pop, punch_in, sparkle, grid_bg, calendar, spotlights, person, gamepad, glow,
                       DARK, INK_BG, GOLD_BG, NIGHT_BG, TEAL_BG, COBALT_BG, MAGENTA_BG, PINK_BG, STAGE_BG, SUNSET_BG)

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments078.json"))
ST = [s[0] for s in SEG]
RED_BG = gradient((150, 28, 40), (24, 4, 10))
GREEN_BG = gradient((16, 96, 66), (2, 14, 10))
SOFT_RED = (255, 110, 110)


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


def big(im, s):
    return im.resize((s, int(im.height * s / im.width)), Image.LANCZOS)


def fit(text, size, w, fill=WHITE):
    tx = r.text_img(text, size, fill=fill)
    return tx if tx.width <= w else tx.resize((w, int(tx.height * w / tx.width)), Image.LANCZOS)


def on_card(st, rot=-8):
    bg = Image.new("RGBA", st.size, (0, 0, 0, 0))
    ImageDraw.Draw(bg).rounded_rectangle([0, 0, bg.width - 1, bg.height - 1], 20, fill=(255, 244, 214, 255))
    bg.alpha_composite(st)
    return bg.rotate(rot, expand=True, resample=Image.BICUBIC)


MINT, CORAL, ICY, VIOLET = (120, 240, 160), (255, 120, 110), (170, 215, 255), (178, 120, 255)
PURPLE_BG = gradient((84, 48, 150), (10, 6, 30))
ARMY_BG = gradient((74, 92, 48), (12, 16, 8))
E_MIC, E_HELMET, E_TROPHY, E_FIRE, E_PAN, E_PHONES, E_SUN, E_MOON, E_CLIP, E_ARM = (emoji(ch, 170) for ch in [
    "\U0001F3A4", "\U0001FA96", "\U0001F3C6", "\U0001F525", "\U0001F373", "\U0001F3A7", "\U0001F31E", "\U0001F31B",
    "\U0001F4CB", "\U0001F4AA"])


def vinyl(w=560, col=(178, 120, 255), text=""):
    """Original generic vinyl record with a coloured label."""
    im = Image.new("RGBA", (w, w), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([0, 0, w - 1, w - 1], fill=(16, 16, 22, 255), outline=(96, 98, 116, 255), width=max(3, w // 90))
    for k in range(5):
        q = w * (.06 + .055 * k)
        d.ellipse([q, q, w - q, w - q], outline=(52, 54, 68, 255), width=max(1, w // 180))
    for a0 in (20, 200):
        d.pieslice([w * .03, w * .03, w * .97, w * .97], a0, a0 + 22, fill=(70, 72, 92, 255))
    d.ellipse([w * .31, w * .31, w * .69, w * .69], fill=col + (255,))
    if text:
        t_ = fit(text, int(w * .16), int(w * .32), (20, 16, 34))
        im.alpha_composite(t_, ((w - t_.width) // 2, int(w * .5 - t_.height / 2)))
    else:
        d.rectangle([w * .47, w * .34, w * .53, w * .42], fill=(255, 255, 255, 255))
        d.ellipse([w * .475, w * .475, w * .525, w * .525], fill=(16, 16, 22, 255))
    return im


REC = vinyl(600)
COLS = [(178, 120, 255), (255, 120, 110), (120, 240, 160), (255, 206, 90), (110, 180, 255)]
MINI = [vinyl(150, c_) for c_ in COLS]
REC7, REC_Q1, REC_Q2 = vinyl(560, (255, 206, 90)), vinyl(400, (255, 206, 90)), vinyl(400, (110, 180, 255))
SOLO, BAND = person(GOLD, 420), person((120, 130, 170), 250)
SOLO_S = person(GOLD, 230)


def spin(im, g, v=60):
    return im.rotate(-g * v, resample=Image.BICUBIC)


def eq(c, g, base=1330, col=(178, 120, 255), a=120, n=18):
    """Bouncing equaliser along the bottom."""
    d = ImageDraw.Draw(c, "RGBA")
    for i in range(n):
        h = 60 + 150 * abs(math.sin(g * (3 + i % 5) + i * 1.7))
        x = 20 + i * (W - 40) / n
        d.rounded_rectangle([x, base - h, x + 42, base], 10, fill=col + (a,))


def seven_people(c, x0, x1, y, im, sc=1.0):
    for i in range(7):
        paste_center(c, im, x0 + (x1 - x0) * i / 6, y + (26 if i % 2 else 0), sc)


def s_open(c, t, g):
    """CONTINUOUS opening: sentences 1 and 2 share one stage (record, race, 19 records), slow push-in."""
    fast, two, nt = at(0, 5), ST[1], at(1, 3)
    tmp = Image.new("RGBA", (W, H))
    tmp.paste(PURPLE_BG); spotlights(tmp, g); eq(tmp, g)
    if t < fast:
        punch(tmp, "h1", "JUNGKOOK", 520, 150, t + .3, color=WHITE, stroke=14)
        paste_center(tmp, spin(REC, g, 120), W / 2, 960)
        if t > at(0, 3):
            punch(tmp, "h2", "12 BILLION", 960, 172, t - at(0, 3), color=GOLD, stroke=18)
    elif t < two:
        k = (t - fast) / (two - fast)
        punch(tmp, "h3", "FASTER THAN BTS?!", 520, 86, t - fast, color=GOLD, stroke=14)
        d = ImageDraw.Draw(tmp, "RGBA")
        for y in (900, 1240):
            d.rounded_rectangle([40, y, W - 40, y + 14], 7, fill=(255, 255, 255, 90))
        paste_center(tmp, SOLO_S, 160 + 740 * ease(k * 1.2), 782 + 8 * math.sin(g * 16))
        x = 60 + 170 * k
        seven_people(tmp, x, x + 420, 1125 + 5 * math.sin(g * 12), BAND, .75)
    elif t < nt:
        punch(tmp, "o1", "HOW MANY SONGS?", 580, 86, t - two, color=WHITE, stroke=12)
        paste_center(tmp, spin(REC, g, 120), W / 2, 970, .95)
    else:
        punch(tmp, "o2", "JUST 19", 625, 150, t - nt, color=GOLD, stroke=16)
        for i in range(19):
            row, col_ = (i // 7, i % 7) if i < 14 else (2, i - 14 + 1)
            sc, al = pop(t - nt - i * .035)
            paste_center(tmp, MINI[i % 5], 120 + col_ * 140, 810 + row * 165, sc * .88, al)
    k = 1.0 + 0.05 * min(1, t / ST[2])
    b = tmp.resize((int(W * k), int(H * k)), Image.BILINEAR)
    ox, oy = (b.width - W) // 2, (b.height - H) // 2
    c.paste(b.crop((ox, oy, ox + W, oy + H)))


def camo(c, g):
    d, rnd = ImageDraw.Draw(c, "RGBA"), random.Random(9)
    for _ in range(46):
        x, y, w = rnd.uniform(-80, W), rnd.uniform(0, H), rnd.uniform(90, 260)
        d.ellipse([x + 12 * math.sin(g + y), y, x + w, y + w * .45], fill=rnd.choice([(40, 54, 26, 120), (96, 104, 60, 90), (24, 30, 16, 120)]))


CAL18 = calendar("MONTHS", "18", (74, 104, 44))


def bar(c, x, base, h, w, col, top="", lab="", size=80):
    d = ImageDraw.Draw(c)
    if h > 4:
        d.rounded_rectangle([x - w / 2, base - h, x + w / 2, base], min(22, h / 2), fill=col + (255,), outline=WHITE + (255,), width=6)
    if top:
        paste_center(c, T(("bt", top, size), top, size, fill=WHITE, stroke=10), x, base - h - 60)
    if lab:
        paste_center(c, T(("bl", lab), lab, 46, fill=WHITE, stroke=8), x, base + 40)


def s_army(c, t, g):
    c.paste(ARMY_BG); camo(c, g)
    paste_center(c, CAL18, W / 2, 910, *pop(t))
    paste_center(c, big(E_HELMET, 250), 860, 1190 + 8 * math.sin(g * 6), *pop(t - .25))


def s_salute(c, t, g):
    c.paste(ARMY_BG); camo(c, g)
    punch(c, "ar", "IN THE ARMY", 600, 128, t, color=WHITE, stroke=16)
    paste_center(c, person((150, 170, 100), 460), W / 2, 1090, *pop(t))
    paste_center(c, big(E_HELMET, 270), W / 2, 850, *pop(t - .1))


def s_first(c, t, g):
    c.paste(GOLD_BG); spotlights(c, g); sparkle(c, g, 71, 50)
    punch(c, "fi", "THE FIRST", 610, 150, t, color=WHITE, stroke=16)
    paste_center(c, big(E_TROPHY, 480), W / 2, 1000 + 8 * math.sin(g * 6), *pop(t))


def s_twelve(c, t, g):
    c.paste(COBALT_BG); eq(c, g, 1340, (90, 150, 255), 130)
    v = int(12_000_000_000 * ease(t / .9))
    paste_center(c, r.text_img(f"{v:,}", 100, fill=GOLD, stroke=12), W / 2, 760, *pop(t))
    punch(c, "sp", "STREAMS", 930, 130, t - .3, color=WHITE, stroke=14)


def s_band(c, t, g):
    c.paste(NIGHT_BG); spotlights(c, g)
    seven_people(c, 150, 930, 1130 + 4 * math.sin(g * 6), BAND, 1.05)
    punch(c, "b7", "7+ YEARS", 660, 180, t, color=ICY, stroke=16)


def s_race(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (170, 255, 250), 18)
    k = ease(t / .7)
    bar(c, 320, 1235, 520 * k, 270, (90, 110, 170), "7+ YRS", "BTS", 92)
    bar(c, 760, 1235, 346 * k, 270, (222, 160, 40), "UNDER 5", "JUNGKOOK", 92)


COOKED = on_card(stamp("COOKED", 150, (200, 30, 40), 0), -9)


def s_cooked(c, t, g):
    c.paste(RED_BG); spotlights(c, g)
    seven_people(c, 150, 930, 900, BAND, 1.05)
    for i in range(6):
        paste_center(c, E_FIRE, 120 + i * 168, 1090 + 14 * math.sin(g * 9 + i), 1.0 + .08 * math.sin(g * 11 + i * 2))
    if t > at(5, 2) - ST[5]:
        paste_center(c, COOKED, W / 2, 740, *pop(t - at(5, 2) + ST[5]))


def s_how(c, t, g):
    c.paste(MAGENTA_BG); sparkle(c, g, 73, 40)
    punch(c, "hw", "HOW?!", 640, 250, t, color=GOLD, stroke=18)
    paste_center(c, spin(REC, g, 160), W / 2, 1060, .75)


def s_carry(c, t, g):
    c.paste(COBALT_BG); spotlights(c, g)
    bob = 8 * math.sin(g * 9)
    paste_center(c, spin(REC7, g, 60), W / 2, 760 + bob, *pop(t))
    paste_center(c, person(GOLD, 330), W / 2, 1190 + bob * .4)
    for sx in (-1, 1):
        paste_center(c, big(E_ARM if sx > 0 else E_ARM.transpose(Image.FLIP_LEFT_RIGHT), 150), W / 2 + sx * 190, 1090 + bob)


def s_seven(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 74, 50)
    punch(c, "sv", "“SEVEN”", 560, 170, t, color=WHITE, stroke=16)
    paste_center(c, spin(REC7, g, 120), W / 2, 980, 1.02)
    if t > at(6, 6) - ST[6] - (at(6, 4) - ST[6]):
        punch(c, "3b", "3 BILLION+", 980, 168, t - at(6, 6) + at(6, 4), color=GOLD, stroke=18)


def s_share(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (170, 255, 250), 18)
    punch(c, "qr", "ABOUT 1 IN 4", 560, 126, t, color=GOLD, stroke=16)
    d = ImageDraw.Draw(c, "RGBA")
    box = [W / 2 - 300, 690, W / 2 + 300, 1290]
    d.ellipse(box, fill=(60, 74, 120, 255), outline=WHITE + (255,), width=8)
    d.pieslice(box, -90, -90 + 95 * ease(t / .6), fill=(255, 206, 90, 255), outline=WHITE + (255,), width=6)
    paste_center(c, T("psv", "SEVEN", 56, fill=(24, 18, 34)), W / 2 + 128, 870, alpha=ease((t - .4) / .2))


def s_catch(c, t, g):
    c.paste(INK_BG); spotlights(c, g)
    punch(c, "ca", "THE CATCH", 600, 150, t, color=CORAL, stroke=16)
    paste_center(c, big(E_PHONES, 440), W / 2, 980 + 8 * math.sin(g * 6), *pop(t))


def s_feat(c, t, g):
    c.paste(PURPLE_BG); eq(c, g)
    punch(c, "fe", "+ FEATURES", 580, 140, t, color=GOLD, stroke=16)
    for x, im, dl in ((330, SOLO, 0), (750, person(ICY, 420), .3)):
        paste_center(c, im, x, 1010, *pop(t - dl))
        paste_center(c, big(E_MIC, 130), x + 120, 960 + 6 * math.sin(g * 8 + x), *pop(t - dl))


def arrow(col, flip=False):
    im = Image.new("RGBA", (420, 300), (0, 0, 0, 0))
    ImageDraw.Draw(im).polygon([(0, 150), (180, 0), (180, 90), (420, 90), (420, 210), (180, 210), (180, 300)], fill=col + (255,))
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im


AR_L, AR_R = arrow((255, 120, 110)), arrow((110, 180, 255), True)


def s_lr(c, t, g):
    c.paste(MAGENTA_BG); grid_bg(c, g, (255, 190, 240), 18)
    sw = 18 * math.sin(g * 9)
    paste_center(c, AR_L, 290 - sw, 830, *pop(t))
    paste_center(c, AR_R, 790 + sw, 830, *pop(t - .2))
    punch(c, "le", "LEFT AND RIGHT", 590, 104, t, color=WHITE, stroke=14)
    if t > at(7, 8) - at(7, 6):
        punch(c, "cp", "CHARLIE PUTH", 1130, 116, t - at(7, 8) + at(7, 6), color=GOLD, stroke=14)


HALF = Image.new("L", (W, H), 0)
ImageDraw.Draw(HALF).polygon([(W / 2 + 60, 0), (W, 0), (W, H), (W / 2 - 60, H)], fill=255)


def s_q(c, t, g):
    c.paste(gradient((40, 80, 170), (6, 10, 30)))
    c.paste(gradient((190, 120, 30), (30, 14, 4)), (0, 0), Image.eval(HALF, lambda v: 255 - v))
    a_, b_ = at(8, 2) - ST[8], at(8, 4) - ST[8]
    if t > a_:
        paste_center(c, spin(REC_Q1, g, 110), 270, 900, *pop(t - a_))
        paste_center(c, T("qa", "SEVEN", 72, fill=WHITE, stroke=10), 270, 1170, *pop(t - a_))
    if t > b_:
        paste_center(c, spin(REC_Q2, g, 110), 810, 900, *pop(t - b_))
        paste_center(c, T("qb1", "STANDING", 66, fill=WHITE, stroke=10), 810, 1160, *pop(t - b_))
        paste_center(c, T("qb2", "NEXT TO YOU", 66, fill=WHITE, stroke=10), 810, 1235, *pop(t - b_))
    punch(c, "qq", "BEST SONG?", 560, 140, t, color=GOLD, stroke=16)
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
B = [0.0, ST[2], at(2, 3), ST[3], at(3, 3), ST[4], at(4, 4), ST[5], ST[6], at(6, 1), at(6, 4), at(6, 7), ST[7], at(7, 2), at(7, 6),
     ST[8], ST[9], DUR + 0.1]
FNS = [s_open, s_army, punch_in(s_salute), s_first, punch_in(s_twelve), s_band, punch_in(s_race), s_cooked, punch_in(s_how), s_carry,
       punch_in(s_seven), s_share, s_catch, punch_in(s_feat), s_lr, s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (0.4, at(0, 5) - 0.05, "c1", "BTS STAR GOES SOLO", None),
    (at(0, 5) + 0.2, ST[1] - 0.05, "c1b", "PLOT TWIST", None),
    (at(1, 3) + 0.2, ST[2] - 0.1, "c2", "OWN SONGS, REPORTEDLY", None),
    (ST[2] + 0.2, ST[3] - 0.1, "c3", "MILITARY SERVICE", None),
    (ST[3] + 0.2, at(3, 3) - 0.05, "c4", "K-POP SOLO ARTIST", None),
    (at(3, 3) + 0.2, ST[4] - 0.1, "c5", "ON SPOTIFY", None),
    (ST[4] + 0.2, ST[5] - 0.1, "c6", "TIME TO 12 BILLION", None),
    (at(6, 1) + 0.2, at(6, 4) - 0.05, "c7", "1 SONG, HEAVY LIFTING", None),
    (at(6, 4) + 0.2, at(6, 7) - 0.05, "c8", "HIS BIGGEST SONG", None),
    (at(6, 7) + 0.2, ST[7] - 0.1, "c9", "OF ALL HIS STREAMS", None),
    (at(7, 2) + 0.2, at(7, 6) - 0.05, "c10", "GUEST SPOTS COUNT", None),
    (at(7, 6) + 0.2, ST[8] - 0.1, "c11", "1.2 BILLION STREAMS", None),
]
r.TEASE = (ST[1], ST[6], "HOW DID HE DO IT?")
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
            r.frame(float(s)).save(f"stills/s078_{s}.png")
        sys.exit(0)
    if sys.argv[1] == "chunk":
        sys.exit(chunk(sys.argv[2], int(sys.argv[3]), int(sys.argv[4])))
    n, k = int(round(DUR * FPS)), 4
    cuts = [n * i // k for i in range(k + 1)]
    parts = [f"in/part078_{i}.mp4" for i in range(k)]
    procs = [subprocess.Popen([sys.executable, __file__, "chunk", parts[i], str(cuts[i]), str(cuts[i + 1])]) for i in range(k)]
    assert all([p.wait() == 0 for p in procs]), "a chunk failed"
    open("in/parts078.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
    os.makedirs(os.path.dirname(sys.argv[1]) or ".", exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", "in/parts078.txt", "-i", AUDIO, "-map", "0:v",
                    "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
                    "-movflags", "+faststart", sys.argv[1]], check=True)
    for p in parts + ["in/parts078.txt"]:
        os.remove(p)
