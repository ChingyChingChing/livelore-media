"""Live Lore Short 039 (The Witcher IV cinematic trailer at The Game Awards 2026, Dec 10 in Los Angeles: Lady Gaga
plays the villain Aurelia Vanderhoff, reportedly the Nilfgaardian governor of Cintra, and appeared on stage; the trailer
ends with her character feeding on a victim; Ciri is the protagonist and Geralt returns (Doug Cockle); Matthew Lewis
and Travis Fimmel join the cast; targeting 2028; Witcher series 90M+ copies sold per CD Projekt's Q1 2026 report.)
Reuses render.py and the helper art from render033.py. Usage: python3 render039.py OUT.mp4 [start end]
| python3 render039.py stills t1 t2 ...
All visuals drawn in code: counters, a calendar, cast cards, stage spotlights, a gamepad, generic emoji.
No photos, footage, game art, logos or likenesses; names are plain text.
Music: none (strategy.md music test: 39 mod 4 is 3). Tease bar on (house style from Short 034).
Voice: bm_george 1.26 (strategy.md speed test: odd Short).
"""

import json, math, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, label, punch, paste_center, T, gradient
from render033 import (emoji, stamp, pop, punch_in, sparkle, grid_bg, spotlights, card, calendar, gamepad, RED, DARK,
                       INK_BG, GOLD_BG, NIGHT_BG, TEAL_BG, COBALT_BG, MAGENTA_BG, STAGE_BG, NOIR_BG)

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments039.json"))
ST = [s[0] for s in SEG]
BLOOD_BG = gradient((120, 10, 20), (10, 1, 3))
FOREST_BG = gradient((20, 70, 45), (2, 8, 5))
SILVER_BG = gradient((70, 80, 100), (6, 8, 12))
E_SWORD, E_MIC, E_OGRE, E_SCREAM, E_HOUR, E_TROPHY, E_CROWN, E_CASTLE, E_WOLF, E_BOLT, E_HUNDRED, E_EYES = (
    emoji(ch, 150) for ch in ["⚔️", "🎤", "👹", "😱", "⏳", "🏆", "👑", "🏰", "🐺", "⚡", "💯", "👀"])


def floaty(c, im, x, y, g, k, t, amp=14):
    paste_center(c, im, x + amp * math.sin(g * 3 + k), y + amp * math.cos(g * 2.5 + k * 1.3), *pop(t))


def num(c, t, val, cy, size, fmt, col=GOLD, d=0.9):
    txt = fmt.format(val * ease(t / d))
    paste_center(c, T(("n39", txt, size), txt, size, fill=col, stroke=14), W / 2, cy)


# ---------- scenes ----------
def s_hook(c, t, g):
    c.paste(NOIR_BG); spotlights(c, g)
    lt = t + 0.3  # mute-proof: hook on frame 0
    punch(c, "h1", "LADY GAGA", 600, 150, lt, color=GOLD, stroke=12)
    label(c, "JUST JOINED", 740, 60, WHITE, lt)
    punch(c, "h2", "THE WITCHER", 860, 120, lt - 0.05, color=WHITE, stroke=12)
    floaty(c, E_SWORD.resize((280, 280)), W / 2, 1150, g, 0, lt - 0.1, 10)


def s_sales(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, (150, 190, 255), 26)
    num(c, t, 90, 640, 300, "{:.0f}M+")
    punch(c, "sl1", "GAMES SOLD", 860, 120, t - 0.08, color=WHITE, stroke=10)
    paste_center(c, gamepad(460), W / 2, 1150 + 8 * math.sin(g * 4), *pop(t - 0.15))


def s_char(c, t, g):
    c.paste(BLOOD_BG); spotlights(c, g, ((255, 120, 120), (200, 60, 60), (255, 200, 150)))
    punch(c, "ch1", "HER CHARACTER", 600, 94, t, color=WHITE, stroke=12)
    punch(c, "ch2", "ENDS THE TRAILER", 730, 82, t - 0.06, color=GOLD, stroke=10)
    paste_center(c, E_OGRE.resize((340, 340)).rotate(6 * math.sin(g * 3), resample=Image.BICUBIC), W / 2, 1090,
                 *pop(t - 0.1))


def s_bite(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (255, 140, 140), 22)
    punch(c, "bt1", "BITING INTO", 600, 130, t, color=WHITE, stroke=12)
    punch(c, "bt2", "SOMEONE", 760, 150, t - 0.05, color=RED, stroke=12)
    paste_center(c, E_SCREAM.resize((280, 280)), W / 2 + 10 * math.sin(g * 18), 1080, *pop(t - 0.1))
    if t > 0.45:
        paste_center(c, stamp("CHOMP", 110, GOLD, -8), W / 2, 1300, *pop(t - 0.45, 0.15))


def s_wait(c, t, g):
    c.paste(TEAL_BG); sparkle(c, g, 91, 40, (200, 255, 240))
    punch(c, "wt1", "WAIT...", 640, 190, t, color=WHITE, stroke=14)
    paste_center(c, E_HOUR.resize((320, 320)).rotate(15 * math.sin(g * 3), resample=Image.BICUBIC), W / 2, 1050,
                 *pop(t - 0.08))


def s_2028(c, t, g):
    c.paste(NIGHT_BG); grid_bg(c, g, (255, 220, 140), 25)
    label(c, "NOT OUT UNTIL", 570, 66, GOLD, t)
    paste_center(c, calendar("TARGET", "2028"), W / 2, 960, *pop(t - 0.05))


def s_awards(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 92, 60, (255, 240, 170))
    label(c, "IT ALL DROPPED AT", 570, 60, WHITE, t)
    punch(c, "aw1", "THE GAME AWARDS", 700, 90, t - 0.04, color=GOLD, stroke=12)
    floaty(c, E_TROPHY.resize((340, 340)), W / 2, 1060, g, 1, t - 0.1, 12)


def s_stage(c, t, g):
    c.paste(STAGE_BG); spotlights(c, g)
    punch(c, "sg1", "GAGA", 620, 200, t, color=GOLD, stroke=14)
    punch(c, "sg2", "ON STAGE", 800, 120, t - 0.05, color=WHITE, stroke=12)
    paste_center(c, E_MIC.resize((280, 280)).rotate(-10 + 6 * math.sin(g * 4), resample=Image.BICUBIC), W / 2, 1100,
                 *pop(t - 0.1))


def s_name(c, t, g):
    c.paste(NOIR_BG); grid_bg(c, g, (210, 170, 255), 22)
    label(c, "SHE PLAYS", 570, 66, GOLD, t)
    paste_center(c, card("THE VILLAIN", "AURELIA VANDERHOFF", (150, 30, 40), "THE WITCHER IV"), W / 2, 960,
                 *pop(t - 0.05))


def s_cintra(c, t, g):
    c.paste(SILVER_BG); sparkle(c, g, 93, 40)
    paste_center(c, E_CROWN.resize((200, 200)), W / 2, 600 + 8 * math.sin(g * 4), *pop(t))
    punch(c, "ci1", "GOVERNOR", 790, 140, t - 0.05, color=WHITE, stroke=12)
    punch(c, "ci2", "OF CINTRA", 940, 110, t - 0.1, color=GOLD, stroke=12)
    paste_center(c, E_CASTLE.resize((240, 240)), W / 2, 1180, *pop(t - 0.15))
    if t > 0.45:
        paste_center(c, stamp("REPORTEDLY", 70, (255, 120, 120), 6), W / 2, 1330, *pop(t - 0.45, 0.15))


def s_ciri(c, t, g):
    c.paste(FOREST_BG); spotlights(c, g, ((200, 255, 210), (150, 255, 200), (255, 255, 200)))
    punch(c, "cr1", "CIRI", 620, 210, t, color=WHITE, stroke=14)
    punch(c, "cr2", "IS THE HERO", 810, 110, t - 0.05, color=GOLD, stroke=12)
    paste_center(c, E_SWORD.resize((280, 280)).rotate(10 * math.sin(g * 2), resample=Image.BICUBIC), W / 2, 1110,
                 *pop(t - 0.1))


def s_geralt(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (220, 220, 230), 22)
    punch(c, "gr1", "GERALT", 620, 180, t, color=WHITE, stroke=14)
    punch(c, "gr2", "IS BACK", 800, 130, t - 0.05, color=GOLD, stroke=12)
    floaty(c, E_WOLF.resize((300, 300)), W / 2, 1110, g, 2, t - 0.1, 12)


def s_lewis(c, t, g):
    c.paste(MAGENTA_BG); sparkle(c, g, 94, 50, (255, 200, 240))
    label(c, "ALSO IN THE CAST", 570, 60, GOLD, t)
    paste_center(c, card("HARRY POTTER STAR", "MATTHEW LEWIS", (110, 40, 140)), W / 2, 960, *pop(t - 0.05))


def s_fimmel(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (150, 255, 240), 26)
    label(c, "PLUS", 570, 66, GOLD, t)
    paste_center(c, card("VIKINGS STAR", "TRAVIS FIMMEL", (20, 110, 120)), W / 2, 960, *pop(t - 0.05))


def s_mother(c, t, g):
    c.paste(BLOOD_BG); spotlights(c, g)
    punch(c, "mm1", "MOTHER MONSTER", 600, 90, t, color=GOLD, stroke=12)
    punch(c, "mm2", "PLAYS A MONSTER", 730, 84, t - 0.06, color=WHITE, stroke=10)
    paste_center(c, E_OGRE.resize((300, 300)), W / 2 - 170, 1090 + 8 * math.sin(g * 5), *pop(t - 0.1))
    paste_center(c, E_MIC.resize((240, 240)), W / 2 + 190, 1110 + 8 * math.cos(g * 5), *pop(t - 0.2))


def s_cast(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 95, 60, (255, 240, 170))
    punch(c, "pc1", "PERFECT", 620, 160, t, color=WHITE, stroke=12)
    punch(c, "pc2", "CASTING", 790, 160, t - 0.06, color=GOLD, stroke=12)
    floaty(c, E_HUNDRED.resize((260, 260)), W / 2, 1110, g, 3, t - 0.12, 14)


def s_q(c, t, g):
    c.paste(COBALT_BG); sparkle(c, g, 96, 50)
    punch(c, "q1", "WOULD YOU", 580, 110, t, color=WHITE, stroke=10)
    punch(c, "q2", "PLAY IT?", 720, 140, t - 0.06, color=GOLD, stroke=12)
    paste_center(c, gamepad(420), W / 2, 1080 + 8 * math.sin(g * 4), *pop(t - 0.1))


def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun39", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


B = [0.0, at(0, 3), ST[1], at(1, 3), ST[2], at(2, 2), ST[3], at(3, 3), ST[4], at(4, 3), ST[5], at(5, 3), ST[6],
     at(6, 2), ST[7], at(7, 3), ST[8], ST[9], DUR + 0.1]
FNS = [s_hook, s_sales, punch_in(s_char), s_bite, s_wait, s_2028, punch_in(s_awards), s_stage, s_name, s_cintra,
       s_ciri, s_geralt, s_lewis, s_fimmel, punch_in(s_mother), s_cast, s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (at(0, 4) + 0.05, ST[1] - 0.1, "c1", "CD PROJEKT: SERIES 90M+ SOLD", None),
    (at(1, 2) + 0.05, ST[2] - 0.1, "c2", "THE WITCHER IV CINEMATIC TRAILER", None),
    (at(2, 2) + 0.05, ST[3] - 0.1, "c3", "PS5, XBOX SERIES X|S, PC", None),
    (at(3, 3) + 0.05, ST[4] - 0.1, "c4", "THE GAME AWARDS, DEC 10, LA", None),
    (at(5, 3) + 0.05, ST[6] - 0.1, "c5", "DOUG COCKLE RETURNS AS GERALT", None),
    (at(6, 3) + 0.05, ST[7] - 0.1, "c6", "PER CD PROJEKT RED", None),
]
r.TEASE = (ST[1], ST[4], "WHO DOES GAGA PLAY?")
assert r.TEASE[1] - r.TEASE[0] <= 25
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s039_{s}.png")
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
