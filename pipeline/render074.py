"""Live Lore Short 074 (MrBeast's real-life Squid Game video passes 1 billion YouTube views around Dec 25 2026; he posted
estimated ad revenue of about $3.7M, vs the roughly $3.5M he said it would cost in 2021; sponsorship not included.)
Reuses render.py and helper art from render033. Structure copied from render073.
Usage: python3 render074.py OUT.mp4 | python3 render074.py stills t1 t2 ...   (full renders run in 4 parallel chunks)
All visuals drawn in code: a made-up video player, receipt, blocks, bars, coins, emoji. No footage, faces, logos, show costumes
or symbols; names are plain text. Music: none. Tease bar on. Opening: CONTINUOUS. Ending: FOLLOW arm (74 mod 4 = 2).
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
SEG = json.load(open("segments074.json"))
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



E_MONEY, E_COIN, E_CRANE, E_TROPHY, E_EYES, E_SHAKE, E_PAN, E_NO, E_SUN, E_MOON, E_THINK, E_TV = (
    emoji(ch, 170) for ch in ["\U0001F4B8", "\U0001FA99", "\U0001F3D7\uFE0F", "\U0001F3C6", "\U0001F440", "\U0001F91D",
                              "\U0001F373", "\U0001F6AB", "\u2600\uFE0F", "\U0001F319", "\U0001F914", "\U0001F4FA"])
PAPER = (250, 246, 236)
MINT, CORAL = (120, 240, 160), (255, 120, 110)


def name_card(text, col, w=420, h=200):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle([0, 0, w - 1, h - 1], 34, fill=col + (255,), outline=WHITE + (255,), width=7)
    tx = fit(text, 92, w - 60)
    im.alpha_composite(tx, ((w - tx.width) // 2, (h - tx.height) // 2))
    return im


def player(w=820, h=500):
    """Made-up video player window: play triangle, progress bar (not a real site's design)."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 40, fill=(238, 242, 252, 255))
    d.rounded_rectangle([24, 24, w - 25, h - 90], 26, fill=(34, 40, 78, 255))
    d.ellipse([w / 2 - 84, 60, w / 2 + 84, 228], fill=GOLD + (255,))
    d.polygon([(w / 2 - 28, 100), (w / 2 - 28, 188), (w / 2 + 50, 144)], fill=DARK + (255,))
    d.rounded_rectangle([40, h - 56, w - 40, h - 38], 9, fill=(190, 198, 220, 255))
    d.rounded_rectangle([40, h - 56, w - 130, h - 38], 9, fill=(90, 140, 230, 255))
    d.ellipse([w - 146, h - 63, w - 114, h - 31], fill=(90, 140, 230, 255))
    return im


def receipt(total, w=640, h=760, col=(30, 130, 70)):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    n = 16
    zig = [(w - k * w / n, h - 1 if k % 2 else h - 30) for k in range(n + 1)]
    d.polygon([(0, 0), (w, 0)] + zig, fill=PAPER + (255,))
    for txt, y, sz in (("1 VIDEO", 50, 84), ("5 YEARS", 150, 84), ("1,000,000,000", 250, 74), ("VIEWS", 335, 60)):
        tx = fit(txt, sz, w - 90, DARK)
        im.alpha_composite(tx, ((w - tx.width) // 2, y))
    for x in range(40, w - 40, 34):
        d.rectangle([x, 442, x + 18, 448], fill=(120, 116, 106, 255))
    tx = fit("EST. AD MONEY", 60, w - 110, (90, 86, 78))
    im.alpha_composite(tx, ((w - tx.width) // 2, 470))
    tx = fit(total, 170, w - 80, col)
    im.alpha_composite(tx, ((w - tx.width) // 2, 545))
    return im


def block(w, h, col):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 18, fill=tuple(int(v * .7) for v in col) + (255,))
    d.rounded_rectangle([0, 0, w - 1, h - 22], 18, fill=col + (255,))
    return im


def badge(num, col):
    p = person(col, 300)
    d = ImageDraw.Draw(p)
    d.rounded_rectangle([p.width * .2, 165, p.width * .8, 225], 10, fill=WHITE + (255,))
    tx = fit(num, 46, int(p.width * .5), DARK)
    p.alpha_composite(tx, ((p.width - tx.width) // 2, 195 - tx.height // 2))
    return p


PLAYER = player()
REC_Q, REC_PAID = receipt("$ ? ? ?", col=(200, 60, 50)), receipt("$3.7M")
BRAWL = name_card("BRAWL STARS", (120, 60, 170), 680, 220)
BLOCKS = [block(190, 130, c_) for c_ in ((240, 120, 90), (90, 160, 240), (250, 200, 90), (110, 200, 150))]
CROWD = [badge(n_, c_) for n_, c_ in (("001", (90, 160, 240)), ("228", (240, 150, 90)), ("456", (150, 110, 230)))]
APPROX = on_card(stamp("NOT COUNTED", 96, (200, 30, 40), 0), -7)
COIN_S = big(E_COIN, 84)


def coins(c, g, n, seed, speed=420, y0=740, y1=1330):
    rnd = random.Random(seed)
    for _ in range(n):
        x, o, v = rnd.uniform(60, W - 60), rnd.uniform(0, 900), rnd.uniform(.7, 1.3)
        y = y0 + (o + g * speed * v) % (y1 - y0)
        paste_center(c, COIN_S, x, y, 1, min(1, (y - y0) / 80, (y1 - y) / 80))


def s_open(c, t, g):
    """CONTINUOUS opening: sentences 1 and 2 share one stage and the video player; the text on it changes, slow push-in."""
    bil, barely, yrs, ahead = at(0, 3), at(0, 4), at(1, 1), at(1, 3)
    tmp = Image.new("RGBA", (W, H))
    tmp.paste(COBALT_BG); grid_bg(tmp, g, (150, 190, 255), 22); spotlights(tmp, g); sparkle(tmp, g, 73, 24)
    if t < barely:
        punch(tmp, "h1", "MRBEAST'S SQUID GAME", 580, 74, t + .3, color=WHITE, stroke=12)
        v = int(1e9 * min(1, .35 + .65 * ease(t / max(.1, bil))))
        lab, col = f"{v:,}", GOLD
    elif t < yrs:
        punch(tmp, "h2", "ADS BARELY PAID IT", 580, 84, t - barely, color=CORAL, stroke=12)
        lab, col = "1,000,000,000", GOLD
    elif t < ahead:
        punch(tmp, "o1", "5 YEARS LATER...", 580, 94, t - yrs, color=WHITE, stroke=12)
        lab, col = "1,000,000,000", GOLD
    else:
        punch(tmp, "o2", "ONLY THIS FAR AHEAD", 580, 78, t - ahead, color=WHITE, stroke=12)
        lab, col = "+ $200,000", MINT
    y = 950 + 6 * math.sin(g * 5)
    paste_center(tmp, PLAYER, W / 2, y, 1.08)
    tx = fit(lab, 112, 740, col)
    paste_center(tmp, tx, W / 2, y + 60)
    if barely < t < yrs:
        for k in range(3):
            q = ((t - barely) * .9 + k / 3) % 1
            paste_center(tmp, COIN_S, 330 + 210 * k, 1235 + 60 * q, 1, 1 - q)
    k = 1.0 + 0.06 * min(1, t / ST[2])
    b = tmp.resize((int(W * k), int(H * k)), Image.BILINEAR)
    ox, oy = (b.width - W) // 2, (b.height - H) // 2
    c.paste(b.crop((ox, oy, ox + W, oy + H)))


def s_receipt(c, t, g):
    c.paste(MAGENTA_BG); grid_bg(c, g, (255, 170, 240), 18)
    k = ease(t / 0.5)
    paste_center(c, REC_Q.rotate(2 * math.sin(g * 3), expand=True, resample=Image.BICUBIC), W / 2, 930 - 500 * (1 - k), 1.0, k)
    if t > .7:
        paste_center(c, big(E_EYES, 180), 890, 1190, *pop(t - .7))


def s_2021(c, t, g):
    c.paste(TEAL_BG); sparkle(c, g, 74, 34); spotlights(c, g)
    paste_center(c, calendar("NOV", "2021", (40, 110, 120)), W / 2, 930, *pop(t))


def s_build(c, t, g):
    c.paste(SUNSET_BG); grid_bg(c, g, (255, 220, 180), 16)
    punch(c, "b2", "$2 MILLION", 600, 150, t, color=GOLD, stroke=14)
    for i in range(12):
        lt = t - i * .07
        if lt > 0:
            row, col = divmod(i, 4)
            y = 1250 - row * 135
            paste_center(c, BLOCKS[(i + row) % 4], 240 + col * 200, y - 500 * (1 - ease(lt / .3)), 1, ease(lt / .1))
    paste_center(c, E_CRANE, 850, 770, 1.1)


def s_prize(c, t, g):
    c.paste(GOLD_BG); spotlights(c, g); sparkle(c, g, 75, 46)
    punch(c, "p1", "+ $1.5 MILLION", 620, 104, t, color=GOLD, stroke=14)
    for i, im in enumerate(CROWD):
        paste_center(c, im, 250 + i * 290, 1130 + 22 * abs(math.sin(g * 6 + i)), *pop(t - i * .12))
    paste_center(c, big(E_TROPHY, 190), W / 2, 840, *pop(t - .35))


def s_paid(c, t, g):
    c.paste(NIGHT_BG); grid_bg(c, g, (120, 170, 255), 24)
    punch(c, "pd", "1 BILLION VIEWS =", 620, 98, t, color=WHITE, stroke=12)
    tt = at(4, 2) - ST[4]
    if t > tt:
        coins(c, g, 16, 5)
        v = 3.7 * ease((t - tt) / .9)
        tx = r.text_img(f"${v:.1f}M", 300, fill=GOLD, stroke=16)
        paste_center(c, tx, W / 2, 960)
    else:
        paste_center(c, big(E_THINK, 330), W / 2, 970 + 10 * math.sin(g * 8))


def s_bars(c, t, g):
    c.paste(GREEN_BG); grid_bg(c, g, (170, 255, 200), 16)
    d = ImageDraw.Draw(c)
    for i, (lab, v, col) in enumerate((("COST", 3.5, CORAL), ("ADS", 3.7, MINT))):
        x, bh = 300 + i * 480, 480 * v / 3.7 * ease((t - i * .15) / .5)
        d.rounded_rectangle([x - 140, 1230 - bh, x + 140, 1230], 20, fill=col + (255,))
        paste_center(c, T(("bv", v), f"${v}M", 104, fill=WHITE, stroke=8), x, 1230 - bh - 70, 1, ease((t - .2) / .2))
        paste_center(c, T(("bl", lab), lab, 74, fill=WHITE, stroke=8), x, 1290)


def s_rpm(c, t, g):
    c.paste(COBALT_BG); spotlights(c, g); sparkle(c, g, 76, 50)
    punch(c, "rp", "$3.70", 760, 290, t - (at(5, 1) - ST[5]) + .1 if t > at(5, 1) - ST[5] else 0, color=GOLD, stroke=16)
    for k in range(4):
        paste_center(c, big(E_COIN, 180), 240 + k * 200, 1100 + 26 * abs(math.sin(g * 6 + k * .7)), *pop(t - k * .1))


def s_thousand(c, t, g):
    c.paste(INK_BG)
    d = ImageDraw.Draw(c)
    n = int(1000 * ease(t / .9))
    for k in range(n):
        row, col = divmod(k, 40)
        x, y = 100 + col * 22.6, 740 + row * 22.6
        d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(GOLD if k % 7 else MINT) + (255,))
    punch(c, "th", "1,000 VIEWS", 620, 128, t, color=WHITE, stroke=12)


def s_ads(c, t, g):
    c.paste(RED_BG); grid_bg(c, g, (255, 190, 190), 18)
    punch(c, "ad", "JUST THE ADS!", 640, 120, t, color=WHITE, stroke=12)
    paste_center(c, big(E_TV, 400), W / 2, 1010 + 10 * math.sin(g * 6), *pop(t))


def s_sponsor(c, t, g):
    c.paste(MAGENTA_BG); spotlights(c, g); sparkle(c, g, 77, 40)
    punch(c, "sp", "THE SPONSOR", 610, 120, t, color=GOLD, stroke=12)
    paste_center(c, BRAWL, W / 2, 860, *pop(t))
    paste_center(c, big(E_SHAKE, 230), W / 2, 1140, *pop(t - .3))


def s_extra(c, t, g):
    c.paste(NIGHT_BG); grid_bg(c, g, (120, 170, 255), 24)
    punch(c, "ex", "SPONSOR MONEY", 600, 104, t, color=WHITE, stroke=12)
    paste_center(c, big(E_MONEY, 400), W / 2, 960 + 10 * math.sin(g * 6), *pop(t))
    if t > .45:
        paste_center(c, APPROX, W / 2, 1160, *pop(t - .45, .15))


def s_cooked(c, t, g):
    c.paste(TEAL_BG); sparkle(c, g, 78, 50); spotlights(c, g)
    punch(c, "ck", "NOT COOKED", 610, 122, t, color=MINT, stroke=14)
    paste_center(c, big(E_PAN, 400), W / 2, 990 + 8 * math.sin(g * 10))
    paste_center(c, big(E_NO, 200), 800, 1180, *pop(t - .35))


def s_q(c, t, g):
    c.paste(COBALT_BG); spotlights(c, g)
    j = at(7, 2) - ST[7]
    punch(c, "q1", "1B VIEWS = $3.7M", 580, 104, t, color=WHITE, stroke=12)
    if t > j:
        paste_center(c, block_w, 310, 960 + 12 * math.sin(g * 7), *pop(t - j))
        paste_center(c, block_l, 770, 960 - 12 * math.sin(g * 7), *pop(t - j - .35))
    else:
        coins(c, g, 14, 9)


def s_outro(c, t, g):
    c.paste(r.NIGHT); sparkle(c, g, 81, 40)
    punch(c, "fo1", "FOLLOW", 660, 170, t, color=GOLD, stroke=12)
    if t > at(8, 1) - ST[8]:
        punch(c, "fo2", "2 STORIES A DAY", 840, 96, t - at(8, 1) + ST[8], color=WHITE, stroke=12)
    paste_center(c, big(E_SUN, 200), 370, 1120, *pop(t - at(8, 3) + ST[8]))
    paste_center(c, big(E_MOON, 190), 710, 1120, *pop(t - at(8, 4) + ST[8]))
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


def letter(ch, col):
    im = block(380, 460, col)
    tx = r.text_img(ch, 330, fill=WHITE)
    im.alpha_composite(tx, ((380 - tx.width) // 2, (438 - tx.height) // 2))
    return im


block_w, block_l = letter("W", (40, 160, 90)), letter("L", (205, 60, 60))

# CONTINUOUS opening: sentences 1+2 share s_open, first cut at ST[2].
B = [0.0, ST[2], ST[3], at(3, 1), at(3, 5), ST[4], at(4, 3), ST[5], at(5, 2), ST[6], at(6, 2), at(6, 5), at(6, 7), ST[7], ST[8],
     DUR + 0.1]
FNS = [s_open, s_receipt, s_2021, s_build, punch_in(s_prize), s_paid, s_bars, s_rpm, s_thousand, punch_in(s_ads), s_sponsor,
       s_extra, punch_in(s_cooked), s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (0.4, at(0, 4) - 0.05, "c1", "1 BILLION VIEWS", None),
    (at(0, 4) + 0.1, at(1, 0) - 0.05, "c1b", "ADS vs BUDGET", None),
    (at(1, 1) + 0.2, ST[2] - 0.1, "c2", "AFTER 5 YEARS", None),
    (ST[2] + 0.3, ST[3] - 0.1, "c3", "HE SHARED IT ON X", None),
    (at(3, 1) + 0.2, at(3, 5) - 0.05, "c4", "SETS + PRODUCTION", None),
    (at(3, 5) + 0.2, ST[4] - 0.1, "c5", "ABOUT $3.5M TOTAL", None),
    (at(4, 3) + 0.2, ST[5] - 0.1, "c6", "HIS 2021 ESTIMATE vs ADS", None),
    (ST[5] + 0.2, at(5, 2) - 0.05, "c7", "ROUGHLY", None),
    (at(6, 2) + 0.2, at(6, 5) - 0.05, "c8", "PAID SPONSOR", None),
]
r.TEASE = (ST[1], ST[4], "WHAT DO 1B VIEWS PAY?")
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
            r.frame(float(s)).save(f"stills/s074_{s}.png")
        sys.exit(0)
    if sys.argv[1] == "chunk":
        sys.exit(chunk(sys.argv[2], int(sys.argv[3]), int(sys.argv[4])))
    n, k = int(round(DUR * FPS)), 4
    cuts = [n * i // k for i in range(k + 1)]
    parts = [f"in/part074_{i}.mp4" for i in range(k)]
    procs = [subprocess.Popen([sys.executable, __file__, "chunk", parts[i], str(cuts[i]), str(cuts[i + 1])]) for i in range(k)]
    assert all([p.wait() == 0 for p in procs]), "a chunk failed"
    open("in/parts074.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
    os.makedirs(os.path.dirname(sys.argv[1]) or ".", exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", "in/parts074.txt", "-i", AUDIO, "-map", "0:v",
                    "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
                    "-movflags", "+faststart", sys.argv[1]], check=True)
    for p in parts + ["in/parts074.txt"]:
        os.remove(p)
