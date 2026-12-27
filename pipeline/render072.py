"""Live Lore Short 072 (The Angry Birds Movie 3: lowest critic score of the series on Rotten Tomatoes, in the 20s, but the best
CinemaScore of the series, A-; part 2 was the best-reviewed video game movie when it came out in 2019.)
Reuses render.py and helper art from render033.
Usage: python3 render072.py OUT.mp4 | python3 render072.py stills t1 t2 ...   (full renders run in 4 parallel chunks)
All visuals drawn in code: generic slingshot, crates, score meters, report card, emoji. No film footage, character designs, posters
or logos; names are plain text.
Music: none. Tease bar on. Opening: CONTINUOUS. Ending: RECAP arm (72 mod 4 = 0). Voice: bm_george 1.18 (mod 4 = 0).
"""

import json, math, os, random, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, punch, paste_center, T, gradient
from render033 import (emoji, stamp, pop, punch_in, sparkle, grid_bg, spotlights, person, DARK, INK_BG, GOLD_BG,
                       NIGHT_BG, TEAL_BG, COBALT_BG, MAGENTA_BG, PINK_BG, STAGE_BG, SUNSET_BG, NOIR_BG)

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments072.json"))
ST = [s[0] for s in SEG]
GREEN_BG = gradient((16, 96, 66), (2, 14, 10))
RED_BG = gradient((150, 28, 40), (24, 4, 10))
SOFT_RED = (255, 110, 110)
LIME = (150, 240, 120)
E = {k: emoji(ch, 170) for k, ch in dict(bird="\U0001F426", chick="\U0001F425", tomato="\U0001F345", pop="\U0001F37F", film="\U0001F3AC",
     game="\U0001F3AE", trophy="\U0001F3C6", fire="\U0001F525", think="\U0001F914", tv="\U0001F4FA", sofa="\U0001F6CB\uFE0F", heart="\U0001F496",
     cap="\U0001F9E2", clap="\U0001F44F", down="\U0001F4C9", ticket="\U0001F39F\uFE0F", house="\U0001F3E0", star="\u2B50").items()}


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


def big(im, s):
    return im.resize((s, int(im.height * s / im.width)), Image.LANCZOS)


def on_card(st, rot=-8):
    bg = Image.new("RGBA", st.size, (0, 0, 0, 0))
    ImageDraw.Draw(bg).rounded_rectangle([0, 0, bg.width - 1, bg.height - 1], 20, fill=(255, 244, 214, 255))
    bg.alpha_composite(st)
    return bg.rotate(rot, expand=True, resample=Image.BICUBIC)


def slingshot(w=330, h=470):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for col, o in (((70, 40, 20, 255), 0), ((150, 92, 48, 255), 9)):
        k = 58 - o * 2
        d.line([(w / 2, h - 12), (w / 2, h * .5)], fill=col, width=k)
        d.line([(w / 2, h * .53), (52, 60)], fill=col, width=k - 8)
        d.line([(w / 2, h * .53), (w - 52, 60)], fill=col, width=k - 8)
        for x, y, q in ((52, 60, k - 8), (w - 52, 60, k - 8), (w / 2, h * .52, k)):
            d.ellipse([x - q / 2, y - q / 2, x + q / 2, y + q / 2], fill=col)
    return im


def crate(s=150):
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, s - 1, s - 1], 12, fill=(196, 138, 72, 255), outline=(104, 64, 28, 255), width=11)
    d.line([(14, 14), (s - 15, s - 15)], fill=(104, 64, 28, 255), width=14)
    d.line([(s - 15, 14), (14, s - 15)], fill=(104, 64, 28, 255), width=14)
    return im


def report(grade, col, title="AUDIENCE GRADE", w=640, h=640):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 30, fill=(250, 244, 232, 255))
    d.rounded_rectangle([0, 0, w - 1, 118], 30, fill=(40, 60, 130, 255))
    d.rectangle([0, 80, w - 1, 118], fill=(40, 60, 130, 255))
    tx = r.text_img(title, 52, fill=WHITE)
    im.alpha_composite(tx, ((w - tx.width) // 2, 28))
    for y in range(190, h - 30, 66):
        d.line([(36, y), (w - 36, y)], fill=(200, 210, 230, 255), width=4)
    if grade:
        g = r.text_img(grade, 340, fill=col)
        im.alpha_composite(g, ((w - g.width) // 2, 118 + (h - 118 - g.height) // 2))
    return im


def meterbar(c, y, name, val, txt, col, lt, w=860):
    """Horizontal score meter that fills up."""
    if lt <= 0:
        return
    x = (W - w) // 2
    p = ease(lt / .5)
    d = ImageDraw.Draw(c)
    nm = r.text_img(name, 60, fill=WHITE, stroke=8)
    c.alpha_composite(nm, (x, int(y - 96)))
    d.rounded_rectangle([x, y, x + w, y + 104], 30, fill=(20, 22, 34, 255), outline=(255, 255, 255, 255), width=6)
    d.rounded_rectangle([x + 10, y + 10, x + 10 + max(60, (w - 20) * val / 100 * p), y + 94], 24, fill=col + (255,))
    tx = r.text_img(txt, 92, fill=GOLD, stroke=10)
    c.alpha_composite(tx, (x + w - tx.width - 24, int(y + 52 - tx.height / 2)))


SLING, CRATE = slingshot(), crate()
R_Q, R_A, R_B = report("?", (120, 130, 150)), report("A-", (20, 150, 80)), report("B+", (210, 130, 20), "PARTS 1 + 2")
FLOP = on_card(stamp("WORST REVIEWS", 104, (200, 30, 40), 0))
BEST = on_card(stamp("BEST GRADE YET", 96, (20, 140, 70), 0))
COOKED = on_card(stamp("COOKED?", 170, (200, 30, 40), 0))
SKY_BG = gradient((70, 170, 236), (190, 232, 250))


def hills(c, g):
    d = ImageDraw.Draw(c)
    for k in range(3):
        x = (180 + 430 * k + g * 26) % 1400 - 160
        for dx, rr in ((-70, 46), (0, 66), (72, 44)):
            d.ellipse([x + dx - rr, 720 + 60 * (k % 2) - rr, x + dx + rr, 720 + 60 * (k % 2) + rr], fill=(255, 255, 255, 255))
    d.ellipse([-300, 1190, 760, 1900], fill=(96, 190, 90, 255))
    d.ellipse([420, 1220, 1500, 1950], fill=(76, 168, 78, 255))
    d.rectangle([0, 1330, W, H], fill=(58, 140, 66, 255))


def s_open(c, t, g):
    """CONTINUOUS opening: sentences 1 and 2 share one field with a slingshot and a crate tower; slow push-in."""
    s1, worst, but, opp = ST[1], at(0, 2), at(0, 4), at(0, 6)
    last, best, vid, tm_ = at(1, 1), at(1, 3), at(1, 4), at(1, 6)
    tmp = Image.new("RGBA", (W, H))
    tmp.paste(SKY_BG); hills(tmp, g)
    hit = worst + .2                               # the bird reaches the tower
    fly = ease((t - worst + .35) / .55) if t > worst - .35 else 0
    k = max(0, t - hit)
    for n, (x, y) in enumerate(((800, 1255), (950, 1255), (800, 1105), (950, 1105), (875, 955))):
        if k and n >= 2:                           # upper crates tumble
            f = min(1, k / .6)
            paste_center(tmp, CRATE.rotate(-70 * f * (1 if n % 2 else -1), expand=True), x + (60 - 50 * (n - 2)) * f,
                         y + ((1255 if n < 4 else 1105) - y) * f * f - 120 * math.sin(f * math.pi))
        else:
            paste_center(tmp, CRATE, x, y)
    paste_center(tmp, SLING, 230, 1110)
    if t < hit + .1:
        pull = 70 * min(1, t / .8)
        bx = 230 - pull + (650 + pull) * fly
        by = 930 + pull * .7 - pull * .7 * fly - 170 * math.sin(fly * math.pi) + 70 * fly
        if fly == 0:
            d = ImageDraw.Draw(tmp)
            d.line([(125, 935), (bx, by), (335, 935)], fill=(60, 30, 20, 255), width=14)
        paste_center(tmp, big(E["bird"], 190).rotate(-220 * fly, expand=True), bx, by)
    else:
        paste_center(tmp, big(E["bird"], 190), 520, 1240 + 8 * math.sin(g * 7))
    if t < worst:
        punch(tmp, "o1", "ANGRY BIRDS", 560, 134, t + .3, color=WHITE, stroke=14)
    elif t < but:
        paste_center(tmp, FLOP, W / 2, 580, *pop(t - worst, .15))
    elif t < s1:
        punch(tmp, "o3", "AUDIENCES?", 530, 134, t - but, color=WHITE, stroke=14)
        if t > opp - .35:
            punch(tmp, "o4", "THE OPPOSITE!", 672, 122, t - opp + .35, color=GOLD, stroke=14)
    elif t < last:
        punch(tmp, "o5", "GET THIS...", 580, 130, t - s1, color=WHITE, stroke=14)
    elif t < best:
        punch(tmp, "o6", "THE LAST ONE", 580, 126, t - last, color=WHITE, stroke=14)
    else:
        punch(tmp, "o7", "BEST-REVIEWED", 580, 94, t - best, color=GOLD, stroke=14)
        if t > vid:
            punch(tmp, "o8", "GAME MOVIE EVER*", 692, 84, t - vid, color=WHITE, stroke=14)
            paste_center(tmp, big(E["trophy"], 250), 530, 940 + 8 * math.sin(g * 5), *pop(t - vid))
        if t > tm_:
            paste_center(tmp, T("ast", "*in 2019", 54, fill=WHITE, stroke=9), W / 2, 778, *pop(t - tm_))
    z = 1.0 + 0.06 * min(1, t / ST[2])
    b = tmp.resize((int(W * z), int(H * z)), Image.BILINEAR)
    ox, oy = (b.width - W) // 2, (b.height - H) // 2
    c.paste(b.crop((ox, oy, ox + W, oy + H)))


def s_20s(c, t, g):
    c.paste(RED_BG); spotlights(c, g)
    punch(c, "tw", "IN THE 20s", 620, 170, t, color=WHITE, stroke=14)
    meterbar(c, 860, "CRITICS: PART 3", 26, "20s", (225, 60, 60), t)
    for k in range(3):
        y = 1160 + 40 * abs(math.sin(g * 5 + k))
        paste_center(c, big(E["tomato"], 180), 270 + 270 * k, y, *pop(t - .12 * k))


def s_cooked(c, t, g):
    c.paste(SUNSET_BG); sparkle(c, g, 61, 40)
    j = at(2, 4) - at(2, 3)
    if t < j:
        paste_center(c, COOKED, W / 2, 660, *pop(t, .15))
        paste_center(c, big(E["fire"], 420), W / 2, 1050 + 12 * math.sin(g * 9), *pop(t))
    else:
        punch(c, "oi", "OR IS IT?", 640, 180, t - j, color=GOLD, stroke=14)
        paste_center(c, big(E["think"], 420), W / 2, 1050, *pop(t - j))


def s_72(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (160, 255, 250), 18)
    punch(c, "p2", "PART TWO", 580, 130, t, color=WHITE, stroke=12)
    v = int(72 * ease((t - .5) / .8)) if t > .5 else 0
    paste_center(c, r.text_img(f"~{v}%", 330, fill=GOLD, stroke=16), W / 2, 900)
    paste_center(c, big(E["game"], 220), W / 2, 1210 + 8 * math.sin(g * 5), *pop(t - .2))


def s_all3(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, (170, 200, 255), 18)
    j = at(3, 5) - at(3, 3)
    meterbar(c, 640, "PART 2", 72, "~72%", (70, 190, 90), t + .4)
    meterbar(c, 880, "PART 1", 44, "44%", (240, 160, 40), t - j)
    meterbar(c, 1120, "PART 3", 26, "20s", (225, 60, 60), t - j - .9)


def s_polls(c, t, g):
    c.paste(MAGENTA_BG); spotlights(c, g)
    punch(c, "cs", "CINEMASCORE", 580, 122, t, color=GOLD, stroke=12)
    for k in range(4):
        x = (120 + 290 * k + t * 150) % 1300 - 110
        paste_center(c, PEOPLE[k], x, 1120 + 12 * abs(math.sin(g * 7 + k)))
    paste_center(c, big(E["pop"], 190), W / 2, 790, *pop(t - .2))


PEOPLE = [person(cl, 440) for cl in ((255, 196, 84), (120, 210, 255), (255, 130, 160), (150, 235, 150))]


def s_grade(c, t, g):
    c.paste(GREEN_BG); spotlights(c, g); sparkle(c, g, 62, 60)
    j = at(4, 6) - at(4, 4)
    paste_center(c, R_Q if t < j else R_A, W / 2, 900, *(pop(t) if t < j else pop(t - j, .15)))
    if t > j + .15:
        for x in (150, 930):
            paste_center(c, big(E["clap"], 170), x, 1200 + 14 * math.sin(g * 11 + x), *pop(t - j - .15))


def s_bplus(c, t, g):
    c.paste(NIGHT_BG); spotlights(c, g)
    paste_center(c, R_B, W / 2, 900, *pop(t))


def s_best(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 63, 70)
    paste_center(c, R_A.resize((520, 520), Image.LANCZOS), W / 2, 930, *pop(t))
    paste_center(c, BEST, W / 2, 1220, *pop(t - .25, .15))
    if t > at(5, 6) - at(5, 3):
        paste_center(c, big(E["cap"], 200), 880, 660, *pop(t - at(5, 6) + at(5, 3)))


def s_catch(c, t, g):
    c.paste(SUNSET_BG); grid_bg(c, g, (255, 220, 190), 18)
    punch(c, "ct", "THE CATCH?", 620, 146, t, color=WHITE, stroke=12)
    paste_center(c, big(E["down"], 380), W / 2, 1020, *pop(t))


def s_money(c, t, g, both=False):
    c.paste(STAGE_BG); spotlights(c, g)
    j = at(6, 5)
    d = ImageDraw.Draw(c)
    for k, (x, v, nm, sb, cl, st) in enumerate(((300, 18, "PART 3", "5 DAYS", (225, 60, 60), at(6, 1)),
                                              (780, 38, "PART 1", "3 DAYS", (70, 190, 90), j))):
        lt = g - st
        if lt <= 0:
            continue
        hh = 480 * v / 38 * ease(lt / .5)
        d.rounded_rectangle([x - 130, 1180 - hh, x + 130, 1180], 18, fill=cl + (255,))
        paste_center(c, T(("m", k), "UNDER $20M" if k == 0 else "$38M", 74 if k == 0 else 120, fill=GOLD, stroke=10), x, 1180 - hh - 74)
        paste_center(c, T(("mn", k), nm, 64, fill=WHITE, stroke=8), x, 1236)
        paste_center(c, T(("ms", k), sb, 52, fill=(200, 215, 255), stroke=8), x, 1310)


def s_loved(c, t, g):
    c.paste(PINK_BG); sparkle(c, g, 64, 40)
    punch(c, "lv", "LOVED IT", 600, 160, t, color=WHITE, stroke=12)
    for k in range(5):
        paste_center(c, big(E["heart"], 130), 150 + 195 * k, 800 + 40 * math.sin(g * 5 + k), *pop(t - .08 * k))
    for k in range(3):
        paste_center(c, PEOPLE[k], 250 + 290 * k, 1110 + 14 * abs(math.sin(g * 8 + k)))


def s_home(c, t, g):
    c.paste(NOIR_BG); spotlights(c, g)
    punch(c, "hm", "STAYED HOME", 600, 112, t, color=GOLD, stroke=12)
    paste_center(c, big(E["house"], 420), W / 2, 1010, *pop(t))


def s_q(c, t, g):
    c.paste(COBALT_BG); spotlights(c, g)
    b = at(8, 2) - ST[8]
    punch(c, "q1", "YOUR MOVE?", 580, 140, t, color=WHITE, stroke=12)
    paste_center(c, big(E["ticket"], 270), 290, 940, *pop(t - .1))
    paste_center(c, r.text_img("THEATER", 88, fill=LIME, stroke=10), 290, 1190, *pop(t - .1))
    if t > b:
        paste_center(c, big(E["tv"], 260), 790, 940, *pop(t - b))
        paste_center(c, r.text_img("STREAMING", 78, fill=(255, 170, 220), stroke=10), 790, 1190, *pop(t - b))


def s_outro(c, t, g):
    c.paste(r.NIGHT); sparkle(c, g, 85, 40)
    punch(c, "x1", "FULL BREAKDOWN", 680, 96, t, color=WHITE, stroke=12)
    punch(c, "x2", "SUNDAY", 860, 190, t - .35, color=GOLD, stroke=14)
    paste_center(c, big(E["film"], 230), W / 2, 1140, *pop(t - .4))
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


# CONTINUOUS opening: sentences 1+2 share s_open, first cut at ST[2].
B = [0.0, ST[2], at(2, 3), ST[3], at(3, 3), ST[4], at(4, 4), ST[5], at(5, 3), ST[6], at(6, 1), ST[7], at(7, 3), ST[8], ST[9], DUR + 0.1]
FNS = [s_open, punch_in(s_20s), s_cooked, s_72, s_all3, s_polls, punch_in(s_grade), s_bplus, punch_in(s_best), s_catch, s_money,
       s_loved, punch_in(s_home), s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (at(0, 2) + 0.1, at(0, 4) - 0.05, "c1", "FROM CRITICS", None),
    (at(1, 3) + 0.2, ST[2] - 0.1, "c2", "PART TWO", None),
    (ST[2] + 0.2, at(2, 3) - 0.05, "c3", "ROTTEN TOMATOES", None),
    (at(3, 5) + 0.1, ST[4] - 0.05, "c4", "LOWEST OF THE 3", None),
    (at(4, 2) + 0.0, at(4, 4) - 0.05, "c5", "REAL MOVIEGOERS", None),
    (at(4, 6) + 0.1, ST[5] - 0.05, "c6", "PART 3 GOT AN A-", None),
    (at(6, 1) + 0.2, ST[7] - 0.05, "c7", "US + CANADA OPENING", None),
]
r.TEASE = (ST[1], at(4, 6), "WHAT DID AUDIENCES SAY?")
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
            r.frame(float(s)).save(f"stills/s072_{s}.png")
        sys.exit(0)
    if sys.argv[1] == "chunk":
        sys.exit(chunk(sys.argv[2], int(sys.argv[3]), int(sys.argv[4])))
    n, k = int(round(DUR * FPS)), 4
    cuts = [n * i // k for i in range(k + 1)]
    parts = [f"in/part072_{i}.mp4" for i in range(k)]
    procs = [subprocess.Popen([sys.executable, __file__, "chunk", parts[i], str(cuts[i]), str(cuts[i + 1])]) for i in range(k)]
    assert all([p.wait() == 0 for p in procs]), "a chunk failed"
    open("in/parts072.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
    os.makedirs(os.path.dirname(sys.argv[1]) or ".", exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", "in/parts072.txt", "-i", AUDIO, "-map", "0:v",
                    "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
                    "-movflags", "+faststart", sys.argv[1]], check=True)
    for p in parts + ["in/parts072.txt"]:
        os.remove(p)
