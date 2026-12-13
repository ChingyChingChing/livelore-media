"""Live Lore Short 043 (Dune: Part Three reviews: review embargo lifted Dec 9 2026; Rotten Tomatoes critics ~77-78%
(snapshots vary), lowest of Denis Villeneuve's trilogy (Dune 2021 83%, Part Two 92%); Metacritic 65 vs 79 for Part Two;
critics praise spectacle and battles, fault the story (THR's David Rooney: messy plotting); opens Dec 18 2026, the same
day as Avengers: Doomsday.)
Reuses render.py and the helper art from render033.py. Usage: python3 render043.py OUT.mp4 [start end]
| python3 render043.py stills t1 t2 ...
All visuals drawn in code: dunes, suns, gauges, bars, calendars, stamps, generic emoji. No film footage, posters,
logos, stills or likenesses; names and outlets are plain text. No tomato icon (avoids any Rotten Tomatoes branding).
Music: none (strategy.md music test: 43 mod 4 is 3). Tease bar on (house style from Short 034).
Voice: bm_george 1.26 (strategy.md speed test: odd Short).
"""

import json, math, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, label, punch, paste_center, T, gradient
from render033 import (emoji, stamp, pop, punch_in, sparkle, grid_bg, spotlights, card, calendar, RED, DARK,
                       INK_BG, GOLD_BG, NIGHT_BG, TEAL_BG, COBALT_BG, MAGENTA_BG, NOIR_BG)

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments043.json"))
ST = [s[0] for s in SEG]
SAND_BG = gradient((214, 140, 60), (40, 16, 4))
DUSK_BG = gradient((120, 50, 30), (10, 4, 4))
SPICE_BG = gradient((230, 110, 30), (24, 8, 2))
PURPLE_BG = gradient((90, 40, 140), (8, 3, 14))
GREEN_BG = gradient((40, 120, 70), (3, 12, 6))
SKY_BG = gradient((30, 120, 190), (3, 10, 22))
SAND = (236, 180, 100)
(E_FILM, E_DOWN, E_BOOM, E_SWORDS, E_SCROLL, E_SCALE, E_POP, E_THINK, E_EYES, E_TICKET, E_FIRE, E_SPARK) = (
    emoji(ch, 150) for ch in ["🎬", "📉", "💥", "⚔️", "📜", "⚖️", "🍿", "🤔", "👀", "🎟️", "🔥", "✨"])


def floaty(c, im, x, y, g, k, t, amp=14):
    paste_center(c, im, x + amp * math.sin(g * 3 + k), y + amp * math.cos(g * 2.5 + k * 1.3), *pop(t))


def dunes(c, g, base=1250, col=(150, 80, 30), n=3):
    """Layered sand dunes drifting slowly (original art)."""
    d = ImageDraw.Draw(c)
    for k in range(n):
        y0 = base + k * 110
        shade = tuple(int(v * (1.0 - 0.18 * k)) for v in col)
        pts = [(x, y0 + 60 * math.sin(x / (260 - 40 * k) + g * (0.3 + 0.1 * k) + k)) for x in range(-20, W + 40, 20)]
        d.polygon(pts + [(W + 40, H), (-20, H)], fill=shade)


def suns(c, g, cy=820):
    d = ImageDraw.Draw(c)
    for i, (dx, rr, col) in enumerate(((-180, 120, (255, 220, 150)), (170, 80, (255, 170, 110)))):
        x = W / 2 + dx + 10 * math.sin(g + i)
        d.ellipse([x - rr, cy - rr, x + rr, cy + rr], fill=col)


def gauge(c, t, pct, cx, cy, rad=300, col=GOLD):
    """Half-ring meter filling to pct (generic score dial, no brand)."""
    d = ImageDraw.Draw(c)
    box = [cx - rad, cy - rad, cx + rad, cy + rad]
    d.arc(box, 180, 360, fill=(255, 255, 255), width=40)
    v = pct * ease(t / 0.8)
    if v > 0.5:
        d.arc(box, 180, 180 + 180 * v / 100, fill=col, width=40)
    txt = f"{int(round(v))}%"
    paste_center(c, T(("gz", txt), txt, 190, fill=WHITE, stroke=10), cx, cy - 70)


def vbars(c, t, items, top=640, bottom=1300):
    d = ImageDraw.Draw(c)
    n = len(items)
    bw = 230
    gap = (W - n * bw) / (n + 1)
    for i, (lab, v, col, delay) in enumerate(items):
        x = gap + i * (bw + gap)
        a = ease((t - delay) / 0.5)
        hh = (bottom - top - 140) * (v / 100) * a
        d.rounded_rectangle([x, bottom - hh, x + bw, bottom], 18, fill=col + (255,))
        if a > 0.3:
            vt = f"{v}%"
            paste_center(c, T(("vb", vt), vt, 80, fill=WHITE, stroke=7), x + bw / 2, bottom - hh - 60, alpha=a)
        lt = T(("vl", lab), lab, 46, fill=WHITE, weight="ExtraBold")
        if lt.width > bw + gap - 10:
            lt = lt.resize((int(bw + gap - 10), int(lt.height * (bw + gap - 10) / lt.width)))
        paste_center(c, lt, x + bw / 2, bottom + 50)


def worm(c, g, t, x0=W / 2, y0=1500):
    """Abstract sand-worm ribbon rising from the dunes (generic shape)."""
    d = ImageDraw.Draw(c)
    k = ease(t / 1.0)
    pts = [(x0 - 300 + 600 * j / 40, y0 - 260 * k * math.sin(math.pi * j / 40) + 18 * math.sin(j / 3 + g * 4))
           for j in range(41)]
    d.line(pts, fill=(110, 70, 40), width=70, joint="curve")
    d.line(pts, fill=(160, 110, 70), width=40, joint="curve")


# ---------- scenes ----------
def s_hook(c, t, g):
    c.paste(SAND_BG); dunes(c, g, 1230)
    lt = t + 0.3  # mute-proof: hook on frame 0
    punch(c, "h1", "DUNE PART THREE", 560, 96, lt, color=WHITE, stroke=12)
    label(c, "LOWEST SCORE OF THE TRILOGY", 670, 46, GOLD, lt)
    gauge(c, lt + 0.4, 77, W / 2, 1120, 280)


def s_lowest(c, t, g):
    c.paste(DUSK_BG); sparkle(c, g, 131, 40, (255, 200, 150))
    punch(c, "lo1", "77%", 650, 300, t, color=GOLD, stroke=14)
    punch(c, "lo2", "TRILOGY LOW", 900, 120, t - 0.05, color=WHITE, stroke=12)
    floaty(c, E_DOWN.resize((260, 260)), W / 2, 1150, g, 0, t - 0.1, 10)


def s_sameday(c, t, g):
    c.paste(NOIR_BG); spotlights(c, g, ((255, 200, 120), (255, 120, 90), (200, 160, 255)))
    punch(c, "sd1", "SAME DAY AS", 600, 120, t, color=WHITE, stroke=12)
    paste_center(c, calendar("DEC 2026", "18", RED), W / 2, 1060, *pop(t - 0.05))


def s_vs(c, t, g):
    c.paste(PURPLE_BG); grid_bg(c, g, (220, 190, 255), 22)
    punch(c, "vs1", "DUNE", 620, 170, t, color=GOLD, stroke=12)
    punch(c, "vs2", "VS", 820, 120, t - 0.1, color=WHITE, stroke=10)
    punch(c, "vs3", "AVENGERS:", 1000, 120, t - 0.2, color=WHITE, stroke=12)
    punch(c, "vs4", "DOOMSDAY", 1140, 120, t - 0.25, color=(255, 120, 110), stroke=12)
    floaty(c, E_FIRE.resize((150, 150)), W / 2 + 380, 1320, g, 1, t - 0.3, 8)


def s_bars(c, t, g):
    c.paste(SPICE_BG); dunes(c, g, 1450, (120, 60, 20), 2)
    label(c, "CRITICS' SCORES", 570, 60, GOLD, t)
    vbars(c, t, [("DUNE (2021)", 83, (220, 160, 80), 0.0), ("PART TWO", 92, (255, 200, 60), 0.5),
                 ("PART THREE", 77, (200, 90, 60), 1.0)])


def s_92(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 132, 60, (255, 240, 170))
    punch(c, "n1", "PART TWO", 600, 130, t, color=WHITE, stroke=12)
    punch(c, "n2", "92%", 900, 300, t - 0.05, color=GOLD, stroke=14)
    floaty(c, E_SPARK.resize((180, 180)), W / 2 + 330, 1180, g, 2, t - 0.2, 10)


def s_meta(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (200, 255, 245), 22)
    punch(c, "me1", "EVEN ROUGHER", 590, 112, t, color=WHITE, stroke=12)
    label(c, "METACRITIC", 700, 56, GOLD, t - 0.05)
    paste_center(c, stamp("65", 260, (255, 140, 120), -6), W / 2, 1050, *pop(t - 0.1))


def s_meta2(c, t, g):
    c.paste(COBALT_BG); sparkle(c, g, 133, 40, (190, 210, 255))
    label(c, "METACRITIC", 570, 60, GOLD, t)
    paste_center(c, T("mx_79", "79", 240, fill=(170, 200, 255), stroke=12), W / 2 - 250, 900, *pop(t))
    d = ImageDraw.Draw(c)
    a = ease((t - 0.2) / 0.4)
    if a > 0:
        paste_center(c, T("mx_l", "PART TWO", 54, fill=WHITE, weight="ExtraBold"), W / 2 - 250, 1080, alpha=a)
    if t > 0.5:
        paste_center(c, T("mx_arrow", "→", 160, fill=WHITE, stroke=6), W / 2, 900, alpha=ease((t - 0.5) / 0.3))
    if t > 0.8:
        paste_center(c, T("mx_65", "65", 240, fill=GOLD, stroke=12), W / 2 + 250, 900, *pop(t - 0.8))
        paste_center(c, T("mx_r", "PART THREE", 54, fill=WHITE, weight="ExtraBold"), W / 2 + 250, 1080)


def s_dec9(c, t, g):
    c.paste(NIGHT_BG); grid_bg(c, g, (255, 220, 140), 25)
    punch(c, "d91", "REVIEWS DROPPED", 590, 104, t, color=WHITE, stroke=12)
    paste_center(c, calendar("DEC 2026", "9", (200, 110, 40)), W / 2, 1060, *pop(t - 0.05))


def s_split(c, t, g):
    c.paste(MAGENTA_BG); sparkle(c, g, 134, 40, (255, 200, 240))
    punch(c, "sp1", "CRITICS:", 600, 140, t, color=WHITE, stroke=12)
    punch(c, "sp2", "LOWKEY SPLIT", 760, 130, t - 0.05, color=GOLD, stroke=12)
    floaty(c, E_SCALE.resize((300, 300)), W / 2, 1120, g, 3, t - 0.1, 10)


def s_visuals(c, t, g):
    c.paste(SAND_BG); suns(c, g, 820); dunes(c, g, 1300); worm(c, g, t, W / 2, 1360)
    punch(c, "vi1", "VISUALS + BATTLES", 580, 96, t, color=WHITE, stroke=12)
    paste_center(c, E_BOOM.resize((200, 200)), W / 2 - 260, 1000, *pop(t - 0.2))
    paste_center(c, E_SWORDS.resize((200, 200)), W / 2 + 260, 1000 + 8 * math.sin(g * 3), *pop(t - 0.35))


def s_ate(c, t, g):
    c.paste(GREEN_BG); sparkle(c, g, 135, 60, (220, 255, 220))
    punch(c, "at1", "EVERYONE AGREES:", 600, 100, t, color=WHITE, stroke=12)
    paste_center(c, stamp("THOSE ATE", 150, (255, 235, 150), -8), W / 2, 1000, *pop(t - 0.05, 0.2))


def s_story(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (255, 150, 120), 22)
    punch(c, "st1", "BUT THE STORY", 600, 120, t, color=WHITE, stroke=12)
    floaty(c, E_SCROLL.resize((320, 320)), W / 2, 1100, g, 4, t - 0.1, 8)
    if t > 0.6:
        d = ImageDraw.Draw(c)
        k = ease((t - 0.6) / 0.4)
        pts = [(W / 2 - 170 + 340 * j / 6, 950 + 300 * j / 6 * k + (30 if j % 2 else -30)) for j in range(7)]
        d.line(pts, fill=(255, 90, 80), width=14, joint="curve")


def s_thr(c, t, g):
    c.paste(DUSK_BG); sparkle(c, g, 136, 30, (255, 200, 160))
    label(c, "THE HOLLYWOOD REPORTER", 570, 56, GOLD, t)
    paste_center(c, card("THE REVIEW SAYS", "MESSY PLOTTING", (190, 70, 60)), W / 2, 1000,
                 *pop(t - 0.05))


def s_pulse(c, t, g):
    c.paste(NOIR_BG)
    d = ImageDraw.Draw(c)
    pts = []
    for j in range(0, W + 20, 12):
        ph = (j / W) * 8 - g * 2
        amp = 160 * max(0.15, 1 - j / W)
        pts.append((j, 1050 + amp * math.sin(ph * math.pi) * (1 if (int(ph * 2) % 4) else 0.3)))
    d.line(pts, fill=(255, 100, 90), width=10, joint="curve")
    punch(c, "pu1", "EMOTIONAL PULSE", 600, 88, t, color=WHITE, stroke=12)
    label(c, "WEAKENED, SAYS THR", 730, 52, GOLD, t - 0.05)


def s_fresh(c, t, g):
    c.paste(GREEN_BG); grid_bg(c, g, (200, 255, 210), 22)
    punch(c, "fr1", "STILL 77%", 600, 150, t, color=WHITE, stroke=12)
    paste_center(c, stamp("FRESH", 200, (170, 255, 170), -8), W / 2, 1040, *pop(t - 0.05, 0.2))


def s_notcooked(c, t, g):
    c.paste(SPICE_BG); dunes(c, g, 1400, (130, 60, 20), 2)
    punch(c, "nc1", "NOT COOKED", 600, 150, t, color=GOLD, stroke=12)
    punch(c, "nc2", "JUST NOT PART TWO", 770, 90, t - 0.1, color=WHITE, stroke=10)
    floaty(c, E_POP.resize((260, 260)), W / 2, 1110, g, 5, t - 0.2, 10)


def s_dec18(c, t, g):
    c.paste(SKY_BG); grid_bg(c, g, (200, 230, 255), 25)
    punch(c, "c18", "IN CINEMAS", 590, 130, t, color=WHITE, stroke=12)
    paste_center(c, calendar("DEC 2026", "18", (200, 110, 40)), W / 2, 1060, *pop(t - 0.05))
    floaty(c, E_TICKET.resize((150, 150)), W / 2 + 380, 1320, g, 6, t - 0.2, 8)


def s_q(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 137, 60, (255, 240, 170))
    punch(c, "q1", "DUNE", 600, 160, t, color=GOLD, stroke=12)
    punch(c, "q2", "OR DOOMSDAY", 770, 130, t - 0.05, color=WHITE, stroke=12)
    floaty(c, E_THINK.resize((260, 260)), W / 2, 1110, g, 7, t - 0.1, 10)
    if t > 1.0:
        paste_center(c, stamp("FIRST?", 110, (255, 245, 220), 6), W / 2, 1330, *pop(t - 1.0, 0.15))


def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun43", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


B = [0.0, at(0, 6), ST[1], at(1, 4), ST[2], at(2, 3), ST[3], at(3, 3), ST[4], at(4, 2), ST[5], at(5, 3), ST[6],
     at(6, 2), at(6, 5), ST[7], at(7, 3), ST[8], at(8, 2), ST[9], DUR + 0.1]
FNS = [s_hook, s_lowest, punch_in(s_sameday), s_vs, s_bars, punch_in(s_92), s_meta, s_meta2, s_dec9, s_split,
       s_visuals, s_ate, s_story, s_thr, punch_in(s_pulse), s_fresh, s_notcooked, s_dec18, s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (at(0, 6) + 0.05, ST[1] - 0.1, "c1", "ROTTEN TOMATOES CRITICS", None),
    (at(1, 4) + 0.05, ST[2] - 0.1, "c2", "BOTH OPEN DEC 18", None),
    (at(2, 3) + 0.05, ST[3] - 0.1, "c3", "DUNE 2021: 83%", None),
    (at(3, 3) + 0.05, ST[4] - 0.1, "c4", "PART THREE: 65", None),
    (ST[4] + 0.05, at(4, 2) - 0.1, "c5", "REVIEW EMBARGO LIFTED", None),
    (at(6, 2) + 0.05, at(6, 5) - 0.1, "c6", "CRITIC DAVID ROONEY", None),
    (ST[7] + 0.05, at(7, 3) - 0.1, "c7", "SCORES CAN CHANGE", None),
    (ST[8] + 0.05, at(8, 2) - 0.1, "c8", "BASED ON DUNE MESSIAH", None),
]
r.TEASE = (ST[1], ST[6], "WHAT DO CRITICS HATE?")
assert r.TEASE[1] - r.TEASE[0] <= 25
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s043_{s}.png")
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
