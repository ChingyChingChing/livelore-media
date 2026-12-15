"""Live Lore Short 047 (Faye Wong surprise EP 《是名王菲》 / Highlights, released on music platforms Dec 15 2026
with no advance promo: 6 new songs + 2 instrumental interludes; Zhang Yadong is record director and composed and
produced all 6 songs; Faye Wong wrote the lyrics for 尘埃 (Dust) and 不无非; first studio record since To Love (将爱,
2003), "23 years" per The Paper, GMW, am730, Marie Claire TW, Dimsum Daily. Google Trends HK daily feed (pulled
2026-12-15 05:40 UTC): 是名王菲 200+. Context: Eyes on Me, Final Fantasy VIII (1999); Chungking Express (1994).)
Reuses render.py and helper art from render033.py / render042.py. Usage: python3 render047.py OUT.mp4 [start end]
| python3 render047.py stills t1 t2 ...
All visuals drawn in code: generic discs, sound bars, film strips, calendars, timelines, notebook, plain text.
No cover art, photos, film or game footage, logos or brand marks; names and titles are plain text only.
Music: none (strategy.md: no music from Short 46). Tease bar on. Opening cut test: 47 mod 4 = 3 -> CUT at ST[1].
Voice: bm_george 1.26 (strategy.md speed test: odd Short).
"""

import json, math, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, label, punch, paste_center, T, gradient
from render033 import (emoji, stamp, pop, punch_in, sparkle, grid_bg, spotlights, cjk, calendar, RED, DARK,
                       INK_BG, GOLD_BG, NIGHT_BG, TEAL_BG, COBALT_BG, MAGENTA_BG)
from render042 import disc, sketchpad

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments047.json"))
ST = [s[0] for s in SEG]
PURPLE_BG = gradient((90, 40, 140), (8, 3, 14))
ROSE_BG = gradient((170, 60, 110), (16, 4, 10))
SKY_BG = gradient((30, 120, 190), (3, 10, 22))
ORANGE_BG = gradient((200, 100, 30), (24, 8, 2))
GREEN_BG = gradient((30, 120, 80), (3, 12, 6))
(E_SHOCK, E_NOTE, E_HEAD, E_FILM, E_GAME, E_PENCIL, E_CROWN, E_EYES, E_MIC, E_SPARK) = (
    emoji(ch, 150) for ch in ["😱", "🎵", "🎧", "🎞️", "🎮", "✏️", "👑", "👀", "🎤", "✨"])
TRACKS = ["尘埃", "嗯", "嘿", "INTERLUDE 1", "雾", "INTERLUDE 2", "亲爱", "不无非"]


def floaty(c, im, x, y, g, k, t, amp=14):
    paste_center(c, im, x + amp * math.sin(g * 3 + k), y + amp * math.cos(g * 2.5 + k * 1.3), *pop(t))


def spin_disc(c, g, cx, cy, col=(240, 200, 70), size=520, t=1.0):
    im = disc(col, size).rotate(-g * 120 % 360, resample=Image.BICUBIC)
    paste_center(c, im, cx, cy, *pop(t))


def bars(c, g, base=1420, col=(255, 210, 120), n=16, hmax=200):
    d = ImageDraw.Draw(c)
    bw = W / n
    for i in range(n):
        hh = 40 + hmax * abs(math.sin(g * 4 + i * 0.7)) * abs(math.sin(g * 1.3 + i))
        d.rounded_rectangle([i * bw + 10, base - hh, (i + 1) * bw - 10, base], 10, fill=col)


def player(c, t, g, cy=1050, w=760):
    d = ImageDraw.Draw(c)
    x0 = W / 2 - w / 2
    d.rounded_rectangle([x0, cy - 260, x0 + w, cy + 260], 50, fill=(250, 246, 238))
    d.rounded_rectangle([x0 + 50, cy - 210, x0 + 290, cy + 30], 30, fill=(40, 40, 52))
    paste_center(c, E_NOTE.resize((120, 120)), x0 + 170, cy - 90)
    for k in range(3):
        d.rounded_rectangle([x0 + 330, cy - 190 + 70 * k, x0 + w - 60 - 90 * k, cy - 160 + 70 * k], 14,
                            fill=(200, 196, 186))
    k = min(1, max(0, t) / 2.5)
    d.rounded_rectangle([x0 + 50, cy + 110, x0 + w - 50, cy + 130], 10, fill=(210, 206, 196))
    d.rounded_rectangle([x0 + 50, cy + 110, x0 + 50 + (w - 100) * k, cy + 130], 10, fill=RED)
    d.ellipse([x0 + 50 + (w - 100) * k - 20, cy + 100, x0 + 50 + (w - 100) * k + 20, cy + 140], fill=RED)
    d.polygon([(W / 2 - 30, cy + 170), (W / 2 - 30, cy + 240), (W / 2 + 35, cy + 205)], fill=DARK)


def timeline(c, t, cy=1050):
    d = ImageDraw.Draw(c)
    x0, x1 = 140, W - 140
    k = ease(t / 1.2)
    d.line([(x0, cy), (x1, cy)], fill=(255, 255, 255, 90), width=10)
    d.line([(x0, cy), (x0 + (x1 - x0) * k, cy)], fill=GOLD, width=16)
    for i in range(24):
        x = x0 + (x1 - x0) * i / 23
        if (x - x0) / (x1 - x0) <= k + 1e-6:
            d.ellipse([x - 9, cy - 9, x + 9, cy + 9], fill=WHITE)
    paste_center(c, T("tl03", "2003", 80, fill=WHITE, stroke=8), x0 + 40, cy - 110)
    if k > 0.95:
        paste_center(c, T("tl26", "2026", 80, fill=GOLD, stroke=8), x1 - 40, cy - 110, *pop(t - 1.2, 0.15))
    yrs = int(round(23 * k))
    paste_center(c, T(("yrs", yrs), f"{yrs} YEARS", 120, fill=WHITE, stroke=10), W / 2, cy + 230)


def filmstrip(c, g, cy=1050, col=(30, 30, 36)):
    d = ImageDraw.Draw(c)
    d.rectangle([0, cy - 230, W, cy + 230], fill=col)
    off = (g * 220) % 260
    for i in range(-1, 6):
        x = i * 260 - off
        d.rounded_rectangle([x + 20, cy - 160, x + 240, cy + 160], 16, fill=(70 + 30 * (i % 3), 120, 140 + 20 * (i % 2)))
        for yy in (cy - 205, cy + 185):
            for j in range(4):
                d.rectangle([x + 20 + j * 62, yy, x + 50 + j * 62, yy + 22], fill=(230, 230, 230))


def crystal(c, g, cx, cy, s=1.0, col=(140, 220, 255)):
    d = ImageDraw.Draw(c)
    b = 10 * math.sin(g * 2)
    pts = [(cx, cy - 260 * s + b), (cx + 110 * s, cy + b), (cx, cy + 260 * s + b), (cx - 110 * s, cy + b)]
    d.polygon(pts, fill=col)
    d.polygon([pts[0], pts[1], (cx, cy + b)], fill=tuple(min(255, v + 60) for v in col))
    d.line(pts + [pts[0]], fill=WHITE, width=6)


def notebook(c, t, cy=1060):
    paste_center(c, sketchpad(t, 700, 600), W / 2, cy, *pop(t))


def tracklist(c, t, top=700):
    d = ImageDraw.Draw(c)
    for i, nm in enumerate(TRACKS):
        lt = t - 0.12 * i
        if lt <= 0:
            continue
        y = top + i * 80
        inter = nm.startswith("INTER")
        a = ease(lt / 0.15)
        x0 = W / 2 - 380 + (1 - a) * 200
        d.rounded_rectangle([x0, y, x0 + 760, y + 66], 22, fill=(70, 70, 90) if inter else (250, 246, 238))
        num = T(("tn", i), f"{i + 1:02d}", 44, fill=GOLD if inter else RED, weight="Black")
        c.alpha_composite(num, (int(x0 + 30), int(y + 33 - num.height / 2)))
        im = T(("ti", nm), nm, 40, fill=(210, 210, 220), weight="Bold") if inter else cjk(nm, 50, DARK)
        c.alpha_composite(im, (int(x0 + 130), int(y + 33 - im.height / 2)))


# ---------- scenes ----------
def s_hook(c, t, g):
    c.paste(ROSE_BG); spotlights(c, g, ((255, 220, 230), (255, 200, 150), (220, 180, 255)))
    lt = t + 0.3  # mute-proof: hook on frame 0
    punch(c, "h1", "FAYE WONG", 560, 150, lt, color=WHITE, stroke=12)
    punch(c, "h1b", "1ST RECORD IN 23 YEARS", 720, 70, lt, color=GOLD, stroke=10)
    spin_disc(c, g, W / 2, 1100, t=lt)


def s_23(c, t, g):
    c.paste(ROSE_BG); grid_bg(c, g, (255, 200, 220), 22)
    v = int(round(23 * ease(t / 0.6)))
    paste_center(c, T(("n23", v), str(v), 420, fill=GOLD, stroke=14), W / 2, 880)
    punch(c, "h2", "YEARS", 1130, 150, t - 0.1, color=WHITE, stroke=12)
    if t > 0.7:
        paste_center(c, stamp("ZERO WARNING", 90, (255, 235, 150), -6), W / 2, 1330, *pop(t - 0.7, 0.15))


def s_surprise(c, t, g):
    c.paste(PURPLE_BG); sparkle(c, g, 171, 50, (230, 200, 255))
    punch(c, "sp1", "NO TEASER", 600, 120, t, color=WHITE, stroke=12)
    punch(c, "sp2", "NO COUNTDOWN", 750, 100, t - 0.3, color=GOLD, stroke=12)
    floaty(c, E_SHOCK.resize((300, 300)), W / 2, 1110, g, 1, t - 0.2, 12)


def s_six(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, (170, 200, 255), 22)
    punch(c, "six", "6 NEW SONGS", 580, 120, t, color=WHITE, stroke=12)
    for i in range(6):
        col = [(240, 200, 70), (255, 120, 110), (120, 220, 255), (190, 140, 255), (120, 230, 160), (255, 170, 90)][i]
        x = W / 2 + ((i % 3) - 1) * 300
        y = 930 + (i // 3) * 330
        paste_center(c, disc(col, 260).rotate(-g * 90 % 360, resample=Image.BICUBIC), x, y, *pop(t - 0.1 * i))


def s_stream(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (180, 255, 240), 22)
    punch(c, "st1", "STRAIGHT TO STREAMING", 580, 70, t, color=WHITE, stroke=12)
    player(c, t, g)


def s_ff(c, t, g):
    c.paste(SKY_BG); sparkle(c, g, 172, 60, (200, 230, 255))
    punch(c, "ff1", "EYES ON ME", 580, 130, t, color=WHITE, stroke=12)
    label(c, "THE FINAL FANTASY VIII THEME", 720, 46, GOLD, t - 0.1)
    crystal(c, g, W / 2 - 230, 1120, 0.8, (140, 220, 255))
    crystal(c, g + 1, W / 2 + 230, 1120, 0.8, (200, 160, 255))
    floaty(c, E_MIC.resize((220, 220)), W / 2, 1120, g, 2, t - 0.2, 10)


def s_film(c, t, g):
    c.paste(INK_BG); spotlights(c, g, ((255, 230, 150), (150, 230, 255), (255, 170, 200)))
    punch(c, "fl1", "CHUNGKING EXPRESS", 580, 84, t, color=WHITE, stroke=12)
    label(c, "WONG KAR-WAI'S 1994 FILM", 710, 52, GOLD, t - 0.1)
    filmstrip(c, g, 1080)


def s_2003(c, t, g):
    c.paste(ORANGE_BG); grid_bg(c, g, (255, 220, 170), 22)
    punch(c, "y03", "LAST ALBUM: TO LOVE", 580, 74, t, color=WHITE, stroke=12)
    paste_center(c, calendar("RELEASED", "2003"), W / 2, 1060, *pop(t - 0.05))


def s_gap(c, t, g):
    c.paste(NIGHT_BG); sparkle(c, g, 173, 40, (200, 220, 255))
    punch(c, "gap", "THE GAP", 580, 130, t, color=GOLD, stroke=12)
    timeline(c, t)


def s_title(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 174, 50, (255, 240, 170))
    punch(c, "tt1", "THE NEW EP", 580, 110, t, color=WHITE, stroke=12)
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([W / 2 - 400, 760, W / 2 + 400, 1260], 40, fill=(250, 246, 238))
    paste_center(c, cjk("是名王菲", 190, DARK), W / 2, 960, *pop(t - 0.1))
    label(c, "SHI MING WANG FEI", 1160, 56, RED, t - 0.3)


def s_named(c, t, g):
    c.paste(MAGENTA_BG); grid_bg(c, g, (255, 200, 240), 22)
    label(c, "ROUGHLY:", 600, 64, GOLD, t)
    punch(c, "nm1", "\"NAMED", 820, 140, t - 0.05, color=WHITE, stroke=12)
    punch(c, "nm2", "FAYE WONG\"", 1000, 140, t - 0.15, color=WHITE, stroke=12)
    floaty(c, E_SPARK.resize((180, 180)), W / 2, 1270, g, 3, t - 0.3, 10)


def s_producer(c, t, g):
    c.paste(PURPLE_BG); spotlights(c, g, ((255, 220, 150), (200, 160, 255), (160, 210, 255)))
    punch(c, "pr1", "ZHANG YADONG", 580, 104, t, color=WHITE, stroke=12)
    label(c, "HER LONGTIME PRODUCER", 720, 54, GOLD, t - 0.1)
    floaty(c, E_HEAD.resize((260, 260)), W / 2, 1000, g, 4, t - 0.2, 10)
    bars(c, g, 1400, (200, 170, 255))


def s_reunion(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, (170, 200, 255), 22)
    punch(c, "ru1", "SAME DUO", 580, 130, t, color=WHITE, stroke=12)
    punch(c, "ru2", "AS TO LOVE", 730, 100, t - 0.1, color=GOLD, stroke=12)
    spin_disc(c, g, W / 2 - 200, 1130, (240, 200, 70), 380, t - 0.15)
    spin_disc(c, g + 0.5, W / 2 + 200, 1130, (255, 140, 160), 380, t - 0.3)


def s_lyrics(c, t, g):
    c.paste(GREEN_BG); grid_bg(c, g, (200, 255, 210), 22)
    punch(c, "ly1", "SHE WROTE THE LYRICS", 580, 70, t, color=WHITE, stroke=12)
    notebook(c, t, 950)
    floaty(c, E_PENCIL.resize((180, 180)), W / 2 + 300, 720, g, 5, t - 0.2, 12)
    label(c, "FOR 2 OF THE 6 SONGS", 1310, 54, GOLD, t - 0.4)


def s_tracks(c, t, g):
    c.paste(INK_BG); sparkle(c, g, 175, 30, (200, 200, 220))
    punch(c, "tr1", "6 SONGS + 2 BREAKS", 560, 88, t, color=WHITE, stroke=12)
    tracklist(c, t, 660)


def s_promo(c, t, g):
    c.paste(ORANGE_BG)
    grid_bg(c, g, (255, 220, 170), 22)
    punch(c, "pm1", "ZERO PROMO", 600, 140, t, color=WHITE, stroke=12)
    floaty(c, E_CROWN.resize((300, 300)), W / 2, 980, g, 6, t - 0.1, 12)
    label(c, "LEGEND BEHAVIOUR", 1260, 64, GOLD, t - 0.3)


def s_nocap(c, t, g):
    c.paste(MAGENTA_BG); grid_bg(c, g, (255, 200, 240), 22)
    paste_center(c, stamp("NO CAP", 200, (255, 235, 150), -8), W / 2, 950, *pop(t, 0.15))


def s_q(c, t, g):
    c.paste(TEAL_BG); sparkle(c, g, 176, 60, (200, 255, 240))
    punch(c, "q1", "WOULD YOU", 600, 130, t, color=WHITE, stroke=12)
    punch(c, "q2", "STREAM IT?", 750, 120, t - 0.05, color=GOLD, stroke=12)
    floaty(c, E_EYES.resize((240, 240)), W / 2, 1080, g, 7, t - 0.1, 10)


def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun47", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


# CUT arm (47 mod 4 = 3): hard scene change at ST[1].
B = [0.0, at(0, 4), ST[1], at(1, 2), at(1, 4), ST[2], ST[3], ST[4], at(4, 3), ST[5], at(5, 3), ST[6], at(6, 3),
     ST[7], ST[8], at(8, 2), at(8, 6), ST[9], ST[10], DUR + 0.1]
FNS = [s_hook, s_23, punch_in(s_surprise), s_six, s_stream, s_ff, s_film, s_2003, s_gap, s_title, s_named,
       s_producer, s_reunion, s_lyrics, s_tracks, s_promo, punch_in(s_nocap), s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (at(0, 2) + 0.05, at(0, 6) - 0.1, "c1", "OUT DEC 15, 2026", None),
    (ST[1] + 0.05, ST[2] - 0.1, "c2", "NO PRE-RELEASE PROMO", None),
    (ST[2] + 0.05, ST[3] - 0.1, "c3", "GAME THEME, 1999", None),
    (ST[4] + 0.05, at(4, 3) - 0.1, "c4", "HER LAST STUDIO ALBUM", None),
    (ST[6] + 0.05, at(6, 3) - 0.1, "c5", "RECORD DIRECTOR + COMPOSER", None),
    (at(6, 3) + 0.05, ST[7] - 0.1, "c6", "HE PRODUCED TO LOVE (2003)", None),
    (ST[8] + 0.05, at(8, 2) - 0.1, "c7", "HER LYRICS: TRACKS 1 + 8", None),
]
r.TEASE = (ST[1], ST[6], "WHO MADE IT WITH HER?")
assert r.TEASE[1] - r.TEASE[0] <= 25
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s047_{s}.png")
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
