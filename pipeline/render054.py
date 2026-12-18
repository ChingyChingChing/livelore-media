"""Live Lore Short 054 (Coyote vs. Acme: the finished Looney Tunes movie Warner Bros. shelved in Nov 2023 for a tax
write-off; Ketchup Entertainment reportedly paid ~$50M for it; in cinemas Aug 2026 (~96% on Rotten Tomatoes,
reportedly the best-reviewed Looney Tunes movie); streaming on Paramount+ from Dec 18 2026, and Paramount Skydance
closed its takeover of Warner Bros. Discovery in Oct 2026.) Reuses render.py and helper art from render033.py.
Usage: python3 render054.py OUT.mp4 [start end] | python3 render054.py stills t1 t2 ...
All visuals drawn in code: a desert with a dirt mound and a generic film reel, a score bar, a courtroom with a scale
and exploding gadgets (emoji), a shelf with a film can, a money counter, a cinema marquee, a generic TV, two plain
company blocks. No film footage, posters, logos (no Warner, Paramount, Looney Tunes or Acme marks), characters or
photos; names are plain text only.
Music: none (strategy.md: no music from Short 46). Tease bar on. Opening cut test: 54 mod 4 = 2 -> CONTINUOUS
(sentences 1 and 2 share one scene; first cut at ST[2]). Voice: bm_george 1.26 (speed test: mod 4 = 2 -> 1.26).
"""

import json, math, random, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, label, punch, paste_center, T, gradient
from render033 import (emoji, stamp, pop, punch_in, sparkle, grid_bg, spotlights, counter, meter, marquee, RED, DARK,
                       INK_BG, GOLD_BG, NIGHT_BG, TEAL_BG, COBALT_BG, MAGENTA_BG)

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments054.json"))
ST = [s[0] for s in SEG]
DESERT_BG = gradient((235, 140, 60), (90, 30, 20))
CANYON_BG = gradient((200, 90, 50), (40, 12, 10))
COURT_BG = gradient((90, 60, 40), (14, 8, 4))
DUST_BG = gradient((90, 90, 100), (14, 14, 18))
KETCHUP_BG = gradient((170, 20, 20), (20, 2, 2))
GREEN = (60, 200, 110)
E_BOMB, E_FIRE, E_SCALE, E_STAR, E_POP, E_TRASH, E_MONEY, E_TOMATO, E_GHOST, E_COOK, E_SHOVEL, E_BOOM = (
    emoji(ch, 150) for ch in ["💣", "🔥", "⚖️", "⭐", "🍿", "🗑️", "💸", "🍅", "👻", "🍳", "🪏", "💥"])


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


def floaty(c, im, x, y, g, k, t, amp=14):
    paste_center(c, im, x + amp * math.sin(g * 3 + k), y + amp * math.cos(g * 2.5 + k * 1.3), *pop(t))


def reel(size=360, spin=0.0, col=(225, 225, 235)):
    """Generic film reel."""
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c0 = size / 2
    d.ellipse([4, 4, size - 4, size - 4], fill=col + (255,), outline=(60, 60, 70, 255), width=8)
    for k in range(5):
        a = spin + k * 2 * math.pi / 5
        x, y = c0 + size * 0.27 * math.cos(a), c0 + size * 0.27 * math.sin(a)
        rr = size * 0.11
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(40, 40, 50, 255))
    d.ellipse([c0 - 22, c0 - 22, c0 + 22, c0 + 22], fill=(40, 40, 50, 255))
    return im


def cactus(c, x, base, h=300, col=(40, 120, 60)):
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([x - 30, base - h, x + 30, base], 30, fill=col)
    d.rounded_rectangle([x - 110, base - h * 0.65, x - 60, base - h * 0.3], 25, fill=col)
    d.rectangle([x - 85, base - h * 0.38, x - 25, base - h * 0.3], fill=col)
    d.rounded_rectangle([x + 60, base - h * 0.8, x + 110, base - h * 0.45], 25, fill=col)
    d.rectangle([x + 25, base - h * 0.53, x + 85, base - h * 0.45], fill=col)


def mesa(c, g):
    d = ImageDraw.Draw(c)
    d.polygon([(0, 1200), (160, 980), (420, 980), (520, 1200)], fill=(150, 60, 35))
    d.polygon([(620, 1200), (760, 1040), (1000, 1040), (1080, 1200)], fill=(170, 75, 40))
    d.rectangle([0, 1200, W, H], fill=(190, 110, 60))
    cy = 380 + 10 * math.sin(g)
    d.ellipse([W - 260, cy - 70, W - 120, cy + 70], fill=(255, 240, 190))


def s_open(c, t, g):
    """CONTINUOUS opening (54 mod 4 = 2): sentences 1 and 2 share this desert scene; only words and props change."""
    lt = t + 0.3  # hook on frame 0 (mute-proof)
    s1 = ST[1]
    k = 1.0 + 0.05 * ease((t - s1) / 5.0) if t > s1 else 1.0  # slow push-in during sentence 2
    tmp = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    tmp.paste(DESERT_BG)
    mesa(tmp, g)
    cactus(tmp, 150, 1330, 280)
    cactus(tmp, W - 140, 1300, 220)
    d = ImageDraw.Draw(tmp)
    back = at(0, 3)  # "AND IT JUST CAME BACK"
    if t < back:  # reel sinking into a dirt mound
        sink = ease(t / max(back - 0.2, 0.5))
        rl = reel(360, g * 0.6)
        paste_center(tmp, rl, W / 2, 1060 + 170 * sink)
        d.ellipse([W / 2 - 330, 1180, W / 2 + 330, 1330], fill=(140, 80, 40))
        paste_center(tmp, E_SHOVEL.resize((190, 190)), W / 2 + 290, 1130, 1.0)
    else:  # reel bursts back out, spinning
        lt2 = t - back
        d.ellipse([W / 2 - 330, 1180, W / 2 + 330, 1330], fill=(140, 80, 40))
        y = 1230 - 260 * ease(lt2 / 0.35) + 12 * math.sin(g * 4)
        paste_center(tmp, reel(380, g * 4), W / 2, y)
        if lt2 > 0.15:
            paste_center(tmp, E_BOOM.resize((180, 180)), W / 2 - 300, 1140, *pop(lt2 - 0.15, 0.15))
            paste_center(tmp, E_GHOST.resize((170, 170)), W / 2 + 300, 1050 + 15 * math.sin(g * 3), *pop(lt2 - 0.3))
        if t > s1:
            for i in range(5):  # stars rising around the reel in sentence 2
                st = t - s1 - 0.6 - 0.15 * i
                if st > 0:
                    a = i * 2 * math.pi / 5 + g * 0.8
                    paste_center(tmp, E_STAR.resize((90, 90)), W / 2 + 330 * math.cos(a), 960 + 120 * math.sin(a),
                                 *pop(st, 0.15))
    if k > 1.0:
        big = tmp.resize((int(W * k), int(H * k)), Image.BILINEAR)
        ox, oy = (big.width - W) // 2, (big.height - H) // 2
        tmp = big.crop((ox, oy, ox + W, oy + H))
    c.paste(tmp)
    if t < s1:
        punch(c, "h1", "WARNER BROS.", 560, 120, lt, color=WHITE, stroke=12)
        if t < back:
            punch(c, "h2", "BURIED LOONEY TUNES", 690, 76, lt - 0.05, color=(255, 210, 120), stroke=12)
        else:
            punch(c, "h3", "IT CAME BACK", 690, 110, t - back, color=GOLD, stroke=12)
    else:
        lt3 = t - s1
        sc = at(1, 2)
        if t < sc:
            punch(c, "o1", "CRITICS GAVE IT", 600, 96, lt3, color=WHITE, stroke=12)
        else:
            n = int(round(96 * ease((t - sc) / 0.8)))
            paste_center(c, T(("pct", n), f"{n}%", 190, fill=GOLD, stroke=12), W / 2, 600)
            if t > at(1, 4):
                punch(c, "o2", "BEST LOONEY TUNES SCORE", 760, 60, t - at(1, 4), color=WHITE, stroke=10)


def s_court(c, t, g):
    c.paste(COURT_BG); grid_bg(c, g, (255, 210, 150), 16)
    punch(c, "ct1", "COYOTE VS. ACME", 560, 92, t, color=GOLD, stroke=12)
    floaty(c, E_SCALE.resize((300, 300)), W / 2, 1020, g, 1, t - 0.15, 8)
    paste_center(c, T("sues", "A COYOTE SUES", 76, fill=WHITE, stroke=8), W / 2, 720, alpha=ease((t - 0.5) / 0.2))


def s_gadgets(c, t, g):
    c.paste(CANYON_BG); sparkle(c, g, 54, 26, (255, 220, 160))
    punch(c, "gd1", "EVERY GADGET", 560, 100, t, color=WHITE, stroke=12)
    punch(c, "gd2", "BLEW UP", 700, 140, t - 0.05, color=(255, 140, 90), stroke=12)
    for i, (e, x, y) in enumerate([(E_BOMB, 260, 1000), (E_BOOM, W / 2, 1180), (E_FIRE, W - 260, 1000)]):
        floaty(c, e.resize((220, 220)), x, y, g, i, t - 0.2 - 0.2 * i, 12)


def film_can(w=420):
    im = Image.new("RGBA", (w, int(w * 0.42)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([0, 0, w - 1, im.height - 1], fill=(150, 155, 165, 255), outline=(70, 72, 80, 255), width=8)
    d.ellipse([w * 0.3, im.height * 0.3, w * 0.7, im.height * 0.7], fill=(90, 92, 100, 255))
    return im


def s_shelved(c, t, g):
    c.paste(DUST_BG)
    d = ImageDraw.Draw(c)
    for y in (980, 1280):
        d.rectangle([90, y, W - 90, y + 26], fill=(120, 80, 50))
    for i in range(6):  # dusty boxes on the shelves
        d.rectangle([130 + i * 140, 1160, 240 + i * 140, 1280], fill=(110, 100, 90))
    drop = ease(t / 0.5)
    paste_center(c, film_can(380), W / 2, 760 + 160 * drop)
    punch(c, "sv1", "SHELVED", 560, 150, t, color=WHITE, stroke=12)
    paste_center(c, T("y23", "2023", 120, fill=GOLD, stroke=10), W / 2, 700, alpha=ease((t - 0.3) / 0.2))


def s_writeoff(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (255, 130, 130), 20)
    punch(c, "wo1", "TAX WRITE-OFF", 580, 96, t, color=(255, 130, 130), stroke=12)
    paste_center(c, film_can(380), W / 2 - 160, 1060)
    floaty(c, E_TRASH.resize((260, 260)), W / 2 + 200, 1060, g, 2, t - 0.1, 8)
    if t > 0.5:
        paste_center(c, stamp("BUT IT WAS DONE", 76, GOLD, -8), W / 2, 820, *pop(t - 0.5, 0.15))


def s_ketchup(c, t, g):
    c.paste(KETCHUP_BG); sparkle(c, g, 55, 30, (255, 200, 200))
    punch(c, "kc1", "KETCHUP ENT.", 560, 120, t, color=WHITE, stroke=12)
    floaty(c, E_TOMATO.resize((280, 280)), W / 2, 1050, g, 1, t - 0.15, 10)
    paste_center(c, T("indie", "INDIE STUDIO", 70, fill=GOLD, stroke=8), W / 2, 1300, alpha=ease((t - 0.4) / 0.2))


def s_money(c, t, g):
    c.paste(GOLD_BG); spotlights(c, g, ((255, 230, 150), (255, 200, 120), (255, 255, 200)))
    punch(c, "mn1", "REPORTEDLY PAID", 560, 96, t, color=WHITE, stroke=12)
    counter(c, t - 0.1, 50, 760, 200, GOLD, 0.9, 0)
    for i in range(6):
        rnd = random.Random(i)
        y = 900 + ((g * 300 + rnd.randint(0, 500)) % 500)
        paste_center(c, E_MONEY.resize((110, 110)), 140 + i * 160, y, 1.0, 0.9)
    paste_center(c, reel(260, g * 2), W / 2, 1160, *pop(t - 0.4))


def tv(c, g, cx=W / 2, cy=1080, w=820, h=480, text="PARAMOUNT+"):
    d = ImageDraw.Draw(c)
    d.rectangle([cx - 20, cy + h / 2, cx + 20, cy + h / 2 + 80], fill=(60, 60, 70))
    d.rounded_rectangle([cx - 180, cy + h / 2 + 70, cx + 180, cy + h / 2 + 100], 12, fill=(60, 60, 70))
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], 30, fill=(20, 20, 26), outline=(90, 90, 110),
                        width=10)
    d.rounded_rectangle([cx - w / 2 + 26, cy - h / 2 + 26, cx + w / 2 - 26, cy + h / 2 - 26], 18, fill=(20, 50, 130))
    for i in range(6):
        x = cx - w / 2 + 40 + ((g * 160 + i * 140) % (w - 80))
        d.rectangle([x, cy - h / 2 + 40, x + 40, cy + h / 2 - 40], fill=(30, 66, 150))
    paste_center(c, T(("tvt", text), text, 96, fill=WHITE, stroke=8), cx, cy - 60)
    s = 60 + 6 * math.sin(g * 5)
    d.ellipse([cx - s, cy + 90 - s, cx + s, cy + 90 + s], fill=(250, 250, 255))
    d.polygon([(cx - s * 0.3, cy + 90 - s * 0.45), (cx - s * 0.3, cy + 90 + s * 0.45), (cx + s * 0.5, cy + 90)],
              fill=(20, 50, 130))


def s_cinema(c, t, g):
    c.paste(NIGHT_BG); spotlights(c, g)
    punch(c, "cn1", "IN CINEMAS", 560, 120, t, color=WHITE, stroke=12)
    paste_center(c, marquee(g, text="AUGUST"), W / 2, 1020, *pop(t - 0.1))
    floaty(c, E_POP.resize((180, 180)), W / 2 + 330, 1300, g, 1, t - 0.3, 8)


def s_stream(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, (170, 200, 255), 22)
    punch(c, "sm1", "NOW STREAMING", 560, 96, t, color=GOLD, stroke=12)
    tmp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    tv(tmp, g, cy=1080)
    paste_center(c, tmp, W / 2, H / 2, *pop(t - 0.05))


def block(text, w, h, col):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 30, fill=col + (255,), outline=(255, 255, 255, 255), width=6)
    tx = r.text_img(text, 64 if w > 500 else 48, fill=WHITE, weight="Black")
    if tx.width > w - 40:
        tx = tx.resize((w - 40, int(tx.height * (w - 40) / tx.width)))
    im.alpha_composite(tx, ((w - tx.width) // 2, 30))
    return im


def s_owns(c, t, g):
    c.paste(MAGENTA_BG); spotlights(c, g, ((255, 230, 150), (255, 170, 220), (200, 180, 255)))
    punch(c, "ow1", "THE TWIST?", 560, 120, t, color=GOLD, stroke=12)
    paste_center(c, block("PARAMOUNT", 820, 560, (30, 70, 170)), W / 2, 1100, *pop(t - 0.1))
    k = ease((t - 0.8) / 0.6)
    y = 760 + 400 * k
    if t > 0.5:
        paste_center(c, block("WARNER BROS.", 420, 200, (110, 40, 120)), W / 2, y, 1.0 - 0.15 * k,
                     ease((t - 0.5) / 0.2))
    if t > 1.6:
        punch(c, "ow2", "NOW OWNS", 700, 80, t - 1.6, color=WHITE, stroke=10)


def s_irony(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (180, 255, 220), 22)
    punch(c, "ir1", "NEW BOSS STREAMS", 560, 80, t, color=WHITE, stroke=12)
    punch(c, "ir2", "WHAT WARNER TOSSED", 680, 74, t - 0.05, color=GOLD, stroke=12)
    paste_center(c, E_TRASH.resize((220, 220)), 230, 1120, *pop(t - 0.1))
    x = 230 + (W - 560) * ease((t - 0.4) / 0.8)
    yy = 1120 - 300 * math.sin(math.pi * min(max((t - 0.4) / 0.8, 0), 1))
    paste_center(c, reel(200, g * 5), x, yy, 1.0, ease((t - 0.3) / 0.1))
    tmp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    tv(tmp, g, cx=W / 2, cy=1080, w=820, h=480, text="")
    paste_center(c, tmp, W - 230, 1100 - (H / 2 - 1080) * 0.0 - 0, 0.38)


def s_q(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 57, 30, (255, 230, 160))
    punch(c, "q1", "WAS WARNER", 560, 120, t, color=WHITE, stroke=12)
    punch(c, "q2", "COOKED?", 700, 150, t - 0.05, color=GOLD, stroke=14)
    floaty(c, E_COOK.resize((260, 260)), W / 2 - 170, 1080, g, 1, t - 0.1, 10)
    floaty(c, E_FIRE.resize((220, 220)), W / 2 + 190, 1080, g, 2, t - 0.25, 10)


def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun54", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


# CONTINUOUS arm (54 mod 4 = 2): no scene boundary at ST[1]; first cut at ST[2].
B = [0.0, ST[2], at(2, 4), ST[3], at(3, 2), ST[4], at(4, 3), ST[5], at(5, 2), ST[6], at(6, 3), ST[7], ST[8],
     DUR + 0.1]
FNS = [s_open, s_court, punch_in(s_gadgets), s_shelved, punch_in(s_writeoff), s_ketchup, punch_in(s_money),
       s_cinema, punch_in(s_stream), s_owns, s_irony, s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (1.2, ST[1] - 0.1, "c1", "COYOTE VS. ACME (2026)", None),
    (at(1, 3) + 0.05, ST[2] - 0.1, "c2", "ROTTEN TOMATOES, SCORES CHANGE", None),
    (at(3, 2) + 0.05, ST[4] - 0.1, "c3", "SHELVED NOV 2023, PER AP", None),
    (at(4, 3) + 0.05, ST[5] - 0.1, "c4", "REPORTED FIGURE, NOT OFFICIAL", None),
    (at(5, 2) + 0.05, ST[6] - 0.1, "c5", "PARAMOUNT+ FROM DEC 18", None),
    (ST[6] + 1.2, at(6, 3) - 0.1, "c6", "DEAL CLOSED OCT 2026", None),
]
r.TEASE = (ST[1], ST[5], "WHERE DID IT END UP?")
assert r.TEASE[1] - r.TEASE[0] <= 25
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s054_{s}.png")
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
