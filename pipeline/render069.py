"""Live Lore Short 069 (LEGO The Incredibles, 2018 game: delisted from Steam, PlayStation, Xbox and Nintendo stores on Dec 23-24
2026 without warning, during a 95%-off Steam sale at $1.99; owners keep it; LEGO Lord of the Rings came back in 2020.)
Reuses render.py and helper art from render033.
Usage: python3 render069.py OUT.mp4 | python3 render069.py stills t1 t2 ...   (full renders run in 4 parallel chunks)
All visuals drawn in code: generic toy blocks, a plain game case, price tags, shop fronts, emoji. No game footage, box art,
characters, posters, store or brand logos; names are plain text. Music: none. Tease bar on. Opening: CONTINUOUS.
Ending: FOLLOW arm (69 mod 4 = 1). Voice: bm_george 1.18 (mod 4 = 1).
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
SEG = json.load(open("segments069.json"))
ST = [s[0] for s in SEG]
RED_BG = gradient((150, 28, 40), (24, 4, 10))
GREEN_BG = gradient((16, 96, 66), (2, 14, 10))
SOFT_RED = (255, 110, 110)
E_CART, E_PAN, E_ZIP, E_RING, E_THINK, E_CHECK, E_DOWN, E_SUN, E_MOON, E_SAD, E_PARTY = (
    emoji(ch, 170) for ch in ["\U0001F6D2", "\U0001F373", "\U0001F910", "\U0001F48D", "\U0001F914", "\u2705", "\u2B07\uFE0F",
                              "\u2600\uFE0F", "\U0001F319", "\U0001F62D", "\U0001F389"])


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


def big(im, s):
    return im.resize((s, int(im.height * s / im.width)), Image.LANCZOS)


def fit(text, size, w, fill=WHITE):
    tx = r.text_img(text, size, fill=fill)
    return tx if tx.width <= w else tx.resize((w, int(tx.height * w / tx.width)), Image.LANCZOS)


def case(w=460, h=600, top="LEGO", l1="THE", l2="INCREDIBLES", col=(200, 34, 40)):
    """Plain game case: flat colour, a burst and the title as plain text (not the real box art)."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 26, fill=(28, 30, 42, 255))
    d.rounded_rectangle([22, 22, w - 14, h - 22], 14, fill=col + (255,))
    cx, cy = w * .52, h * .66
    pts = []
    for k in range(24):
        a, q = k * math.pi / 12, (w * .37 if k % 2 == 0 else w * .25)
        pts.append((cx + q * math.cos(a), cy + q * math.sin(a)))
    d.polygon(pts, fill=GOLD + (255,))
    im.alpha_composite(big(gamepad(300, (40, 42, 58)), int(w * .42)), (int(cx - w * .21), int(cy - w * .12)))
    y = 44
    for tx, s in ((top, 92), (l1, 44), (l2, 92)):
        t_ = fit(tx, s, w - 80)
        im.alpha_composite(t_, (int((w + 8 - t_.width) / 2), y))
        y += int(t_.height * .92)
    return im


def block(col, w=150, h=100):
    """Generic toy building block."""
    im = Image.new("RGBA", (w, h + 22), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    dk = tuple(int(v * .7) for v in col)
    for x in (.14, .56):
        d.rounded_rectangle([w * x, 2, w * (x + .3), 40], 8, fill=dk + (255,))
    d.rounded_rectangle([0, 22, w - 1, h + 21], 12, fill=col + (255,))
    d.rectangle([10, h + 6, w - 11, h + 12], fill=dk + (255,))
    return im


BLOCKS = [block(c) for c in ((230, 60, 60), (250, 200, 50), (70, 140, 240), (70, 190, 100), (240, 130, 50))]


def rain(c, g, seed=5, n=12, a=0.55):
    rnd = random.Random(seed)
    for k in range(n):
        x, sp, o = rnd.uniform(40, W - 40), rnd.uniform(90, 200), rnd.uniform(0, H)
        paste_center(c, BLOCKS[k % 5], x, (o + g * sp) % (H + 200) - 100, 0.7, a)


def tag(text, col=GOLD, fg=DARK, w=470, h=220):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.polygon([(0, h / 2), (80, 0), (w - 1, 0), (w - 1, h - 1), (80, h - 1)], fill=col + (255,))
    d.ellipse([48, h / 2 - 18, 84, h / 2 + 18], fill=(20, 20, 30, 255))
    tx = fit(text, 150, w - 140, fg)
    im.alpha_composite(tx, (100 + (w - 120 - tx.width) // 2, (h - tx.height) // 2))
    return im.rotate(6, expand=True, resample=Image.BICUBIC)


def shop(name, col, w=440, h=330, shut=0.0):
    """Generic shop front; a shutter rolls down as shut goes 0 -> 1."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([10, 60, w - 11, h - 1], 16, fill=(245, 240, 228, 255))
    d.rectangle([40, 130, w - 41, h - 20], fill=(120, 200, 240, 255))
    im.alpha_composite(CASE_S, ((w - CASE_S.width) // 2, 146))
    if shut > 0:
        y1 = 130 + (h - 150) * shut
        d.rectangle([40, 130, w - 41, y1], fill=(110, 114, 128, 255))
        for y in range(140, int(y1), 18):
            d.line([(40, y), (w - 41, y)], fill=(78, 82, 96, 255), width=4)
    d.rounded_rectangle([0, 0, w - 1, 118], 20, fill=col + (255,))
    tx = fit(name, 66, w - 50)
    im.alpha_composite(tx, ((w - tx.width) // 2, (118 - tx.height) // 2))
    return im


def disc(s=420):
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([0, 0, s - 1, s - 1], fill=(196, 206, 224, 255))
    for k, col in enumerate([(255, 190, 200), (190, 230, 255), (210, 255, 210)]):
        d.pieslice([12, 12, s - 13, s - 13], 20 + k * 120, 62 + k * 120, fill=col + (255,))
    d.ellipse([s * .33, s * .33, s * .67, s * .67], fill=(230, 234, 244, 255))
    d.ellipse([s * .43, s * .43, s * .57, s * .57], fill=(24, 40, 40, 255))
    return im


def paper(w=520, h=600):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 20, fill=(250, 244, 230, 255))
    tx = fit("LICENSE", 100, w - 90, DARK)
    im.alpha_composite(tx, ((w - tx.width) // 2, 40))
    for k in range(6):
        d.rounded_rectangle([50, 200 + k * 46, w - 50 - (k % 3) * 60, 214 + k * 46], 7, fill=(180, 176, 166, 255))
    d.line([(60, h - 60), (240, h - 60)], fill=DARK + (255,), width=5)
    return im


def on_card(st, rot=-8):
    bg = Image.new("RGBA", st.size, (0, 0, 0, 0))
    ImageDraw.Draw(bg).rounded_rectangle([0, 0, bg.width - 1, bg.height - 1], 20, fill=(255, 244, 214, 255))
    bg.alpha_composite(st)
    return bg.rotate(rot, expand=True, resample=Image.BICUBIC)


CASE = case()
CASE_S = CASE.resize((112, 146), Image.LANCZOS)
RINGS = case(top="LEGO", l1="LORD OF", l2="THE RINGS", col=(40, 96, 70))
GHOST = Image.merge("RGBA", [*[Image.new("L", CASE.size, 20)] * 3, CASE.getchannel("A").point(lambda v: int(v * .55))])
T95, T2 = tag("-95%"), tag("$1.99", (90, 220, 130))
GONE = on_card(stamp("GONE", 150, (200, 30, 40), 0))
UNCONF = on_card(stamp("JUST A GUESS", 104, (200, 30, 40), 0), -6)
SHOPS = [("STEAM", (40, 62, 100)), ("PLAYSTATION", (40, 80, 190)), ("XBOX", (30, 130, 60)), ("NINTENDO", (200, 40, 50))]
DISC, PAPER_ = disc(), paper()


def s_open(c, t, g):
    """CONTINUOUS opening: sentences 1 and 2 share one shop stage; props change, slow push-in."""
    lt, s1 = t + 0.3, ST[1]
    tmp = Image.new("RGBA", (W, H))
    tmp.paste(COBALT_BG); rain(tmp, g, a=0.4); spotlights(tmp, g)
    d = ImageDraw.Draw(tmp)
    d.rounded_rectangle([150, 1300, 930, 1340], 14, fill=(150, 100, 60, 255))
    off, van, two = at(0, 3), at(0, 4), at(1, 1)
    if t < van:
        paste_center(tmp, CASE, W / 2, 1000 + 6 * math.sin(g * 5))
        punch(tmp, "h1b" if t > off else "h1", "95% OFF..." if t > off else "LEGO INCREDIBLES", 570, 120 if t > off else 96,
              t - off if t > off else lt, color=GOLD if t > off else WHITE, stroke=12)
        if t > off:
            paste_center(tmp, T95, 770, 1190, *pop(t - off))
    else:
        k = ease((t - van) / 0.5)
        paste_center(tmp, GHOST, W / 2, 1000)
        paste_center(tmp, CASE, W / 2, 1000 - 500 * k, 1 - 0.5 * k, 1 - k)
        if t < s1:
            punch(tmp, "h2", "THEN IT VANISHED", 600, 92, t - van, color=GOLD, stroke=12)
            paste_center(tmp, GONE, W / 2, 1000, *pop(t - van - 0.5, 0.15))
        elif t > two:
            paste_center(tmp, T2, W / 2, 1000, *pop(t - two))
            j = at(1, 3)
            punch(tmp, "o3" if t > j else "o2", "NO WARNING" if t > j else "DOWN TO $2", 640, 124, t - (j if t > j else two),
                  color=SOFT_RED if t > j else WHITE, stroke=12)
        else:
            paste_center(tmp, GONE, W / 2, 1000)
    k = 1.0 + 0.06 * min(1, t / ST[2])
    b = tmp.resize((int(W * k), int(H * k)), Image.BILINEAR)
    ox, oy = (b.width - W) // 2, (b.height - H) // 2
    c.paste(b.crop((ox, oy, ox + W, oy + H)))


def shops(c, t, shut=0.0):
    for k, (n, col) in enumerate(SHOPS):
        lt = t - (at(2, k) - ST[2])
        if lt > 0:
            paste_center(c, shop(n, col, shut=shut), 290 + 500 * (k % 2), 720 + 370 * (k // 2), *pop(lt))


def s_stores(c, t, g):
    c.paste(NIGHT_BG); grid_bg(c, g, (120, 170, 255), 24); shops(c, t)


def s_allgone(c, t, g):
    c.paste(RED_BG); grid_bg(c, g, (255, 190, 190), 18)
    shops(c, 99, ease(t / 0.45))
    if t > 0.4:
        paste_center(c, GONE, W / 2, 905, *pop(t - 0.4, 0.15))


def s_own(c, t, g):
    c.paste(GREEN_BG); spotlights(c, g); sparkle(c, g, 71, 26)
    punch(c, "ow1", "ALREADY OWN IT?", 570, 96, t, color=WHITE, stroke=12)
    paste_center(c, CASE, 420, 1010 + 6 * math.sin(g * 5))
    paste_center(c, big(E_CHECK, 280), 800, 1040, *pop(t - at(3, 2) + ST[3]))


def s_download(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (160, 255, 250), 18)
    punch(c, "dw", "STILL YOURS", 640, 112, t, color=WHITE, stroke=12)
    paste_center(c, big(E_DOWN, 300), W / 2, 920 + 24 * math.sin(g * 7), *pop(t))
    d, p = ImageDraw.Draw(c), min(1, t / 1.0)
    d.rounded_rectangle([190, 1160, 890, 1230], 35, fill=(8, 30, 34, 255), outline=WHITE + (255,), width=6)
    d.rounded_rectangle([202, 1172, 202 + max(48, 676 * p), 1218], 23, fill=GOLD + (255,))


def s_disc(c, t, g):
    c.paste(SUNSET_BG); sparkle(c, g, 72, 34)
    punch(c, "ds", "DISCS WORK TOO", 570, 100, t, color=WHITE, stroke=12)
    paste_center(c, DISC.rotate(-g * 200, resample=Image.BICUBIC), W / 2, 1010, *pop(t))


def s_wait(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, (170, 200, 255), 18)
    punch(c, "wt", "WAITING TO BUY?", 570, 96, t, color=WHITE, stroke=12)
    paste_center(c, big(E_CART, 420), 440 + 60 * ease(t / 1.2), 1040)
    paste_center(c, GHOST.resize((200, 261)), 830, 1000, 1, 0.9)


def s_cooked(c, t, g):
    c.paste(SUNSET_BG); sparkle(c, g, 73, 40)
    punch(c, "ck", "COOKED", 620, 190, t, color=GOLD, stroke=14)
    paste_center(c, big(E_PAN, 440), W / 2 + 10 * math.sin(g * 14), 1030)


def s_why(c, t, g):
    c.paste(MAGENTA_BG); spotlights(c, g)
    punch(c, "wy", "BUT WHY?", 620, 160, t, color=WHITE, stroke=14)
    paste_center(c, big(E_THINK, 400), W / 2, 1020 + 10 * math.sin(g * 5), *pop(t))


def s_quiet(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (200, 210, 255), 14)
    punch(c, "qt", "NO EXPLANATION", 620, 88, t, color=SOFT_RED, stroke=12)
    paste_center(c, big(E_ZIP, 420), W / 2, 1010, *pop(t))


def s_license(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (160, 255, 250), 18)
    j = at(5, 7) - at(5, 4)
    punch(c, "lc", "LICENSE RAN OUT?", 570, 92, t, color=WHITE, stroke=12)
    paste_center(c, PAPER_, W / 2, 1000, *pop(t))
    if t > j:
        paste_center(c, UNCONF, W / 2, 1060, *pop(t - j, 0.15))


def s_twist(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 74, 50); spotlights(c, g)
    punch(c, "tw1", "PLOT", 700, 210, t, color=WHITE, stroke=14)
    punch(c, "tw2", "TWIST", 920, 210, t - 0.35, color=GOLD, stroke=14)
    paste_center(c, BLOCKS[0], 250, 1180, 1.4 * pop(t)[0]); paste_center(c, BLOCKS[2], 540, 1210, 1.4 * pop(t)[0])
    paste_center(c, BLOCKS[3], 830, 1180, 1.4 * pop(t)[0])


def s_rings(c, t, g):
    c.paste(GREEN_BG); rain(c, g, 9, 9, 0.35)
    punch(c, "rg", "IT HAPPENED BEFORE", 560, 86, t, color=WHITE, stroke=12)
    paste_center(c, RINGS, W / 2 - 60, 990 + 6 * math.sin(g * 5), *pop(t))
    paste_center(c, big(E_RING, 230), 830, 1130, *pop(t - 0.4))


def s_2019(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (200, 210, 255), 16)
    j = at(6, 6) - at(6, 4)
    paste_center(c, RINGS, W / 2, 990, 1, max(0.18, 1 - ease(t / 0.7)))
    punch(c, "yr1", "ALSO PULLED", 570, 116, t, color=SOFT_RED, stroke=12)
    if t > j - 0.2:
        punch(c, "yr2", "2019", 990, 260, t - j + 0.2, color=WHITE, stroke=16)


def s_back(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 75, 60); spotlights(c, g)
    j = at(6, 9) - at(6, 7)
    punch(c, "bk", "IT CAME BACK!", 580, 104, t, color=GOLD, stroke=12)
    paste_center(c, RINGS, W / 2, 1010 + 14 * abs(math.sin(g * 6)), *pop(t))
    paste_center(c, big(E_PARTY, 200), 870, 860, *pop(t - 0.4))
    if t > j:
        paste_center(c, tag("2020", (90, 220, 130)), 250, 1190, *pop(t - j))


def s_inc3(c, t, g):
    c.paste(RED_BG); spotlights(c, g); sparkle(c, g, 76, 30)
    punch(c, "i1", "INCREDIBLES", 640, 130, t, color=WHITE, stroke=12)
    punch(c, "i3", "3", 960, 480, t - 0.35, color=GOLD, stroke=18)


def s_2028(c, t, g):
    c.paste(COBALT_BG); sparkle(c, g, 77, 34)
    punch(c, "dt", "IN THEATERS", 560, 118, t, color=WHITE, stroke=12)
    paste_center(c, calendar("JUNE", "2028", (190, 40, 50)), W / 2, 1010, *pop(t))


def s_q(c, t, g):
    c.paste(MAGENTA_BG); spotlights(c, g)
    k = at(8, 2) - ST[8]
    punch(c, "q1", "GRABBED IT?", 560, 124, t, color=WHITE, stroke=12)
    paste_center(c, CASE, 300, 1060, 0.8)
    if t > k:
        punch(c, "q2", "OR MISSED IT?", 700, 116, t - k, color=GOLD, stroke=12)
        paste_center(c, big(E_SAD, 330), 780, 1060, *pop(t - k))


def s_outro(c, t, g):
    c.paste(r.NIGHT); sparkle(c, g, 78, 40)
    punch(c, "fo1", "FOLLOW", 660, 170, t, color=GOLD, stroke=12)
    if t > at(9, 1) - ST[9]:
        punch(c, "fo2", "2 STORIES A DAY", 840, 96, t - at(9, 1) + ST[9], color=WHITE, stroke=12)
    paste_center(c, big(E_SUN, 200), 370, 1120, *pop(t - at(9, 3) + ST[9]))
    paste_center(c, big(E_MOON, 190), 710, 1120, *pop(t - at(9, 4) + ST[9]))
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


# CONTINUOUS opening: sentences 1+2 share s_open, first cut at ST[2].
B = [0.0, ST[2], at(2, 4), ST[3], at(3, 3), at(3, 5), ST[4], at(4, 3), ST[5], at(5, 2), at(5, 4), ST[6], at(6, 2), at(6, 4),
     at(6, 7), ST[7], at(7, 1), ST[8], ST[9], DUR + 0.1]
FNS = [s_open, s_stores, s_allgone, s_own, punch_in(s_download), s_disc, s_wait, punch_in(s_cooked), s_why, punch_in(s_quiet),
       s_license, punch_in(s_twist), s_rings, s_2019, punch_in(s_back), s_inc3, s_2028, s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (at(0, 3) + 0.3, at(0, 4) - 0.05, "c1", "ON STEAM", None),
    (at(1, 1) + 0.2, ST[2] - 0.1, "c2", "WAS $39.99", None),
    (at(3, 3) + 0.2, at(3, 5) - 0.05, "c3", "OWNERS KEEP IT", None),
    (at(5, 2) + 0.2, at(5, 4) - 0.05, "c4", "NOT A WORD", None),
    (at(5, 4) + 0.2, ST[6] - 0.1, "c5", "UNCONFIRMED", None),
    (at(6, 4) + 0.2, at(6, 7) - 0.05, "c6", "NO WARNING EITHER", None),
    (at(6, 7) + 0.2, ST[7] - 0.1, "c7", "BACK ON STEAM", None),
    (at(7, 1) + 0.2, ST[8] - 0.1, "c8", "JUNE 16, 2028", None),
]
r.TEASE = (ST[1], ST[6], "IS IT GONE FOREVER?")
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
            r.frame(float(s)).save(f"stills/s069_{s}.png")
        sys.exit(0)
    if sys.argv[1] == "chunk":
        sys.exit(chunk(sys.argv[2], int(sys.argv[3]), int(sys.argv[4])))
    n, k = int(round(DUR * FPS)), 4
    cuts = [n * i // k for i in range(k + 1)]
    parts = [f"in/part069_{i}.mp4" for i in range(k)]
    procs = [subprocess.Popen([sys.executable, __file__, "chunk", parts[i], str(cuts[i]), str(cuts[i + 1])]) for i in range(k)]
    assert all([p.wait() == 0 for p in procs]), "a chunk failed"
    open("in/parts069.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
    os.makedirs(os.path.dirname(sys.argv[1]) or ".", exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", "in/parts069.txt", "-i", AUDIO, "-map", "0:v",
                    "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
                    "-movflags", "+faststart", sys.argv[1]], check=True)
    for p in parts + ["in/parts069.txt"]:
        os.remove(p)
