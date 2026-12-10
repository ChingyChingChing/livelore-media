"""Live Lore Short 038 (Netflix's Trinity, Dec 2026: Jed Mercurio's 7-episode thriller starring Richard Madden,
released Dec 1 2026, No. 1 on Netflix's English TV list for Nov 30-Dec 6 with 13.5M views / 59.6M hours, Top 10 in 90
countries and No. 1 in 74, despite Rotten Tomatoes critic and audience scores in the 20s (as of ~Dec 9); reportedly the
worst-reviewed TV show of Madden's career.)
Reuses render.py and the helper art from render033.py. Usage: python3 render038.py OUT.mp4 [start end]
| python3 render038.py stills t1 t2 ...
All visuals drawn in code: a #1 badge, score meters, a dot world map, episode tiles, bars, counters, generic emoji.
No photos, footage, posters, logos or likenesses; names are plain text.
Music: lofi from music.py (strategy.md music test: 38 mod 4 is 2). Tease bar on (house style from Short 034).
Voice: bm_george 1.18 (strategy.md speed test: even Short).
"""

import json, math, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, label, punch, paste_center, T, gradient
from render033 import (emoji, stamp, pop, punch_in, sparkle, grid_bg, spotlights, RED, DARK,
                       INK_BG, GOLD_BG, NIGHT_BG, TEAL_BG, COBALT_BG, MAGENTA_BG, STAGE_BG, NOIR_BG)

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments038.json"))
ST = [s[0] for s in SEG]
RED_BG = gradient((140, 16, 24), (14, 2, 4))
PLUM_BG = gradient((70, 20, 110), (6, 2, 12))
E_GLOBE, E_DOWN, E_SPY, E_POP, E_TV, E_HOUR, E_EYES, E_SCALE, E_FIRE, E_CHART, E_THUMB = (
    emoji(ch, 150) for ch in ["🌍", "👎", "🕵️", "🍿", "📺", "⏳", "👀", "⚖️", "🔥", "📉", "👍"])


def badge(c, t, cy=1130, size=420):
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([0, 0, size - 1, size - 1], fill=GOLD + (255,))
    d.ellipse([22, 22, size - 23, size - 23], outline=(120, 80, 10, 255), width=8)
    tx = T("b1_38", "#1", int(size * 0.48), fill=DARK)
    im.alpha_composite(tx, ((size - tx.width) // 2, (size - tx.height) // 2))
    s, a = pop(t)
    paste_center(c, im.rotate(6 * math.sin(t * 2), resample=Image.BICUBIC), W / 2, cy, s, a)


def meter(c, t, lab, val, y, col, maxw=760):
    d = ImageDraw.Draw(c)
    x0 = W / 2 - maxw / 2
    a = ease(t / 0.6)
    d.rounded_rectangle([x0, y, x0 + maxw, y + 90], 45, fill=(50, 50, 60, 255))
    d.rounded_rectangle([x0, y, x0 + max(90, maxw * val / 100 * a), y + 90], 45, fill=col + (255,))
    paste_center(c, T(("m38", lab), lab, 64, fill=WHITE, weight="Black"), W / 2, y - 60)
    paste_center(c, T(("mp38", lab), "100%", 44, fill=(150, 150, 165)), x0 + maxw - 70, y + 45)


def dots(c, t, g, n_lit=74, cy=1080):
    d = ImageDraw.Draw(c)
    cols, rows = 15, 7
    k = 0
    for row in range(rows):
        for col in range(cols):
            x = W / 2 - (cols - 1) * 30 + col * 60
            y = cy - (rows - 1) * 30 + row * 60
            lit = k < n_lit * ease(t / 0.9) and (k * 37 % 105) < 90
            r_ = 20 + (3 * math.sin(g * 5 + k) if lit else 0)
            d.ellipse([x - r_, y - r_, x + r_, y + r_], fill=(GOLD if lit else (60, 70, 90)) + (255,))
            k += 1


def num(c, t, val, cy, size, fmt, col=GOLD, d=1.0):
    v = val * ease(t / d)
    txt = fmt.format(v)
    paste_center(c, T(("n38", txt, size), txt, size, fill=col, stroke=14), W / 2, cy)


def floaty(c, im, x, y, g, k, t, amp=14):
    paste_center(c, im, x + amp * math.sin(g * 3 + k), y + amp * math.cos(g * 2.5 + k * 1.3), *pop(t))


# ---------- scenes ----------
def s_hook(c, t, g):
    c.paste(RED_BG); spotlights(c, g)
    lt = t + 0.3  # mute-proof: hook on frame 0
    punch(c, "h1", "RICHARD MADDEN", 600, 94, lt, color=WHITE, stroke=12)
    punch(c, "h2", "NETFLIX", 740, 130, lt - 0.06, color=GOLD, stroke=12)
    badge(c, lt - 0.1)


def s_score(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (255, 150, 150), 22)
    punch(c, "sc1", "SCORES IN THE", 600, 100, t, color=WHITE, stroke=10)
    paste_center(c, T("sc2", "20s", 320, fill=RED, stroke=16), W / 2, 860, *pop(t - 0.06))
    paste_center(c, E_CHART.resize((200, 200)), W / 2, 1200 + 8 * math.sin(g * 4), *pop(t - 0.2))


def s_world(c, t, g):
    c.paste(TEAL_BG); sparkle(c, g, 81, 40, (200, 255, 240))
    punch(c, "w1", "NUMBER 1 IN", 600, 120, t, color=WHITE, stroke=12)
    paste_center(c, E_GLOBE.resize((380, 380)).rotate(5 * math.sin(g * 2), resample=Image.BICUBIC), W / 2, 1020,
                 *pop(t - 0.08))


def s_74(c, t, g):
    c.paste(NIGHT_BG)
    n = int(round(74 * ease(t / 0.8)))
    paste_center(c, T(("c74", n), str(n), 300, fill=GOLD, stroke=16), W / 2, 680, *pop(t))
    label(c, "COUNTRIES", 880, 80, WHITE, t - 0.1)
    dots(c, t - 0.1, g, cy=1180)


def s_trinity(c, t, g):
    c.paste(PLUM_BG); spotlights(c, g)
    label(c, "THE SHOW IS", 580, 66, GOLD, t)
    punch(c, "tri", "TRINITY", 780, 200, t - 0.05, color=WHITE, stroke=14)
    paste_center(c, E_SPY.resize((260, 260)), W / 2, 1120 + 8 * math.sin(g * 4), *pop(t - 0.15))


def s_eps(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (200, 170, 255), 22)
    punch(c, "ep1", "7 EPISODES", 580, 130, t, color=GOLD, stroke=12)
    d = ImageDraw.Draw(c)
    for k in range(7):
        row, col = divmod(k, 4)
        x = W / 2 - 430 + col * 220 + (110 if row else 0)
        y = 760 + row * 220
        a = ease((t - 0.1 - k * 0.06) / 0.3)
        if a <= 0:
            continue
        d.rounded_rectangle([x, y, x + 200, y + 190], 26, fill=(120, 50, 170, 255))
        paste_center(c, T(("ep38", k), str(k + 1), 90, fill=WHITE), x + 100, y + 95, alpha=a)
    label(c, "FROM THE CREATOR OF BODYGUARD", 1290, 44, WHITE, t - 0.5)


def s_critics(c, t, g):
    c.paste(RED_BG); grid_bg(c, g, (255, 160, 160), 22)
    punch(c, "cr1", "CRITICS", 600, 150, t, color=WHITE, stroke=12)
    paste_center(c, E_DOWN.resize((320, 320)), W / 2, 960 + 10 * math.sin(g * 6), *pop(t - 0.08))
    if t > 0.4:
        paste_center(c, stamp("NOT HAVING IT", 80, GOLD, -7), W / 2, 1260, *pop(t - 0.4, 0.15))


def s_fans(c, t, g):
    c.paste(INK_BG); spotlights(c, g)
    punch(c, "fn1", "FANS: EVEN LOWER", 580, 100, t, color=GOLD, stroke=10)
    meter(c, t - 0.1, "CRITICS", 26, 830, (230, 90, 60))
    meter(c, t - 0.3, "FANS", 20, 1110, RED)


def s_worst(c, t, g):
    c.paste(NIGHT_BG); grid_bg(c, g, (255, 220, 140), 25)
    punch(c, "wr1", "MADDEN'S WORST", 600, 98, t, color=WHITE, stroke=12)
    punch(c, "wr2", "REVIEWED SHOW", 740, 100, t - 0.06, color=WHITE, stroke=10)
    paste_center(c, E_CHART.resize((240, 240)), W / 2, 1000, *pop(t - 0.12))
    if t > 0.45:
        paste_center(c, stamp("CAREER LOW", 110, RED, -7), W / 2, 1260, *pop(t - 0.45, 0.15))


def s_views(c, t, g):
    c.paste(MAGENTA_BG); sparkle(c, g, 82, 50, (255, 200, 240))
    label(c, "NETFLIX SAYS", 580, 66, WHITE, t)
    num(c, t, 13.5, 820, 270, "{:.1f}M")
    punch(c, "vw1", "VIEWS", 1050, 130, t - 0.1, color=WHITE, stroke=10)
    paste_center(c, E_EYES.resize((200, 200)), W / 2, 1270, *pop(t - 0.25))


def s_hours(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (150, 255, 240), 30)
    paste_center(c, E_HOUR.resize((260, 260)).rotate(8 * math.sin(g * 3), resample=Image.BICUBIC), W / 2, 680,
                 *pop(t))
    num(c, t, 59.6, 960, 250, "{:.1f}M")
    punch(c, "hr1", "HOURS IN WEEK 1", 1170, 100, t - 0.1, color=WHITE, stroke=10)


def s_hate(c, t, g):
    c.paste(PLUM_BG); spotlights(c, g)
    punch(c, "ht1", "HATE WATCH", 600, 130, t, color=WHITE, stroke=12)
    punch(c, "ht2", "OR REAL HIT?", 750, 120, t - 0.06, color=GOLD, stroke=12)
    paste_center(c, E_SCALE.resize((300, 300)).rotate(10 * math.sin(g * 3), resample=Image.BICUBIC), W / 2, 1080,
                 *pop(t - 0.12))


def s_eat(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 83, 60, (255, 240, 170))
    punch(c, "et1", "NETFLIX", 620, 150, t, color=WHITE, stroke=12)
    punch(c, "et2", "IS EATING", 790, 150, t - 0.06, color=GOLD, stroke=12)
    floaty(c, E_FIRE.resize((260, 260)), W / 2, 1100, g, 0, t - 0.15, 16)


def s_q(c, t, g):
    c.paste(COBALT_BG); sparkle(c, g, 84, 50)
    punch(c, "q1", "WOULD YOU", 580, 110, t, color=WHITE, stroke=10)
    punch(c, "q2", "BINGE IT?", 720, 140, t - 0.06, color=GOLD, stroke=12)
    paste_center(c, E_TV.resize((260, 260)), W / 2 - 150, 1080, *pop(t - 0.1))
    paste_center(c, E_POP.resize((220, 220)), W / 2 + 180, 1110 + 8 * math.sin(g * 5), *pop(t - 0.2))


def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun38", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


# 0 hook | 1 74 countries | 2 Trinity | 3 critics/fans | 4 worst | 5 views/hours | 6 take | 7 q | 8 outro
B = [0.0, at(0, 3), ST[1], at(1, 2), ST[2], at(2, 2), ST[3], at(3, 2), ST[4], ST[5], at(5, 3), ST[6], at(6, 2),
     ST[7], ST[8], DUR + 0.1]
FNS = [s_hook, s_score, punch_in(s_world), s_74, s_trinity, s_eps, punch_in(s_critics), s_fans, s_worst, s_views,
       s_hours, s_hate, punch_in(s_eat), s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (at(0, 2) + 0.05, ST[1] - 0.1, "c1", "NETFLIX TOP 10, NOV 30-DEC 6", None),
    (at(1, 2) + 0.05, ST[2] - 0.1, "c2", "TOP 10 IN 90 COUNTRIES", None),
    (at(2, 1) + 0.05, ST[3] - 0.1, "c3", "OUT DEC 1, CREATOR JED MERCURIO", None),
    (at(3, 2) + 0.05, ST[4] - 0.1, "c4", "ROTTEN TOMATOES, ~DEC 9", None),
    (at(5, 1) + 0.05, ST[6] - 0.1, "c5", "NETFLIX TOP 10 DATA", None),
]
r.TEASE = (ST[1], ST[5], "SO HOW MANY WATCHED?")
assert r.TEASE[1] - r.TEASE[0] <= 25
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s038_{s}.png")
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
