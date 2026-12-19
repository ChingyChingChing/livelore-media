"""Live Lore Short 055 (Nintendo schedules a Nintendo Direct with no games: a Direct only for the live-action
The Legend of Zelda movie (Sony Pictures / Nintendo, dir. Wes Ball), Tue Dec 22 2026, 6 AM PT / 10 PM HKT; Nintendo
promises a first look at the world brought to life and fans expect the first trailer; the Sept 2026 40th-anniversary
Direct showed only the title/logo; release date March 26 -> May 7 -> April 30, 2027; The Super Mario Bros. Movie's
first trailer debuted in a Direct (Oct 2022) and the film made $1.36B.) Reuses render.py and helper art from render033.
Usage: python3 render055.py OUT.mp4 [start end] | python3 render055.py stills t1 t2 ...
All visuals drawn in code: a generic TV with a crossed-out gamepad, a cinema screen with a sword emoji, a blank
"LOGO" card, a castle/forest emoji world, calendars, a clock, a mushroom emoji and a money counter. No footage, game
art, logos (no Nintendo, Zelda, Triforce, Hylian shield or Mario marks), characters or photos; names are plain text.
Music: none (strategy.md: no music from Short 46). Tease bar on. Opening cut test: 55 mod 4 = 3 -> CUT at ST[1].
Voice: bm_george 1.26 (speed test: mod 4 = 3 -> 1.26).
"""

import json, math, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, punch, paste_center, T, gradient
from render033 import (emoji, stamp, pop, punch_in, sparkle, grid_bg, gamepad, calendar, clock_face, RED, DARK,
                       INK_BG, GOLD_BG, NIGHT_BG, TEAL_BG, COBALT_BG, MAGENTA_BG)

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments055.json"))
ST = [s[0] for s in SEG]
FOREST_BG = gradient((40, 130, 90), (4, 20, 14))
RUBY_BG = gradient((170, 30, 40), (18, 3, 5))
GREEN = (70, 200, 110)
E_SWORD, E_EYES, E_CASTLE, E_TREE, E_Q, E_POP, E_MUSH, E_MONEY, E_FIRE, E_PLATE, E_X, E_CLAP = (
    emoji(ch, 150) for ch in ["🗡️", "👀", "🏰", "🌲", "❓", "🍿", "🍄", "💸", "🔥", "🍽️", "❌", "🎬"])


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


def floaty(c, im, x, y, g, k, t, amp=14):
    paste_center(c, im, x + amp * math.sin(g * 3 + k), y + amp * math.cos(g * 2.5 + k * 1.3), *pop(t))


def tv(w=820, h=500, scr=(20, 26, 40), text="", tcol=WHITE, tsize=80):
    """Generic flat TV: dark bezel, coloured screen, small stand. Plain text only."""
    im = Image.new("RGBA", (w, h + 90), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w, h], 30, fill=(18, 18, 22, 255))
    d.rounded_rectangle([24, 24, w - 24, h - 24], 18, fill=scr + (255,))
    d.rectangle([w / 2 - 40, h, w / 2 + 40, h + 50], fill=(30, 30, 36, 255))
    d.rounded_rectangle([w / 2 - 170, h + 50, w / 2 + 170, h + 80], 12, fill=(30, 30, 36, 255))
    if text:
        tx = r.text_img(text, tsize, fill=tcol, weight="Black")
        if tx.width > w - 100:
            tx = tx.resize((w - 100, int(tx.height * (w - 100) / tx.width)))
        im.alpha_composite(tx, ((w - tx.width) // 2, (h - tx.height) // 2))
    return im


def screen(w=900, h=420, glow=0.0):
    """Cinema screen with curtains edges, empty white glow."""
    im = Image.new("RGBA", (w, h + 60), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    v = int(200 + 55 * glow)
    d.rectangle([40, 30, w - 40, h], fill=(v, v, min(255, v + 10), 255))
    d.rectangle([0, 0, 60, h + 60], fill=(150, 20, 35, 255))
    d.rectangle([w - 60, 0, w, h + 60], fill=(150, 20, 35, 255))
    d.rectangle([0, 0, w, 36], fill=(120, 14, 28, 255))
    return im


def logo_card(w=620, h=420):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w, h], 30, fill=(28, 30, 40, 255), outline=GOLD + (255,), width=8)
    for k in range(0, w, 40):  # dashed placeholder box
        d.line([(60 + k, 90), (80 + k, 90)], fill=(120, 124, 140, 255), width=6) if 60 + k < w - 80 else None
        d.line([(60 + k, h - 90), (80 + k, h - 90)], fill=(120, 124, 140, 255), width=6) if 60 + k < w - 80 else None
    tx = r.text_img("LOGO", 130, fill=(200, 204, 220), weight="Black")
    im.alpha_composite(tx, ((w - tx.width) // 2, (h - tx.height) // 2))
    return im


def s_open(c, t, g):
    """CUT arm hook scene: a TV announcing a Direct; the gamepad gets crossed out."""
    lt = t + 0.3  # hook text on frame 0 (mute-proof)
    c.paste(RUBY_BG); grid_bg(c, g, (255, 180, 180), 22)
    paste_center(c, tv(760, 420, (30, 40, 70), "DIRECT", GOLD, 120), W / 2, 1005 + 6 * math.sin(g * 2))
    nog = at(0, 4)  # "AND THERE'S NOT A SINGLE GAME"
    pad = gamepad(260)
    paste_center(c, pad, W / 2, 1290, 1.0)
    if t > nog:
        paste_center(c, E_X.resize((220, 220)), W / 2, 1280, *pop(t - nog, 0.15))
    punch(c, "h1", "NINTENDO DIRECT", 560, 100, lt, color=WHITE, stroke=12)
    if t < nog:
        punch(c, "h2", "JUST ANNOUNCED", 690, 80, lt - 0.05, color=(255, 210, 120), stroke=10)
    else:
        punch(c, "h3", "0 GAMES", 700, 140, t - nog, color=GOLD, stroke=14)


def s_movie(c, t, g):
    c.paste(NIGHT_BG); sparkle(c, g, 11, 30, (200, 220, 255))
    paste_center(c, screen(900, 420, 0.5 + 0.5 * math.sin(g * 2)), W / 2, 1060)
    floaty(c, E_SWORD.resize((260, 260)), W / 2, 1030, g, 1, t - 0.15, 10)
    punch(c, "mv1", "LIVE-ACTION", 560, 100, t, color=WHITE, stroke=12)
    punch(c, "mv2", "ZELDA MOVIE", 690, 120, t - 0.1, color=GOLD, stroke=12)


def s_notrailer(c, t, g):
    c.paste(INK_BG)
    paste_center(c, tv(820, 480, (8, 8, 12)), W / 2, 1080)
    for k in range(3):
        floaty(c, E_Q.resize((150, 150)), W / 2 - 220 + 220 * k, 1040, g, k, t - 0.1 - 0.12 * k, 12)
    punch(c, "nt1", "TRAILERS SEEN:", 560, 90, t, color=WHITE, stroke=12)
    punch(c, "nt2", "0", 720, 190, t - 0.15, color=GOLD, stroke=14)


def s_sept(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (160, 255, 240), 20)
    paste_center(c, calendar("SEPT", "40TH", (40, 120, 200)), W / 2, 1120, *pop(t))
    punch(c, "sp1", "ZELDA'S 40TH", 580, 110, t, color=WHITE, stroke=12)


def s_logo(c, t, g):
    c.paste(INK_BG)
    paste_center(c, logo_card(), W / 2, 1060, *pop(t))
    if t > 0.5:
        paste_center(c, stamp("THAT'S IT?", 90, RED, -8), W / 2 + 60, 1270, *pop(t - 0.5, 0.15))
    punch(c, "lg1", "JUST A LOGO", 600, 120, t, color=GOLD, stroke=12)


def s_world(c, t, g):
    c.paste(FOREST_BG); sparkle(c, g, 23, 26, (220, 255, 200))
    d = ImageDraw.Draw(c)
    d.polygon([(0, 1400), (300, 1150), (620, 1400)], fill=(30, 90, 60))
    d.polygon([(420, 1400), (800, 1100), (1080, 1400)], fill=(25, 80, 55))
    d.rectangle([0, 1400, W, H], fill=(20, 60, 40))
    floaty(c, E_CASTLE.resize((340, 340)), W / 2, 1060, g, 1, t - 0.1, 8)
    floaty(c, E_TREE.resize((200, 200)), 170, 1260, g, 2, t - 0.2, 6)
    floaty(c, E_TREE.resize((200, 200)), W - 170, 1260, g, 3, t - 0.3, 6)
    punch(c, "wd1", "\"A FIRST LOOK\"", 580, 110, t, color=WHITE, stroke=12)


def s_expect(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, (150, 190, 255), 22)
    sc = tv(820, 480, (240, 240, 250))
    paste_center(c, sc, W / 2, 1080)
    d = ImageDraw.Draw(c)  # play triangle
    k = 1.0 + 0.06 * math.sin(g * 5)
    cx, cy = W / 2, 1060
    d.polygon([(cx - 60 * k, cy - 80 * k), (cx - 60 * k, cy + 80 * k), (cx + 90 * k, cy)], fill=RED)
    floaty(c, E_EYES.resize((170, 170)), W / 2 + 330, 820, g, 1, t - 0.2, 10)
    punch(c, "ex1", "FIRST TRAILER?", 600, 110, t, color=GOLD, stroke=12)


def s_time(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 31, 30, (255, 230, 160))
    paste_center(c, calendar("DEC", "22", RED).resize((400, 400)), W / 2 - 220, 960, *pop(t))
    paste_center(c, clock_face(t, 380), W / 2 + 230, 960, *pop(t - 0.15))
    punch(c, "tm1", "TUESDAY DEC 22", 570, 100, t, color=WHITE, stroke=12)
    if t > at(4, 2) - ST[4]:
        punch(c, "tm2", "10PM HKT", 1240, 120, t - (at(4, 2) - ST[4]), color=GOLD, stroke=12)
        paste_center(c, T("pt", "6AM PT  /  11PM JST", 54, fill=WHITE, stroke=6), W / 2, 1345,
                     alpha=ease((t - (at(4, 2) - ST[4]) - 0.3) / 0.2))


def s_dates(c, t, g):
    c.paste(MAGENTA_BG); grid_bg(c, g, (255, 170, 230), 18)
    cals = [("MAR", "26"), ("MAY", "7"), ("APR", "30")]
    for i, (m, dd) in enumerate(cals):
        st = (at(5, [2, 3, 4][i]) - ST[5]) if i else 0.15
        if t > st:
            x = 200 + i * 340
            paste_center(c, calendar(m, dd, (90, 90, 110) if i < 2 else RED).resize((300, 300)), x, 1000,
                         *pop(t - st))
            if i < 2 and t > (at(5, [3, 4][i]) - ST[5]):
                paste_center(c, E_X.resize((200, 200)), x, 1000, 1.0)
    punch(c, "dt1", "RELEASE DATE", 570, 100, t, color=WHITE, stroke=12)
    if t > at(5, 5) - ST[5]:
        punch(c, "dt2", "APRIL 30, 2027", 1270, 100, t - (at(5, 5) - ST[5]), color=GOLD, stroke=12)


def s_mario(c, t, g):
    c.paste(RUBY_BG); grid_bg(c, g, (255, 200, 200), 20)
    floaty(c, E_MUSH.resize((300, 300)), W / 2 - 180, 1060, g, 1, t - 0.1, 10)
    paste_center(c, tv(440, 280, (30, 40, 70), "DIRECT", GOLD, 70), W / 2 + 200, 1080, *pop(t - 0.3))
    punch(c, "mr1", "MARIO PLAYBOOK", 580, 100, t, color=GOLD, stroke=12)


def s_billion(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 47, 34, (255, 230, 160))
    v = 1.36 * ease(t / 0.9)
    paste_center(c, T(("bn", round(v, 2)), f"${v:.2f}B", 210, fill=GOLD, stroke=12), W / 2, 760)
    for k in range(4):
        floaty(c, E_MONEY.resize((150, 150)), 180 + k * 240, 1150 + 40 * (k % 2), g, k, t - 0.2 - 0.1 * k, 14)
    punch(c, "bn1", "MARIO MOVIE (2023)", 920, 70, t - 0.3, color=WHITE, stroke=10)


def s_q(c, t, g):
    c.paste(FOREST_BG); sparkle(c, g, 57, 30, (220, 255, 200))
    punch(c, "q1", "LIVE-ACTION ZELDA", 560, 90, t, color=WHITE, stroke=12)
    punch(c, "q2", "GONNA EAT?", 700, 140, t - 0.05, color=GOLD, stroke=14)
    floaty(c, E_PLATE.resize((260, 260)), W / 2 - 170, 1080, g, 1, t - 0.1, 10)
    floaty(c, E_SWORD.resize((220, 220)), W / 2 + 190, 1080, g, 2, t - 0.25, 10)


def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun55", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


# CUT arm (55 mod 4 = 3): hard cut at ST[1] as house style.
B = [0.0, ST[1], at(1, 5), ST[2], at(2, 3), ST[3], at(3, 4), ST[4], ST[5], ST[6], at(6, 6), ST[7], ST[8],
     DUR + 0.1]
FNS = [s_open, s_movie, punch_in(s_notrailer), s_sept, punch_in(s_logo), s_world, punch_in(s_expect), s_time,
       s_dates, s_mario, punch_in(s_billion), s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (1.2, ST[1] - 0.1, "c1", "ZELDA MOVIE DIRECT, DEC 22", None),
    (ST[1] + 1.2, ST[2] - 0.1, "c2", "SONY PICTURES + NINTENDO", None),
    (ST[2] + 1.0, ST[3] - 0.1, "c3", "40TH ANNIVERSARY DIRECT, SEPT 8", None),
    (at(3, 4) + 0.05, ST[4] - 0.1, "c4", "TRAILER EXPECTED, NOT CONFIRMED", None),
    (ST[5] + 1.0, ST[6] - 0.1, "c5", "DIR. WES BALL (MAZE RUNNER)", None),
    (ST[6] + 1.0, at(6, 6) - 0.1, "c6", "FIRST TRAILER: OCT 2022 DIRECT", None),
]
r.TEASE = (ST[1], ST[4], "WHEN CAN WE WATCH IT?")
assert r.TEASE[1] - r.TEASE[0] <= 25
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s055_{s}.png")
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
