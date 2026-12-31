"""Live Lore Short 080 (a fan-made AI Demon Slayer movie got a reported 17M views, then Sony Music Japan had it pulled.)
Reuses render.py and helper art from render033. Structure copied from render079.
Usage: python3 render080.py OUT.mp4 | python3 render080.py stills t1 t2 ...   (full renders run in 4 parallel chunks)
All visuals drawn in code: generic night landscape, stick swordsman, horned shadow, player window, plug, book, emoji.
No Demon Slayer characters, footage, posters or logos; names are plain text. Music: none. Tease bar on.
Opening: CONTINUOUS. Ending: QUESTION arm (80 mod 4 = 0). Sentence 2: GET THIS arm. Voice: bm_george 1.18.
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
SEG = json.load(open("segments080.json"))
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
E_ROBOT, E_CASH, E_FIRE, E_BOOK, E_HAND, E_CLOCK, E_PEN, E_POP, E_HEART, E_LOCK, E_PC, E_EYES = (emoji(ch, 170) for ch in [
    "\U0001F916", "\U0001F4B8", "\U0001F525", "\U0001F4D6", "\U0001F64B", "\u23F3", "\u270F\uFE0F", "\U0001F37F",
    "\U0001F60D", "\U0001F512", "\U0001F4BB", "\U0001F440"])


def landscape(g, w=900, h=506, demon=True):
    """Original anime-style night scene: moon, ridges, stick swordsman, horned shadow."""
    im = gradient((40, 24, 92), (150, 50, 84), w, h).convert("RGBA")
    d = ImageDraw.Draw(im, "RGBA")
    d.ellipse([w * .39, h * .12, w * .61, h * .12 + w * .22], fill=(255, 236, 190, 255))
    rnd = random.Random(5)
    for lay, col in enumerate([(52, 30, 84), (30, 18, 56), (14, 10, 30)]):
        base = h * (.62 + lay * .12)
        pts = [(0, h)] + [(x * w / 8, base - rnd.uniform(0, h * (.2 - lay * .05))) for x in range(9)] + [(w, h)]
        d.polygon(pts, fill=col + (255,))
    ink = (6, 5, 14, 255)
    if demon:  # generic horned shadow with glowing eyes
        x, y = w * .77, h * .5 + 6 * math.sin(g * 4)
        d.ellipse([x - 95, y - 80, x + 95, y + 110], fill=ink)
        d.polygon([(x - 80, y - 40), (x - 105, y - 170), (x - 25, y - 74)], fill=ink)
        d.polygon([(x + 80, y - 40), (x + 105, y - 170), (x + 25, y - 74)], fill=ink)
        d.polygon([(x - 160, h), (x - 80, y + 40), (x + 80, y + 40), (x + 160, h)], fill=ink)
        for q in (-38, 38):
            d.ellipse([x + q - 17, y - 14, x + q + 17, y + 8], fill=(255, 80, 70, 255))
    x, y = w * .27, h * .92  # swordsman
    d.ellipse([x - 26, y - 200, x + 26, y - 148], fill=ink)
    d.polygon([(x - 52, y), (x - 26, y - 146), (x + 26, y - 146), (x + 52, y)], fill=ink)
    a = -.75 + .22 * math.sin(g * 5)
    hx, hy = x + 48, y - 112
    d.line([(x + 10, y - 128), (hx, hy)], fill=ink, width=18)
    d.line([(hx, hy), (hx + 190 * math.cos(a), hy + 190 * math.sin(a))], fill=(214, 236, 255, 255), width=9)
    return im


def static(w=900, h=506, k=0):
    rnd = random.Random(k)
    im = Image.new("RGBA", (w, h), (20, 22, 34, 255))
    d = ImageDraw.Draw(im)
    for _ in range(420):
        x, y, v = rnd.uniform(0, w), rnd.uniform(0, h), rnd.randint(40, 105)
        d.rectangle([x, y, x + rnd.uniform(10, 70), y + 5], fill=(v, v, v + 14, 255))
    return im


def player(scene, prog=.4, w=940):
    """Generic video window with a progress bar."""
    h = scene.height + 110
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 30, fill=(16, 18, 30, 255), outline=WHITE + (255,), width=6)
    im.alpha_composite(scene, ((w - scene.width) // 2, 20))
    y = h - 46
    d.polygon([(40, y - 20), (40, y + 20), (74, y)], fill=WHITE + (255,))
    d.rounded_rectangle([100, y - 7, w - 40, y + 7], 7, fill=(90, 94, 112, 255))
    d.rounded_rectangle([100, y - 7, 100 + (w - 140) * prog, y + 7], 7, fill=CORAL + (255,))
    return im


def plug(gap, w=700):
    """Original unplugged cable: plug and socket pulled apart by gap px."""
    im = Image.new("RGBA", (w, 180), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    m, wh = w / 2, (240, 240, 246, 255)
    d.line([(0, 90), (m - 120 - gap, 90)], fill=wh, width=18)
    d.rounded_rectangle([m - 140 - gap, 35, m - 45 - gap, 145], 20, fill=wh)
    for y in (62, 106):
        d.rectangle([m - 45 - gap, y, m - 4 - gap, y + 14], fill=GOLD + (255,))
    d.rounded_rectangle([m + 5 + gap, 30, m + 105 + gap, 150], 20, fill=(70, 74, 96, 255), outline=wh, width=5)
    d.line([(m + 105 + gap, 90), (w, 90)], fill=wh, width=18)
    return im


REMOVED = on_card(stamp("REMOVED", 130, (200, 30, 40), 0), -8)
MAKER = person(GOLD, 400)


def s_open(c, t, g):
    """CONTINUOUS opening: sentences 1 and 2 share the player scene, slow push-in."""
    sony, two, days = at(0, 6), ST[1], at(1, 4)
    tmp = Image.new("RGBA", (W, H)); tmp.paste(PURPLE_BG); sparkle(tmp, g, 80, 30)
    if t < sony:
        punch(tmp, "h1", "AI DEMON SLAYER?!", 530, 84, t + .3, color=WHITE, stroke=14)
        paste_center(tmp, player(landscape(g), .1 + .05 * g), W / 2, 920)
        v = 17 * ease((t + .4) / 3.2)
        paste_center(tmp, r.text_img(f"{v:.0f}M VIEWS", 140, fill=GOLD, stroke=18), W / 2, 1285)
    elif t < two:
        lt = t - sony
        cut = at(0, 7) - sony
        scr = landscape(g) if lt < cut else static(k=int(g * 15))
        punch(tmp, "h2", "THEN SONY...", 530, 120, lt, color=WHITE, stroke=14)
        paste_center(tmp, player(scr, .45), W / 2, 920)
        if lt >= cut:
            paste_center(tmp, REMOVED, W / 2, 880, *pop(lt - cut))
        paste_center(tmp, plug(70 * ease((lt - cut) / .2)), W / 2, 1290)
    else:
        lt = t - two
        paste_center(tmp, player(landscape(g), .5), W / 2, 920)
        tmp.alpha_composite(Image.new("RGBA", (W, H), (6, 6, 20, 120)), (0, 0))
        if t < days:
            punch(tmp, "o1", "ONE PERSON", 620, 128, t - at(1, 1), color=WHITE, stroke=16)
            paste_center(tmp, MAKER, 420, 1040, *pop(t - at(1, 1)))
            paste_center(tmp, big(E_PC, 300), 720, 1080, *pop(t - at(1, 1) - .15))
        else:
            punch(tmp, "o2", "IN JUST", 700, 120, t - days, color=WHITE, stroke=16)
            punch(tmp, "o3", "5 DAYS", 920, 215, t - days, color=GOLD, stroke=20)
    k = 1.0 + 0.05 * min(1, t / ST[2])
    b = tmp.resize((int(W * k), int(H * k)), Image.BILINEAR)
    ox, oy = (b.width - W) // 2, (b.height - H) // 2
    c.paste(b.crop((ox, oy, ox + W, oy + H)))


def s_cost(c, t, g):
    c.paste(GREEN_BG); sparkle(c, g, 12, 40)
    v = int(2000 * ease((t + .2) / 1.0))
    paste_center(c, r.text_img(f"~${v:,}", 230, fill=GOLD, stroke=18), W / 2, 680)
    paste_center(c, big(E_ROBOT, 300), 330, 1080 + 8 * math.sin(g * 6), *pop(t - .1))
    paste_center(c, big(E_CASH, 300), 750, 1080 - 8 * math.sin(g * 6), *pop(t - .25))


def s_long(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, (120, 170, 255), 22)
    punch(c, "l1", "103", 720, 300, t, color=GOLD, stroke=20)
    punch(c, "l2", "MINUTES", 960, 150, t - .15, color=WHITE, stroke=16)
    d, x0, x1 = ImageDraw.Draw(c), 120, W - 120  # film strip filling up
    d.rounded_rectangle([x0, 1120, x1, 1290], 20, fill=(12, 14, 26, 255), outline=WHITE + (255,), width=6)
    for i in range(7):
        if ease(t / 1.4) * 7 > i:
            d.rectangle([x0 + 24 + i * 114, 1156, x0 + 124 + i * 114, 1254], fill=(178, 120, 255, 255))
        d.rectangle([x0 + 50 + i * 114, 1132, x0 + 84 + i * 114, 1146], fill=WHITE + (255,))
        d.rectangle([x0 + 50 + i * 114, 1264, x0 + 84 + i * 114, 1278], fill=WHITE + (255,))


def s_why(c, t, g):
    c.paste(MAGENTA_BG); spotlights(c, g)
    punch(c, "w1", "17M VIEWS. WHY?", 610, 98, t, color=WHITE, stroke=14)
    paste_center(c, big(E_EYES, 460), W / 2, 980 + 10 * math.sin(g * 7), *pop(t))


def s_ending(c, t, g):
    c.paste(SUNSET_BG); sparkle(c, g, 14, 30)
    punch(c, "e1", "THE ENDING", 605, 132, t, color=GOLD, stroke=16)
    paste_center(c, player(landscape(g), .97), W / 2, 1020, *pop(t))


def shelf(c, t, g):
    d = ImageDraw.Draw(c)
    for i in range(7):
        k = ease((t - i * .06) / .25)
        last = i == 6
        col = GOLD if last else (70, 84, 130)
        x, h_ = 130 + i * 122, 420 + (50 if last else 0)
        y1 = 1240
        d.rounded_rectangle([x, y1 - h_ * k, x + 104, y1], 10, fill=col + (255,), outline=WHITE + (255,), width=5)
        if last and k > .9:
            f = r.text_img("FINAL ARC", 70, fill=DARK).rotate(90, expand=True)
            paste_center(c, f, x + 52, y1 - h_ / 2)
    d.rounded_rectangle([90, 1240, W - 90, 1270], 10, fill=(150, 104, 60, 255))


def s_arc(c, t, g):
    c.paste(TEAL_BG)
    punch(c, "a1", "MANGA: FINISHED", 610, 104, t, color=WHITE, stroke=14)
    shelf(c, t, g)


def s_notyet(c, t, g):
    c.paste(NIGHT_BG); spotlights(c, g)
    punch(c, "n1", "OFFICIAL MOVIES?", 600, 86, t, color=WHITE, stroke=14)
    paste_center(c, big(E_LOCK, 300), W / 2, 900 + 8 * math.sin(g * 6), *pop(t))
    punch(c, "n2", "NOT THERE YET", 1210, 104, t - .6, color=CORAL, stroke=14)


def s_date(c, t, g):
    c.paste(BLUE_BG); sparkle(c, g, 16, 40)
    punch(c, "d1", "NEXT MOVIE", 580, 130, t, color=WHITE, stroke=14)
    paste_center(c, CAL, W / 2, 1000, *pop(t))


CAL = calendar("DATE", "???")
FAN, ART = person((120, 240, 160), 340), person((255, 120, 110), 340)


def s_fans(c, t, g):
    c.paste(GREEN_BG); spotlights(c, g)
    punch(c, "f1", "LOCKED IN", 600, 150, t, color=MINT, stroke=16)
    for i in range(3):
        paste_center(c, FAN, 230 + i * 310, 1080 + 14 * abs(math.sin(g * 7 + i)), *pop(t - i * .08))
    paste_center(c, big(E_POP, 170), W / 2, 780, *pop(t - .2))


def s_artists(c, t, g):
    c.paste(RED_BG)
    punch(c, "r1", "RIPPING OFF", 600, 116, t, color=WHITE, stroke=16)
    punch(c, "r2", "REAL ARTISTS?", 735, 104, t - .2, color=CORAL, stroke=14)
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([190, 840, 890, 1290], 20, fill=(250, 246, 236, 255), outline=(120, 90, 60, 255), width=10)
    k = ease(t / 1.6)
    d.arc([400, 900, 680, 1180], -90, -90 + 360 * k, fill=(30, 30, 44, 255), width=12)
    if k > .6:
        for q in (-50, 50):
            d.ellipse([540 + q - 14, 1010, 540 + q + 14, 1050], fill=(30, 30, 44, 255))
        d.arc([480, 1040, 600, 1125], 20, 160, fill=(30, 30, 44, 255), width=10)
    a = -math.pi / 2 + 2 * math.pi * k
    paste_center(c, big(E_PEN, 170), 540 + 140 * math.cos(a) + 60, 1040 + 140 * math.sin(a) - 60)


def s_claim(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (255, 120, 110), 18)
    punch(c, "k1", "SONY MUSIC JAPAN", 580, 86, t, color=WHITE, stroke=14)
    paste_center(c, player(static(k=int(g * 15)), .45), W / 2, 970, *pop(t))
    paste_center(c, CLAIM, W / 2, 940, *pop(t - (at(7, 3) - ST[7])))


CLAIM = on_card(stamp("COPYRIGHT", 120, (200, 30, 40), 0), -8)
COOKED = on_card(stamp("COOKED", 150, (200, 30, 40), 0), -9)


def s_cooked(c, t, g):
    c.paste(RED_BG); spotlights(c, g)
    paste_center(c, big(player(landscape(g), .45), 720), W / 2, 950)
    for i in range(6):
        paste_center(c, E_FIRE, 120 + i * 168, 1210 + 14 * math.sin(g * 9 + i), 1.0 + .08 * math.sin(g * 11 + i * 2))
    paste_center(c, COOKED, W / 2, 640, *pop(t))


def s_twist(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 71, 50)
    punch(c, "t1", "PLOT TWIST", 560, 150, t, color=GOLD, stroke=18)
    paste_center(c, big(MAKER, 330), W / 2, 1010 + 6 * math.sin(g * 5), *pop(t))


def s_nofight(c, t, g):
    c.paste(COBALT_BG); spotlights(c, g)
    punch(c, "x1", "NO FIGHT", 600, 170, t, color=WHITE, stroke=16)
    paste_center(c, big(E_HAND, 440), W / 2, 1000 + 8 * math.sin(g * 6), *pop(t))


def s_onme(c, t, g):
    c.paste(TEAL_BG)
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([90, 580, W - 90, 1020], 50, fill=(250, 246, 236, 255))
    d.polygon([(460, 1010), (560, 1010), (510, 1090)], fill=(250, 246, 236, 255))
    for i, ln in enumerate(['"THAT\'S', 'COMPLETELY', 'ON ME"']):
        tx = fit(ln, 112, 780, DARK)
        paste_center(c, tx, W / 2, 680 + i * 120, *pop(t - i * .15))
    paste_center(c, big(MAKER, 150), 510, 1220)


def s_q(c, t, g):
    c.paste(PURPLE_BG); sparkle(c, g, 81, 40)
    punch(c, "q1", "WOULD YOU", 560, 150, t, color=WHITE, stroke=16)
    punch(c, "q2", "WATCH IT?", 730, 150, t - .15, color=GOLD, stroke=18)
    paste_center(c, big(E_ROBOT, 330), 350, 1090 + 8 * math.sin(g * 5), *pop(t))
    paste_center(c, big(E_POP, 330), 730, 1090 - 8 * math.sin(g * 5), *pop(t - .1))
    paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - .4) / .3))


# CONTINUOUS opening: sentences 1+2 share s_open, first cut at ST[2].
B = [0.0, ST[2], at(2, 3), ST[3], at(3, 2), ST[4], at(4, 3), ST[5], ST[6], at(6, 2), ST[7], at(7, 5), ST[8], at(8, 2),
     at(8, 5), ST[9], DUR + 0.1]
FNS = [s_open, s_cost, punch_in(s_long), s_why, punch_in(s_ending), s_arc, punch_in(s_notyet), s_date, s_fans,
       punch_in(s_artists), s_claim, punch_in(s_cooked), s_twist, punch_in(s_nofight), s_onme, s_q]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (0.4, at(0, 6) - 0.05, "c1", "MADE BY A FAN", None),
    (at(0, 7) + 0.2, ST[1] - 0.05, "c1b", "GONE", None),
    (at(1, 1) + 0.2, ST[2] - 0.1, "c2", "REPORTEDLY", None),
    (ST[2] + 0.2, at(2, 3) - 0.05, "c3", "REPORTED COST", None),
    (at(2, 3) + 0.2, ST[3] - 0.1, "c4", "A FULL MOVIE", None),
    (at(3, 2) + 0.2, ST[4] - 0.1, "c5", "SPOILER TERRITORY", None),
    (ST[5] + 0.2, ST[6] - 0.1, "c6", "INFINITY CASTLE PART 2", None),
    (ST[6] + 0.2, at(6, 2) - 0.05, "c7", "TEAM WATCH", None),
    (at(6, 2) + 0.2, ST[7] - 0.1, "c8", "TEAM NOPE", None),
    (at(7, 5) + 0.2, ST[8] - 0.1, "c9", "TAKEN DOWN", None),
    (at(8, 5) + 0.2, ST[9] - 0.1, "c10", "THE CREATOR, ON X", None),
]
r.TEASE = (ST[1], min(ST[1] + 25, at(8, 2)), "DID THE CREATOR FIGHT IT?")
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
            r.frame(float(s)).save(f"stills/s080_{s}.png")
        sys.exit(0)
    if sys.argv[1] == "chunk":
        sys.exit(chunk(sys.argv[2], int(sys.argv[3]), int(sys.argv[4])))
    n, k = int(round(DUR * FPS)), 4
    cuts = [n * i // k for i in range(k + 1)]
    parts = [f"in/part080_{i}.mp4" for i in range(k)]
    procs = [subprocess.Popen([sys.executable, __file__, "chunk", parts[i], str(cuts[i]), str(cuts[i + 1])]) for i in range(k)]
    assert all([p.wait() == 0 for p in procs]), "a chunk failed"
    open("in/parts080.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
    os.makedirs(os.path.dirname(sys.argv[1]) or ".", exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", "in/parts080.txt", "-i", AUDIO, "-map", "0:v",
                    "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
                    "-movflags", "+faststart", sys.argv[1]], check=True)
    for p in parts + ["in/parts080.txt"]:
        os.remove(p)
