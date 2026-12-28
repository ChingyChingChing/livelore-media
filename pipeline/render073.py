"""Live Lore Short 073 (the "Nintendo PlayStation": SDK, BIOS and code for two unreleased games reportedly found on an old
Digital Pictures backup drive, announced Dec 21 2026, not yet verified by experts; Sony showed the Play Station at CES in June
1991, Nintendo picked Philips the next day; one prototype sold for $360,000 in 2020.)
Reuses render.py and helper art from render033.
Usage: python3 render073.py OUT.mp4 | python3 render073.py stills t1 t2 ...   (full renders run in 4 parallel chunks)
All visuals drawn in code: a made-up console box, hard drive, discs, name cards, emoji. No real product design, game footage,
box art or logos; names are plain text. Music: none. Tease bar on. Opening: CONTINUOUS. Ending: FOLLOW arm (73 mod 4 = 1).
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
SEG = json.load(open("segments073.json"))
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


def disc(s=420):
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([0, 0, s - 1, s - 1], fill=(196, 206, 224, 255))
    for k, col in enumerate([(255, 190, 200), (190, 230, 255), (210, 255, 210)]):
        d.pieslice([12, 12, s - 13, s - 13], 20 + k * 120, 62 + k * 120, fill=col + (255,))
    d.ellipse([s * .33, s * .33, s * .67, s * .67], fill=(230, 234, 244, 255))
    d.ellipse([s * .43, s * .43, s * .57, s * .57], fill=(24, 40, 40, 255))
    return im


def on_card(st, rot=-8):
    bg = Image.new("RGBA", st.size, (0, 0, 0, 0))
    ImageDraw.Draw(bg).rounded_rectangle([0, 0, bg.width - 1, bg.height - 1], 20, fill=(255, 244, 214, 255))
    bg.alpha_composite(st)
    return bg.rotate(rot, expand=True, resample=Image.BICUBIC)



E_ICE, E_TOOL, E_CROWN, E_GAVEL, E_GLASS, E_BALL, E_SHAKE, E_NO, E_SUN, E_MOON, E_THINK, E_MONEY, E_GHOST, E_SHARK = (
    emoji(ch, 170) for ch in ["\U0001F976", "\U0001F6E0\uFE0F", "\U0001F451", "\U0001F528", "\U0001F50D", "\U0001F3C8",
                              "\U0001F91D", "\U0001F6AB", "\u2600\uFE0F", "\U0001F319", "\U0001F914", "\U0001F4B8",
                              "\U0001F319", "\U0001F988"])
CREAM, GREY = (226, 222, 208), (150, 148, 140)


def machine(l1="NINTENDO", l2="PLAYSTATION", w=720, h=400, col=CREAM, fg=DARK, cart=True):
    """Made-up hybrid console: a slab with a cartridge on top and a disc tray (not the real design)."""
    im = Image.new("RGBA", (w, h + 150), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if cart:
        d.rounded_rectangle([w * .3, 0, w * .7, 190], 16, fill=(96, 98, 112, 255))
        d.rounded_rectangle([w * .35, 24, w * .65, 116], 10, fill=GOLD + (255,))
        d.rounded_rectangle([w * .4, 60, w * .6, 76], 6, fill=DARK + (255,))
    dk = tuple(int(v * .72) for v in col)
    d.rounded_rectangle([0, 130, w - 1, h + 120], 40, fill=dk + (255,))
    d.rounded_rectangle([0, 130, w - 1, h + 90], 40, fill=col + (255,))
    y = 164
    for tx in (l1, l2):
        if tx:
            t_ = fit(tx, 84, w - 90, fg)
            im.alpha_composite(t_, ((w - t_.width) // 2, y)); y += 96
    d.rounded_rectangle([60, h + 6, w - 170, h + 40], 16, fill=(28, 30, 40, 255))
    d.ellipse([w - 130, h - 6, w - 74, h + 50], fill=(215, 60, 60, 255))
    return im


def drive(w=620, h=430):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 34, fill=(92, 98, 116, 255))
    d.rounded_rectangle([18, 18, w - 19, h - 19], 24, fill=(176, 184, 202, 255))
    d.rounded_rectangle([60, 60, w - 60, h - 130], 14, fill=(250, 244, 230, 255))
    tx = fit("OLD BACKUPS", 92, w - 170, DARK)
    im.alpha_composite(tx, ((w - tx.width) // 2, 60 + (h - 190 - tx.height) // 2))
    for x, y in ((40, 40), (w - 40, 40), (40, h - 40), (w - 40, h - 40)):
        d.ellipse([x - 11, y - 11, x + 11, y + 11], fill=(92, 98, 116, 255))
    d.rounded_rectangle([60, h - 92, w - 220, h - 60], 14, fill=(120, 128, 148, 255))
    return im


def name_card(text, col, w=420, h=200):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle([0, 0, w - 1, h - 1], 34, fill=col + (255,), outline=WHITE + (255,), width=7)
    tx = fit(text, 92, w - 60)
    im.alpha_composite(tx, ((w - tx.width) // 2, (h - tx.height) // 2))
    return im


def tagged(title, em, col):
    """A disc with a plain title card under it."""
    im = Image.new("RGBA", (440, 620), (0, 0, 0, 0))
    im.alpha_composite(DISC, (10, 0)); im.alpha_composite(big(em, 170), (135, 125))
    im.alpha_composite(name_card(title, col, 440, 160), (0, 450))
    return im


DISC, DRIVE = disc(), drive()
MACH, MACH_BLANK, MACH_PS = machine(), machine("", ""), machine("PLAY", "STATION")
SONY_BOX = machine("PLAYSTATION", "", 640, 330, (70, 76, 96), WHITE, cart=False)
SONY, NINT, PHIL = name_card("SONY", (40, 80, 190)), name_card("NINTENDO", (200, 40, 50)), name_card("PHILIPS", (30, 130, 170))
NIGHT_D, SHARK_D = tagged("NIGHT TRAP", E_GHOST, (120, 50, 150)), tagged("SEWER SHARK", E_SHARK, (30, 120, 90))
Q_D = tagged("GAME ???", E_THINK, (60, 70, 110))
UNVER = on_card(stamp("NOT CHECKED YET", 92, (200, 30, 40), 0), -6)
NOSALE = on_card(stamp("NEVER RELEASED", 98, (200, 30, 40), 0))


def s_open(c, t, g):
    """CONTINUOUS opening: sentences 1 and 2 share one stage; props change, slow push-in."""
    lt = t + 0.3
    lost, sit, dead = at(0, 3), at(1, 2), at(1, 4)
    tmp = Image.new("RGBA", (W, H))
    tmp.paste(COBALT_BG); grid_bg(tmp, g, (150, 190, 255), 22); spotlights(tmp, g); sparkle(tmp, g, 73, 24)
    ImageDraw.Draw(tmp).rounded_rectangle([110, 1290, 970, 1330], 14, fill=(24, 34, 80, 255))
    if t < lost:
        paste_center(tmp, MACH, W / 2, 1010 + 6 * math.sin(g * 5))
        punch(tmp, "h1", "THIS WAS REAL", 600, 112, lt, color=GOLD, stroke=12)
    elif t < sit:
        punch(tmp, "h2", "LOST FILES FOUND?", 600, 88, t - lost, color=GOLD, stroke=12)
        paste_center(tmp, MACH, W / 2, 1010 + 6 * math.sin(g * 5))
        for k in range(6):
            a = g * 1.6 + k * math.pi / 3
            paste_center(tmp, FILE, W / 2 + 430 * math.cos(a), 960 + 230 * math.sin(a), 0.8, ease((t - lost) / 0.3))
    else:
        paste_center(tmp, DRIVE, W / 2, 1020 + 6 * math.sin(g * 5), *pop(t - sit))
        j = t > dead
        punch(tmp, "o3" if j else "o2", "FROM A DEAD STUDIO" if j else "ON AN OLD DRIVE", 680, 80, t - (dead if j else sit),
              color=SOFT_RED if j else WHITE, stroke=12)
    k = 1.0 + 0.06 * min(1, t / ST[2])
    b = tmp.resize((int(W * k), int(H * k)), Image.BILINEAR)
    ox, oy = (b.width - W) // 2, (b.height - H) // 2
    c.paste(b.crop((ox, oy, ox + W, oy + H)))


def file_icon(w=130, h=160):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.polygon([(0, 0), (w - 40, 0), (w - 1, 40), (w - 1, h - 1), (0, h - 1)], fill=(250, 244, 230, 255))
    for k in range(4):
        d.rounded_rectangle([20, 56 + k * 24, w - 24 - (k % 2) * 26, 64 + k * 24], 4, fill=(90, 140, 230, 255))
    return im


FILE = file_icon()


def s_code(c, t, g):
    c.paste(INK_BG)
    d, rnd = ImageDraw.Draw(c), random.Random(4)
    for k in range(26):
        x, y = rnd.uniform(20, W - 200), (rnd.uniform(0, H) - g * 160) % H
        d.rounded_rectangle([x, y, x + rnd.uniform(60, 240), y + 12], 6, fill=(40, 120, 80, 255))
    punch(c, "cd", "CODE FOR 2 GAMES", 640, 96, t, color=(120, 240, 160), stroke=12)
    paste_center(c, Q_D, 290, 1040, 0.88 * pop(t - 0.2)[0], pop(t - 0.2)[1])
    paste_center(c, Q_D, 790, 1040, 0.88 * pop(t - 0.5)[0], pop(t - 0.5)[1])


def s_nobody(c, t, g):
    c.paste(RED_BG); grid_bg(c, g, (255, 190, 190), 18)
    paste_center(c, MACH, W / 2, 1000 + 6 * math.sin(g * 5))
    if t > 0.5:
        paste_center(c, NOSALE, W / 2, 1040, *pop(t - 0.5, 0.15))


def s_1991(c, t, g):
    c.paste(TEAL_BG); sparkle(c, g, 74, 34); spotlights(c, g)
    paste_center(c, calendar("JUNE", "1991", (40, 80, 190)), W / 2, 960, *pop(t))


def s_snescd(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, (170, 200, 255), 18)
    j = at(3, 4) - at(3, 1)
    punch(c, "sn", "CARTRIDGES + CDS", 640, 96, t, color=WHITE, stroke=12)
    paste_center(c, MACH_BLANK, W / 2 - 70, 1020, *pop(t))
    if t > j:
        paste_center(c, DISC.rotate(-g * 200, resample=Image.BICUBIC), 850 + 300 * (1 - ease((t - j) / 0.4)), 1130, 0.75)


def s_name(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 75, 46); spotlights(c, g)
    punch(c, "nm", "THE FIRST ONE", 640, 112, t, color=GOLD, stroke=12)
    paste_center(c, MACH_PS, W / 2, 1010, *pop(t))


def s_nextday(c, t, g):
    c.paste(MAGENTA_BG); grid_bg(c, g, (255, 170, 240), 18)
    punch(c, "n1", "THE NEXT", 760, 170, t, color=WHITE, stroke=14)
    punch(c, "n2", "DAY...", 980, 220, t - 0.3, color=GOLD, stroke=14)


def s_dump(c, t, g):
    c.paste(NIGHT_BG); grid_bg(c, g, (120, 170, 255), 24)
    j = at(4, 3) - at(4, 2)
    k = ease((t - j) / 0.4) if t > j else 0
    punch(c, "dp", "NINTENDO SWITCHED", 590, 86, t, color=WHITE, stroke=12)
    paste_center(c, NINT, W / 2, 800, *pop(t))
    paste_center(c, SONY, 290 - 60 * k, 1160 + 40 * k, 1 - .15 * k, 1 - .6 * k)
    if t > j:
        paste_center(c, PHIL, 780, 1130, *pop(t - j))
        paste_center(c, big(E_SHAKE, 150), 700, 965, *pop(t - j - 0.15))
        paste_center(c, big(E_NO, 130), 290, 985, *pop(t - j - 0.15))


def s_ice(c, t, g):
    c.paste(COBALT_BG); sparkle(c, g, 76, 60, (200, 235, 255))
    punch(c, "ic", "ICE COLD", 620, 180, t, color=(160, 225, 255), stroke=14)
    paste_center(c, big(E_ICE, 430), W / 2 + 8 * math.sin(g * 22), 1030)


def s_build(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (160, 255, 250), 18)
    punch(c, "bd", "SONY WENT SOLO", 640, 104, t, color=WHITE, stroke=12)
    paste_center(c, SONY_BOX, W / 2, 1010, *pop(t))
    paste_center(c, E_TOOL.rotate(18 * math.sin(g * 12), resample=Image.BICUBIC), 850, 860, 1.1)


def s_ate(c, t, g):
    c.paste(SUNSET_BG); sparkle(c, g, 77, 50); spotlights(c, g)
    punch(c, "at", "AND ATE", 640, 190, t, color=GOLD, stroke=14)
    paste_center(c, SONY_BOX, W / 2, 1050 + 16 * abs(math.sin(g * 7)))


def s_best(c, t, g):
    c.paste(GOLD_BG); spotlights(c, g); sparkle(c, g, 78, 60)
    d = ImageDraw.Draw(c)
    punch(c, "b1", "NO. 1 EVER", 590, 160, t, color=GOLD, stroke=14)
    d.rounded_rectangle([200, 1200, 880, 1340], 20, fill=(150, 104, 30, 255))
    paste_center(c, SONY_BOX, W / 2, 1020, *pop(t))
    paste_center(c, big(E_CROWN, 220), W / 2, 800 + 10 * math.sin(g * 6), *pop(t - 0.35))


def s_proto(c, t, g):
    c.paste(MAGENTA_BG); spotlights(c, g)
    punch(c, "pr", "UP FOR AUCTION", 620, 108, t, color=WHITE, stroke=12)
    paste_center(c, MACH_PS, W / 2 - 60, 1020, *pop(t))
    paste_center(c, E_GAVEL.rotate(30 * math.sin(g * 9), resample=Image.BICUBIC), 890, 900, 1.3)


def s_360(c, t, g):
    c.paste(GREEN_BG); sparkle(c, g, 79, 60, (190, 255, 200))
    v = int(round(360000 * ease(t / 0.9), -3)) if t < 0.9 else 360000
    tx = r.text_img(f"${v:,}", 210, fill=GOLD, stroke=14)
    paste_center(c, tx, W / 2, 760, min(1, 960 / tx.width))
    paste_center(c, big(E_MONEY, 330), W / 2, 1080 + 12 * math.sin(g * 6), *pop(t))


def s_games(c, t, g):
    c.paste(NIGHT_BG); spotlights(c, g); sparkle(c, g, 80, 30)
    punch(c, "gm", "THE 2 LOST GAMES", 560, 96, t, color=WHITE, stroke=12)
    for k, (im, x) in enumerate(((NIGHT_D, 285), (SHARK_D, 795))):
        lt = t - (at(7, 2 + k) - ST[7])
        if lt > 0:
            paste_center(c, im, x, 1010, *pop(lt))
        else:
            paste_center(c, Q_D, x, 1010, 1, 0.5)


def s_check(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (200, 210, 255), 16)
    punch(c, "ck", "ARE THEY LEGIT?", 590, 104, t, color=WHITE, stroke=12)
    paste_center(c, DRIVE, W / 2, 1010, *pop(t))
    paste_center(c, big(E_GLASS, 260), W / 2 + 230 * math.sin(g * 2.4), 940 + 50 * math.cos(g * 3))
    if t > 0.8:
        paste_center(c, UNVER, W / 2, 1170, *pop(t - 0.8, 0.15))


def s_q(c, t, g):
    c.paste(RED_BG); spotlights(c, g)
    k = at(8, 1) - ST[8]
    punch(c, "q1", "THE BIGGEST", 580, 130, t, color=WHITE, stroke=12)
    if t > k:
        punch(c, "q2", "FUMBLE EVER?", 740, 130, t - k, color=GOLD, stroke=12)
    y = 960 + 240 * abs(math.cos(t * 4.2)) * (1 if t < 2.6 else .3)
    paste_center(c, big(E_BALL, 260).rotate(-g * 160, expand=True, resample=Image.BICUBIC), 300 + 170 * min(t, 2.8), y + 40)


def s_outro(c, t, g):
    c.paste(r.NIGHT); sparkle(c, g, 81, 40)
    punch(c, "fo1", "FOLLOW", 660, 170, t, color=GOLD, stroke=12)
    if t > at(9, 1) - ST[9]:
        punch(c, "fo2", "2 STORIES A DAY", 840, 96, t - at(9, 1) + ST[9], color=WHITE, stroke=12)
    paste_center(c, big(E_SUN, 200), 370, 1120, *pop(t - at(9, 3) + ST[9]))
    paste_center(c, big(E_MOON, 190), 710, 1120, *pop(t - at(9, 4) + ST[9]))
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


# CONTINUOUS opening: sentences 1+2 share s_open, first cut at ST[2].
B = [0.0, ST[2], at(2, 3), ST[3], at(3, 1), at(3, 5), ST[4], at(4, 2), at(4, 5), ST[5], at(5, 2), at(5, 3), ST[6], at(6, 3),
     ST[7], at(7, 4), ST[8], ST[9], DUR + 0.1]
FNS = [s_open, s_code, punch_in(s_nobody), s_1991, s_snescd, s_name, punch_in(s_nextday), s_dump, punch_in(s_ice), s_build,
       punch_in(s_ate), s_best, s_proto, punch_in(s_360), s_games, s_check, s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (0.4, at(0, 3) - 0.05, "c1", "SONY x NINTENDO", None),
    (at(1, 1) + 0.2, ST[2] - 0.1, "c2", "NOT VERIFIED YET", None),
    (ST[2] + 0.3, at(2, 3) - 0.05, "c3", "REPORTEDLY", None),
    (at(3, 1) + 0.2, at(3, 5) - 0.05, "c4", "SHOWN AT CES 1991", None),
    (at(4, 2) + 0.2, at(4, 5) - 0.05, "c5", "BYE, SONY", None),
    (at(5, 3) + 0.2, ST[6] - 0.1, "c6", "PER GUINNESS", None),
    (at(6, 3) + 0.2, ST[7] - 0.1, "c7", "SOLD IN 2020", None),
    (at(7, 4) + 0.2, ST[8] - 0.1, "c8", "EXPERTS STILL TO CONFIRM", None),
]
r.TEASE = (ST[1], at(4, 2), "WHO KILLED THIS CONSOLE?")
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
            r.frame(float(s)).save(f"stills/s073_{s}.png")
        sys.exit(0)
    if sys.argv[1] == "chunk":
        sys.exit(chunk(sys.argv[2], int(sys.argv[3]), int(sys.argv[4])))
    n, k = int(round(DUR * FPS)), 4
    cuts = [n * i // k for i in range(k + 1)]
    parts = [f"in/part073_{i}.mp4" for i in range(k)]
    procs = [subprocess.Popen([sys.executable, __file__, "chunk", parts[i], str(cuts[i]), str(cuts[i + 1])]) for i in range(k)]
    assert all([p.wait() == 0 for p in procs]), "a chunk failed"
    open("in/parts073.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
    os.makedirs(os.path.dirname(sys.argv[1]) or ".", exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", "in/parts073.txt", "-i", AUDIO, "-map", "0:v",
                    "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
                    "-movflags", "+faststart", sys.argv[1]], check=True)
    for p in parts + ["in/parts073.txt"]:
        os.remove(p)
