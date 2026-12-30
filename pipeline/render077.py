"""Live Lore Short 077 (HBO's Harry Potter series sets HBO's premiere record, and the old films get their best week ever on
HBO Max.) Reuses render.py and helper art from render033. Structure copied from render076.
Usage: python3 render077.py OUT.mp4 | python3 render077.py stills t1 t2 ...   (full renders run in 4 parallel chunks)
All visuals drawn in code: made-up castle, TV, film reels, wand, bars, calendars, emoji. No footage, photos, logos or
film designs; names are plain text. Music: none. Tease bar on. Opening: CONTINUOUS. Ending: FOLLOW arm (77 mod 4 = 1).
Voice: bm_george 1.18 (mod 4 = 1).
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
SEG = json.load(open("segments077.json"))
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


E_OWL, E_CROWN, E_POP, E_FIRE, E_DRAGON, E_SPARK, E_GLOBE, E_CLAP, E_SUN, E_MOON, E_HOUR, E_TREE = (
    emoji(ch, 170) for ch in ["\U0001F989", "\U0001F451", "\U0001F37F", "\U0001F525", "\U0001F409", "\u2728",
                              "\U0001F30D", "\U0001F3AC", "\U0001F31E", "\U0001F31B", "\u23F3", "\U0001F384"])
MINT, CORAL, ICY = (120, 240, 160), (255, 120, 110), (170, 215, 255)
PURPLE_BG = gradient((84, 48, 150), (10, 6, 30))


def castle(w=900, h=520, col=(16, 14, 34)):
    """Original generic storybook castle silhouette with lit windows."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    rnd = random.Random(4)
    for x, tw, th in ((20, 120, 230), (150, 90, 330), (250, 150, 260), (410, 110, 420), (530, 160, 290), (700, 90, 370), (790, 100, 220)):
        d.rectangle([x, h - th, x + tw, h], fill=col + (255,))
        d.polygon([(x - 14, h - th), (x + tw / 2, h - th - 95), (x + tw + 14, h - th)], fill=col + (255,))
        for wy in range(h - th + 30, h - 40, 62):
            for wx in range(x + 22, x + tw - 26, 40):
                if rnd.random() < .6:
                    d.rounded_rectangle([wx, wy, wx + 15, wy + 28], 7, fill=(255, 206, 110, 255))
    d.rectangle([0, h - 110, w, h], fill=col + (255,))
    return im


CASTLE = castle()


def tv(w=620, h=430, label="", tint=(60, 40, 130)):
    im = Image.new("RGBA", (w, h + 60), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([w / 2 - 110, h + 34, w / 2 + 110, h + 56], fill=(70, 74, 92, 255))
    d.rectangle([w / 2 - 24, h - 10, w / 2 + 24, h + 40], fill=(70, 74, 92, 255))
    d.rounded_rectangle([0, 0, w - 1, h - 1], 34, fill=(24, 26, 36, 255), outline=(150, 156, 180, 255), width=8)
    scr = gradient(tint, (10, 8, 26), w - 52, h - 52).convert("RGBA")
    cs = CASTLE.resize((int((w - 52) * .8), int((w - 52) * .8 * 520 / 900)), Image.LANCZOS)
    if not label:
        ImageDraw.Draw(scr).ellipse([scr.width - 130, 22, scr.width - 50, 102], fill=(255, 240, 200, 255))
    scr.alpha_composite(cs, ((scr.width - cs.width) // 2, scr.height - cs.height))
    im.paste(scr.convert("RGB"), (26, 26))
    if label:
        t_ = fit(label, 66, w - 90, GOLD)
        im.alpha_composite(t_, ((w - t_.width) // 2, 40))
    return im


def reel(w=440, col=(196, 202, 218)):
    im = Image.new("RGBA", (w, w), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([0, 0, w - 1, w - 1], fill=col + (255,), outline=(90, 94, 112, 255), width=10)
    for k in range(5):
        a = k * math.tau / 5 - math.pi / 2
        x, y, q = w / 2 + math.cos(a) * w * .29, w / 2 + math.sin(a) * w * .29, w * .125
        d.ellipse([x - q, y - q, x + q, y + q], fill=(34, 32, 60, 255))
    d.ellipse([w * .44, w * .44, w * .56, w * .56], fill=(34, 32, 60, 255))
    return im


def wand(w=560):
    im = Image.new("RGBA", (w, 70), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.polygon([(0, 14), (0, 56), (w, 40), (w, 30)], fill=(134, 84, 44, 255))
    d.rounded_rectangle([0, 8, 150, 62], 20, fill=(84, 48, 24, 255), outline=(200, 150, 90, 255), width=5)
    return im


TV_NEW, TV_BIG, TV_Q = tv(560, 390, "NEW SHOW"), tv(720, 470), tv(430, 310)
REEL, REEL_S, WAND = reel(430), reel(330), wand().rotate(38, expand=True, resample=Image.BICUBIC)


def spin(im, g, v=60):
    return im.rotate(-g * v, resample=Image.BICUBIC)


def sparks(c, x, y, g, seed=1, n=26, col=(255, 224, 130)):
    """Burst of light from a wand tip."""
    rnd, d = random.Random(seed), ImageDraw.Draw(c)
    for i in range(n):
        a, sp, ph = rnd.uniform(0, math.tau), rnd.uniform(110, 330), rnd.random()
        p = (g * .9 + ph) % 1
        xx, yy, s = x + math.cos(a) * sp * p, y + math.sin(a) * sp * p + 80 * p * p, 11 * (1 - p) + 2
        d.ellipse([xx - s, yy - s, xx + s, yy + s], fill=col + (int(255 * (1 - p)),))


def film_strip(c, y, g, v=150):
    d = ImageDraw.Draw(c)
    d.rectangle([0, y, W, y + 120], fill=(18, 18, 28, 255))
    off = (g * v) % 90
    for i in range(-1, 14):
        x = i * 90 + off
        for yy in (y + 9, y + 91):
            d.rounded_rectangle([x, yy, x + 46, yy + 20], 6, fill=(230, 230, 240, 255))


def s_open(c, t, g):
    """CONTINUOUS opening: sentences 1 and 2 share one stage (new show on TV, then the old film reels), slow push-in."""
    old, two, best = at(0, 3), ST[1], at(1, 3)
    tmp = Image.new("RGBA", (W, H))
    tmp.paste(PURPLE_BG); spotlights(tmp, g); sparkle(tmp, g, 70, 40)
    film_strip(tmp, 1200, g)
    if t < old:
        punch(tmp, "h1", "HARRY POTTER", 540, 116, t + .3, color=WHITE, stroke=12)
        paste_center(tmp, TV_NEW, W / 2, 900, 1.15)
        sparks(tmp, W / 2, 860, g, 3)
    else:
        k = ease((t - old) / .4)
        paste_center(tmp, TV_NEW, W / 2 - 270 * k, 900 + 60 * k, 1.15 - .5 * k)
        paste_center(tmp, spin(REEL, g, 110), 1300 - 540 * k, 930, 1.0 + .03 * math.sin(g * 6))
        if t < two:
            punch(tmp, "h2", "BACK TO THE", 540, 92, t - old, color=WHITE, stroke=12)
            if t > at(0, 6):
                punch(tmp, "h3", "OLD MOVIES?!", 650, 120, t - at(0, 6), color=GOLD, stroke=14)
        elif t < best:
            punch(tmp, "o1", "THE OLD FILMS", 600, 108, t - two, color=WHITE, stroke=12)
        else:
            punch(tmp, "o2", "BEST WEEK EVER", 600, 98, t - best, color=GOLD, stroke=14)
    k = 1.0 + 0.06 * min(1, t / ST[2])
    b = tmp.resize((int(W * k), int(H * k)), Image.BILINEAR)
    ox, oy = (b.width - W) // 2, (b.height - H) // 2
    c.paste(b.crop((ox, oy, ox + W, oy + H)))


def bar(c, x, base, h, w, col, top="", lab="", size=80):
    d = ImageDraw.Draw(c)
    if h > 4:
        d.rounded_rectangle([x - w / 2, base - h, x + w / 2, base], min(22, h / 2), fill=col + (255,), outline=WHITE + (255,), width=6)
    if top:
        paste_center(c, T(("bt", top, size), top, size, fill=WHITE, stroke=10), x, base - h - 60)
    if lab:
        paste_center(c, T(("bl", lab), lab, 46, fill=WHITE, stroke=8), x, base + 40)


def s_double(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (170, 255, 250), 18)
    punch(c, "up", "+110%", 640, 190, t, color=MINT, stroke=16)
    bar(c, 330, 1290, 230 * ease(t / .3), 250, (90, 110, 150), "", "WEEK BEFORE")
    bar(c, 750, 1290, 483 * ease((t - .3) / .7), 250, (40, 180, 110), "", "PREMIERE WEEK")
    if t > .3:
        paste_center(c, spin(REEL_S, g, 160), 330, 910, .7, ease((t - .3) / .2))


def s_flop(c, t, g):
    c.paste(MAGENTA_BG); spotlights(c, g)
    f = at(3, 2) - ST[3]
    paste_center(c, TV_BIG.rotate(-7 * ease((t - f) / .3), expand=True, resample=Image.BICUBIC), W / 2, 960, *pop(t))
    if t > f:
        punch(c, "fl", "FLOP?", 610, 170, t - f, color=CORAL, stroke=16)


def s_nope(c, t, g):
    c.paste(GOLD_BG); spotlights(c, g); sparkle(c, g, 71, 50)
    paste_center(c, TV_BIG, W / 2, 1050, *pop(t))
    paste_center(c, big(E_CROWN, 270), W / 2, 700 + 8 * math.sin(g * 6), *pop(t - .15))


def s_hist(c, t, g):
    c.paste(COBALT_BG); sparkle(c, g, 72, 40)
    paste_center(c, CASTLE, W / 2, 1090, 1.05)
    punch(c, "hi", "NO. 1 EVER", 620, 150, t, color=GOLD, stroke=16)
    for i in range(3):
        p = (g * .7 + i / 3) % 1
        sparks(c, 250 + 290 * i, 780, g + i * .3, 20 + i, 14)


def s_count(c, t, g):
    c.paste(NIGHT_BG); sparkle(c, g, 73, 60)
    paste_center(c, WAND, 410, 1080, *pop(t))
    sparks(c, 640, 880, g, 5, 40)
    v = 46.8 * ease(t / 1.1)
    paste_center(c, r.text_img(f"{v:.1f}M", 260, fill=GOLD, stroke=16), W / 2, 680, *pop(t))


def s_world(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (170, 255, 250), 18)
    paste_center(c, big(E_GLOBE, 470), W / 2, 960 + 10 * math.sin(g * 5), *pop(t))
    d3 = at(4, 5) - at(4, 3)
    if t > d3:
        punch(c, "d3", "IN 3 DAYS", 620, 140, t - d3, color=GOLD, stroke=16)


def s_dragon(c, t, g):
    c.paste(RED_BG); spotlights(c, g)
    paste_center(c, big(E_DRAGON, 470), W / 2, 1010 + 14 * math.sin(g * 5), *pop(t))
    punch(c, "od", "OLD RECORD", 610, 120, t, color=WHITE, stroke=14)


def s_versus(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, a=20)
    k = ease(t / .8)
    bar(c, 320, 1290, 340 * k, 280, (170, 50, 50), "28.8M", "DRAGON", 96)
    bar(c, 760, 1290, 552 * k, 280, (120, 80, 200), "46.8M", "POTTER", 96)
    ck = at(5, 5) - at(5, 3)
    if t > ck:
        paste_center(c, COOKED, 320, 1130, *pop(t - ck))


COOKED = on_card(stamp("COOKED", 72, (200, 30, 40), 0), -10)


def s_catch(c, t, g):
    c.paste(INK_BG); spotlights(c, g)
    punch(c, "ca", "THE CATCH", 610, 140, t, color=CORAL, stroke=16)
    paste_center(c, big(E_CLAP, 400), W / 2, 980 + 8 * math.sin(g * 6), *pop(t))


def s_toobig(c, t, g):
    c.paste(PURPLE_BG); sparkle(c, g, 74, 40)
    paste_center(c, CASTLE, W / 2, 1090, .5 + .75 * ease(t / 1.2))
    punch(c, "tb", "TOO BIG", 610, 160, t, color=GOLD, stroke=16)


NOT_YR = on_card(stamp("NOT YEARLY", 104, (200, 30, 40), 0), -9)


def s_yearly(c, t, g):
    c.paste(RED_BG); grid_bg(c, g, (255, 190, 190), 16)
    for i, y in enumerate(YEARS):
        paste_center(c, y, 230 + i * 310, 850, *pop(t - i * .12))
    if t > .7:
        paste_center(c, NOT_YR, W / 2, 1130, *pop(t - .7))


YEARS = [big(calendar("XMAS", y, (24, 120, 74)), 280) for y in ("'27", "'28", "'29")]


def s_s2(c, t, g):
    c.paste(GREEN_BG); spotlights(c, g)
    punch(c, "s2", "SEASON 2", 610, 160, t, color=WHITE, stroke=16)
    paste_center(c, TV_BIG, W / 2, 1000, *pop(t))


CAL_Q = calendar("SEASON 2", "?", (104, 60, 170))


def s_nodate(c, t, g):
    c.paste(NIGHT_BG); sparkle(c, g, 75, 50)
    paste_center(c, CAL_Q.rotate(4 * math.sin(g * 5), expand=True, resample=Image.BICUBIC), W / 2, 880, *pop(t))
    paste_center(c, big(E_HOUR, 190), 880, 1180, *pop(t - .2))


def s_q(c, t, g):
    c.paste(gradient((84, 48, 150), (10, 6, 30)))
    c.paste(gradient((190, 120, 30), (30, 14, 4)), (0, 0), HALF)
    a, b = at(8, 1) - ST[8], at(8, 3) - ST[8]
    if t > a:
        paste_center(c, spin(REEL_S, g, 110), 270, 930, *pop(t - a))
        paste_center(c, T("qa", "OLD MOVIES", 66, fill=WHITE, stroke=10), 270, 1190, *pop(t - a))
    if t > b:
        paste_center(c, TV_Q, 805, 930, *pop(t - b))
        paste_center(c, T("qb", "NEW SHOW", 66, fill=WHITE, stroke=10), 805, 1190, *pop(t - b))
    punch(c, "qq", "PICK ONE", 600, 150, t, color=GOLD, stroke=16)
    paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - .4) / .3))


HALF = Image.new("L", (W, H), 0)
ImageDraw.Draw(HALF).polygon([(W / 2 + 60, 0), (W, 0), (W, H), (W / 2 - 60, H)], fill=255)


def s_outro(c, t, g):
    c.paste(r.NIGHT); sparkle(c, g, 81, 40)
    punch(c, "fo1", "FOLLOW", 660, 170, t, color=GOLD, stroke=12)
    if t > at(9, 1) - ST[9]:
        punch(c, "fo2", "2 STORIES A DAY", 840, 96, t - at(9, 1) + ST[9], color=WHITE, stroke=12)
    paste_center(c, big(E_SUN, 200), 370, 1120, *pop(t - at(9, 3) + ST[9]))
    paste_center(c, big(E_MOON, 190), 710, 1120, *pop(t - at(9, 4) + ST[9]))
    paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


# CONTINUOUS opening: sentences 1+2 share s_open, first cut at ST[2].
B = [0.0, ST[2], ST[3], at(3, 3), at(3, 6), ST[4], at(4, 3), ST[5], at(5, 3), ST[6], at(6, 3), at(6, 5), ST[7], at(7, 2), ST[8], ST[9],
     DUR + 0.1]
FNS = [s_open, s_double, s_flop, punch_in(s_nope), s_hist, punch_in(s_count), s_world, punch_in(s_dragon), s_versus, s_catch, s_toobig,
       punch_in(s_yearly), s_s2, punch_in(s_nodate), s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (0.4, at(0, 3) - 0.05, "c1", "HBO'S REMAKE", None),
    (at(0, 3) + 0.2, ST[1] - 0.05, "c1b", "PLOT TWIST", None),
    (at(1, 2) + 0.2, ST[2] - 0.1, "c2", "ON HBO MAX", None),
    (ST[2] + 0.2, ST[3] - 0.1, "c3", "THE ORIGINAL MOVIES", None),
    (at(3, 3) + 0.2, at(3, 6) - 0.05, "c4", "BIGGEST HBO PREMIERE", None),
    (ST[4] + 0.2, at(4, 3) - 0.05, "c5", "HBO'S OWN COUNT", None),
    (at(4, 3) + 0.2, ST[5] - 0.1, "c6", "WORLDWIDE VIEWERS", None),
    (ST[5] + 0.2, at(5, 3) - 0.05, "c7", "HOUSE OF THE DRAGON", None),
    (at(5, 3) + 0.2, ST[6] - 0.1, "c8", "FIRST 3 DAYS", None),
    (at(6, 3) + 0.2, at(6, 5) - 0.05, "c9", "SAYS HBO'S BOSS", None),
    (at(7, 2) + 0.2, ST[8] - 0.1, "c10", "NO DATE YET", None),
]
r.TEASE = (ST[1], ST[6], "WHEN IS SEASON 2?")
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
            r.frame(float(s)).save(f"stills/s077_{s}.png")
        sys.exit(0)
    if sys.argv[1] == "chunk":
        sys.exit(chunk(sys.argv[2], int(sys.argv[3]), int(sys.argv[4])))
    n, k = int(round(DUR * FPS)), 4
    cuts = [n * i // k for i in range(k + 1)]
    parts = [f"in/part077_{i}.mp4" for i in range(k)]
    procs = [subprocess.Popen([sys.executable, __file__, "chunk", parts[i], str(cuts[i]), str(cuts[i + 1])]) for i in range(k)]
    assert all([p.wait() == 0 for p in procs]), "a chunk failed"
    open("in/parts077.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
    os.makedirs(os.path.dirname(sys.argv[1]) or ".", exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", "in/parts077.txt", "-i", AUDIO, "-map", "0:v",
                    "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
                    "-movflags", "+faststart", sys.argv[1]], check=True)
    for p in parts + ["in/parts077.txt"]:
        os.remove(p)
