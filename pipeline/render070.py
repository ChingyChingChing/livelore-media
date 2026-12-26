"""Live Lore Short 070 (KPop Demon Hunters: Netflix's most-watched movie had almost no official toys for Christmas 2025 because
toymakers weren't interested before release; Mattel + Hasbro both signed Oct 2025; Christmas 2026 shelves are full.)
Reuses render.py and helper art from render033.
Usage: python3 render070.py OUT.mp4 | python3 render070.py stills t1 t2 ...   (full renders run in 4 parallel chunks)
All visuals drawn in code: generic toy shelves, faceless dolls, a tiger emoji turned into toy blocks, gift boxes, emoji. No film
footage, characters, posters, product photos or logos; names are plain text. Music: none. Tease bar on. Opening: CONTINUOUS.
Ending: FOLLOW arm (70 mod 4 = 2). Voice: bm_george 1.26 (mod 4 = 2).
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
SEG = json.load(open("segments070.json"))
ST = [s[0] for s in SEG]
RED_BG = gradient((150, 28, 40), (24, 4, 10))
GREEN_BG = gradient((16, 96, 66), (2, 14, 10))
SOFT_RED = (255, 110, 110)
E = {k: emoji(ch, 170) for k, ch in dict(cards="\U0001F0CF", orn="\U0001F384", phone="\U0001F4F1", pan="\U0001F373", hand="\U0001F91D",
     tiger="\U0001F42F", mic="\U0001F3A4", note="\U0001F3B5", gift="\U0001F381", eyes="\U0001F440", shrug="\U0001F937", film="\U0001F3AC",
     money="\U0001F4B0", sun="\u2600\uFE0F", moon="\U0001F319", zzz="\U0001F4A4", chart="\U0001F4C8", clock="\u23F3").items()}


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



def doll(hair, dress, h=430):
    """Generic faceless fashion doll (not a film character)."""
    w = int(h * .5)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    skin = (242, 206, 178, 255)
    d.rounded_rectangle([w * .2, h * .03, w * .8, h * .42], int(w * .28), fill=hair + (255,))
    for x in (.36, .54):
        d.rounded_rectangle([w * x, h * .7, w * (x + .1), h * .95], 8, fill=skin)
        d.rounded_rectangle([w * (x - .02), h * .92, w * (x + .13), h - 2], 8, fill=DARK + (255,))
    d.line([(w * .36, h * .4), (w * .1, h * .6)], fill=skin, width=int(w * .09))
    d.line([(w * .64, h * .4), (w * .9, h * .3)], fill=skin, width=int(w * .09))
    d.polygon([(w * .33, h * .35), (w * .67, h * .35), (w * .84, h * .76), (w * .16, h * .76)], fill=dress + (255,))
    d.ellipse([w * .29, h * .08, w * .71, h * .34], fill=skin)
    d.pieslice([w * .27, h * .04, w * .73, h * .32], 180, 360, fill=hair + (255,))
    return im


def boxed(inner, col, name, w=300, h=470):
    """Generic toy box with a window."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 22, fill=col + (255,))
    d.rounded_rectangle([24, 24, w - 25, h - 100], 14, fill=(250, 240, 250, 255))
    s = min((w - 70) / inner.width, (h - 150) / inner.height)
    q = inner.resize((int(inner.width * s), int(inner.height * s)), Image.LANCZOS)
    im.alpha_composite(q, ((w - q.width) // 2, 24 + (h - 124 - q.height) // 2))
    tx = fit(name, 60, w - 50)
    im.alpha_composite(tx, ((w - tx.width) // 2, h - 90 + (80 - tx.height) // 2))
    return im


def blocky(src, n=17, cell=34):
    """Emoji re-drawn as generic studded toy bricks."""
    a = src.crop(src.getbbox()).resize((n, n), Image.BOX)
    im = Image.new("RGBA", (n * cell, n * cell), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for y in range(n):
        for x in range(n):
            p = a.getpixel((x, y))
            if p[3] < 110:
                continue
            q, X, Y = p[:3], x * cell, y * cell
            d.rounded_rectangle([X, Y, X + cell - 2, Y + cell - 2], 5, fill=q + (255,))
            d.ellipse([X + 8, Y + 7, X + cell - 11, Y + cell - 12], fill=tuple(min(255, int(v * 1.18) + 12) for v in q) + (255,))
            d.arc([X + 8, Y + 7, X + cell - 11, Y + cell - 12], 20, 160, fill=tuple(int(v * .65) for v in q) + (255,), width=3)
    return im


def blaster(w=560, h=300):
    """Generic foam-dart toy blaster."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([90, 70, 430, 160], 24, fill=(60, 140, 250, 255))
    d.rounded_rectangle([420, 92, 500, 138], 10, fill=(250, 130, 40, 255))
    d.rounded_rectangle([500, 102, 556, 128], 12, fill=(255, 220, 70, 255))
    d.polygon([(130, 150), (215, 150), (185, 290), (90, 290)], fill=(250, 130, 40, 255))
    d.rounded_rectangle([225, 150, 290, 205], 18, outline=(30, 40, 60, 255), width=10)
    d.rounded_rectangle([200, 40, 330, 74], 12, fill=(250, 220, 70, 255))
    return im


DOLLS = [doll((150, 70, 200), (250, 200, 60)), doll((230, 70, 120), (60, 70, 120)), doll((30, 34, 60), (70, 200, 220))]
BOXES = [boxed(q, c, "DOLL") for q, c in zip(DOLLS, [(190, 60, 150), (90, 70, 200), (30, 150, 170)])]
TIGER, GUN = blocky(E["tiger"]), blaster()
GONE = on_card(stamp("ALMOST EMPTY", 104, (200, 30, 40), 0))
NOPE = on_card(stamp("NOT READY", 120, (200, 30, 40), 0))


def shelf(c, y, x0=110, x1=970):
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([x0, y, x1, y + 34], 10, fill=(176, 122, 72, 255))
    d.rectangle([x0, y + 26, x1, y + 34], fill=(120, 78, 44, 255))


def store(c):
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([90, 720, 990, 1345], 26, fill=(52, 34, 70, 255), outline=(176, 122, 72, 255), width=16)
    shelf(c, 1010); shelf(c, 1310)


def s_open(c, t, g):
    """CONTINUOUS opening: sentences 1 and 2 share one toy-shop shelf; slow push-in."""
    s1, big_, last, no = ST[1], at(0, 1), at(0, 3), at(0, 5)
    pit, yr, nob = at(1, 2), at(1, 3), at(1, 5)
    tmp = Image.new("RGBA", (W, H))
    tmp.paste(MAGENTA_BG); spotlights(tmp, g); store(tmp)
    if t < last:
        paste_center(tmp, big(E["film"], 230), 270, 880); paste_center(tmp, big(E["mic"], 230), 810, 880)
        punch(tmp, "n1", "#1", 880, 230, t + .3 if t < big_ else t - big_ + .1, color=GOLD, stroke=14)
        punch(tmp, "h1", "KPOP DEMON", 530, 122, t + .3, color=WHITE, stroke=12)
        punch(tmp, "h1b", "HUNTERS", 645, 122, t + .3, color=GOLD, stroke=12)
        for k, q in enumerate((E["note"], E["mic"], E["note"])):
            paste_center(tmp, q, 270 + 270 * k, 1200 + 14 * math.sin(g * 6 + k))
    elif t < s1:
        punch(tmp, "h2", "LAST YEAR:" if t < no else "ALMOST NO TOYS", 590, 140 if t < no else 100, t - (last if t < no else no),
              color=WHITE if t < no else GOLD, stroke=12)
        if t > no:
            paste_center(tmp, GONE, W / 2, 1160, *pop(t - no, .15))
    elif t < pit:
        punch(tmp, "g1", "GET THIS...", 590, 130, t - s1, color=WHITE, stroke=12)
        paste_center(tmp, GONE, W / 2, 1160)
    else:
        a, b = ("PITCHED EARLY", pit) if t < nob else ("LOW INTEREST", nob)
        punch(tmp, a, a, 610, 108 if t < nob else 116, t - b, color=WHITE if t < nob else SOFT_RED, stroke=12)
        for k, col in enumerate([(90, 150, 250), (250, 150, 80), (110, 210, 140)]):
            p = PEOPLE[k]
            sh = 16 * math.sin(g * 9 + k) if t > nob else 0
            paste_center(tmp, p, 290 + 250 * k + sh, 1175, *pop(t - pit - .1 * k))
        paste_center(tmp, big(E["clock"] if t < nob else E["zzz"], 180), W / 2, 880, *pop(t - (yr if t < nob else nob)))
    k = 1.0 + 0.06 * min(1, t / ST[2])
    b = tmp.resize((int(W * k), int(H * k)), Image.BILINEAR)
    ox, oy = (b.width - W) // 2, (b.height - H) // 2
    c.paste(b.crop((ox, oy, ox + W, oy + H)))


PEOPLE = [person(col, 260) for col in ((90, 150, 250), (250, 150, 80), (110, 210, 140))]


def s_found(c, t, g):
    c.paste(GREEN_BG); sparkle(c, g, 71, 26)
    punch(c, "fd", "WHAT YOU GOT", 600, 112, t, color=WHITE, stroke=12)
    paste_center(c, big(E["gift"], 420), W / 2, 1010 + 10 * math.sin(g * 5), *pop(t))


def s_items(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (160, 255, 250), 18)
    punch(c, "it", "THAT'S IT?", 560, 130, t, color=WHITE, stroke=12)
    for k, (n, lab) in enumerate((("cards", "CARD GAME"), ("orn", "ORNAMENTS"), ("phone", "PHONE GRIPS"))):
        lt = t - (at(2, 2 + k) - at(2, 2))
        if lt > 0:
            paste_center(c, big(E[n], {"cards": 140, "phone": 105}.get(n, 180)), 270, 780 + 220 * k, *pop(lt))
            tx = fit(lab, 88, 560)
            paste_center(c, tx, 400 + tx.width / 2, 780 + 220 * k, *pop(lt))


def s_dolls(c, t, g):
    c.paste(NIGHT_BG); spotlights(c, g)
    j = at(3, 1) - ST[3]
    punch(c, "dl", "THE DOLLS?", 560, 126, t, color=WHITE, stroke=12)
    for k, q in enumerate(SHADOWS):
        paste_center(c, q, 250 + 290 * k, 1020, *pop(t - .06 * k))
    if t > j:
        paste_center(c, NOPE, W / 2, 1030, *pop(t - j, .15))


SHADOWS = [Image.merge("RGBA", [*[Image.new("L", q.size, v) for v in (70, 74, 110)], q.getchannel("A")]) for q in DOLLS]


def s_cooked(c, t, g):
    c.paste(SUNSET_BG); sparkle(c, g, 73, 40)
    punch(c, "ck", "COOKED", 620, 190, t, color=GOLD, stroke=14)
    paste_center(c, big(E["pan"], 440), W / 2 + 10 * math.sin(g * 14), 1030)


def s_sign(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, (170, 200, 255), 18)
    j = at(4, 2) - ST[4]
    punch(c, "m1", "MATTEL", 610, 170, t - at(4, 1) + ST[4] + .25, color=WHITE, stroke=14)
    paste_center(c, big(E["hand"], 330), W / 2, 890 + 8 * math.sin(g * 6), *pop(t))
    if t > j:
        punch(c, "m2", "HASBRO", 1180, 170, t - j, color=GOLD, stroke=14)


def s_rivals(c, t, g):
    c.paste(RED_BG); spotlights(c, g)
    punch(c, "rv", "RIVALS", 640, 180, t, color=WHITE, stroke=14)
    k = ease(t / .5)
    paste_center(c, RIV[0], 60 + 230 * k, 1040); paste_center(c, RIV[1], W - 60 - 230 * k, 1040)
    if t > .4:
        punch(c, "vs", "+" if t > at(4, 4) - at(4, 3) else "VS", 1040, 180, t - .4, color=GOLD, stroke=14)


RIV = [person((90, 150, 250), 470), person((250, 150, 80), 470)]


def s_glow(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 74, 60); spotlights(c, g)
    j = at(5, 1) - ST[5]
    punch(c, "xm", "THIS CHRISTMAS" if t < j else "GLOW UP", 580, 104 if t < j else 176, t if t < j else t - j, color=WHITE, stroke=12)
    store(c)
    for k in range(6):
        paste_center(c, BOXES[k % 3], 270 + 270 * (k % 3), 872 + 300 * (k // 3), .56 * pop(t - .12 * k)[0], pop(t - .12 * k)[1])


def s_sing(c, t, g):
    c.paste(MAGENTA_BG); spotlights(c, g); sparkle(c, g, 75, 40)
    punch(c, "sg", "THEY SING!", 570, 140, t, color=GOLD, stroke=12)
    for k, q in enumerate(DOLLS):
        paste_center(c, q, 250 + 290 * k, 1060 + 22 * math.sin(g * 9 + k * 1.6), *pop(t))
    for k in range(4):
        paste_center(c, big(E["note"], 100), 170 + 250 * k, 760 + 24 * math.sin(g * 5 + k))


def s_nerf(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (160, 255, 250), 18)
    punch(c, "nf", "NERF GEAR", 570, 146, t, color=WHITE, stroke=12)
    paste_center(c, GUN, 440 - 30 * ease(t / .2) * (1 - ease(t / .6)), 1020, 1.25)
    d, x = ImageDraw.Draw(c), 800 + (t * 900) % 420
    d.rounded_rectangle([x, 948, x + 110, 980], 14, fill=(255, 140, 50, 255))


def s_tiger(c, t, g):
    c.paste(COBALT_BG); sparkle(c, g, 76, 50); spotlights(c, g)
    punch(c, "tg", "LEGO TIGER", 560, 140, t, color=GOLD, stroke=12)
    paste_center(c, TIGER, W / 2, 1010 + 10 * math.sin(g * 5), *pop(t))


def s_views(c, t, g):
    c.paste(RED_BG); spotlights(c, g); sparkle(c, g, 77, 30)
    v = int(690 * ease(t / 1.4))
    paste_center(c, r.text_img(f"{v}M" if v < 690 else "690M", 330, fill=GOLD, stroke=14), W / 2, 760)
    punch(c, "vw", "VIEWS", 1010, 170, t - .3, color=WHITE, stroke=12)
    paste_center(c, big(E["eyes"], 200), W / 2, 1210)


def s_bet(c, t, g):
    c.paste(GREEN_BG); grid_bg(c, g, (170, 255, 200), 18)
    punch(c, "bt", "NETFLIX'S BET", 570, 116, t, color=WHITE, stroke=12)
    paste_center(c, big(E["money"], 360), 330, 1040, *pop(t)); paste_center(c, big(E["chart"], 340), 740, 1040 - 20 * math.sin(g * 5), *pop(t - .25))


def s_beat(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 78, 50)
    punch(c, "be", "BEAT THE REST?", 560, 108, t, color=WHITE, stroke=12)
    d = ImageDraw.Draw(c)
    for k, (hh, col) in enumerate(((190, (130, 130, 160)), (270, (130, 130, 160)), (560, (230, 70, 160)))):
        q = hh * ease((t - .15 * k) / .5)
        d.rounded_rectangle([200 + 240 * k, 1330 - q, 400 + 240 * k, 1330], 16, fill=col + (255,))
    paste_center(c, big(E["mic"], 130), 780, 850, *pop(t - .6))


def s_q(c, t, g):
    c.paste(MAGENTA_BG); spotlights(c, g)
    a, b = at(7, 2) - ST[7], at(7, 3) - ST[7]
    punch(c, "q1", "BIGGER L?", 560, 150, t, color=WHITE, stroke=12)
    if t > a:
        punch(c, "q2", "NETFLIX", 790, 140, t - a, color=GOLD, stroke=12)
    if t > b:
        punch(c, "q3", "OR", 940, 90, t - b, color=WHITE, stroke=10)
        punch(c, "q4", "TOYMAKERS", 1090, 140, t - b, color=GOLD, stroke=12)
    else:
        paste_center(c, big(E["shrug"], 230), W / 2, 1090, *pop(t))


def s_outro(c, t, g):
    c.paste(r.NIGHT); sparkle(c, g, 79, 40)
    punch(c, "fo1", "FOLLOW", 660, 170, t, color=GOLD, stroke=12)
    if t > at(8, 1) - ST[8]:
        punch(c, "fo2", "2 STORIES A DAY", 840, 96, t - at(8, 1) + ST[8], color=WHITE, stroke=12)
    paste_center(c, big(E["sun"], 200), 370, 1120, *pop(t - at(8, 3) + ST[8]))
    paste_center(c, big(E["moon"], 190), 710, 1120, *pop(t - at(8, 4) + ST[8]))
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


# CONTINUOUS opening: sentences 1+2 share s_open, first cut at ST[2].
B = [0.0, ST[2], at(2, 2), ST[3], at(3, 2), ST[4], at(4, 3), ST[5], at(5, 2), at(5, 3), at(5, 4), ST[6], at(6, 3), at(6, 6),
     ST[7], ST[8], DUR + 0.1]
FNS = [s_open, s_found, s_items, s_dolls, punch_in(s_cooked), s_sign, punch_in(s_rivals), s_glow, s_sing, punch_in(s_nerf), s_tiger,
       s_views, s_bet, punch_in(s_beat), s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (at(0, 1) + 0.2, at(0, 3) - 0.05, "c1", "NETFLIX'S BIGGEST MOVIE", None),
    (at(1, 3) + 0.1, at(1, 5) - 0.05, "c2", "A YEAR EARLY", None),
    (at(1, 5) + 0.2, ST[2] - 0.1, "c2b", "REPORTEDLY", None),
    (at(2, 0) + 0.3, at(2, 2) - 0.05, "c3", "CHRISTMAS 2025", None),
    (at(4, 4) + 0.1, ST[5] - 0.1, "c4", "BOTH AT ONCE", None),
    (at(5, 1) + 0.2, at(5, 2) - 0.05, "c5", "CHRISTMAS 2026", None),
    (at(6, 1) + 0.2, at(6, 3) - 0.05, "c6", "REPORTEDLY", None),
]
r.TEASE = (ST[1], ST[5], "DID NETFLIX FIX IT?")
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
            r.frame(float(s)).save(f"stills/s070_{s}.png")
        sys.exit(0)
    if sys.argv[1] == "chunk":
        sys.exit(chunk(sys.argv[2], int(sys.argv[3]), int(sys.argv[4])))
    n, k = int(round(DUR * FPS)), 4
    cuts = [n * i // k for i in range(k + 1)]
    parts = [f"in/part070_{i}.mp4" for i in range(k)]
    procs = [subprocess.Popen([sys.executable, __file__, "chunk", parts[i], str(cuts[i]), str(cuts[i + 1])]) for i in range(k)]
    assert all([p.wait() == 0 for p in procs]), "a chunk failed"
    open("in/parts070.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
    os.makedirs(os.path.dirname(sys.argv[1]) or ".", exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", "in/parts070.txt", "-i", AUDIO, "-map", "0:v",
                    "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
                    "-movflags", "+faststart", sys.argv[1]], check=True)
    for p in parts + ["in/parts070.txt"]:
        os.remove(p)
