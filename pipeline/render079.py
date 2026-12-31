"""Live Lore Short 079 (Steam got a record 36,000+ new games in 2026, but only 10% of playtime went to them.)
Reuses render.py and helper art from render033. Structure copied from render078.
Usage: python3 render079.py OUT.mp4 | python3 render079.py stills t1 t2 ...   (full renders run in 4 parallel chunks)
All visuals drawn in code: generic game cases, stick figures, pie chart, calendar, retro screen, emoji. No game art,
screenshots or logos; names are plain text. Music: none. Tease bar on. Opening: CONTINUOUS. Ending: QUESTION arm (79 mod 4 = 3).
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
SEG = json.load(open("segments079.json"))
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


MINT, CORAL, ICY = (120, 240, 160), (255, 120, 110), (170, 215, 255)
BLUE_BG = gradient((30, 84, 140), (4, 12, 30))
PURPLE_BG = gradient((84, 48, 150), (10, 6, 30))
E_FIRE, E_LOCK, E_SLEEP, E_CAKE, E_WEB, E_CLOCK, E_ARC = (emoji(ch, 170) for ch in [
    "\U0001F525", "\U0001F512", "\U0001F634", "\U0001F382", "\U0001F578", "\u23F3", "\U0001F47E"])
COLS = [(178, 120, 255), (255, 120, 110), (90, 205, 140), (240, 180, 60), (90, 160, 245), (240, 110, 180)]


def case(w=200, col=(178, 120, 255), text="", tag="", shape=0):
    """Original generic game case: coloured box, spine, simple shape or plain text."""
    h = int(w * 1.3)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], w // 12, fill=col + (255,), outline=WHITE + (255,), width=max(3, w // 45))
    d.rectangle([w * .05, h * .05, w * .13, h * .95], fill=tuple(int(v * .6) for v in col) + (255,))
    if text:
        tx = fit(text, int(w * .3), int(w * .74), (18, 18, 30))
        im.alpha_composite(tx, (int(w * .56 - tx.width / 2), int(h * .42 - tx.height / 2)))
    else:
        cx, cy, q = w * .56, h * .42, w * .2
        dk = (18, 18, 30, 200)
        if shape % 3 == 0:
            d.ellipse([cx - q, cy - q, cx + q, cy + q], fill=dk)
        elif shape % 3 == 1:
            d.polygon([(cx, cy - q), (cx + q, cy + q), (cx - q, cy + q)], fill=dk)
        else:
            d.rectangle([cx - q, cy - q, cx + q, cy + q], fill=dk)
    if tag:
        tg = fit(tag, int(w * .16), int(w * .7), WHITE)
        d.rounded_rectangle([w * .18, h * .76, w * .94, h * .93], 8, fill=(18, 18, 30, 255))
        im.alpha_composite(tg, (int(w * .56 - tg.width / 2), int(h * .845 - tg.height / 2)))
    return im


SMALL = [case(130, c_, shape=i) for i, c_ in enumerate(COLS)]
MID = [case(200, c_, shape=i) for i, c_ in enumerate(COLS)]
GREY = case(400, (120, 124, 140), "NEW")
PLAYER, PLAYER_G = person(GOLD, 430), person((120, 130, 170), 330)


def rain(c, g, n=34, v=520):
    """Endless rain of new game cases."""
    rnd = random.Random(4)
    for i in range(n):
        x, y0, sp = rnd.uniform(40, W - 40), rnd.uniform(0, 2000), rnd.uniform(.7, 1.3)
        paste_center(c, SMALL[i % 6], x, (y0 + g * v * sp) % 2100 - 90)


def shade(c, y0, y1, a=150):
    ov = Image.new("RGBA", (W, y1 - y0), (4, 10, 24, a))
    c.alpha_composite(ov, (0, y0))


def s_open(c, t, g):
    """CONTINUOUS opening: sentences 1 and 2 share the falling-games scene, slow push-in."""
    but, two, hun = at(0, 5), ST[1], at(1, 1)
    tmp = Image.new("RGBA", (W, H)); tmp.paste(BLUE_BG)
    rain(tmp, g)
    if t < but:
        shade(tmp, 440, 1130)
        punch(tmp, "h1", "STEAM", 545, 210, t + .3, color=WHITE, stroke=16)
        v = int(36000 * ease((t + .5) / 1.6))
        paste_center(tmp, r.text_img(f"{v:,}", 250, fill=GOLD, stroke=18), W / 2, 800)
        punch(tmp, "h2", "NEW GAMES", 1020, 130, t + .3, color=WHITE, stroke=14)
    elif t < two:
        shade(tmp, 440, 1330, 170)
        punch(tmp, "h3", "BARELY TOUCHED?!", 550, 88, t - but, color=GOLD, stroke=14)
        paste_center(tmp, GREY, 330, 990 + 6 * math.sin(g * 5), *pop(t - but))
        paste_center(tmp, big(E_WEB, 260), 440, 830, *pop(t - but - .2))
        paste_center(tmp, PLAYER, 800, 1060, *pop(t - but - .1))
        paste_center(tmp, big(E_SLEEP, 190), 800, 830 + 8 * math.sin(g * 6), *pop(t - but - .3))
    else:
        shade(tmp, 480, 1080)
        if t < hun:
            punch(tmp, "o1", "HOW MANY A DAY?", 760, 92, t - two, color=WHITE, stroke=14)
        else:
            punch(tmp, "o2", "ALMOST 100", 700, 136, t - hun, color=GOLD, stroke=18)
            punch(tmp, "o3", "EVERY DAY", 900, 136, t - at(1, 4), color=WHITE, stroke=16)
    k = 1.0 + 0.05 * min(1, t / ST[2])
    b = tmp.resize((int(W * k), int(H * k)), Image.BILINEAR)
    ox, oy = (b.width - W) // 2, (b.height - H) // 2
    c.paste(b.crop((ox, oy, ox + W, oy + H)))


def s_typical(c, t, g):
    c.paste(TEAL_BG); spotlights(c, g)
    punch(c, "ty", "TYPICAL PLAYER", 620, 108, t, color=WHITE, stroke=14)
    paste_center(c, big(PLAYER, 330), W / 2, 980, *pop(t))
    paste_center(c, gamepad(230), W / 2, 1090 + 6 * math.sin(g * 9), *pop(t - .15))


def s_four(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, (120, 170, 255), 22)
    punch(c, "fo", "JUST 4 GAMES", 640, 112, t, color=GOLD, stroke=16)
    for i in range(4):
        paste_center(c, MID[i], 150 + i * 260, 930 + 10 * math.sin(g * 5 + i), *pop(t - .1 - i * .12))
    punch(c, "fy", "ALL YEAR", 1200, 116, t - .5, color=WHITE, stroke=14)


def pie(c, t, frac, col, mid, start=-90):
    """Animated playtime ring with a big number inside."""
    d = ImageDraw.Draw(c, "RGBA")
    box = [W / 2 - 320, 660, W / 2 + 320, 1300]
    d.ellipse(box, fill=(52, 64, 108, 255))
    d.pieslice(box, start, start + 360 * frac * ease(t / .8), fill=col + (255,))
    d.ellipse([W / 2 - 215, 765, W / 2 + 215, 1195], fill=(10, 14, 34, 255))
    paste_center(c, r.text_img(f"{int(round(mid * ease(t / .8)))}%", 180, fill=col, stroke=8), W / 2, 980)


def s_clock(c, t, g):
    c.paste(NIGHT_BG); sparkle(c, g, 12, 40)
    punch(c, "cl", "PLAYTIME", 610, 150, t, color=WHITE, stroke=16)
    paste_center(c, big(E_CLOCK, 400).rotate(8 * math.sin(g * 4), resample=Image.BICUBIC), W / 2, 1000, *pop(t))


def s_ten(c, t, g):
    c.paste(PURPLE_BG); pie(c, t, .10, GOLD, 10)
    punch(c, "tn", "2026 GAMES GOT", 592, 84, t, color=WHITE, stroke=14)


def s_lock(c, t, g):
    c.paste(MAGENTA_BG); sparkle(c, g, 73, 40)
    punch(c, "lk", "LOCKED IN ON...", 610, 112, t, color=WHITE, stroke=14)
    paste_center(c, big(E_LOCK, 400), W / 2, 990 + 8 * math.sin(g * 8), *pop(t))


def crt(w=640):
    """Original retro screen with a blocky pixel landscape."""
    h = int(w * .82)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 50, fill=(196, 180, 150, 255), outline=(90, 78, 60, 255), width=8)
    d.rounded_rectangle([50, 45, w - 50, h - 110], 36, fill=(8, 34, 22, 255))
    for i, k in enumerate([2, 3, 5, 4, 2, 3, 6, 4, 3, 2]):
        d.rectangle([80 + i * 48, h - 150 - k * 22, 122 + i * 48, h - 150], fill=(80, 240, 140, 255))
    for x in (w - 170, w - 100):
        d.ellipse([x, h - 82, x + 42, h - 40], fill=(90, 78, 60, 255))
    return im


CRT = crt()


def s_old(c, t, g):
    c.paste(SUNSET_BG); spotlights(c, g)
    punch(c, "ol", "OLD STUFF", 590, 150, t, color=GOLD, stroke=18)
    paste_center(c, CRT, W / 2, 1010 + 6 * math.sin(g * 5), *pop(t))


def s_half(c, t, g):
    c.paste(TEAL_BG); pie(c, t, .46, MINT, 46)
    punch(c, "hf", "ALMOST HALF", 580, 116, t, color=WHITE, stroke=14)


def s_eight(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 71, 50)
    punch(c, "e8", "8+ YEARS OLD", 610, 114, t, color=WHITE, stroke=16)
    paste_center(c, big(E_CAKE, 440), W / 2, 1010 + 8 * math.sin(g * 6), *pop(t))


def s_reviews(c, t, g):
    c.paste(INK_BG); rain(c, g * .35, 22); shade(c, 440, 1340, 185)
    punch(c, "rv", "UNDER 10 REVIEWS", 600, 90, t, color=CORAL, stroke=14)
    paste_center(c, big(GREY, 370), W / 2, 960, *pop(t))


COOKED = on_card(stamp("COOKED", 150, (200, 30, 40), 0), -9)


def s_cooked(c, t, g):
    c.paste(RED_BG); spotlights(c, g)
    for i in range(4):
        paste_center(c, MID[i], 150 + i * 260, 960 + 8 * math.sin(g * 8 + i))
    for i in range(6):
        paste_center(c, E_FIRE, 120 + i * 168, 1170 + 14 * math.sin(g * 9 + i), 1.0 + .08 * math.sin(g * 11 + i * 2))
    paste_center(c, COOKED, W / 2, 660, *pop(t))


def s_catch(c, t, g):
    c.paste(INK_BG); spotlights(c, g)
    punch(c, "ca", "THE CATCH", 610, 148, t, color=CORAL, stroke=16)
    paste_center(c, big(E_ARC, 380), W / 2, 990 + 10 * math.sin(g * 7), *pop(t))


def s_dead(c, t, g):
    c.paste(NIGHT_BG); sparkle(c, g, 9, 40)
    punch(c, "od", "OLD ≠ DEAD", 590, 138, t, color=GOLD, stroke=16)
    paste_center(c, big(CRT, 520), W / 2, 960 + 6 * math.sin(g * 5), *pop(t))
    d = ImageDraw.Draw(c)
    pts = [(120, 1290), (400, 1290), (450, 1230), (510, 1345), (560, 1290), (960, 1290)]
    k = ease(t / .7) * (len(pts) - 1)
    for i in range(len(pts) - 1):
        f = max(0, min(1, k - i))
        if f > 0:
            (x0, y0), (x1, y1) = pts[i], pts[i + 1]
            d.line([(x0, y0), (x0 + (x1 - x0) * f, y0 + (y1 - y0) * f)], fill=MINT + (255,), width=12)


OLD2 = [case(400, (240, 110, 100), "DOTA 2", "2013"), case(400, (240, 180, 60), "PUBG", "2017")]


def s_two(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, (120, 170, 255), 22)
    for i, j in ((0, 5), (1, 6)):
        lt = t - (at(7, j) - at(7, 4))
        paste_center(c, OLD2[i], 290 + i * 500, 940 + 8 * math.sin(g * 5 + i * 2), *pop(lt))


def s_update(c, t, g):
    c.paste(TEAL_BG); spotlights(c, g)
    punch(c, "up", "STILL UPDATING", 620, 100, t, color=GOLD, stroke=14)
    paste_center(c, gamepad(440), W / 2, 890 + 8 * math.sin(g * 6), *pop(t))
    d, k = ImageDraw.Draw(c), min(1, t / 1.3)
    d.rounded_rectangle([140, 1160, 940, 1230], 35, fill=(8, 20, 30, 255), outline=WHITE + (255,), width=6)
    d.rounded_rectangle([152, 1172, 152 + 40 + 736 * k, 1218], 23, fill=MINT + (255,))


def s_q(c, t, g):
    c.paste(PURPLE_BG); sparkle(c, g, 81, 40)
    punch(c, "q1", "YOUR OLDEST", 570, 130, t, color=WHITE, stroke=16)
    punch(c, "q2", "GAME?", 730, 190, t - .15, color=GOLD, stroke=18)
    paste_center(c, big(CRT, 540), W / 2, 1090 + 8 * math.sin(g * 5), *pop(t))
    paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - .4) / .3))


# CONTINUOUS opening: sentences 1+2 share s_open, first cut at ST[2].
B = [0.0, ST[2], at(2, 2), ST[3], at(3, 2), ST[4], at(4, 3), ST[5], at(5, 5), ST[6], at(6, 6), ST[7], at(7, 2), at(7, 4),
     at(7, 8), ST[8], DUR + 0.1]
FNS = [s_open, s_typical, punch_in(s_four), s_clock, punch_in(s_ten), s_lock, punch_in(s_old), s_half, punch_in(s_eight),
       s_reviews, punch_in(s_cooked), s_catch, punch_in(s_dead), s_two, punch_in(s_update), s_q]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (0.4, at(0, 5) - 0.05, "c1", "A NEW RECORD", None),
    (at(0, 5) + 0.2, ST[1] - 0.05, "c1b", "PLOT TWIST", None),
    (at(1, 1) + 0.2, ST[2] - 0.1, "c2", "NEW GAMES IN 2026", None),
    (at(2, 2) + 0.2, ST[3] - 0.1, "c3", "STEAM MEDIAN, 2026", None),
    (ST[3] + 0.2, at(3, 2) - 0.05, "c4", "STEAM'S OWN DATA", None),
    (at(3, 2) + 0.2, ST[4] - 0.1, "c5", "SHARE OF PLAYTIME", None),
    (ST[5] + 0.2, at(5, 5) - 0.05, "c6", "SHARE OF PLAYTIME", None),
    (at(5, 5) + 0.2, ST[6] - 0.1, "c7", "HAPPY BIRTHDAY?", None),
    (ST[6] + 0.2, at(6, 6) - 0.05, "c8", "MOST NEW GAMES", None),
    (at(7, 4) + 0.2, at(7, 8) - 0.05, "c9", "OLD, BUT ALIVE", None),
    (at(7, 8) + 0.2, ST[8] - 0.1, "c10", "THAT'S THE TRICK", None),
]
r.TEASE = (ST[1], at(4, 3), "WHAT DID THEY PLAY?")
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
            r.frame(float(s)).save(f"stills/s079_{s}.png")
        sys.exit(0)
    if sys.argv[1] == "chunk":
        sys.exit(chunk(sys.argv[2], int(sys.argv[3]), int(sys.argv[4])))
    n, k = int(round(DUR * FPS)), 4
    cuts = [n * i // k for i in range(k + 1)]
    parts = [f"in/part079_{i}.mp4" for i in range(k)]
    procs = [subprocess.Popen([sys.executable, __file__, "chunk", parts[i], str(cuts[i]), str(cuts[i + 1])]) for i in range(k)]
    assert all([p.wait() == 0 for p in procs]), "a chunk failed"
    open("in/parts079.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
    os.makedirs(os.path.dirname(sys.argv[1]) or ".", exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", "in/parts079.txt", "-i", AUDIO, "-map", "0:v",
                    "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
                    "-movflags", "+faststart", sys.argv[1]], check=True)
    for p in parts + ["in/parts079.txt"]:
        os.remove(p)
