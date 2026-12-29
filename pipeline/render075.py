"""Live Lore Short 075 (Netflix has a two-season animated Twilight series, Midnight Sun, in the works, while all five Twilight
movies leave Netflix in the US on Jan 1 2027 and are listed for Hulu the same day; the 2008 leak that stalled the book.)
Reuses render.py and helper art from render033. Structure copied from render074.
Usage: python3 render075.py OUT.mp4 | python3 render075.py stills t1 t2 ...   (full renders run in 4 parallel chunks)
All visuals drawn in code: a made-up TV, disc tiles, night forest, book, calendars, emoji. No footage, posters, faces or logos;
names are plain text. Music: none. Tease bar on. Opening: CONTINUOUS. Ending: question (75 mod 4 = 3).
Voice: bm_george 1.26 (mod 4 = 3).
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
SEG = json.load(open("segments075.json"))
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



E_VAMP, E_WOLF, E_MOON, E_SUN, E_POP, E_PEN, E_NO, E_TREE, E_RING, E_SNOW, E_EYES, E_CLOCK, E_HEART = (
    emoji(ch, 170) for ch in ["\U0001F9DB", "\U0001F43A", "\U0001F319", "\u2600\uFE0F", "\U0001F37F", "\u270F\uFE0F",
                              "\U0001F6AB", "\U0001F332", "\U0001F48D", "\u2744\uFE0F", "\U0001F440",
                              "\u23F3", "\U0001F494"])
PAPER = (250, 246, 236)
MINT, CORAL, ICY = (120, 240, 160), (255, 120, 110), (170, 215, 255)
FOREST_BG = gradient((38, 70, 104), (4, 10, 18))


def forest(seed, col):
    rnd = random.Random(seed)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for x in range(-40, W + 80, 84):
        h, y = rnd.randint(420, 760), 1920
        for k in range(5):
            ww = 40 + k * 26
            top = y - h + k * h * .15
            d.polygon([(x, top), (x - ww, top + h * .28), (x + ww, top + h * .28)], fill=col + (255,))
        d.rectangle([x - 90, y - h * .2, x + 90, y], fill=col + (255,))
    return im


TREES_B, TREES_F = forest(4, (20, 42, 62)), forest(9, (8, 18, 28))


def woods(c, g):
    c.paste(FOREST_BG); sparkle(c, g, 75, 40)
    c.alpha_composite(TREES_B)
    c.alpha_composite(TREES_F, (0, 150))


def tile(n, icon, col):
    """One made-up movie tile: number and a simple icon (not a real poster)."""
    im = Image.new("RGBA", (156, 220), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 155, 219], 22, fill=col + (255,), outline=WHITE + (255,), width=6)
    ic = big(icon, 100)
    im.alpha_composite(ic, ((156 - ic.width) // 2, 24))
    tx = r.text_img(str(n), 72, fill=WHITE)
    im.alpha_composite(tx, ((156 - tx.width) // 2, 128))
    return im


TILES = [tile(i + 1, ic, col) for i, (ic, col) in enumerate(((E_TREE, (44, 92, 84)), (E_MOON, (62, 66, 130)), (E_SNOW, (60, 120, 170)),
                                                         (E_RING, (140, 60, 90)), (E_SUN, (170, 100, 40))))]


def tv(w=940, h=500, name=None, col=(200, 40, 50)):
    im = Image.new("RGBA", (w, h + 60), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([w * .3, h - 10, w * .7, h + 50], fill=(150, 156, 176, 255))
    d.rounded_rectangle([0, 0, w - 1, h - 1], 40, fill=(222, 226, 238, 255))
    d.rounded_rectangle([20, 20, w - 21, h - 21], 28, fill=(18, 22, 40, 255))
    if name:
        d.rounded_rectangle([44, 42, w - 45, 160], 22, fill=col + (255,))
        tx = fit(name, 78, w - 140)
        im.alpha_composite(tx, ((w - tx.width) // 2, 101 - tx.height // 2))
    return im


TV_N, TV_R, TV_H = tv(name="NETFLIX US"), tv(name="A RIVAL", col=(30, 130, 90)), tv(name="HULU", col=(30, 130, 90))


def book(title, w=460, h=600, col=(30, 34, 60)):
    im = Image.new("RGBA", (w + 30, h + 24), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([24, 20, w + 26, h + 22], 20, fill=PAPER + (255,))
    d.rounded_rectangle([0, 0, w, h], 20, fill=col + (255,), outline=GOLD + (255,), width=8)
    d.rectangle([34, 6, 44, h - 6], fill=GOLD + (255,))
    for k, ln in enumerate(title.split("|")):
        tx = fit(ln, 110, w - 110, GOLD)
        im.alpha_composite(tx, (60 + (w - 80 - tx.width) // 2, 70 + k * 120))
    return im


BOOK_Q, BOOK_M = book("?"), book("MIDNIGHT|SUN")
BOOK_M.alpha_composite(big(E_MOON, 170), (180, 370))
BOOK_Q.alpha_composite(big(E_EYES, 190), (165, 330))
PAGE = Image.new("RGBA", (170, 220), (0, 0, 0, 0))
_d = ImageDraw.Draw(PAGE)
_d.rounded_rectangle([0, 0, 169, 219], 10, fill=PAPER + (255,))
for _y in range(30, 195, 24):
    _d.rectangle([20, _y, 150 - (_y * 7) % 50, _y + 8], fill=(120, 124, 140, 255))


def tiles_row(c, y, t, g, step=.07, drop=0.0):
    for i, im in enumerate(TILES):
        s, a = pop(t - i * step) if t - i * step > 0 else (.6, 0)
        f = max(0.0, drop - i * .1)
        paste_center(c, im.rotate(-40 * f * (1 if i % 2 else -1), expand=True) if f else im, 208 + i * 166,
                     y + 5 * math.sin(g * 5 + i) + 900 * f * f, s, a * max(0, 1 - f * 1.3))


def s_open(c, t, g):
    """CONTINUOUS opening: sentences 1 and 2 share one forest and TV; what is on the TV changes, slow push-in."""
    lose, two, rival = at(0, 3), ST[1], at(1, 1)
    tmp = Image.new("RGBA", (W, H))
    woods(tmp, g)
    paste_center(tmp, TV_N if t < rival else TV_R, W / 2, 960 + 4 * math.sin(g * 4))
    if t < lose:
        punch(tmp, "h1", "NEW TWILIGHT SHOW", 580, 80, t + .3, color=GOLD, stroke=12)
        s, a = pop(t + .3)
        paste_center(tmp, big(E_VAMP, 230), 390, 1030, s, a)
        paste_center(tmp, big(E_WOLF, 230), 690, 1030, s, a)
    elif t < rival:
        punch(tmp, "h2", "LOSING ALL 5 MOVIES", 580, 74, t - lose, color=CORAL, stroke=12)
        tiles_row(tmp, 1040, t - lose + .3, g, drop=max(0, t - at(0, 5)))
    else:
        punch(tmp, "o1", "SAME DAY, NEW HOME", 590, 72, t - rival, color=MINT, stroke=12)
        tiles_row(tmp, 1040, t - rival - .25, g, step=.12)
    k = 1.0 + 0.06 * min(1, t / ST[2])
    b = tmp.resize((int(W * k), int(H * k)), Image.BILINEAR)
    ox, oy = (b.width - W) // 2, (b.height - H) // 2
    c.paste(b.crop((ox, oy, ox + W, oy + H)))


def s_book(c, t, g):
    c.paste(MAGENTA_BG); spotlights(c, g); sparkle(c, g, 76, 30)
    paste_center(c, BOOK_Q.rotate(3 * math.sin(g * 3), expand=True, resample=Image.BICUBIC), W / 2, 920, *pop(t))


def s_almost(c, t, g):
    c.paste(RED_BG); grid_bg(c, g, (255, 170, 170), 16)
    punch(c, "al", "ALMOST NEVER", 590, 104, t, color=WHITE, stroke=14)
    punch(c, "al2", "FINISHED", 730, 150, t - .15, color=CORAL, stroke=14)
    paste_center(c, PAGE.rotate(-10, expand=True), 400, 1060, *[v * (1.7 if i == 0 else 1) for i, v in enumerate(pop(t))])
    paste_center(c, big(E_PEN, 260), 660, 1060 + 14 * math.sin(g * 9), *pop(t - .2))


def s_jan(c, t, g):
    c.paste(COBALT_BG); sparkle(c, g, 77, 50); spotlights(c, g)
    paste_center(c, CAL_JAN, W / 2, 900, *pop(t))


def s_leave(c, t, g):
    c.paste(RED_BG); grid_bg(c, g, (255, 190, 190), 16)
    paste_center(c, TV_N, W / 2, 900)
    for i, im in enumerate(TILES):
        x = 208 + i * 166 + 1300 * ease(max(0, t - .35 - (4 - i) * .12) / 1.4) ** 2
        if x < W + 120:
            paste_center(c, im, x, 980 + 5 * math.sin(g * 6 + i))


def s_hulu(c, t, g):
    c.paste(GREEN_BG); spotlights(c, g); sparkle(c, g, 78, 30)
    paste_center(c, TV_H, W / 2, 900, *pop(t))
    tiles_row(c, 980, t - .2, g, step=.1)


def s_2021(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (170, 255, 250), 18)
    paste_center(c, CAL_2021, W / 2, 860, *pop(t))


def s_top5(c, t, g):
    c.paste(GOLD_BG); spotlights(c, g)
    punch(c, "tp", "TOP 5", 540, 150, t, color=GOLD, stroke=14)
    d = ImageDraw.Draw(c)
    for i in range(5):
        k = ease((t - .1 - i * .13) / .25)
        if k <= 0:
            continue
        x0, y = 130 - 900 * (1 - k), 670 + i * 128
        d.rounded_rectangle([x0, y, x0 + 820, y + 112], 24, fill=TILE_COLS[i] + (255,), outline=WHITE + (255,), width=5)
        paste_center(c, T(("tn", i), f"#{i + 1}", 78, fill=GOLD), x0 + 100, y + 56)
        paste_center(c, T("tw", "TWILIGHT MOVIE", 60, fill=WHITE), x0 + 480, y + 56)


TILE_COLS = ((44, 92, 84), (62, 66, 130), (60, 120, 170), (140, 60, 90), (170, 100, 40))
CAL_JAN, CAL_2021 = calendar("JAN", "1", (200, 50, 60)), calendar("JULY", "2021", (30, 120, 120))
CARD_12 = calendar("YEARS", "12", (90, 60, 160))


def s_mid(c, t, g):
    woods(c, g)
    punch(c, "ms1", "MIDNIGHT", 640, 160, t, color=ICY, stroke=14)
    punch(c, "ms2", "SUN", 810, 190, t - .15, color=GOLD, stroke=14)
    paste_center(c, big(E_MOON, 260), 400 - 40 * ease(t), 1120, *pop(t - .1))
    paste_center(c, big(E_SUN, 260), 680 + 40 * ease(t), 1120, *pop(t - .25))


def s_edward(c, t, g):
    c.paste(NIGHT_BG); spotlights(c, g); sparkle(c, g, 79, 60)
    punch(c, "ed", "EDWARD'S SIDE", 610, 102, t, color=ICY, stroke=14)
    paste_center(c, big(E_VAMP, 480), W / 2, 980 + 8 * math.sin(g * 6), *pop(t))


def s_leak(c, t, g):
    c.paste(MAGENTA_BG); grid_bg(c, g, (255, 170, 240), 18)
    paste_center(c, BOOK_M, W / 2, 900, *pop(t))
    lk = at(6, 3) - ST[6]
    rnd = random.Random(3)
    for i in range(14):
        a, v, lt = rnd.uniform(0, 6.28), rnd.uniform(300, 620), t - lk - i * .03
        if lt > 0:
            q = ease(lt / 1.0)
            paste_center(c, PAGE.rotate(lt * 90 + i * 40, expand=True), W / 2 + math.cos(a) * v * q, 900 + math.sin(a) * v * .75 * q,
                         1, max(0, 1 - lt / 2.2))
    if t > lk:
        paste_center(c, LEAKED, W / 2, 930, *pop(t - lk))


LEAKED = on_card(stamp("LEAKED ONLINE", 92, (200, 30, 40), 0), -7)


def s_author(c, t, g):
    c.paste(COBALT_BG); spotlights(c, g)
    punch(c, "au", "THE AUTHOR", 600, 124, t, color=WHITE, stroke=14)
    paste_center(c, person((150, 170, 230), 520), W / 2, 1010, *pop(t))
    if t > at(6, 6) - ST[6] - (at(6, 4) - ST[6]):
        paste_center(c, big(E_HEART, 200), 800, 840, *pop(t - at(6, 6) + at(6, 4)))


def s_stop(c, t, g):
    c.paste(RED_BG); grid_bg(c, g, (255, 170, 170), 16)
    punch(c, "sp", "STOPPED WRITING", 600, 88, t, color=WHITE, stroke=14)
    paste_center(c, big(E_PEN, 380), W / 2, 960)
    paste_center(c, big(E_NO, 470), W / 2, 960, *pop(t - .25))


def s_12(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 80, 46); spotlights(c, g)
    paste_center(c, CARD_12, W / 2, 860, *pop(t))
    paste_center(c, big(E_CLOCK, 190), 850, 1130, *pop(t - .3))


def s_seasons(c, t, g):
    woods(c, g)
    punch(c, "se", "2 SEASONS", 600, 144, t, color=MINT, stroke=14)
    for i in range(2):
        im = Image.new("RGBA", (340, 420), (0, 0, 0, 0))
        ImageDraw.Draw(im).rounded_rectangle([0, 0, 339, 419], 40, fill=((62, 66, 130), (140, 60, 90))[i] + (255,), outline=WHITE + (255,), width=8)
        tx = r.text_img(f"S{i + 1}", 180, fill=WHITE)
        im.alpha_composite(tx, ((340 - tx.width) // 2, (420 - tx.height) // 2))
        paste_center(c, im, 330 + i * 420, 980 + 10 * math.sin(g * 5 + i * 2), *pop(t - i * .18))


def s_nodate(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (150, 160, 200), 20)
    paste_center(c, CAL_Q, W / 2, 880, *pop(t))


CAL_Q = calendar("DATE", "?", (90, 94, 110))


def s_snack(c, t, g):
    c.paste(SUNSET_BG); spotlights(c, g)
    paste_center(c, big(E_POP, 480), W / 2, 930 + 16 * abs(math.sin(g * 7)), *pop(t))


def s_q(c, t, g):
    d = ImageDraw.Draw(c)
    c.paste(gradient((40, 60, 140), (6, 8, 26)))
    c.paste(gradient((150, 80, 30), (22, 8, 4)), (0, 0), HALF)
    a, b = at(8, 1) - ST[8], at(8, 2) - ST[8]
    punch(c, "tq", "BE HONEST...", 520, 110, t, color=WHITE, stroke=14)
    if t > a:
        paste_center(c, T("te", "EDWARD", 104, fill=WHITE, stroke=12), 280, 720, *pop(t - a))
        paste_center(c, big(E_VAMP, 360), 280, 1010 + 14 * math.sin(g * 7), *pop(t - a))
    if t > b:
        paste_center(c, T("tj", "JACOB", 104, fill=WHITE, stroke=12), 800, 720, *pop(t - b))
        paste_center(c, big(E_WOLF, 360), 800, 1010 - 14 * math.sin(g * 7), *pop(t - b))
    if t > .4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - .4) / .3))


HALF = Image.new("L", (W, H), 0)
ImageDraw.Draw(HALF).polygon([(W / 2 + 60, 0), (W, 0), (W, H), (W / 2 - 60, H)], fill=255)

# CONTINUOUS opening: sentences 1+2 share s_open, first cut at ST[2].
B = [0.0, ST[2], at(2, 3), ST[3], at(3, 2), at(3, 4), ST[4], at(4, 3), ST[5], at(5, 3), ST[6], at(6, 4), at(6, 7), ST[7], at(7, 3),
     at(7, 5), at(7, 7), ST[8], DUR + 0.1]
FNS = [s_open, s_book, punch_in(s_almost), s_jan, s_leave, punch_in(s_hulu), s_2021, s_top5, s_mid, punch_in(s_edward), s_leak,
       s_author, punch_in(s_stop), s_12, s_seasons, s_nodate, s_snack, s_q]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (0.4, at(0, 3) - 0.05, "c1", "NETFLIX x TWILIGHT", None),
    (at(0, 3) + 0.1, ST[1] - 0.05, "c1b", "US ONLY", None),
    (at(1, 1) + 0.2, ST[2] - 0.1, "c2", "IN THE US", None),
    (ST[2] + 0.2, at(2, 3) - 0.05, "c3", "THE STORY BEHIND IT", None),
    (ST[3] + 0.2, at(3, 2) - 0.05, "c4", "ALL 5 MOVIES", None),
    (at(3, 2) + 0.2, at(3, 4) - 0.05, "c5", "LEAVING NETFLIX US", None),
    (at(3, 4) + 0.2, ST[4] - 0.1, "c6", "LISTED FOR JAN 1", None),
    (ST[4] + 0.2, at(4, 3) - 0.05, "c7", "THEY HIT NETFLIX", None),
    (ST[5] + 0.2, at(5, 3) - 0.05, "c8", "THE NEW ANIMATED SHOW", None),
    (ST[6] + 0.2, at(6, 4) - 0.05, "c9", "2008", None),
    (at(6, 4) + 0.2, at(6, 7) - 0.05, "c10", "STEPHENIE MEYER", None),
    (ST[7] + 0.2, at(7, 3) - 0.05, "c11", "2008 TO 2020", None),
    (at(7, 5) + 0.15, at(7, 7) - 0.05, "c12", "NO RELEASE DATE", None),
    (at(7, 7) + 0.1, ST[8] - 0.1, "c13", "BRING SNACKS", None),
]
r.TEASE = (ST[1], ST[6], "WHY DID THE BOOK STOP?")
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
            r.frame(float(s)).save(f"stills/s075_{s}.png")
        sys.exit(0)
    if sys.argv[1] == "chunk":
        sys.exit(chunk(sys.argv[2], int(sys.argv[3]), int(sys.argv[4])))
    n, k = int(round(DUR * FPS)), 4
    cuts = [n * i // k for i in range(k + 1)]
    parts = [f"in/part075_{i}.mp4" for i in range(k)]
    procs = [subprocess.Popen([sys.executable, __file__, "chunk", parts[i], str(cuts[i]), str(cuts[i + 1])]) for i in range(k)]
    assert all([p.wait() == 0 for p in procs]), "a chunk failed"
    open("in/parts075.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
    os.makedirs(os.path.dirname(sys.argv[1]) or ".", exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", "in/parts075.txt", "-i", AUDIO, "-map", "0:v",
                    "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
                    "-movflags", "+faststart", sys.argv[1]], check=True)
    for p in parts + ["in/parts075.txt"]:
        os.remove(p)
