"""Live Lore Short 048 (Narnia: The Magician's Nephew full trailer, Dec 15 2026: first time we hear Meryl Streep
as Aslan; Liam Neeson voiced Aslan in the 2005, 2008 and 2010 films; reactions split (Den of Geek: gravity but no
joy; World of Reel: a major misfire; Yahoo/Cinemablend-style fan pieces: instantly captivating). Greta Gerwig
(Barbie) directs; in cinemas Feb 12 2027, Netflix's first global wide theatrical release; Netflix Apr 2 2027.)
Reuses render.py and helper art from render033.py / render042.py. Usage: python3 render048.py OUT.mp4 [start end]
| python3 render048.py stills t1 t2 ...
All visuals drawn in code: a generic geometric lion, screens, scales, targets, hearts, book, calendar, globe.
No trailer footage, posters, logos, photos or brand marks; names and titles are plain text only.
Music: none (strategy.md: no music from Short 46). Tease bar on. Opening cut test: 48 mod 4 = 0 -> CUT at ST[1].
Voice: bm_george 1.18 (strategy.md speed test: even Short).
"""

import json, math, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, label, punch, paste_center, T, gradient
from render033 import (emoji, stamp, pop, punch_in, sparkle, grid_bg, spotlights, calendar, RED, DARK,
                       INK_BG, GOLD_BG, NIGHT_BG, TEAL_BG, COBALT_BG, MAGENTA_BG)
from render042 import disc

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments048.json"))
ST = [s[0] for s in SEG]
PURPLE_BG = gradient((90, 40, 140), (8, 3, 14))
ROSE_BG = gradient((200, 70, 140), (20, 4, 12))
SKY_BG = gradient((30, 120, 190), (3, 10, 22))
ORANGE_BG = gradient((200, 100, 30), (24, 8, 2))
GREEN_BG = gradient((30, 120, 80), (3, 12, 6))
SNOW_BG = gradient((120, 170, 220), (10, 20, 40))
(E_THUP, E_THDN, E_EAR, E_HEART, E_SPARK, E_EYES, E_POP, E_FIRE) = (
    emoji(ch, 150) for ch in ["👍", "👎", "👂", "💖", "✨", "👀", "🍿", "🔥"])


def floaty(c, im, x, y, g, k, t, amp=14):
    paste_center(c, im, x + amp * math.sin(g * 3 + k), y + amp * math.cos(g * 2.5 + k * 1.3), *pop(t))


def lion(c, g, cx, cy, s=1.0, t=1.0, mane=(230, 150, 40)):
    """Generic geometric lion face drawn in code."""
    im = Image.new("RGBA", (700, 700), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    o = 350
    n = 18
    pts = []
    for i in range(n * 2):
        a = math.pi * i / n + g * 0.3
        rr = 330 if i % 2 == 0 else 250
        pts.append((o + rr * math.cos(a), o + rr * math.sin(a)))
    d.polygon(pts, fill=mane)
    d.ellipse([o - 250, o - 250, o + 250, o + 250], fill=(200, 110, 30))
    d.ellipse([o - 190, o - 190, o + 190, o + 200], fill=(250, 200, 110))
    for ex in (-80, 80):  # ears
        d.ellipse([o + ex - 50, o - 240, o + ex + 50, o - 150], fill=(250, 200, 110))
    blink = 1 if (g % 3) > 0.12 else 0.15
    for ex in (-70, 70):
        d.ellipse([o + ex - 26, o - 50 - 26 * blink, o + ex + 26, o - 50 + 26 * blink], fill=(40, 25, 10))
    d.polygon([(o - 45, o + 30), (o + 45, o + 30), (o, o + 80)], fill=(90, 45, 30))
    d.line([(o, o + 80), (o, o + 115)], fill=(90, 45, 30), width=8)
    d.arc([o - 60, o + 80, o, o + 150], 0, 180, fill=(90, 45, 30), width=8)
    d.arc([o, o + 80, o + 60, o + 150], 0, 180, fill=(90, 45, 30), width=8)
    im = im.resize((int(700 * s), int(700 * s)), Image.LANCZOS)
    paste_center(c, im, cx, cy, *pop(t))


def waves(c, g, cx, cy, col=GOLD, n=5):
    d = ImageDraw.Draw(c)
    for side in (-1, 1):
        for i in range(n):
            rr = 120 + i * 70 + (g * 120) % 70
            a = max(0, 255 - int(rr))
            box = [cx - rr, cy - rr, cx + rr, cy + rr]
            st = -40 if side == 1 else 140
            d.arc(box, st, st + 80, fill=col + (a,), width=14)


def screen(c, g, t, cy=1060, crack=0.0):
    d = ImageDraw.Draw(c)
    w, h = 820, 480
    x0, y0 = W / 2 - w / 2, cy - h / 2
    sh = crack * 60
    for side, xs in ((-1, x0), (1, x0 + w / 2)):
        dx = side * sh
        d.rounded_rectangle([xs + dx, y0, xs + w / 2 + dx, y0 + h], 30, fill=(20, 20, 28), outline=WHITE, width=8)
    if crack == 0:
        d.polygon([(W / 2 - 50, cy - 70), (W / 2 - 50, cy + 70), (W / 2 + 70, cy)], fill=GOLD)
    else:
        paste_center(c, E_THUP.resize((200, 200)), W / 2 - 200 - sh, cy, *pop(t))
        paste_center(c, E_THDN.resize((200, 200)), W / 2 + 200 + sh, cy, *pop(t - 0.15))


def scale(c, g, t, cy=1080):
    d = ImageDraw.Draw(c)
    tilt = 0.25 * ease(t / 0.8)
    L = 330
    lx, ly = W / 2 - L * math.cos(tilt), cy - 200 + L * math.sin(tilt)
    rx, ry = W / 2 + L * math.cos(tilt), cy - 200 - L * math.sin(tilt)
    d.rectangle([W / 2 - 14, cy - 200, W / 2 + 14, cy + 260], fill=(240, 230, 210))
    d.rounded_rectangle([W / 2 - 150, cy + 240, W / 2 + 150, cy + 290], 20, fill=(240, 230, 210))
    d.line([(lx, ly), (rx, ry)], fill=(240, 230, 210), width=18)
    for (x, y, txt, col) in ((lx, ly, "GRAVITY", GOLD), (rx, ry, "JOY", (255, 140, 170))):
        d.line([(x, y), (x - 110, y + 180)], fill=WHITE, width=5)
        d.line([(x, y), (x + 110, y + 180)], fill=WHITE, width=5)
        d.pieslice([x - 140, y + 100, x + 140, y + 260], 0, 180, fill=col)
        paste_center(c, T(("sc", txt), txt, 56, fill=WHITE, stroke=8), x, y + 130)


def target(c, g, t, cy=1080):
    d = ImageDraw.Draw(c)
    for i, col in enumerate([(240, 240, 240), RED, (240, 240, 240), RED, (240, 240, 240)]):
        rr = 300 - i * 60
        d.ellipse([W / 2 - rr, cy - rr, W / 2 + rr, cy + rr], fill=col)
    k = ease(t / 0.5)
    ax, ay = -200 + (W / 2 + 360 + 200) * k, cy - 330 + 30 * k  # arrow flies past, misses
    d.line([(ax - 220, ay), (ax, ay)], fill=(60, 40, 20), width=14)
    d.polygon([(ax, ay - 26), (ax + 50, ay), (ax, ay + 26)], fill=(120, 120, 130))
    if t > 0.5:
        paste_center(c, stamp("MISS", 110, (255, 235, 150), 10), W / 2 + 300, cy + 200, *pop(t - 0.5, 0.15))


def hearts(c, g, t):
    for i in range(9):
        x = 140 + (i * 113) % 820
        y = 1330 - ((g * 160 + i * 170) % 600)
        paste_center(c, E_HEART.resize((110, 110)), x, y, *pop(t - 0.05 * i))


def book(c, g, t, cy=1100):
    d = ImageDraw.Draw(c)
    k = ease(t / 0.5)
    w = 380 * k
    d.polygon([(W / 2, cy - 160), (W / 2 - w, cy - 200), (W / 2 - w, cy + 160), (W / 2, cy + 200)], fill=(250, 244, 230))
    d.polygon([(W / 2, cy - 160), (W / 2 + w, cy - 200), (W / 2 + w, cy + 160), (W / 2, cy + 200)], fill=(240, 232, 214))
    d.line([(W / 2, cy - 160), (W / 2, cy + 200)], fill=(160, 140, 110), width=6)
    for i in range(5):  # little trees growing out of the pages
        gt = t - 0.4 - 0.12 * i
        if gt <= 0:
            continue
        hh = 200 * ease(gt / 0.5)
        x = W / 2 - 280 + i * 140
        d.rectangle([x - 10, cy - 170 - hh * 0.3, x + 10, cy - 170], fill=(110, 70, 30))
        d.polygon([(x, cy - 170 - hh), (x - 70, cy - 170 - hh * 0.25), (x + 70, cy - 170 - hh * 0.25)],
                  fill=(60, 170, 90))
    sparkle(c, g, 181, 20, (255, 240, 170))


def globe(c, g, t, cx, cy, rr=300):
    d = ImageDraw.Draw(c)
    s = pop(t)[0]
    rr = rr * s
    d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(40, 120, 200))
    for k in range(-2, 3):
        e = rr * abs(math.cos(g * 0.8 + k * 0.6))
        d.ellipse([cx - e, cy - rr, cx + e, cy + rr], outline=(200, 230, 255), width=4)
        y = cy + k * rr / 3
        hw = math.sqrt(max(0, rr * rr - (y - cy) ** 2))
        d.line([(cx - hw, y), (cx + hw, y)], fill=(200, 230, 255), width=4)
    d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=WHITE, width=8)


# ---------- scenes ----------
def s_hook(c, t, g):
    c.paste(NIGHT_BG); spotlights(c, g, ((255, 220, 150), (255, 190, 120), (220, 200, 255)))
    lt = t + 0.3  # mute-proof: hook on frame 0
    punch(c, "h1", "ASLAN =", 560, 120, lt, color=WHITE, stroke=12)
    punch(c, "h1b", "MERYL STREEP", 700, 120, lt, color=GOLD, stroke=12)
    lion(c, g, W / 2, 1110, 1.0, lt)


def s_split(c, t, g):
    c.paste(NIGHT_BG); spotlights(c, g, ((255, 220, 150), (255, 190, 120), (220, 200, 255)))
    punch(c, "sp1", "FANS CAN'T AGREE", 580, 90, t, color=WHITE, stroke=12)
    lion(c, g, W / 2, 1110, 0.8, 1.0)
    floaty(c, E_THUP.resize((200, 200)), W / 2 - 330, 1120, g, 1, t)
    floaty(c, E_THDN.resize((200, 200)), W / 2 + 330, 1120, g, 2, t - 0.15)


def s_neeson(c, t, g):
    c.paste(SNOW_BG); sparkle(c, g, 182, 60, (240, 250, 255))
    punch(c, "ne1", "LIAM NEESON", 580, 120, t, color=WHITE, stroke=12)
    label(c, "THE OLD VOICE OF ASLAN", 720, 54, GOLD, t - 0.1)
    lion(c, g, W / 2, 1120, 0.85, t - 0.1, (200, 170, 110))


def s_three(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, (170, 200, 255), 22)
    punch(c, "th1", "ALL 3 MOVIES", 580, 120, t, color=WHITE, stroke=12)
    for i, yr in enumerate(["2005", "2008", "2010"]):
        x = W / 2 + (i - 1) * 300
        paste_center(c, disc([(240, 200, 70), (120, 220, 255), (255, 140, 160)][i], 260).rotate(
            -g * 90 % 360, resample=Image.BICUBIC), x, 1000, *pop(t - 0.15 * i))
        paste_center(c, T(("yr", yr), yr, 70, fill=WHITE, stroke=8), x, 1220, *pop(t - 0.15 * i))


def s_trailer(c, t, g):
    c.paste(INK_BG); spotlights(c, g, ((255, 230, 150), (150, 230, 255), (255, 170, 200)))
    punch(c, "tr1", "NEW TRAILER", 580, 120, t, color=WHITE, stroke=12)
    screen(c, g, t)
    floaty(c, E_POP.resize((180, 180)), W / 2 + 330, 1350, g, 3, t - 0.2, 10)


def s_first(c, t, g):
    c.paste(PURPLE_BG); grid_bg(c, g, (220, 190, 255), 22)
    punch(c, "fi1", "FIRST TIME", 580, 130, t, color=GOLD, stroke=12)
    label(c, "WE HEAR HER ASLAN", 720, 56, WHITE, t - 0.1)
    waves(c, g, W / 2, 1100)
    floaty(c, E_EAR.resize((240, 240)), W / 2, 1100, g, 4, t - 0.1, 8)


def s_internet(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (200, 200, 220), 22)
    punch(c, "in1", "THE INTERNET SPLIT", 580, 84, t, color=WHITE, stroke=12)
    screen(c, g, t, crack=ease(t / 0.4))


def s_den(c, t, g):
    c.paste(ORANGE_BG); grid_bg(c, g, (255, 220, 170), 22)
    punch(c, "dn1", "DEN OF GEEK:", 580, 110, t, color=WHITE, stroke=12)
    scale(c, g, t)


def s_misfire(c, t, g):
    c.paste(GREEN_BG); grid_bg(c, g, (200, 255, 210), 22)
    punch(c, "mf1", "WORLD OF REEL:", 580, 100, t, color=WHITE, stroke=12)
    punch(c, "mf2", "\"MAJOR MISFIRE\"", 720, 90, t - 0.15, color=GOLD, stroke=12)
    target(c, g, t, 1080)


def s_obsessed(c, t, g):
    c.paste(ROSE_BG)
    hearts(c, g, t)
    punch(c, "ob1", "OTHER FANS:", 580, 110, t, color=WHITE, stroke=12)
    paste_center(c, stamp("OBSESSED", 150, (255, 235, 150), -6), W / 2, 1000, *pop(t - 0.1, 0.15))


def s_captive(c, t, g):
    c.paste(MAGENTA_BG); sparkle(c, g, 183, 60, (255, 220, 250))
    punch(c, "cp1", "\"INSTANTLY", 820, 130, t, color=WHITE, stroke=12)
    punch(c, "cp2", "CAPTIVATING\"", 990, 120, t - 0.1, color=GOLD, stroke=12)
    floaty(c, E_SPARK.resize((200, 200)), W / 2, 1250, g, 5, t - 0.2, 10)


def s_book(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (180, 255, 240), 22)
    punch(c, "bk1", "THE MAGICIAN'S NEPHEW", 580, 66, t, color=WHITE, stroke=12)
    book(c, g, t)


def s_began(c, t, g):
    c.paste(GREEN_BG); sparkle(c, g, 184, 70, (230, 255, 200))
    punch(c, "bg1", "HOW NARNIA BEGAN", 580, 90, t, color=WHITE, stroke=12)
    lion(c, g, W / 2, 1090, 0.75, t)
    waves(c, g, W / 2, 1090, (255, 240, 170), 4)


def s_gerwig(c, t, g):
    c.paste(ROSE_BG); grid_bg(c, g, (255, 200, 230), 22)
    punch(c, "gw1", "GRETA GERWIG", 580, 120, t, color=WHITE, stroke=12)
    label(c, "THE BARBIE DIRECTOR", 720, 58, GOLD, t - 0.1)
    d = ImageDraw.Draw(c)
    k = ease((t - 0.1) / 0.4)
    d.rounded_rectangle([W / 2 - 300, 1000 - 200 * k, W / 2 + 300, 1000 + 200 * k], 40, fill=(255, 120, 190))
    if k > 0.9:
        paste_center(c, T("dir", "DIRECTED BY", 80, fill=WHITE, stroke=8), W / 2, 1000)


def s_feb(c, t, g):
    c.paste(SKY_BG); sparkle(c, g, 185, 50, (200, 230, 255))
    punch(c, "fb1", "IN CINEMAS", 580, 120, t, color=WHITE, stroke=12)
    paste_center(c, calendar("FEB 2027", "12"), W / 2, 1060, *pop(t - 0.05))


def s_global(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, (170, 200, 255), 22)
    punch(c, "gl1", "NETFLIX'S 1ST EVER", 560, 84, t, color=WHITE, stroke=12)
    punch(c, "gl2", "GLOBAL WIDE RELEASE", 680, 76, t - 0.1, color=GOLD, stroke=12)
    globe(c, g, t - 0.1, W / 2, 1080)


def s_q(c, t, g):
    c.paste(NIGHT_BG); spotlights(c, g, ((255, 220, 150), (255, 190, 120), (220, 200, 255)))
    punch(c, "q1", "MERYL'S ASLAN:", 580, 110, t, color=WHITE, stroke=12)
    punch(c, "q2", "W OR L?", 740, 150, t - 0.05, color=GOLD, stroke=12)
    lion(c, g, W / 2, 1150, 0.7, t - 0.1)


def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun48", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


# CUT arm (48 mod 4 = 0): hard scene change at ST[1].
B = [0.0, at(0, 3), ST[1], at(1, 3), ST[2], at(2, 2), at(2, 4), ST[3], ST[4], ST[5], at(5, 3), ST[6], at(6, 2),
     at(6, 4), ST[7], at(7, 2), ST[8], ST[9], DUR + 0.1]
FNS = [s_hook, s_split, s_neeson, s_three, s_trailer, s_first, punch_in(s_internet), s_den, s_misfire, s_obsessed,
       s_captive, s_book, s_began, s_gerwig, s_feb, s_global, s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (at(0, 3) + 0.05, ST[1] - 0.1, "c1", "FULL TRAILER: DEC 15, 2026", None),
    (at(1, 3) + 0.05, ST[2] - 0.1, "c2", "2005, 2008 + 2010", None),
    (ST[3] + 0.05, ST[4] - 0.1, "c3", "FROM A CRITIC'S REVIEW", None),
    (ST[5] + 0.05, ST[6] - 0.1, "c4", "FAN REACTIONS ONLINE", None),
    (ST[6] + 0.05, at(6, 2) - 0.1, "c5", "C.S. LEWIS BOOK, 1955", None),
    (at(7, 2) + 0.05, ST[8] - 0.1, "c6", "THEN NETFLIX: APRIL 2", None),
]
r.TEASE = (ST[1], ST[3], "DO FANS LIKE IT?")
assert r.TEASE[1] - r.TEASE[0] <= 25
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s048_{s}.png")
        sys.exit(0)
    out = sys.argv[1]
    t0 = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
    t1 = float(sys.argv[3]) if len(sys.argv) > 3 else DUR
    n = int(round((t1 - t0) * FPS))
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-ss", str(t0), "-t", str(t1 - t0), "-i", AUDIO,
           "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-maxrate", "10M",
           "-bufsize", "20M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
           "-movflags", "+faststart", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(r.frame(t0 + i / FPS).tobytes())
        if i % 300 == 0:
            print(f"frame {i}/{n}", file=sys.stderr)
    p.stdin.close()
    sys.exit(p.wait())
