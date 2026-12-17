"""Live Lore Short 051 (GTA 6 sales: tracker Alinea Analytics estimates ~60M copies in 21 days (reported Dec 10-12
2026; consoles only, PS5 + Xbox Series X|S, no PC version yet); per Alinea, GTA 5 needed 869 days to reach 60M.
Take-Two's official figures (Nov 20 2026): 32.5M units sold before release and $3.79B through the end of launch day
(Nov 19), "the biggest entertainment launch in history". Google Year in Search 2026 (Dec 9): GTA 6 most-searched game.)
Reuses render.py and helper art from render033.py / render042.py. Usage: python3 render051.py OUT.mp4 [start end]
| python3 render051.py stills t1 t2 ...
All visuals drawn in code: synthwave sun, palm trees, neon skyline, counters, bars, boxes, coins, generic consoles,
search bar, trophy. No game footage, trailer frames, cover art, logos or photos; names are plain text only.
Music: none (strategy.md: no music from Short 46). Tease bar on. Opening cut test: 51 mod 4 = 3 -> CUT at ST[1].
Voice: bm_george 1.26 (strategy.md speed test: odd Short).
"""

import json, math, random, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, label, punch, paste_center, T, gradient
from render033 import (emoji, stamp, pop, punch_in, sparkle, grid_bg, spotlights, calendar, console_box, gamepad,
                       hbars, retro_city, RED, DARK, INK_BG, GOLD_BG, NIGHT_BG, TEAL_BG, COBALT_BG, MAGENTA_BG)

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments051.json"))
ST = [s[0] for s in SEG]
SUNSET_BG = gradient((120, 30, 120), (255, 120, 80))
PURPLE_BG = gradient((90, 40, 140), (8, 3, 14))
GREEN_BG = gradient((30, 120, 80), (3, 12, 6))
ORANGE_BG = gradient((200, 100, 30), (24, 8, 2))
PINK, CYAN = (255, 80, 170), (80, 220, 255)
E_FIRE, E_EYES, E_TROPHY, E_MONEY, E_CHART, E_MAG, E_NO = (emoji(ch, 150) for ch in
                                                        ["🔥", "👀", "🏆", "💰", "📈", "🔍", "🚫"])


def floaty(c, im, x, y, g, k, t, amp=14):
    paste_center(c, im, x + amp * math.sin(g * 3 + k), y + amp * math.cos(g * 2.5 + k * 1.3), *pop(t))


def synth_sun(c, g, cy=1050, rr=330):
    """Striped retro sun over a scrolling neon grid floor, drawn in code."""
    sun = Image.new("RGBA", (rr * 2, rr * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(sun)
    for y in range(rr * 2):
        k = y / (rr * 2)
        col = (255, int(220 - 140 * k), int(80 + 60 * k), 255)
        d.line([(0, y), (rr * 2, y)], fill=col)
    mask = Image.new("L", (rr * 2, rr * 2), 0)
    md = ImageDraw.Draw(mask)
    md.ellipse([0, 0, rr * 2, rr * 2], fill=255)
    for i in range(6):
        y = int(rr * 1.0 + i * 48 + (g * 30) % 48)
        md.rectangle([0, y, rr * 2, y + 8 + i * 3], fill=0)
    sun.putalpha(mask)
    c.alpha_composite(sun, (int(W / 2 - rr), int(cy - rr)))
    d = ImageDraw.Draw(c)
    hz = cy + rr * 0.55
    d.rectangle([0, hz, W, H], fill=(25, 5, 40))
    for i in range(-12, 13):
        d.line([(W / 2 + i * 40, hz), (W / 2 + i * 260, H)], fill=PINK, width=3)
    for j in range(10):
        y = hz + ((j + (g * 1.5) % 1) ** 2) * 12
        if y < H:
            d.line([(0, y), (W, y)], fill=PINK, width=3)


def palm(c, x, base, h, g, flip=1, col=(20, 6, 30)):
    d = ImageDraw.Draw(c)
    top = (x + flip * 60, base - h)
    d.line([(x, base), (x + flip * 30, base - h / 2), top], fill=col, width=26, joint="curve")
    sway = 0.12 * math.sin(g * 1.6 + x)
    for k in range(7):
        a = -math.pi / 2 + (k - 3) * 0.5 + sway
        L = 210
        ex, ey = top[0] + L * math.cos(a) * 1.3, top[1] + L * math.sin(a) + 120 * abs(math.cos(a))
        mx, my = (top[0] + ex) / 2, (top[1] + ey) / 2 - 50
        d.line([top, (mx, my), (ex, ey)], fill=col, width=22, joint="curve")


def boxes(c, g, t, n=14, cy=1140):
    d = ImageDraw.Draw(c)
    for i in range(n):
        row, col = divmod(i, 5)
        bt = t - 0.05 * i
        if bt <= 0:
            continue
        x = W / 2 + (col - 2) * 170
        y = cy + 160 - row * 150 - 400 * (1 - ease(bt / 0.3))
        d.rounded_rectangle([x - 70, y - 65, x + 70, y + 65], 14, fill=(30, 30, 40), outline=GOLD, width=6)
        d.line([(x - 40, y), (x + 40, y)], fill=PINK, width=8)


def coins(c, g, t):
    for i in range(16):
        rnd = random.Random(i)
        x = rnd.randint(80, W - 80)
        y = 780 + ((g * (420 + rnd.randint(0, 200)) + rnd.randint(0, 900)) % 700)
        if y > 1340:
            continue
        d = ImageDraw.Draw(c)
        w = 70 * abs(math.cos(g * 4 + i))
        d.ellipse([x - w, y - 70, x + w, y + 70], fill=GOLD, outline=(160, 110, 10), width=6)


def trend_line(c, g, t, cy=1100):
    d = ImageDraw.Draw(c)
    x0, x1, y0 = 140, W - 140, cy + 240
    d.line([(x0, y0), (x1, y0)], fill=WHITE, width=6)
    d.line([(x0, y0), (x0, cy - 280)], fill=WHITE, width=6)
    pts = [(0, 0), (0.25, 0.45), (0.5, 0.72), (0.75, 0.86), (1.0, 0.95)]
    k = ease(t / 0.8)
    path = [(x0 + (x1 - x0) * px, y0 - 480 * py) for px, py in pts if px <= k + 1e-6]
    if len(path) > 1:
        d.line(path, fill=CYAN, width=14, joint="curve")
    for i, (px, py) in enumerate(pts[1:], 1):
        if px <= k + 1e-6:
            x, y = x0 + (x1 - x0) * px, y0 - 480 * py
            d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=GOLD)
    for i, lab in enumerate(["45M", "53M", "60M"]):
        px = [0.25, 0.5, 1.0][i]
        if px <= k + 1e-6:
            py = [0.45, 0.72, 0.95][i]
            paste_center(c, T(("tl", lab), lab, 54, fill=WHITE, stroke=6), x0 + (x1 - x0) * px - 20, y0 - 480 * py - 60)


def search_bar(c, g, t, cy=1040, text="GTA 6"):
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([90, cy - 90, W - 90, cy + 90], 90, fill=(250, 250, 252), outline=CYAN, width=8)
    n = int(len(text) * min(1, max(0, t / 0.6)))
    s = text[:n] + ("|" if (g * 2) % 1 < 0.5 else "")
    tx = T(("sb", s), s, 90, fill=DARK)
    c.alpha_composite(tx, (200, int(cy - tx.height / 2)))
    paste_center(c, E_MAG.resize((110, 110)), W - 190, cy)


def pc_monitor(w=420):
    im = Image.new("RGBA", (w, int(w * 0.85)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    h = int(w * 0.62)
    d.rounded_rectangle([0, 0, w, h], 20, fill=(40, 42, 52), outline=WHITE, width=8)
    d.rectangle([20, 20, w - 20, h - 20], fill=(30, 80, 160))
    d.rectangle([w / 2 - 20, h, w / 2 + 20, h + 60], fill=(200, 200, 210))
    d.rounded_rectangle([w / 2 - 110, h + 55, w / 2 + 110, h + 80], 10, fill=(200, 200, 210))
    tx = r.text_img("PC", 110, fill=WHITE, weight="Black")
    im.alpha_composite(tx, (int((w - tx.width) / 2), int((h - tx.height) / 2)))
    return im


# ---------- scenes ----------
def s_hook(c, t, g):
    c.paste(SUNSET_BG); synth_sun(c, g)
    palm(c, 110, 1500, 430, g, 1); palm(c, W - 110, 1500, 390, g, -1)
    lt = t + 0.3  # mute-proof: hook on frame 0
    punch(c, "h1", "GTA 6:", 520, 120, lt, color=WHITE, stroke=12)
    punch(c, "h2", "60 MILLION", 680, 150, lt, color=GOLD, stroke=14)
    punch(c, "h3", "IN 3 WEEKS?", 830, 100, lt - 0.1, color=WHITE, stroke=12)


def s_yes(c, t, g):
    c.paste(SUNSET_BG); synth_sun(c, g, 1150, 280)
    palm(c, 110, 1500, 430, g, 1); palm(c, W - 110, 1500, 390, g, -1)
    punch(c, "y1", "ANALYSTS SAY:", 580, 100, t, color=WHITE, stroke=12)
    paste_center(c, stamp("YES", 200, (255, 235, 150), -8), W / 2, 860, *pop(t - 0.1, 0.15))


def s_gta5(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, (170, 200, 255), 30)
    punch(c, "g5", "GTA 5 NEEDED", 580, 110, t, color=WHITE, stroke=12)
    for i in range(4):  # flipping calendar pages
        k = ((g * 3 + i * 0.25) % 1)
        paste_center(c, calendar("DAY", str(int(1 + (g * 160 + i * 40) % 869))).resize((440, 440)),
                     W / 2 + (i - 1.5) * 40, 1080 - i * 10, alpha=0.4 + 0.6 * (i == 3))


def s_869(c, t, g):
    c.paste(INK_BG); spotlights(c, g, ((255, 230, 150), (150, 230, 255), (255, 170, 200)))
    v = int(869 * ease(t / 0.8))
    paste_center(c, T(("n869", v), str(v), 300, fill=GOLD, stroke=14), W / 2, 930)
    punch(c, "d869", "DAYS", 1150, 140, t - 0.1, color=WHITE, stroke=12)


def s_race(c, t, g):
    c.paste(PURPLE_BG); grid_bg(c, g, (220, 190, 255), 22)
    punch(c, "rc1", "TIME TO 60 MILLION", 580, 84, t, color=WHITE, stroke=12)
    hbars(c, t, [("GTA 5", 869, (120, 140, 170), "869 DAYS"), ("GTA 6", 21, GOLD, "21 DAYS")], top=860, row=240)
    if t > 1.2:
        paste_center(c, stamp("~2.5 YEARS VS 3 WEEKS", 64, (255, 235, 150), -4), W / 2, 1310, *pop(t - 1.2, 0.15))


def s_official(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (180, 255, 240), 22)
    punch(c, "of1", "TAKE-TWO'S", 580, 110, t, color=WHITE, stroke=12)
    punch(c, "of2", "OFFICIAL COUNT", 720, 100, t - 0.1, color=GOLD, stroke=12)
    paste_center(c, stamp("OFFICIAL", 150, (255, 235, 150), -8), W / 2, 1080, *pop(t - 0.2, 0.15))


def s_preorder(c, t, g):
    c.paste(NIGHT_BG); sparkle(c, g, 511, 40, (255, 220, 160))
    punch(c, "pr1", "32.5 MILLION", 580, 130, t, color=GOLD, stroke=12)
    label(c, "SOLD BEFORE LAUNCH DAY", 720, 56, WHITE, t - 0.1)
    boxes(c, g, t)


def s_money(c, t, g):
    c.paste(GOLD_BG); coins(c, g, t)
    punch(c, "mn1", "$3.79 BILLION", 600, 130, t, color=GOLD, stroke=14)
    floaty(c, E_MONEY.resize((260, 260)), W / 2, 1000, g, 1, t - 0.1)


def s_day1(c, t, g):
    c.paste(ORANGE_BG); grid_bg(c, g, (255, 220, 170), 22)
    punch(c, "dy1", "BY END OF DAY 1", 580, 100, t, color=WHITE, stroke=12)
    paste_center(c, calendar("NOV 2026", "19"), W / 2, 1060, *pop(t - 0.05))


def s_estimate(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (120, 200, 255), 26)
    punch(c, "es1", "AN ESTIMATE", 580, 120, t, color=WHITE, stroke=12)
    trend_line(c, g, t, 1060)


def s_consoles(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, (170, 200, 255), 22)
    punch(c, "cs1", "CONSOLES ONLY", 580, 110, t, color=WHITE, stroke=12)
    paste_center(c, console_box("PS5", 300, 190), W / 2 - 200, 860, *pop(t - 0.05))
    paste_center(c, console_box("XBOX", 300, 190, acc=(80, 200, 90)), W / 2 + 200, 860, *pop(t - 0.15))
    paste_center(c, pc_monitor(380), W / 2, 1180, *pop(t - 0.25))
    if t > 0.45:
        paste_center(c, E_NO.resize((300, 300)), W / 2, 1150, *pop(t - 0.45, 0.15))


def s_search(c, t, g):
    c.paste(GREEN_BG); sparkle(c, g, 512, 40, (220, 255, 220))
    punch(c, "se1", "GOOGLE 2026", 580, 120, t, color=WHITE, stroke=12)
    search_bar(c, g, t, 1040)


def s_most(c, t, g):
    c.paste(MAGENTA_BG); spotlights(c, g, ((255, 230, 150), (255, 170, 220), (200, 180, 255)))
    punch(c, "ms1", "MOST SEARCHED", 580, 110, t, color=WHITE, stroke=12)
    punch(c, "ms2", "GAME OF 2026", 720, 100, t - 0.1, color=GOLD, stroke=12)
    floaty(c, E_TROPHY.resize((320, 320)), W / 2, 1100, g, 2, t - 0.15, 10)


def s_vice(c, t, g):
    c.paste(SUNSET_BG); synth_sun(c, g, 1000, 300)
    retro_city(c, g, (30, 8, 45), 1330, 51)
    palm(c, 90, 1500, 420, g, 1); palm(c, W - 90, 1500, 380, g, -1)
    punch(c, "vc1", "EATING EVERY", 560, 110, t, color=WHITE, stroke=12)
    punch(c, "vc2", "RECORD", 700, 140, t - 0.1, color=GOLD, stroke=12)
    floaty(c, E_FIRE.resize((180, 180)), W / 2, 880, g, 3, t - 0.2, 10)


def s_q(c, t, g):
    c.paste(NIGHT_BG); spotlights(c, g, ((255, 220, 150), (150, 230, 255), (255, 170, 200)))
    punch(c, "q1", "PLAYING NOW", 580, 110, t, color=WHITE, stroke=12)
    punch(c, "q2", "OR WAITING?", 720, 110, t - 0.05, color=GOLD, stroke=12)
    paste_center(c, gamepad(420), W / 2 - 230, 1080, *pop(t - 0.1))
    paste_center(c, pc_monitor(340), W / 2 + 230, 1080, *pop(t - 0.2))
    paste_center(c, T("vs", "VS", 90, fill=WHITE, stroke=10), W / 2, 1080)


def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun51", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


# CUT arm (51 mod 4 = 3): hard scene change at ST[1].
B = [0.0, at(0, 5), ST[1], at(1, 3), ST[2], ST[3], at(3, 2), ST[4], at(4, 2), ST[5], at(5, 3), ST[6], at(6, 2),
     ST[7], ST[8], ST[9], DUR + 0.1]
FNS = [s_hook, s_yes, punch_in(s_gta5), s_869, s_race, s_official, s_preorder, s_money, s_day1, s_estimate,
       s_consoles, s_search, s_most, s_vice, s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (at(0, 5) + 0.05, ST[1] - 0.1, "c1", "PER TRACKER ALINEA ANALYTICS", None),
    (at(1, 3) + 0.05, ST[2] - 0.1, "c2", "GTA 5 CAME OUT IN 2013", None),
    (at(3, 2) + 0.05, ST[4] - 0.1, "c3", "TAKE-TWO, NOV 20, 2026", None),
    (ST[4] + 0.05, ST[5] - 0.1, "c4", "COMPANY FIGURE, LAUNCH DAY", None),
    (at(5, 3) + 0.05, ST[6] - 0.1, "c5", "PS5 + XBOX SERIES X|S", None),
    (ST[6] + 0.05, at(6, 2) - 0.1, "c6", "GOOGLE YEAR IN SEARCH", None),
]
r.TEASE = (ST[1], ST[3], "WHAT'S THE OFFICIAL COUNT?")
assert r.TEASE[1] - r.TEASE[0] <= 25
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s051_{s}.png")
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
