"""Live Lore Short 071 (Frankenstein's monster has been free for ages, but the famous 1931 Universal film look only enters the US
public domain on Jan 1 2027, with the 1931 Dracula; Bride of Frankenstein stays locked until 2031; trademarks survive.)
Reuses render.py and helper art from render033.
Usage: python3 render071.py OUT.mp4 | python3 render071.py stills t1 t2 ...   (full renders run in 4 parallel chunks)
All visuals drawn in code. The Universal monster design is deliberately NOT drawn (this goes out before Jan 1): the portrait is a
plain round silhouette with a question mark, plus generic props. No film footage, posters or logos; names are plain text.
Music: none. Tease bar on. Opening: CONTINUOUS. Ending: RECAP arm (71 mod 4 = 3). Voice: bm_george 1.26 (mod 4 = 3).
"""

import json, math, os, random, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, punch, paste_center, T, gradient
from render033 import (emoji, stamp, pop, punch_in, sparkle, grid_bg, calendar, spotlights, book, curtains, DARK, INK_BG, GOLD_BG,
                       NIGHT_BG, TEAL_BG, COBALT_BG, MAGENTA_BG, PINK_BG, STAGE_BG, SUNSET_BG, NOIR_BG)

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments071.json"))
ST = [s[0] for s in SEG]
GREEN_BG = gradient((16, 96, 66), (2, 14, 10))
RED_BG = gradient((150, 28, 40), (24, 4, 10))
SOFT_RED = (255, 110, 110)
LIME = (150, 240, 120)
E = {k: emoji(ch, 170) for k, ch in dict(lock="\U0001F512", unlock="\U0001F513", nut="\U0001F529", bolt="\u26A1", vamp="\U0001F9DB",
     bat="\U0001F987", brush="\U0001F58C\uFE0F", film="\U0001F3AC", gift="\U0001F381", bride="\U0001F470", party="\U0001F389",
     knife="\U0001F52A", heart="\U0001F496", think="\U0001F914", cam="\U0001F3A5", cap="\U0001F9E2", moon="\U0001F315").items()}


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


def portrait(w=520, h=640, bg=(40, 70, 60)):
    """Gold-framed mystery portrait: a plain round-headed silhouette with a question mark."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 26, fill=(196, 148, 50, 255))
    d.rounded_rectangle([18, 18, w - 19, h - 19], 18, fill=(120, 84, 22, 255))
    d.rounded_rectangle([34, 34, w - 35, h - 35], 12, fill=bg + (255,))
    ins = Image.new("RGBA", (w - 70, h - 70), (0, 0, 0, 0))
    q = ImageDraw.Draw(ins)
    iw, ih = ins.size
    q.ellipse([iw / 2 - 190, ih - 180, iw / 2 + 190, ih + 200], fill=(10, 18, 18, 255))
    q.ellipse([iw / 2 - 118, ih / 2 - 205, iw / 2 + 118, ih / 2 + 95], fill=(10, 18, 18, 255))
    im.alpha_composite(ins, (35, 35))
    tx = r.text_img("?", 210, fill=GOLD)
    im.alpha_composite(tx, ((w - tx.width) // 2, 35 + int(ih / 2 - 55 - tx.height / 2)))
    return im


def novel(w=440, h=600):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([12, 10, w - 1, h - 1], 14, fill=(236, 226, 200, 255))
    d.rounded_rectangle([0, 0, w - 16, h - 14], 14, fill=(110, 30, 40, 255))
    d.rectangle([0, 0, 40, h - 14], fill=(76, 16, 26, 255))
    d.rounded_rectangle([66, 34, w - 44, h - 48], 8, outline=GOLD + (255,), width=5)
    for k, (s, z) in enumerate((("THE", 60), ("NOVEL", 84), ("1818", 104))):
        tx = r.text_img(s, z, fill=GOLD if k == 2 else WHITE)
        im.alpha_composite(tx, (52 + (w - 80 - tx.width) // 2, 110 + 130 * k))
    return im


def reel(s=420):
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([0, 0, s - 1, s - 1], fill=(190, 196, 210, 255), outline=(90, 96, 112, 255), width=12)
    for k in range(5):
        a = k * 2 * math.pi / 5
        x, y = s / 2 + s * .28 * math.cos(a), s / 2 + s * .28 * math.sin(a)
        d.ellipse([x - s * .11, y - s * .11, x + s * .11, y + s * .11], fill=(24, 26, 36, 255))
    d.ellipse([s * .45, s * .45, s * .55, s * .55], fill=(24, 26, 36, 255))
    return im


PORT, NOVEL, REEL = portrait(), novel(), reel()
PORT_S = portrait(bg=(70, 60, 74))
NOTIN = on_card(stamp("NOT IN HERE", 100, (200, 30, 40), 0))
LOCKED = on_card(stamp("LOCKED", 150, (200, 30, 40), 0))
FREE = on_card(stamp("FREE!", 190, (20, 140, 70), 0))
FAKE = on_card(stamp("NOT OFFICIAL", 100, (200, 30, 40), 0))


def lab(c, y0=560):
    """Generic night-storm castle room."""
    d = ImageDraw.Draw(c)
    for x in (70, 850):
        d.rounded_rectangle([x, 640, x + 160, 1010], 80, fill=(120, 140, 210, 255), outline=(30, 26, 50, 255), width=14)
        d.line([(x + 80, 640), (x + 80, 1010)], fill=(30, 26, 50, 255), width=10)
        d.line([(x, 830), (x + 160, 830)], fill=(30, 26, 50, 255), width=10)
    d.rectangle([0, 1335, W, 1360], fill=(44, 34, 60, 255))


def s_open(c, t, g):
    """CONTINUOUS opening: sentences 1 and 2 share one stormy room; slow push-in."""
    s1, free, but, wasnt = ST[1], at(0, 2), at(0, 4), at(0, 6)
    flat, nut, arent = at(1, 1), at(1, 3), at(1, 4)
    tmp = Image.new("RGBA", (W, H))
    tmp.paste(NOIR_BG); lab(tmp)
    if (g * 1.1) % 1 < .07:
        tmp.alpha_composite(Image.new("RGBA", (W, H), (190, 200, 255, 60)))
    if t < arent:
        paste_center(tmp, PORT, W / 2, 1010 + 6 * math.sin(g * 4))
    if t < but:
        punch(tmp, "f1", "FRANKENSTEIN'S", 520, 102, t + .3, color=WHITE, stroke=12)
        punch(tmp, "f2", "MONSTER" if t < free else "WAS FREE...", 628, 120, t + .3 if t < free else t - free, color=LIME, stroke=12)
    elif t < s1:
        punch(tmp, "f3", "HIS FACE" if t < wasnt else "WASN'T FREE!", 560, 160 if t < wasnt else 126, t - (but if t < wasnt else wasnt),
              color=WHITE if t < wasnt else GOLD, stroke=12)
        if t > wasnt - .35:
            paste_center(tmp, big(E["lock"], 200), W / 2, 1195, *pop(t - wasnt + .35))
    elif t < arent:
        paste_center(tmp, big(E["lock"], 180), W / 2, 1200)
        a, b = ("GET THIS...", s1) if t < flat else ("FLAT HEAD", flat) if t < nut else ("NECK BOLTS", nut)
        punch(tmp, a, a, 600, 130, t - b, color=WHITE, stroke=12)
        if t > nut:
            for x, sgn in ((200, 1), (880, -1)):
                paste_center(tmp, big(E["nut"], 190), x, 1080 + 8 * math.sin(g * 8), *pop(t - nut))
    else:
        punch(tmp, "bk", "THE BOOK?", 600, 140, t - arent, color=WHITE, stroke=12)
        paste_center(tmp, NOVEL, W / 2, 1010, *pop(t - arent))
        if t > arent + .35:
            paste_center(tmp, NOTIN, W / 2, 1220, *pop(t - arent - .35, .15))
    k = 1.0 + 0.06 * min(1, t / ST[2])
    b = tmp.resize((int(W * k), int(H * k)), Image.BILINEAR)
    ox, oy = (b.width - W) // 2, (b.height - H) // 2
    c.paste(b.crop((ox, oy, ox + W, oy + H)))


def s_makeup(c, t, g):
    c.paste(MAGENTA_BG); spotlights(c, g)
    punch(c, "mk", "MAKEUP ARTIST", 580, 112, t, color=WHITE, stroke=12)
    d = ImageDraw.Draw(c)  # dressing-room mirror
    d.rounded_rectangle([230, 690, 850, 1330], 40, fill=(70, 40, 70, 255))
    d.rounded_rectangle([290, 750, 790, 1270], 24, fill=(196, 214, 236, 255))
    for k in range(5):
        for x in (260, 820):
            on = int(g * 5 + k) % 4
            d.ellipse([x - 20, 780 + 112 * k - 20, x + 20, 780 + 112 * k + 20], fill=(255, 236, 150, 255) if on else (190, 150, 70, 255))
    paste_center(c, big(E["brush"], 300), W / 2 + 50 * math.sin(g * 7), 1010 + 20 * math.cos(g * 7), *pop(t))


def s_1931(c, t, g):
    c.paste(INK_BG); spotlights(c, g, ((210, 210, 220),) * 3)
    paste_center(c, REEL.rotate(-g * 90, resample=Image.BICUBIC), W / 2, 1080)
    punch(c, "yr", "1931", 660, 280, t, color=GOLD, stroke=14)


def s_95(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (160, 255, 250), 18)
    j = at(3, 3) - ST[3]
    v = 1931 + int(95 * ease(t / max(j, .1)))
    punch(c, "cp", "US COPYRIGHT", 570, 118, t, color=WHITE, stroke=12)
    if t < j:
        paste_center(c, r.text_img(str(v), 300, fill=GOLD, stroke=14), W / 2, 830)
    else:
        punch(c, "95", "95 YEARS", 830, 190, t - j, color=GOLD, stroke=14)
    paste_center(c, big(E["lock"], 270), W / 2 + (8 * math.sin(g * 40) if t > j else 0), 1130)


def s_jan1(c, t, g):
    c.paste(COBALT_BG); sparkle(c, g, 81, 50)
    paste_center(c, CAL, W / 2, 860, *pop(t))
    paste_center(c, big(E["party"], 190), 230, 1230, *pop(t - .2)); paste_center(c, big(E["party"], 190), 850, 1230, *pop(t - .3))


CAL = calendar("JANUARY", "1")


def s_free(c, t, g):
    c.paste(GREEN_BG); spotlights(c, g); sparkle(c, g, 82, 60)
    paste_center(c, PORT, W / 2, 900, *pop(t))
    paste_center(c, FREE, W / 2, 1190, *pop(t - .2, .15))
    paste_center(c, big(E["unlock"], 200), 840, 700, *pop(t - .3))


def s_drac(c, t, g):
    c.paste(RED_BG); spotlights(c, g)
    punch(c, "dr", "DRACULA TOO", 570, 130, t, color=WHITE, stroke=12)
    paste_center(c, big(E["vamp"], 420), W / 2, 980 + 10 * math.sin(g * 5), *pop(t))
    for k in range(4):
        paste_center(c, big(E["bat"], 150), (150 + 260 * k + g * 160) % 1100, 760 + 420 * (k % 2) + 30 * math.sin(g * 6 + k))


def s_lugosi(c, t, g):
    c.paste(NIGHT_BG); spotlights(c, g)
    paste_center(c, big(E["moon"], 420), W / 2, 1040)
    for k in range(3):
        paste_center(c, big(E["bat"], 190), 250 + 290 * k, 1010 + 60 * math.sin(g * 5 + k * 2))
    punch(c, "l1", "BELA LUGOSI", 600, 134, t, color=GOLD, stroke=12)
    punch(c, "l2", "1931", 740, 130, t - .2, color=WHITE, stroke=12)


def s_indie(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 83, 60)
    j = at(4, 5) - ST[4]
    punch(c, "in", "INDIE HORROR", 580, 120, t, color=WHITE, stroke=12)
    paste_center(c, big(E["gift"], 400), 340, 1020 + 10 * math.sin(g * 6), *pop(t))
    paste_center(c, big(E["cam"], 340), 760, 1030 - 10 * math.sin(g * 6), *pop(t - .25))


def s_catch(c, t, g):
    c.paste(SUNSET_BG); grid_bg(c, g, (255, 220, 190), 18)
    j = at(5, 1) - ST[5]
    punch(c, "ct", "THE CATCH?", 580, 136, t, color=WHITE, stroke=12)
    if t < j:
        paste_center(c, big(E["think"], 380), W / 2, 1010, *pop(t))
        return
    for k, (n, cl) in enumerate((("1931 MOVIES", LIME), ("LATER ONES", SOFT_RED))):
        lt = t - j - .45 * k
        if lt > 0:
            paste_center(c, big(E["unlock" if k == 0 else "lock"], 170), 210, 850 + 260 * k, *pop(lt))
            tx = r.text_img(n, 92, fill=cl, stroke=10)
            paste_center(c, tx, 320 + tx.width / 2, 850 + 260 * k, *pop(lt))


def s_bride(c, t, g):
    c.paste(PINK_BG); spotlights(c, g)
    j = at(5, 5) - ST[5]
    punch(c, "br", "HIS BRIDE", 580, 150, t, color=WHITE, stroke=12)
    paste_center(c, big(E["bride"], 430), W / 2, 1020, *pop(t))
    if t > j:
        for x in (190, 890):
            paste_center(c, big(E["bolt"], 150), x, 960 + 16 * math.sin(g * 12 + x), *pop(t - j))


def s_2031(c, t, g):
    c.paste(STAGE_BG); spotlights(c, g)
    paste_center(c, LOCKED, W / 2, 680, *pop(t, .15))
    if t > at(5, 8) - at(5, 7) - .1:
        punch(c, "31", "2031", 960, 300, t - (at(5, 8) - at(5, 7) - .1), color=GOLD, stroke=14)
    paste_center(c, big(E["lock"], 150), W / 2, 1230, *pop(t))


def s_tm(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, (170, 200, 255), 18)
    punch(c, "tm1", "UNIVERSAL KEEPS", 570, 100, t, color=WHITE, stroke=12)
    punch(c, "tm2", "TRADEMARKS", 700, 122, t - at(6, 2) + ST[6] + .2, color=GOLD, stroke=12)
    d = ImageDraw.Draw(c)
    paste_center(c, r.text_img("TM", 330, fill=WHITE, stroke=14), W / 2, 1030 + 8 * math.sin(g * 5), *pop(t))


def s_fake(c, t, g):
    c.paste(MAGENTA_BG); sparkle(c, g, 84, 40)
    j = at(6, 5) - at(6, 3)
    punch(c, "yo", "YOUR VERSION", 570, 118, t, color=WHITE, stroke=12)
    paste_center(c, PORT_S, W / 2, 970, *pop(t))
    if t > j:
        paste_center(c, FAKE, W / 2, 1100, *pop(t - j, .15))


def s_q(c, t, g):
    c.paste(NOIR_BG); spotlights(c, g)
    a, b = at(7, 2) - ST[7], at(7, 3) - ST[7]
    punch(c, "q1", "HIS NEXT MOVIE?", 560, 104, t, color=WHITE, stroke=12)
    if t < a:
        paste_center(c, big(E["film"], 380), W / 2, 1000, *pop(t))
    if t > a:
        paste_center(c, big(E["knife"], 220), 290, 960, *pop(t - a))
        paste_center(c, r.text_img("HORROR", 98, fill=SOFT_RED, stroke=10), 290, 1190, *pop(t - a))
    if t > b:
        paste_center(c, big(E["heart"], 230), 790, 960, *pop(t - b))
        paste_center(c, r.text_img("ROM-COM", 98, fill=(255, 170, 220), stroke=10), 790, 1190, *pop(t - b))


def s_outro(c, t, g):
    c.paste(r.NIGHT); sparkle(c, g, 85, 40)
    punch(c, "o1", "FULL BREAKDOWN", 680, 96, t, color=WHITE, stroke=12)
    punch(c, "o2", "SUNDAY", 860, 190, t - .35, color=GOLD, stroke=14)
    paste_center(c, big(E["film"], 230), W / 2, 1140, *pop(t - .4))
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


# CONTINUOUS opening: sentences 1+2 share s_open, first cut at ST[2].
B = [0.0, ST[2], at(2, 4), ST[3], at(3, 4), at(3, 6), ST[4], at(4, 2), at(4, 4), ST[5], at(5, 3), at(5, 7), ST[6], at(6, 3),
     ST[7], ST[8], DUR + 0.1]
FNS = [s_open, s_makeup, punch_in(s_1931), s_95, s_jan1, punch_in(s_free), s_drac, s_lugosi, punch_in(s_indie), s_catch, s_bride,
       punch_in(s_2031), s_tm, s_fake, s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (at(0, 2) + 0.1, at(0, 4) - 0.05, "c1", "FREE FOR AGES", None),
    (at(1, 4) + 0.3, ST[2] - 0.1, "c2", "NOT FROM THE BOOK", None),
    (at(2, 1) + 0.1, at(2, 4) - 0.05, "c3", "UNIVERSAL PICTURES", None),
    (at(3, 4) + 0.2, at(3, 6) - 0.05, "c4", "IN THE US", None),
    (at(4, 0) + 0.2, at(4, 2) - 0.05, "c5", "ALSO JAN 1", None),
    (at(5, 3) + 0.2, at(5, 7) - 0.05, "c6", "1935 MOVIE", None),
]
r.TEASE = (ST[1], at(3, 6), "WHEN IS HIS FACE FREE?")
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
            r.frame(float(s)).save(f"stills/s071_{s}.png")
        sys.exit(0)
    if sys.argv[1] == "chunk":
        sys.exit(chunk(sys.argv[2], int(sys.argv[3]), int(sys.argv[4])))
    n, k = int(round(DUR * FPS)), 4
    cuts = [n * i // k for i in range(k + 1)]
    parts = [f"in/part071_{i}.mp4" for i in range(k)]
    procs = [subprocess.Popen([sys.executable, __file__, "chunk", parts[i], str(cuts[i]), str(cuts[i + 1])]) for i in range(k)]
    assert all([p.wait() == 0 for p in procs]), "a chunk failed"
    open("in/parts071.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
    os.makedirs(os.path.dirname(sys.argv[1]) or ".", exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", "in/parts071.txt", "-i", AUDIO, "-map", "0:v",
                    "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
                    "-movflags", "+faststart", sys.argv[1]], check=True)
    for p in parts + ["in/parts071.txt"]:
        os.remove(p)
