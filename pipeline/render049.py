"""Live Lore Short 049 (Avengers: Doomsday reviews vs box office, Dec 2026): Avengers: Doomsday debuted on Rotten
Tomatoes around 50% (snapshots 46-51% as reviews came in), the first Avengers film rated Rotten (<60%) (Collider,
Screen Rant, ComicBook.com, Yahoo Entertainment, Cineplay, LADbible). Previous lowest Avengers film: Age of Ultron
(~75%) (ComicBook.com, Totally the Bomb). Metacritic ~41-42 (Cineplay, Totally the Bomb). Critics split: Slant
"unfocused, unengaging", GamesRadar+ "a really fun time"; early reactions praise Robert Downey Jr.'s Doctor Doom
(Totally the Bomb, ComicBookMovie test-screening reports). Presales: Deadline ~$240M North America (via Yahoo);
forecasts $300M+ (Deadline), $370-400M (Boxoffice Pro). Only Spider-Man: Brand New Day ($360M, Aug 2026; ABC News,
Fortune) and Avengers: Endgame ($357M, 2019) opened above $300M domestic. Opens Dec 18 2026 with Dune: Part Three.
Usage: python3 render049.py OUT.mp4 [start end] | python3 render049.py stills t1 t2 ...
All visuals drawn in code: generic score gauge, bars, stamps, emoji, plain text titles. No posters, logos (no
Rotten Tomatoes or Marvel marks), film footage or photos of actors; names are plain text only.
Music: none (strategy.md). Tease bar on. Voice: bm_george 1.26 (odd Short). Opening cut test: 49 mod 4 = 1 ->
CONTINUOUS opening (sentences 1 and 2 share the hook scene; first hard cut at ST[2]).
"""

import json, math, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, label, punch, paste_center, T, gradient
from render033 import (emoji, stamp, pop, punch_in, sparkle, grid_bg, spotlights, calendar, counter, bars, RED, DARK,
                       INK_BG, GOLD_BG, NIGHT_BG, TEAL_BG, COBALT_BG, MAGENTA_BG)
from render046 import floaty, PURPLE_BG, GREEN_BG, RED_BG, SKY_BG, ORANGE_BG

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments049.json"))
ST = [s[0] for s in SEG]
(E_POP, E_EYES, E_UP, E_DOWN, E_TICKET, E_FIRE, E_LOCK, E_SKULL, E_VILLAIN, E_SHIELD, E_SCALE, E_CHART) = (
    emoji(ch, 150) for ch in ["🍿", "👀", "👍", "👎", "🎟️", "🔥", "🔒", "💀", "🦹", "🛡️", "⚖️", "📈"])
ROT = (235, 70, 60)
FRESH = (90, 200, 110)


def gauge(c, t, val, cx=W / 2, cy=1180, rad=380, d=1.0, show_line=True):
    """Generic 0-100 half-dial; red zone below 60."""
    d_ = ImageDraw.Draw(c)
    box = [cx - rad, cy - rad, cx + rad, cy + rad]
    d_.pieslice(box, 180, 180 + 180 * 0.6, fill=ROT + (255,))
    d_.pieslice(box, 180 + 180 * 0.6, 360, fill=FRESH + (255,))
    ir = rad - 90
    d_.pieslice([cx - ir, cy - ir, cx + ir, cy + ir], 180, 360, fill=(18, 18, 26, 255))
    d_.rectangle([cx - rad - 5, cy, cx + rad + 5, cy + 12], fill=(18, 18, 26, 255))
    if show_line:
        a = math.radians(180 + 180 * 0.6)
        d_.line([(cx + (ir - 20) * math.cos(a), cy + (ir - 20) * math.sin(a)),
                 (cx + (rad + 30) * math.cos(a), cy + (rad + 30) * math.sin(a))], fill=WHITE, width=10)
    k = ease(t / d)
    v = 100 - (100 - val) * k
    a = math.radians(180 + 180 * v / 100)
    d_.line([(cx, cy), (cx + (rad - 40) * math.cos(a), cy + (rad - 40) * math.sin(a))], fill=GOLD, width=22)
    d_.ellipse([cx - 34, cy - 34, cx + 34, cy + 34], fill=GOLD)
    txt = f"{v:.0f}%"
    paste_center(c, T(("gv", txt), txt, 120, fill=WHITE, stroke=8), cx, cy + 110)


def pbars(c, t, items, top=700, bottom=1300):
    d = ImageDraw.Draw(c)
    n = len(items); bw = 260
    gap = (W - n * bw) / (n + 1)
    for i, (lab, v, col) in enumerate(items):
        x = gap + i * (bw + gap)
        hh = (bottom - top - 120) * (v / 100) * ease((t - i * 0.25) / 0.5)
        d.rounded_rectangle([x, bottom - hh, x + bw, bottom], 18, fill=col + (255,))
        vt = f"~{v}%"
        paste_center(c, T(("pb", vt), vt, 70, fill=WHITE, stroke=6), x + bw / 2, bottom - hh - 55,
                     alpha=ease((t - i * 0.25 - 0.3) / 0.2))
        lt = T(("pl", lab), lab, 44, fill=WHITE, weight="ExtraBold")
        paste_center(c, lt, x + bw / 2, bottom + 45)


# ---------- scenes ----------
def s_open(c, t, g):
    """Continuous opening (open_cut test arm): one scene for sentences 1 and 2."""
    c.paste(NIGHT_BG); spotlights(c, g, ((255, 140, 120), (255, 220, 150), (160, 210, 255)))
    lt = t + 0.3  # mute-proof: hook on frame 0
    s2 = ST[1]
    punch(c, "o1", "AVENGERS: DOOMSDAY", 560, 66, lt, color=WHITE, stroke=12)
    if t < s2:
        punch(c, "o2", "FIRST ROTTEN ONE", 690, 104, lt - 0.1, color=ROT, stroke=12)
        gauge(c, 5.0, 50 + 2 * math.sin(g * 5), cy=1220, rad=360, d=1.0)
    else:
        u = t - s2
        punch(c, "o3", "STILL HUGE", 690, 110, u, color=GOLD, stroke=12)
        counter(c, u + 0.2, 300, 1000, 210, col=WHITE, d=1.0, dec=0)
        if u > 1.6:
            paste_center(c, T("plus49", "+", 160, fill=GOLD, stroke=8), W / 2 + 440, 990, *pop(u - 1.6, 0.15))
        floaty(c, E_POP.resize((220, 220)), W / 2 - 220, 1260, g, 1, u - 0.2, 10)
        floaty(c, E_CHART.resize((220, 220)), W / 2 + 220, 1260, g, 3, u - 0.35, 10)


def open_scene(c, t, g):
    tmp = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    s_open(tmp, t, g)
    s = 1.0 + 0.05 * min(1, t / max(ST[2], 1))
    big = tmp.resize((int(W * s), int(H * s)), Image.BILINEAR)
    ox, oy = (big.width - W) // 2, (big.height - H) // 2
    c.paste(big.crop((ox, oy, ox + W, oy + H)))


def s_50(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (255, 170, 160), 22)
    label(c, "CRITICS SCORE", 570, 64, GOLD, t)
    gauge(c, t, 50, cy=1180, rad=400, d=0.9)


def s_60(c, t, g):
    c.paste(RED_BG); grid_bg(c, g, (255, 170, 170), 22)
    punch(c, "r60a", "ROTTEN =", 600, 130, t, color=WHITE, stroke=12)
    punch(c, "r60b", "UNDER 60%", 760, 140, t - 0.1, color=GOLD, stroke=12)
    floaty(c, E_SKULL.resize((260, 260)), W / 2, 1120, g, 2, t - 0.2, 10)


def s_ultron(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, (170, 200, 255), 22)
    punch(c, "ul1", "OLD LOWEST", 580, 120, t, color=WHITE, stroke=12)
    floaty(c, E_SHIELD.resize((240, 240)), W / 2, 900, g, 4, t - 0.1, 10)
    label(c, "AGE OF ULTRON", 1120, 80, GOLD, t - 0.2)


def s_cmp(c, t, g):
    c.paste(INK_BG); spotlights(c, g, ((160, 210, 255), (255, 140, 120), (255, 220, 150)))
    label(c, "CRITICS SCORE", 570, 54, GOLD, t)
    pbars(c, t, [("ULTRON", 75, FRESH), ("DOOMSDAY", 50, ROT)])


def s_split(c, t, g):
    c.paste(PURPLE_BG); sparkle(c, g, 171, 50, (230, 200, 255))
    punch(c, "sp1", "CRITICS SPLIT", 580, 120, t, color=WHITE, stroke=12)
    paste_center(c, E_UP.resize((260, 260)), W / 2 - 220, 950, *pop(t - 0.1))
    paste_center(c, E_DOWN.resize((260, 260)), W / 2 + 220, 950, *pop(t - 0.3))
    paste_center(c, E_SCALE.resize((180, 180)), W / 2, 1220, *pop(t - 0.5))


def s_doom(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (190, 255, 240), 22)
    punch(c, "dm1", "DOCTOR DOOM", 580, 130, t, color=GOLD, stroke=12)
    floaty(c, E_VILLAIN.resize((300, 300)), W / 2, 930, g, 5, t - 0.1, 12)
    label(c, "ROBERT DOWNEY JR.", 1160, 70, WHITE, t - 0.25)
    if t > 0.7:
        paste_center(c, stamp("BUZZ: W", 100, (255, 235, 150), -8), W / 2, 1320, *pop(t - 0.7, 0.15))


def s_fans(c, t, g):
    c.paste(ORANGE_BG); grid_bg(c, g, (255, 220, 170), 22)
    paste_center(c, stamp("FANS DON'T CARE", 84, WHITE, -5), W / 2, 820, *pop(t, 0.15))
    floaty(c, E_FIRE.resize((260, 260)), W / 2, 1150, g, 6, t - 0.2, 10)


def s_240(c, t, g):
    c.paste(GREEN_BG); sparkle(c, g, 172, 50, (200, 255, 210))
    label(c, "PRESALES, REPORTEDLY", 580, 60, GOLD, t)
    counter(c, t, 240, 820, 220, col=WHITE, d=0.9, dec=0)
    for i in range(3):
        paste_center(c, E_TICKET.resize((170, 170)), W / 2 + (i - 1) * 260, 1120, *pop(t - 0.4 - 0.12 * i))


def s_club(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 173, 50, (255, 240, 170))
    punch(c, "cl1", "$300M+ CLUB", 580, 120, t, color=WHITE, stroke=12)
    label(c, "ONLY 2 MEMBERS", 720, 60, GOLD, t - 0.1)
    floaty(c, E_EYES.resize((220, 220)), W / 2, 1050, g, 7, t - 0.2, 10)


def s_rec(c, t, g):
    c.paste(INK_BG); spotlights(c, g, ((255, 220, 150), (255, 140, 120), (160, 210, 255)))
    label(c, "BIGGEST US OPENINGS, $M", 570, 50, GOLD, t)
    bars(c, t, [("BRAND NEW DAY", 360, (230, 70, 80)), ("ENDGAME", 357, (120, 90, 200))],
         top=700, bottom=1300, maxv=360)


def s_take(c, t, g):
    c.paste(MAGENTA_BG); grid_bg(c, g, (255, 200, 240), 22)
    paste_center(c, stamp("REVIEWS: COOKED", 84, (255, 150, 140), -6), W / 2, 760, *pop(t, 0.15))
    if t > 1.0:
        paste_center(c, stamp("BOX OFFICE: LOCKED IN", 70, (255, 235, 150), 5), W / 2, 1080, *pop(t - 1.0, 0.15))
        paste_center(c, E_LOCK.resize((160, 160)), W / 2, 1290, *pop(t - 1.2))


def s_q(c, t, g):
    c.paste(PURPLE_BG); sparkle(c, g, 174, 60, (230, 200, 255))
    punch(c, "q1", "STILL SEEING", 600, 120, t, color=WHITE, stroke=12)
    punch(c, "q2", "IT?", 740, 140, t - 0.05, color=GOLD, stroke=12)
    floaty(c, E_POP.resize((240, 240)), W / 2 - 170, 1080, g, 4, t - 0.1, 10)
    floaty(c, E_EYES.resize((240, 240)), W / 2 + 170, 1080, g, 7, t - 0.2, 10)


def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun49", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


B = [0.0, ST[2], at(2, 2), ST[3], at(3, 3), ST[4], at(4, 1), ST[5], at(5, 3), ST[6], at(6, 3), ST[7], ST[8], ST[9],
     DUR + 0.1]
FNS = [open_scene, s_50, s_60, s_ultron, s_cmp, s_split, s_doom, s_fans, s_240, s_club, s_rec, punch_in(s_take), s_q,
       s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (at(0, 2) + 0.05, ST[1] - 0.1, "c1", "ROTTEN TOMATOES CRITICS SCORE", None),
    (at(1, 2) + 0.05, ST[2] - 0.1, "c2", "US OPENING FORECASTS", None),
    (ST[2] + 0.05, ST[3] - 0.1, "c3", "SNAPSHOTS: 46-51%, STILL MOVING", None),
    (ST[3] + 0.05, ST[4] - 0.1, "c4", "AGE OF ULTRON, 2015", None),
    (ST[4] + 0.05, ST[5] - 0.1, "c5", "IN CINEMAS DEC 18", None),
    (at(5, 3) + 0.05, ST[6] - 0.1, "c6", "NORTH AMERICA, PER DEADLINE", None),
    (at(6, 3) + 0.05, ST[7] - 0.1, "c7", "ENDGAME, 2019 / SPIDER-MAN, 2026", None),
]
r.TEASE = (ST[1], ST[5], "WILL FANS STILL SHOW UP?")
assert r.TEASE[1] - r.TEASE[0] <= 25
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s049_{s}.png")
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
