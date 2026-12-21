"""Live Lore Short 059 (Robert Pattinson was cast as James Bond (Nov 16 2026) for Denis Villeneuve's Bond 26, filming
reportedly from 2027, no release date; meanwhile IO Interactive + Amazon MGM confirmed a sequel to the video game
007 First Light on Dec 18 2026, with Patrick Gibson returning as Bond; First Light (May 27 2026) has sold 5M+ copies;
IOI says the game has no connection to the film.)
Reuses render.py and helper art from render033.
Usage: python3 render059.py OUT.mp4 [start end] | python3 render059.py stills t1 t2 ...
All visuals drawn in code: tuxedo silhouettes (no faces, no likeness), a drawn gamepad, a plain game box with text,
a film clapboard, calendars, a counter, a broken chain. No photos, posters, key art, logos (no 007 gun-barrel or
studio marks), actors or footage; names are plain text.
Music: none (strategy.md: no music from Short 46). Tease bar on. Opening cut test: 59 mod 4 = 3 -> CUT at ST[1].
Voice: bm_george 1.26 (speed test: mod 4 = 3 -> 1.26).
"""

import json, math, random, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, punch, paste_center, T, gradient
from render033 import (emoji, stamp, pop, punch_in, sparkle, grid_bg, calendar, gamepad, RED, DARK,
                       INK_BG, GOLD_BG, NIGHT_BG, TEAL_BG, COBALT_BG, MAGENTA_BG)

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments059.json"))
ST = [s[0] for s in SEG]
VELVET = gradient((120, 14, 24), (12, 2, 4))
CASINO = gradient((14, 80, 56), (2, 12, 8))
SILVER = (205, 212, 225)
E_GAME, E_FILM, E_Q, E_EYES, E_CLOCK, E_MART, E_FIRE, E_CHAIN = (
    emoji(ch, 150) for ch in ["🎮", "🎬", "❓", "👀", "⏰", "🍸", "🔥", "⛓️"])


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


def floaty(c, im, x, y, g, k, t, amp=14):
    paste_center(c, im, x + amp * math.sin(g * 3 + k), y + amp * math.cos(g * 2.5 + k * 1.3), *pop(t))


def tux(h=560, body=(12, 12, 16), tie=(10, 10, 12)):
    """Generic tuxedo silhouette: head, shoulders, white shirt V, bow tie. No face."""
    w = int(h * 0.62)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    hr = w * 0.2
    d.ellipse([w / 2 - hr, 0, w / 2 + hr, 2.3 * hr], fill=body + (255,))
    top = h * 0.36
    d.rounded_rectangle([w * 0.04, top, w * 0.96, h], int(w * 0.18), fill=body + (255,))
    d.polygon([(w * 0.36, top), (w * 0.64, top), (w / 2, h * 0.74)], fill=(245, 245, 248, 255))
    bx, by, bs = w / 2, top + h * 0.05, w * 0.09
    d.polygon([(bx, by), (bx - bs * 1.6, by - bs), (bx - bs * 1.6, by + bs)], fill=tie + (255,))
    d.polygon([(bx, by), (bx + bs * 1.6, by - bs), (bx + bs * 1.6, by + bs)], fill=tie + (255,))
    d.line([(w * 0.36, top), (w / 2, h * 0.74), (w * 0.64, top)], fill=(60, 60, 70, 255), width=4)
    return im


def rim(im, col, a=150):
    """Coloured glow behind a silhouette so it reads on dark backgrounds."""
    from PIL import ImageFilter
    m = im.split()[3].filter(ImageFilter.GaussianBlur(18))
    g = Image.new("RGBA", im.size, col + (0,))
    g.putalpha(m.point(lambda v: min(255, int(v * a / 100))))
    out = Image.new("RGBA", im.size, (0, 0, 0, 0))
    out.alpha_composite(g)
    out.alpha_composite(im)
    return out


TUX = rim(tux(560), GOLD)
TUX_B = rim(tux(560), (120, 200, 255))
TUX_S = rim(tux(400), GOLD)
TUX_SB = rim(tux(400), (120, 200, 255))


def game_box(w=440):
    h = int(w * 1.25)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w, h], 22, fill=(20, 26, 40, 255))
    d.rounded_rectangle([0, 0, w, h * 0.12], 22, fill=(40, 90, 200, 255))
    d.rectangle([0, h * 0.08, w, h * 0.12], fill=(40, 90, 200, 255))
    for i in range(7):  # sunrise rays = "first light"
        a = math.radians(200 + i * 20)
        cx, cy = w / 2, h * 0.78
        d.line([(cx, cy), (cx + math.cos(a) * w, cy + math.sin(a) * w)], fill=(255, 190, 80, 90), width=14)
    d.pieslice([w * 0.2, h * 0.6, w * 0.8, h * 0.96], 180, 360, fill=(255, 170, 60, 255))
    t1 = r.text_img("007", int(w * 0.3), fill=WHITE, weight="Black")
    t2 = r.text_img("FIRST LIGHT", int(w * 0.13), fill=GOLD, weight="ExtraBold")
    im.alpha_composite(t1, (int((w - t1.width) / 2), int(h * 0.18)))
    im.alpha_composite(t2, (int((w - t2.width) / 2), int(h * 0.45)))
    return im


def clapboard(w=420, txt="BOND 26"):
    h = int(w * 0.85)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([0, h * 0.25, w, h], fill=(25, 25, 30, 255))
    d.rectangle([0, 0, w, h * 0.2], fill=(240, 240, 240, 255))
    for i in range(6):
        x = i * w / 5
        d.polygon([(x, 0), (x + w * 0.1, 0), (x + w * 0.02, h * 0.2), (x - w * 0.08, h * 0.2)], fill=(25, 25, 30, 255))
    for k in range(3):
        y = h * (0.42 + k * 0.18)
        d.line([(w * 0.06, y), (w * 0.94, y)], fill=(200, 200, 210, 255), width=4)
    tx = r.text_img(txt, int(w * 0.13), fill=WHITE, weight="ExtraBold")
    im.alpha_composite(tx, (int((w - tx.width) / 2), int(h * 0.27)))
    return im


GBOX = game_box()
CLAP = clapboard()


def s_open(c, t, g):
    """CUT arm hook: gold-rimmed tux, PATTINSON = NEW BOND, then a blue second tux slides in + 'NOT THE ONLY ONE?!'."""
    lt = t + 0.3  # hook text on frame 0 (mute-proof)
    c.paste(NIGHT_BG); sparkle(c, g, 59, 26, (255, 230, 160))
    b = at(0, 3)  # "BUT HE'S NOT"
    if t < b:
        paste_center(c, TUX, W / 2, 1120 + 6 * math.sin(g * 2))
    else:
        k = ease((t - b) / 0.35)
        paste_center(c, TUX, W / 2 - 230 * k, 1120 + 6 * math.sin(g * 2))
        paste_center(c, TUX_B, W / 2 + 230 + 400 * (1 - k), 1120 + 6 * math.cos(g * 2))
        paste_center(c, E_Q.resize((120, 120)), W / 2 + 230, 760 + 10 * math.sin(g * 3), *pop(t - b - 0.2))
    punch(c, "h1", "ROBERT PATTINSON", 560, 92, lt, color=WHITE, stroke=12)
    punch(c, "h2", "= NEW JAMES BOND", 680, 88, lt - 0.05, color=GOLD, stroke=12)
    if t > at(0, 4):
        paste_center(c, stamp("NOT THE ONLY ONE?!", 64, (255, 90, 90)), W / 2, 1260, *pop(t - at(0, 4), 0.15))


def s_other(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, (120, 200, 255), 24)
    punch(c, "o1", "THE OTHER BOND", 690, 96, t, color=WHITE, stroke=12)
    paste_center(c, TUX_B, W / 2, 1075 + 6 * math.sin(g * 2), *pop(t))
    paste_center(c, stamp("SEQUEL!", 90, GOLD), W / 2, 1230, *pop(t - 0.35, 0.15))


def s_notyet(c, t, g):
    c.paste(INK_BG)
    punch(c, "ny1", "PATTINSON'S MOVIE", 690, 82, t, color=WHITE, stroke=10)
    paste_center(c, CLAP, W / 2, 1000 + 6 * math.sin(g * 2), *pop(t))
    paste_center(c, stamp("NOT FILMING YET", 70, (255, 90, 90)), W / 2, 1250, *pop(t - 0.3, 0.15))


def s_gibson(c, t, g):
    c.paste(CASINO); sparkle(c, g, 7, 20, (160, 255, 200))
    punch(c, "gb1", "PATRICK GIBSON", 690, 100, t, color=WHITE, stroke=12)
    paste_center(c, TUX_SB, W / 2, 980 + 6 * math.sin(g * 2), *pop(t))
    paste_center(c, gamepad(360), W / 2, 1240, *pop(t - 0.25))


def s_box(c, t, g):
    c.paste(GOLD_BG); grid_bg(c, g, (255, 220, 150), 22)
    punch(c, "bx1", "THE VIDEO GAME", 690, 88, t, color=WHITE, stroke=12)
    paste_center(c, GBOX, W / 2, 1050 + 6 * math.sin(g * 2), *pop(t))
    floaty(c, E_GAME.resize((150, 110)), 150, 1150, g, 1, t - 0.2, 10)
    floaty(c, E_MART.resize((120, 150)), W - 150, 1150, g, 2, t - 0.3, 10)


def s_may(c, t, g):
    c.paste(MAGENTA_BG); sparkle(c, g, 21, 26, (255, 200, 240))
    punch(c, "my1", "RELEASED", 690, 96, t, color=WHITE, stroke=12)
    paste_center(c, calendar("2026", "MAY", (40, 90, 200)).resize((440, 440)), W / 2, 1000, *pop(t - 0.1))


def s_5m(c, t, g):
    c.paste(INK_BG); sparkle(c, g, 5, 30, (255, 230, 160))
    punch(c, "fm1", "COPIES SOLD", 690, 96, t, color=WHITE, stroke=12)
    v = int(5_000_000 * ease(t / 0.9))
    txt = f"{v:,}+" if t > 0.9 else f"{v:,}"
    paste_center(c, T(("cnt", txt), txt, 140, fill=GOLD, stroke=12), W / 2, 950)
    for k in range(5):
        floaty(c, E_GAME.resize((130, 96)), 150 + k * 195, 1120 + 50 * (k % 2), g, k, t - 0.3 - 0.08 * k, 12)


def s_dec18(c, t, g):
    c.paste(VELVET); sparkle(c, g, 18, 24, (255, 200, 180))
    punch(c, "d1", "SEQUEL CONFIRMED", 690, 88, t, color=GOLD, stroke=12)
    paste_center(c, calendar("DEC", "18", RED).resize((400, 400)), W / 2, 1010, *pop(t - 0.1))
    floaty(c, E_FIRE.resize((140, 160)), 200, 1230, g, 1, t - 0.3, 10)
    floaty(c, E_GAME.resize((150, 110)), W - 200, 1230, g, 2, t - 0.35, 10)


def s_back(c, t, g):
    c.paste(CASINO); grid_bg(c, g, (160, 255, 200), 18)
    punch(c, "bk1", "GIBSON IS", 690, 96, t, color=WHITE, stroke=12)
    punch(c, "bk2", "BACK AS BOND", 820, 110, t - 0.05, color=GOLD, stroke=12)
    paste_center(c, TUX_SB, W / 2 - 150, 1130 + 6 * math.sin(g * 2), *pop(t - 0.1))
    paste_center(c, GBOX.resize((240, 300)), W / 2 + 200, 1150, *pop(t - 0.25))


def s_cast(c, t, g):
    c.paste(NIGHT_BG); sparkle(c, g, 11, 22, (255, 230, 160))
    punch(c, "ca1", "PATTINSON CAST", 690, 92, t, color=WHITE, stroke=12)
    paste_center(c, calendar("CAST", "NOV", (190, 40, 50)).resize((400, 400)), W / 2 - 200, 1000, *pop(t - 0.1))
    paste_center(c, TUX_S, W / 2 + 230, 1020 + 6 * math.sin(g * 2), *pop(t - 0.25))


def s_2027(c, t, g):
    c.paste(INK_BG)
    punch(c, "y1", "FILMING", 690, 96, t, color=WHITE, stroke=12)
    punch(c, "y2", "2027", 890, 240, t - 0.1, color=GOLD, stroke=16)
    paste_center(c, CLAP.resize((330, 280)), W / 2 - 200, 1200, *pop(t - 0.2))
    floaty(c, E_CLOCK.resize((170, 170)), W / 2 + 220, 1200, g, 1, t - 0.3, 10)


def s_zero(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (160, 255, 240), 20)
    punch(c, "z1", "ZERO CONNECTION", 690, 90, t, color=WHITE, stroke=12)
    paste_center(c, GBOX.resize((300, 375)), 250, 1020, *pop(t - 0.1))
    paste_center(c, CLAP.resize((340, 290)), W - 250, 1020, *pop(t - 0.2))
    if t > 0.4:
        d = ImageDraw.Draw(c)
        a = ease((t - 0.4) / 0.2)
        d.line([(430, 1020), (430 + 220 * a, 1020)], fill=(255, 255, 255, 255), width=10)
        paste_center(c, T("x", "X", 150, fill=(255, 90, 90), stroke=10), W / 2, 1020, *pop(t - 0.6, 0.12))


def s_two(c, t, g):
    c.paste(VELVET); sparkle(c, g, 2, 30, (255, 230, 160))
    punch(c, "tw1", "2 BONDS", 690, 140, t, color=GOLD, stroke=14)
    punch(c, "tw2", "AT ONCE", 850, 100, t - 0.05, color=WHITE, stroke=12)
    paste_center(c, TUX_S, W / 2 - 200, 1170 + 6 * math.sin(g * 2), *pop(t - 0.1))
    paste_center(c, TUX_SB, W / 2 + 200, 1170 + 6 * math.cos(g * 2), *pop(t - 0.2))


def s_q(c, t, g):
    c.paste(COBALT_BG); sparkle(c, g, 9, 24, (180, 210, 255))
    punch(c, "qq1", "WHICH BOND", 690, 110, t, color=WHITE, stroke=12)
    punch(c, "qq2", "ARE YOU PICKING?", 830, 80, t - 0.05, color=GOLD, stroke=12)
    floaty(c, E_FILM.resize((200, 200)), W / 2 - 210, 1080, g, 1, t - 0.1, 10)
    floaty(c, E_GAME.resize((230, 170)), W / 2 + 210, 1080, g, 2, t - 0.2, 10)
    paste_center(c, T("vs", "VS", 110, fill=WHITE, stroke=10), W / 2, 1080, *pop(t - 0.3))


def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun59", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


# CUT arm (59 mod 4 = 3): hard cut at ST[1] as house style.
B = [0.0, ST[1], at(1, 3), ST[2], at(2, 3), ST[3], at(3, 2), ST[4], at(4, 3), ST[5], at(5, 3), ST[6], at(6, 4),
     ST[7], ST[8], DUR + 0.1]
FNS = [s_open, s_other, punch_in(s_notyet), s_gibson, punch_in(s_box), s_may, punch_in(s_5m), s_dec18,
       punch_in(s_back), s_cast, punch_in(s_2027), s_zero, punch_in(s_two), s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (1.2, ST[1] - 0.1, "c1", "CAST NOV 2026 (BOND 26)", None),
    (ST[1] + 1.2, ST[2] - 0.1, "c2", "THE VIDEO GAME BOND", None),
    (ST[2] + 1.0, ST[3] - 0.1, "c3", "IO INTERACTIVE + AMAZON", None),
    (ST[3] + 1.0, ST[4] - 0.1, "c4", "OUT MAY 27, 2026", None),
    (ST[4] + 1.0, ST[5] - 0.1, "c5", "NO RELEASE DATE YET", None),
    (ST[5] + 1.0, ST[6] - 0.1, "c6", "DIR. DENIS VILLENEUVE", None),
    (ST[6] + 1.0, ST[7] - 0.1, "c7", "PER IO INTERACTIVE", None),
]
r.TEASE = (ST[1], ST[5], "WHEN DOES PATTINSON FILM?")
assert r.TEASE[1] - r.TEASE[0] <= 25
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s059_{s}.png")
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
