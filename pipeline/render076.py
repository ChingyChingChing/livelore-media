"""Live Lore Short 076 (Bing Crosby's Ultimate Christmas tops the Billboard 200 chart dated Jan 2 2027, replacing Olivia
Rodrigo, almost 69 years after his last No. 1 album; White Christmas had to be recorded twice, 1942 and 1947.)
Reuses render.py and helper art from render033. Structure copied from render075.
Usage: python3 render076.py OUT.mp4 | python3 render076.py stills t1 t2 ...   (full renders run in 4 parallel chunks)
All visuals drawn in code: made-up records, chart rows, microphone, snow, calendars, emoji. No photos, covers or logos;
names are plain text. Music: none. Tease bar on. Opening: CONTINUOUS. Ending: question (76 mod 4 = 0).
Voice: bm_george 1.18 (mod 4 = 0).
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
SEG = json.load(open("segments076.json"))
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


E_SANTA, E_TREE, E_GIFT, E_CROWN, E_PHONE, E_FIRE, E_SNOW, E_EAR, E_CRY, E_NOTE, E_UP, E_DOWN = (
    emoji(ch, 170) for ch in ["\U0001F385", "\U0001F384", "\U0001F381", "\U0001F451", "\U0001F4F1", "\U0001F525",
                              "\u2744\uFE0F", "\U0001F3A7", "\U0001F62D", "\U0001F3B5", "\U0001F44D", "\U0001F44E"])
MINT, CORAL, ICY = (120, 240, 160), (255, 120, 110), (170, 215, 255)
PURPLE_BG = gradient((104, 52, 160), (14, 6, 32))
XMAS_RED, XMAS_GREEN = (190, 36, 48), (24, 120, 74)


def snow(c, g, seed=1, n=60):
    """Falling snow over the art area."""
    rnd = random.Random(seed)
    d = ImageDraw.Draw(c)
    for _ in range(n):
        x, y, v, s = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(90, 240), rnd.uniform(4, 11)
        xx, yy = x + 30 * math.sin(g * 1.5 + y), (y + v * g) % H
        d.ellipse([xx - s, yy - s, xx + s, yy + s], fill=(255, 255, 255, 210))


def vinyl(w, col, text="", crack=False):
    im = Image.new("RGBA", (w, w), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([0, 0, w - 1, w - 1], fill=(20, 20, 26, 255), outline=(90, 92, 108, 255), width=5)
    for k in range(5):
        q = int(w * (.05 + k * .05))
        d.ellipse([q, q, w - q, w - q], outline=(58, 60, 74, 255), width=3)
    d.pieslice([12, 12, w - 13, w - 13], 215, 235, fill=(70, 72, 88, 255))
    d.pieslice([12, 12, w - 13, w - 13], 35, 55, fill=(70, 72, 88, 255))
    q = int(w * .31)
    d.ellipse([q, q, w - q, w - q], fill=col + (255,))
    if text:
        tx = fit(text, int(w * .14), int(w * .3))
        im.alpha_composite(tx, ((w - tx.width) // 2, int(w * .36)))
    d.ellipse([w / 2 - 12, w / 2 - 12, w / 2 + 12, w / 2 + 12], fill=(240, 240, 240, 255))
    if crack:
        rnd = random.Random(5)
        for k in range(6):
            a, pts = k * 1.05 + .3, []
            for j in range(6):
                rr = w * (.06 + .088 * j)
                b = a + rnd.uniform(-.16, .16)
                pts.append((w / 2 + math.cos(b) * rr, w / 2 + math.sin(b) * rr))
            d.line(pts, fill=(255, 236, 210, 255), width=9, joint="curve")
    return im


def spin(im, g, v=130):
    return im.rotate(-g * v, resample=Image.BICUBIC)


V_OLIVIA, V_BING = vinyl(500, (130, 70, 200)), vinyl(500, XMAS_RED)
V_OLD, V_CRACK, V_NEW = vinyl(620, XMAS_RED, "1942"), vinyl(620, XMAS_RED, "1942", True), vinyl(600, XMAS_GREEN, "1947")


def row(n, name, col, w=900, h=150):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 30, fill=col + (255,), outline=WHITE + (255,), width=6)
    a = fit(n, int(h * .56), 200, GOLD)
    b = fit(name, int(h * .46), w - 290)
    im.alpha_composite(a, (36, (h - a.height) // 2))
    im.alpha_composite(b, (240 + (w - 270 - b.width) // 2, (h - b.height) // 2))
    return im


R_OL1, R_BI1, R_OL4 = row("#1", "OLIVIA RODRIGO", (104, 60, 170)), row("#1", "???", XMAS_RED), row("#4", "OLIVIA RODRIGO", (104, 60, 170))
MIC = Image.new("RGBA", (420, 720), (0, 0, 0, 0))
_d = ImageDraw.Draw(MIC)
_d.rounded_rectangle([90, 10, 330, 390], 120, fill=(196, 202, 218, 255), outline=(250, 250, 255, 255), width=10)
for _y in range(80, 340, 42):
    _d.rounded_rectangle([118, _y, 302, _y + 18], 9, fill=(74, 80, 100, 255))
_d.rectangle([194, 390, 226, 640], fill=(150, 156, 176, 255))
_d.rounded_rectangle([80, 640, 340, 700], 28, fill=(150, 156, 176, 255))


def s_open(c, t, g):
    """CONTINUOUS opening: sentences 1 and 2 share one chart stage; the No. 1 row changes hands, slow push-in."""
    lose, who, yr, two, n69 = at(0, 1), at(0, 3), at(0, 5), ST[1], at(1, 3)
    tmp = Image.new("RGBA", (W, H))
    tmp.paste(PURPLE_BG); spotlights(tmp, g); snow(tmp, g, 2, 40)
    if t < who:
        punch(tmp, "h1", "OLIVIA RODRIGO", 560, 96, t + .3, color=WHITE, stroke=12)
        f = max(0, t - lose - .1)
        paste_center(tmp, spin(V_OLIVIA, g), W / 2, 890)
        paste_center(tmp, R_OL1.rotate(-9 * ease(f * 1.6), expand=True, resample=Image.BICUBIC), W / 2, 1220 + 60 * f, 1 - .3 * ease(f / .7), 1 - ease((f - .15) / .45))
        if t > lose:
            punch(tmp, "h1b", "LOSES NO. 1", 700, 120, t - lose, color=CORAL, stroke=16)
    else:
        if t < two:
            punch(tmp, "h2", "TO A SINGER", 540, 92, t - who, color=WHITE, stroke=12)
            if t > yr - .55:
                punch(tmp, "h3", "WHO DIED IN 1977", 650, 92, t - yr + .55, color=GOLD, stroke=12)
        elif t < n69:
            punch(tmp, "o1", "HIS LAST NO. 1 ALBUM?", 590, 78, t - two, color=WHITE, stroke=12)
        else:
            punch(tmp, "o2", "ALMOST 69 YEARS", 600, 96, t - n69, color=GOLD, stroke=14)
        paste_center(tmp, spin(V_BING, g), W / 2, 950, *pop(t - who))
        paste_center(tmp, R_BI1, W / 2, 1260, *pop(t - who - .15))
    k = 1.0 + 0.06 * min(1, t / ST[2])
    b = tmp.resize((int(W * k), int(H * k)), Image.BILINEAR)
    ox, oy = (b.width - W) // 2, (b.height - H) // 2
    c.paste(b.crop((ox, oy, ox + W, oy + H)))


def mic(c, t, g, x=W / 2, y=950, s=1.0):
    k, a = pop(t)
    paste_center(c, MIC, x, y + 6 * math.sin(g * 5), k * s, a)
    for i in range(4):
        p = (g * .5 + i / 4) % 1
        paste_center(c, big(E_NOTE, 96), x + (1 if i % 2 else -1) * (190 + 190 * p), y + 60 - 330 * p, 1, a * math.sin(p * math.pi))


def s_song(c, t, g):
    c.paste(COBALT_BG); spotlights(c, g); snow(c, g, 3, 40)
    mic(c, t, g)


def s_twice(c, t, g):
    c.paste(MAGENTA_BG); grid_bg(c, g, (255, 170, 240), 18)
    punch(c, "tw", "RECORDED TWICE", 610, 90, t, color=GOLD, stroke=14)
    for i, (x, col) in enumerate(((310, XMAS_RED), (770, XMAS_GREEN))):
        paste_center(c, spin(TWO[i], g), x, 960, *pop(t - i * .4 if i == 0 or t > .4 else -1))
        if i == 0 or t > .4:
            paste_center(c, T(("tk", i), f"TAKE {i + 1}", 80, fill=WHITE, stroke=10), x, 1240, *pop(t - i * .4))


TWO = (vinyl(420, XMAS_RED), vinyl(420, XMAS_GREEN))


def s_bing(c, t, g):
    c.paste(STAGE_BG); spotlights(c, g); snow(c, g, 4, 60)
    punch(c, "b1", "BING CROSBY", 610, 124, t, color=GOLD, stroke=14)
    mic(c, t, g, y=1010, s=.88)


def s_top(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 81, 46); spotlights(c, g)
    paste_center(c, big(E_CROWN, 250), W / 2, 640 + 8 * math.sin(g * 6), *pop(t))
    paste_center(c, R_BING, W / 2, 860, *pop(t))
    for i in range(3):
        k = ease((t - .15 - i * .1) / .25)
        paste_center(c, R_BLANK[i], W / 2 + 900 * (1 - k), 1015 + i * 130)


R_BING = row("#1", "ULTIMATE CHRISTMAS", XMAS_RED, 940, 170)
R_BLANK = [row(f"#{i + 2}", "", (70, 74, 100), 800, 112) for i in range(3)]


def s_stream(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (170, 255, 250), 18)
    punch(c, "st", "MOSTLY STREAMS", 560, 92, t, color=MINT, stroke=14)
    paste_center(c, big(E_PHONE, 340), W / 2, 985 + 8 * math.sin(g * 6), *pop(t))
    paste_center(c, big(E_EAR, 210), 830, 830, *pop(t - .2))


def s_gap(c, t, g):
    """Timeline 1958 to today."""
    c.paste(COBALT_BG); sparkle(c, g, 82, 40)
    d = ImageDraw.Draw(c)
    x0, x1, y, k = 170, 910, 1080, ease(t / 1.5)
    d.rounded_rectangle([x0, y - 12, x1, y + 12], 12, fill=(80, 100, 170, 255))
    d.rounded_rectangle([x0, y - 12, x0 + (x1 - x0) * k + 1, y + 12], 12, fill=GOLD + (255,))
    for x, tx, sh in ((x0, "1958", 1), (x1, "NOW", k > .95)):
        if sh:
            d.ellipse([x - 34, y - 34, x + 34, y + 34], fill=WHITE + (255,))
            paste_center(c, T(("yr", tx), tx, 84, fill=WHITE, stroke=10), x, y + 110)
    paste_center(c, spin(BIT, g, 260), x0 + (x1 - x0) * k, y - 120)
    paste_center(c, T(("gp", int(68 * k)), str(int(68 * k)) + "+ YEARS", 150, fill=GOLD, stroke=14), W / 2, 690, *pop(t))


BIT = vinyl(170, XMAS_RED)


def s_ever(c, t, g):
    c.paste(GOLD_BG); spotlights(c, g); sparkle(c, g, 83, 50)
    punch(c, "ev", "LONGEST EVER", 640, 104, t, color=GOLD, stroke=14)
    paste_center(c, big(E_CROWN, 440), W / 2, 980 + 12 * math.sin(g * 7), *pop(t))


def s_eight(c, t, g):
    c.paste(GREEN_BG); snow(c, g, 5, 50)
    punch(c, "e8", "8 OF THE TOP 10", 570, 100, t, color=WHITE, stroke=14)
    for i in range(10):
        lt = t - .15 - i * .07
        if lt > 0:
            paste_center(c, CELL[i < 8], 172 + (i % 5) * 184, 850 + (i // 5) * 230 + 5 * math.sin(g * 5 + i), *pop(lt))


CELL = []
for _on in (0, 1):
    _im = Image.new("RGBA", (166, 206), (0, 0, 0, 0))
    ImageDraw.Draw(_im).rounded_rectangle([0, 0, 165, 205], 26, fill=(XMAS_RED if _on else (60, 66, 84)) + (255,), outline=WHITE + (255,), width=6)
    _e = big(E_TREE if _on else E_NOTE, 112)
    _im.alpha_composite(_e, ((166 - _e.width) // 2, (206 - _e.height) // 2))
    CELL.append(_im)


def s_santa(c, t, g):
    c.paste(RED_BG); grid_bg(c, g, (255, 190, 190), 16); snow(c, g, 6, 40)
    ck = at(5, 4) - at(5, 3)
    paste_center(c, R_OL4, W / 2, 1230, *pop(t))
    paste_center(c, big(E_SANTA, 460), W / 2, 850 + 14 * abs(math.sin(g * 7)), *pop(t - .1))
    if t > ck:
        for x in (200, 880):
            paste_center(c, big(E_FIRE, 220), x, 1000 + 10 * math.sin(g * 9 + x), *pop(t - ck))


def s_white(c, t, g):
    c.paste(NIGHT_BG); snow(c, g, 7, 110)
    punch(c, "w1", "WHITE", 650, 180, t, color=WHITE, stroke=14)
    punch(c, "w2", "CHRISTMAS", 840, 150, t - .15, color=ICY, stroke=14)
    for i, x in enumerate((260, 540, 820)):
        paste_center(c, big(E_TREE, 250), x, 1140, *pop(t - .1 * i))


def s_copies(c, t, g):
    c.paste(MAGENTA_BG); spotlights(c, g)
    rnd = random.Random(8)
    for i in range(26):
        x, y = rnd.uniform(130, 950), 1300 - (i // 5) * 135 + rnd.uniform(-20, 20)
        lt = t - i * .045
        if lt > 0:
            paste_center(c, COPY[i % 3], x, y - 500 * (1 - ease(lt / .3)), 1, ease(lt / .1))


COPY = [vinyl(220, q) for q in (XMAS_RED, XMAS_GREEN, (200, 150, 40))]


def s_worn(c, t, g):
    c.paste(RED_BG); grid_bg(c, g, (255, 170, 170), 16)
    wo = at(6, 6) - at(6, 4)
    sh = 10 * math.sin(g * 50) * max(0, 1 - (t - wo) * 3) if t > wo else 0
    paste_center(c, V_CRACK if t > wo else spin(V_OLD, t, 60), W / 2 + sh, 900, *pop(t))
    if t > wo:
        paste_center(c, WORN, W / 2, 1180, *pop(t - wo))


WORN = on_card(stamp("WORN OUT", 100, (200, 30, 40), 0), -7)
CAL_47 = calendar("MARCH", "1947", XMAS_GREEN)


def s_47(c, t, g):
    c.paste(TEAL_BG); snow(c, g, 9, 40)
    paste_center(c, CAL_47, W / 2, 880, *pop(t))


def s_again(c, t, g):
    c.paste(STAGE_BG); spotlights(c, g)
    punch(c, "ag", "TAKE 2", 580, 150, t, color=MINT, stroke=14)
    mic(c, t, g, y=1010, s=.9)


def s_today(c, t, g):
    c.paste(GREEN_BG); snow(c, g, 10, 50); spotlights(c, g)
    paste_center(c, spin(V_NEW, g), W / 2, 890, *pop(t))
    if t > .9:
        punch(c, "td", "THE ONE YOU HEAR", 1255, 88, t - .9, color=GOLD, stroke=14)


def s_q(c, t, g):
    c.paste(gradient((24, 100, 70), (2, 14, 10)))
    c.paste(gradient((150, 34, 44), (22, 4, 8)), (0, 0), HALF)
    snow(c, g, 11, 50)
    a, b = at(8, 3) - ST[8], at(8, 4) - ST[8]
    punch(c, "tq", "XMAS SONGS IN JANUARY?", 520, 62, t, color=WHITE, stroke=14)
    if t < a:
        paste_center(c, big(E_TREE, 420), W / 2, 930 + 10 * math.sin(g * 6), *pop(t))
    if t > a:
        paste_center(c, T("tw_", "W", 250, fill=MINT, stroke=16), 280, 790, *pop(t - a))
        paste_center(c, big(E_UP, 270), 280, 1090 + 12 * math.sin(g * 7), *pop(t - a))
    if t > b:
        paste_center(c, T("tl_", "L", 250, fill=CORAL, stroke=16), 800, 790, *pop(t - b))
        paste_center(c, big(E_DOWN, 270), 800, 1090 - 12 * math.sin(g * 7), *pop(t - b))
    if t > .4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - .4) / .3))


HALF = Image.new("L", (W, H), 0)
ImageDraw.Draw(HALF).polygon([(W / 2 + 60, 0), (W, 0), (W, H), (W / 2 - 60, H)], fill=255)

# CONTINUOUS opening: sentences 1+2 share s_open, first cut at ST[2].
B = [0.0, ST[2], at(2, 2), ST[3], at(3, 3), at(3, 5), ST[4], at(4, 4), ST[5], at(5, 3), ST[6], at(6, 2), at(6, 4), ST[7], at(7, 1),
     at(7, 3), ST[8], DUR + 0.1]
FNS = [s_open, s_song, punch_in(s_twice), s_bing, punch_in(s_top), s_stream, s_gap, punch_in(s_ever), s_eight, punch_in(s_santa),
       s_white, s_copies, punch_in(s_worn), s_47, punch_in(s_again), s_today, s_q]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (0.4, at(0, 3) - 0.05, "c1", "BILLBOARD 200 ALBUMS", None),
    (at(0, 3) + 0.2, ST[1] - 0.05, "c1b", "NEW NO. 1", None),
    (at(1, 1) + 0.2, ST[2] - 0.1, "c2", "BACK IN 1958", None),
    (ST[2] + 0.2, at(2, 2) - 0.05, "c3", "HIS BIGGEST SONG", None),
    (ST[3] + 0.2, at(3, 3) - 0.05, "c4", "IT'S HIM", None),
    (at(3, 3) + 0.2, at(3, 5) - 0.05, "c5", "BILLBOARD 200", None),
    (ST[4] + 0.2, at(4, 4) - 0.05, "c6", "BETWEEN NO. 1 ALBUMS", None),
    (ST[5] + 0.2, at(5, 3) - 0.05, "c7", "HOLIDAY ALBUMS", None),
    (at(5, 3) + 0.2, ST[6] - 0.1, "c8", "NOW AT NO. 4", None),
    (ST[6] + 0.2, at(6, 2) - 0.05, "c9", "FIRST RECORDED IN 1942", None),
    (at(6, 2) + 0.2, at(6, 4) - 0.05, "c10", "SO MANY COPIES", None),
    (at(6, 4) + 0.2, ST[7] - 0.1, "c11", "THE MASTER RECORDING", None),
    (ST[7] + 0.15, at(7, 1) - 0.05, "c12", "5 YEARS LATER", None),
    (at(7, 3) + 0.2, ST[8] - 0.1, "c13", "THE 1947 VERSION", None),
]
r.TEASE = (ST[1], ST[6], "WHY RECORD IT TWICE?")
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
            r.frame(float(s)).save(f"stills/s076_{s}.png")
        sys.exit(0)
    if sys.argv[1] == "chunk":
        sys.exit(chunk(sys.argv[2], int(sys.argv[3]), int(sys.argv[4])))
    n, k = int(round(DUR * FPS)), 4
    cuts = [n * i // k for i in range(k + 1)]
    parts = [f"in/part076_{i}.mp4" for i in range(k)]
    procs = [subprocess.Popen([sys.executable, __file__, "chunk", parts[i], str(cuts[i]), str(cuts[i + 1])]) for i in range(k)]
    assert all([p.wait() == 0 for p in procs]), "a chunk failed"
    open("in/parts076.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
    os.makedirs(os.path.dirname(sys.argv[1]) or ".", exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", "in/parts076.txt", "-i", AUDIO, "-map", "0:v",
                    "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
                    "-movflags", "+faststart", sys.argv[1]], check=True)
    for p in parts + ["in/parts076.txt"]:
        os.remove(p)
