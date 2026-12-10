"""Live Lore Short 037 (HBO's Harry Potter series final trailer, Dec 8 2026: first on-screen look at Peeves the
poltergeist, who never appeared in any of the 8 films - Rik Mayall reportedly filmed him for Philosopher's Stone (2001)
and was cut; Peter Serafinowicz plays him in the series; the first trailer drew ~277M views in 48 hours, HBO's
most-watched ever (Warner Bros. Discovery); premieres Dec 25 2026 with 2 of 8 episodes.)
Reuses render.py and the helper art from render033.py. Usage: python3 render037.py OUT.mp4 [start end]
| python3 render037.py stills t1 t2 ...
All visuals drawn in code: film strips, a play-button screen, generic emoji (ghost, wand, castle, scissors, tree,
clock), counters and stamps. No photos, footage, posters, logos or likenesses; names are plain text.
Music: lofi from music.py (strategy.md music test: 37 mod 4 is 1). Tease bar on (house style from Short 034).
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
SEG = json.load(open("segments037.json"))
ST = [s[0] for s in SEG]
HOUSE_BG = gradient((120, 20, 30), (12, 2, 4))
GHOST_BG = gradient((40, 90, 110), (3, 8, 12))
XMAS_BG = gradient((20, 110, 60), (2, 14, 6))
E_GHOST, E_WAND, E_CASTLE, E_CUT, E_TREE, E_CLOCK, E_CLAP, E_EYES, E_TV, E_HOUR, E_MASK, E_GIFT = (
    emoji(ch, 150) for ch in ["👻", "🪄", "🏰", "✂️", "🎄", "⏱️", "🎬", "👀", "📺", "⏳", "🎭", "🎁"])


def film_frames(c, t, n=8, cy=1050, missing=False):
    """Row of 8 plain film frames (2 rows of 4); with missing=True each frame shows an empty ghost slot."""
    d = ImageDraw.Draw(c)
    fw, fh = 200, 150
    for k in range(n):
        row, col = divmod(k, 4)
        x = W / 2 - 2 * (fw + 30) + 15 + col * (fw + 30)
        y = cy - fh - 20 + row * (fh + 40)
        a = ease((t - k * 0.06) / 0.3)
        if a <= 0:
            continue
        d.rounded_rectangle([x, y, x + fw, y + fh], 14, fill=(30, 30, 40, 255), outline=(230, 220, 200, 255), width=5)
        for hx in range(4):
            d.rectangle([x + 18 + hx * 48, y + 8, x + 36 + hx * 48, y + 20], fill=(230, 220, 200, 255))
            d.rectangle([x + 18 + hx * 48, y + fh - 20, x + 36 + hx * 48, y + fh - 8], fill=(230, 220, 200, 255))
        lab = str(k + 1)
        if missing:
            d.line([x + 40, y + 40, x + fw - 40, y + fh - 40], fill=RED + (255,), width=10)
            d.line([x + fw - 40, y + 40, x + 40, y + fh - 40], fill=RED + (255,), width=10)
        else:
            paste_center(c, T(("ff", lab), lab, 70, fill=GOLD), x + fw / 2, y + fh / 2, alpha=a)


def screen(c, t, g, cy=1000):
    """Generic video player with a play button and a progress bar."""
    w, h = 860, 500
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w, h], 36, fill=(14, 14, 22, 255), outline=(240, 240, 250, 255), width=6)
    d.polygon([(w / 2 - 60, h / 2 - 80), (w / 2 - 60, h / 2 + 80), (w / 2 + 80, h / 2)], fill=WHITE + (255,))
    d.rounded_rectangle([40, h - 50, w - 40, h - 36], 7, fill=(80, 80, 90, 255))
    d.rounded_rectangle([40, h - 50, 40 + (w - 80) * ((g * 0.15) % 1), h - 36], 7, fill=RED + (255,))
    paste_center(c, im, W / 2, cy, *pop(t))


def counter(c, t, val, cy, size=260, d=1.2, unit="M", col=GOLD):
    v = val * ease(t / d)
    txt = f"{v:.0f}{unit}"
    paste_center(c, T(("ct37", txt, size), txt, size, fill=col, stroke=14), W / 2, cy)


def floaty(c, im, x, y, g, k, t, amp=14):
    paste_center(c, im, x + amp * math.sin(g * 3 + k), y + amp * math.cos(g * 2.5 + k * 1.3), *pop(t))


# ---------- scenes ----------
def s_hook(c, t, g):
    c.paste(HOUSE_BG); sparkle(c, g, 71, 40, (255, 220, 170))
    lt = t + 0.3  # mute-proof: hook on frame 0
    punch(c, "h1", "HARRY POTTER", 600, 118, lt, color=WHITE, stroke=12)
    punch(c, "h2", "8 MOVIES", 760, 150, lt - 0.06, color=GOLD, stroke=12)
    film_frames(c, lt - 0.1, cy=1180)


def s_zero(c, t, g):
    c.paste(NOIR_BG); grid_bg(c, g, (170, 230, 255), 25)
    punch(c, "z1", "PEEVES:", 620, 140, t, color=WHITE, stroke=12)
    paste_center(c, T("z0", "0", 360, fill=RED, stroke=16), W / 2, 900, *pop(t - 0.08))
    label(c, "SCENES IN ALL 8 FILMS", 1150, 60, GOLD, t - 0.2)
    paste_center(c, E_GHOST.resize((170, 170)).convert("LA").convert("RGBA"), W / 2, 1340, *pop(t - 0.3))


def s_trailer(c, t, g):
    c.paste(INK_BG); spotlights(c, g)
    punch(c, "tr1", "HBO'S FINAL", 560, 110, t, color=WHITE, stroke=10)
    punch(c, "tr2", "TRAILER", 700, 140, t - 0.06, color=GOLD, stroke=12)
    screen(c, t - 0.1, g, cy=1080)


def s_first(c, t, g):
    c.paste(GHOST_BG); sparkle(c, g, 72, 50, (200, 250, 255))
    floaty(c, E_GHOST.resize((380, 380)), W / 2, 920, g, 0, t)
    if t > 0.35:
        paste_center(c, stamp("FIRST TIME ON SCREEN", 66, GOLD, -7), W / 2, 1260, *pop(t - 0.35, 0.15))


def s_rik(c, t, g):
    c.paste(STAGE_BG); spotlights(c, g)
    punch(c, "rk1", "RIK MAYALL", 600, 140, t, color=WHITE, stroke=12)
    label(c, "COMEDY LEGEND", 760, 66, GOLD, t - 0.1)
    paste_center(c, E_CLAP.resize((300, 300)), W / 2, 1080 + 8 * math.sin(g * 4), *pop(t - 0.15))
    label(c, "FILM 1 / 2001", 1310, 60, WHITE, t - 0.3)


def s_cut(c, t, g):
    c.paste(NOIR_BG); grid_bg(c, g, (255, 160, 160), 22)
    paste_center(c, E_CUT.resize((320, 320)).rotate(-15 * math.sin(g * 6), resample=Image.BICUBIC), W / 2, 860,
                 *pop(t))
    if t > 0.3:
        paste_center(c, stamp("CUT", 200, RED, -8), W / 2, 1180, *pop(t - 0.3, 0.15))


def s_peter(c, t, g):
    c.paste(COBALT_BG); sparkle(c, g, 73, 40, (180, 220, 255))
    label(c, "NOW PLAYED BY", 560, 66, GOLD, t)
    punch(c, "pt1", "PETER", 700, 130, t - 0.05, color=WHITE, stroke=12)
    punch(c, "pt2", "SERAFINOWICZ", 850, 110, t - 0.1, color=WHITE, stroke=10)
    paste_center(c, E_MASK.resize((260, 260)), W / 2, 1160 + 8 * math.sin(g * 4), *pop(t - 0.2))


def s_polter(c, t, g):
    c.paste(GHOST_BG); grid_bg(c, g, (200, 250, 255), 25)
    punch(c, "po1", "POLTERGEIST", 580, 130, t, color=GOLD, stroke=12)
    floaty(c, E_GHOST.resize((300, 300)), W / 2, 960, g, 0, t - 0.05, 22)
    floaty(c, E_WAND.resize((150, 150)), W / 2 - 300, 1150, g, 2, t - 0.15, 30)
    floaty(c, E_CASTLE.resize((170, 170)), W / 2 + 300, 1180, g, 4, t - 0.2, 20)
    label(c, "HBO SERIES", 1260, 66, WHITE, t - 0.3)


def s_277(c, t, g):
    c.paste(MAGENTA_BG); spotlights(c, g)
    label(c, "FIRST TRAILER", 580, 66, WHITE, t)
    counter(c, t, 277, 820, 280)
    punch(c, "v1", "VIEWS", 1050, 130, t - 0.1, color=WHITE, stroke=10)
    paste_center(c, E_EYES.resize((200, 200)), W / 2, 1270, *pop(t - 0.25))


def s_48h(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (150, 255, 240), 30)
    paste_center(c, E_CLOCK.resize((300, 300)).rotate(-g * 40 % 360, resample=Image.BICUBIC), W / 2, 760, *pop(t))
    n = min(48, int(1 + 48 * ease(t / 0.7)))
    paste_center(c, T(("h48", n), f"{n} HOURS", 170, fill=GOLD, stroke=12), W / 2, 1080)


def s_record(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 74, 60, (255, 240, 170))
    punch(c, "rc1", "HBO'S BIGGEST", 600, 120, t, color=WHITE, stroke=12)
    punch(c, "rc2", "EVER", 760, 160, t - 0.06, color=GOLD, stroke=12)
    if t > 0.35:
        paste_center(c, stamp("RECORD", 130, RED, -7), W / 2, 1080, *pop(t - 0.35, 0.15))


def s_xmas(c, t, g):
    c.paste(XMAS_BG); sparkle(c, g, 75, 70, (255, 255, 255))
    punch(c, "xm1", "DEC 25", 640, 200, t, color=GOLD, stroke=14)
    paste_center(c, E_TREE.resize((320, 320)), W / 2, 1060 + 8 * math.sin(g * 4), *pop(t - 0.1))


def s_eps(c, t, g):
    c.paste(NIGHT_BG); grid_bg(c, g, (255, 220, 140), 25)
    punch(c, "ep1", "2 EPISODES", 600, 140, t, color=WHITE, stroke=12)
    d = ImageDraw.Draw(c)
    for k in range(8):
        row, col = divmod(k, 4)
        x, y = W / 2 - 430 + col * 220, 850 + row * 230
        a = ease((t - 0.1 - k * 0.06) / 0.3)
        if a <= 0:
            continue
        d.rounded_rectangle([x, y, x + 200, y + 200], 26, fill=((200, 40, 50) if k < 2 else (60, 64, 86)) + (255,))
        paste_center(c, T(("ep", k), str(k + 1), 90, fill=WHITE if k < 2 else (150, 150, 165)), x + 100, y + 100,
                     alpha=a)
    label(c, "OUT OF 8", 1370, 72, GOLD, t - 0.5)


def s_late(c, t, g):
    c.paste(HOUSE_BG); sparkle(c, g, 76, 40, (255, 220, 170))
    punch(c, "lt1", "25 YEARS", 600, 160, t, color=GOLD, stroke=12)
    punch(c, "lt2", "LATE", 770, 130, t - 0.06, color=WHITE, stroke=10)
    paste_center(c, E_HOUR.resize((260, 260)), W / 2, 1080 + 8 * math.sin(g * 4), *pop(t - 0.12))


def s_w(c, t, g):
    c.paste(GHOST_BG); spotlights(c, g)
    paste_center(c, T("bigw37", "W", 520, fill=GOLD, stroke=16), W / 2, 820, *pop(t))
    floaty(c, E_GHOST.resize((200, 200)), W / 2 + 280, 1180, g, 1, t - 0.15, 20)


def s_q(c, t, g):
    c.paste(XMAS_BG); sparkle(c, g, 77, 50)
    punch(c, "q1", "WATCHING ON", 580, 110, t, color=WHITE, stroke=10)
    punch(c, "q2", "CHRISTMAS?", 720, 130, t - 0.06, color=GOLD, stroke=12)
    paste_center(c, E_TV.resize((260, 260)), W / 2 - 150, 1080, *pop(t - 0.1))
    paste_center(c, E_GIFT.resize((200, 200)), W / 2 + 180, 1120 + 8 * math.sin(g * 5), *pop(t - 0.2))


def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun37", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


# 0 hook | 1 final trailer | 2 Rik Mayall cut | 3 Serafinowicz | 4 277M/48h | 5 Dec 25 | 6 take | 7 q | 8 outro
B = [0.0, at(0, 2), ST[1], at(1, 3), ST[2], at(2, 4), ST[3], at(3, 3), ST[4], at(4, 3), at(4, 4), ST[5], at(5, 2),
     ST[6], at(6, 3), ST[7], ST[8], DUR + 0.1]
FNS = [s_hook, s_zero, s_trailer, punch_in(s_first), s_rik, punch_in(s_cut), s_peter, s_polter, s_277, s_48h,
       punch_in(s_record), s_xmas, s_eps, s_late, s_w, s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (at(0, 1) + 0.05, ST[1] - 0.1, "c1", "8 FILMS, 2001-2011", None),
    (at(2, 2) + 0.05, ST[3] - 0.1, "c2", "HIS SCENES WERE NEVER RELEASED", None),
    (at(4, 1) + 0.05, ST[5] - 0.1, "c3", "PER WARNER BROS. DISCOVERY", None),
    (at(5, 0) + 0.05, ST[6] - 0.1, "c4", "HBO + HBO MAX", None),
]
r.TEASE = (ST[1], ST[3], "WHO PLAYS PEEVES NOW?")
assert r.TEASE[1] - r.TEASE[0] <= 25
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s037_{s}.png")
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
