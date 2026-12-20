"""Live Lore Short 057 (Xbox and Skydance announce, Dec 18 2026, the first Halo feature film and a Warcraft TV series
exec-produced by Fallout's Jonathan Nolan and Lisa Joy (Kilter Films); the Halo live-action series was cancelled by
Paramount+ after 2 seasons in July 2024; Halo has been in movie development on and off since 2005; Skydance merged
with Paramount in 2025; Warcraft (2016) was panned by critics but grossed ~$439M worldwide; no cast or date yet.)
Reuses render.py and helper art from render033.
Usage: python3 render057.py OUT.mp4 [start end] | python3 render057.py stills t1 t2 ...
All visuals drawn in code: a starfield with a generic glowing ring world, a drawn TV with a CANCELLED stamp, a film
reel and clapperboard, sword/shield emoji, a radiation emoji, calendars, two merging blocks, a tomato meter, money
counter, empty director chairs. No game art, logos, characters (no Master Chief), photos or footage; names are text.
Music: none (strategy.md: no music from Short 46). Tease bar on. Opening cut test: 57 mod 4 = 1 -> CONTINUOUS.
Voice: bm_george 1.18 (speed test: mod 4 = 1 -> 1.18).
"""

import json, math, random, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, punch, paste_center, T, gradient
from render033 import (emoji, stamp, pop, punch_in, sparkle, grid_bg, calendar, counter, spotlights, RED, DARK,
                       INK_BG, GOLD_BG, NIGHT_BG, TEAL_BG, COBALT_BG, MAGENTA_BG)

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments057.json"))
ST = [s[0] for s in SEG]
SPACE_BG = gradient((16, 24, 60), (1, 2, 8))
RAD_BG = gradient((150, 140, 20), (18, 16, 2))
EMBER_BG = gradient((160, 50, 20), (18, 4, 2))
GREEN_BG = gradient((20, 110, 60), (2, 14, 6))
HALO_BLUE = (120, 200, 255)
GREEN = (60, 200, 110)
E_SWORD, E_SHIELD, E_RAD, E_FIRE, E_TOMATO, E_MONEY, E_CHAIR, E_Q, E_ROCKET, E_CLAP, E_HOURGLASS, E_HANDS = (
    emoji(ch, 150) for ch in ["⚔️", "🛡️", "☢️", "🔥", "🍅", "💸", "🪑", "❓", "🚀", "🎬", "⏳", "🤝"])


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


def floaty(c, im, x, y, g, k, t, amp=14):
    paste_center(c, im, x + amp * math.sin(g * 3 + k), y + amp * math.cos(g * 2.5 + k * 1.3), *pop(t))


def stars(c, g, n=90, seed=7):
    d = ImageDraw.Draw(c)
    rnd = random.Random(seed)
    for _ in range(n):
        x, y, s = rnd.randint(0, W), rnd.randint(0, H), rnd.choice([2, 3, 4])
        a = 140 + int(110 * (0.5 + 0.5 * math.sin(g * 2 + x)))
        d.ellipse([x - s, y - s, x + s, y + s], fill=(a, a, 255))


def ring_world(w=760, tilt=0.28, spin=0.0):
    """Generic glowing ring in space (a plain ellipse band, not any game's art)."""
    h = int(w * tilt)
    im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for k, a in ((26, 50), (18, 90), (10, 255)):
        d.ellipse([20 - k / 2, 20 - k / 2, w + 20 + k / 2, h + 20 + k / 2], outline=HALO_BLUE + (a,), width=k)
    x = 20 + w / 2 + (w / 2) * math.cos(spin)
    y = 20 + h / 2 + (h / 2) * math.sin(spin)
    d.ellipse([x - 10, y - 10, x + 10, y + 10], fill=(255, 255, 255, 255))
    return im


def tv(c, g, cx=W / 2, cy=1080, w=760, h=450, text="HALO: THE SERIES"):
    d = ImageDraw.Draw(c)
    d.rectangle([cx - 20, cy + h / 2, cx + 20, cy + h / 2 + 80], fill=(60, 60, 70))
    d.rounded_rectangle([cx - 180, cy + h / 2 + 70, cx + 180, cy + h / 2 + 100], 12, fill=(60, 60, 70))
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], 30, fill=(20, 20, 26), outline=(90, 90, 110),
                        width=10)
    d.rounded_rectangle([cx - w / 2 + 26, cy - h / 2 + 26, cx + w / 2 - 26, cy + h / 2 - 26], 18, fill=(20, 50, 130))
    for i in range(6):
        x = cx - w / 2 + 40 + ((g * 160 + i * 140) % (w - 80))
        d.rectangle([x, cy - h / 2 + 40, x + 40, cy + h / 2 - 40], fill=(30, 66, 150))
    paste_center(c, T(("tvt", text), text, 76, fill=WHITE, stroke=8), cx, cy)


def reel(size=360, spin=0.0, col=(225, 225, 235)):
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


def clapper(text, w=620, open_=0.0):
    h = int(w * 0.62)
    im = Image.new("RGBA", (w + 40, h + 200), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    top = 150
    d.rounded_rectangle([20, top, w + 20, top + h], 18, fill=(28, 28, 34, 255), outline=(220, 220, 230, 255), width=6)
    tx = r.text_img(text, 70, fill=WHITE, weight="Black")
    if tx.width > w - 60:
        tx = tx.resize((w - 60, int(tx.height * (w - 60) / tx.width)))
    im.alpha_composite(tx, (20 + (w - tx.width) // 2, top + (h - tx.height) // 2))
    bar = Image.new("RGBA", (w, 70), (0, 0, 0, 0))
    bd = ImageDraw.Draw(bar)
    bd.rectangle([0, 0, w, 70], fill=(240, 240, 245, 255))
    for k in range(7):
        bd.polygon([(k * 100, 0), (k * 100 + 50, 0), (k * 100 + 10, 70), (k * 100 - 40, 70)], fill=(28, 28, 34, 255))
    bar = bar.rotate(18 * open_, expand=True, resample=Image.BICUBIC, center=(0, 70))
    im.alpha_composite(bar, (20, max(0, top - bar.height + 6)))
    return im


def s_open(c, t, g):
    """CONTINUOUS opening (57 mod 4 = 1): sentences 1 and 2 share this space scene; only words and props change."""
    lt = t + 0.3  # hook on frame 0 (mute-proof)
    s1 = ST[1]
    k = 1.0 + 0.05 * ease((t - s1) / 5.0) if t > s1 else 1.0  # slow push-in during sentence 2
    tmp = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    tmp.paste(SPACE_BG)
    stars(tmp, g)
    paste_center(tmp, ring_world(900, 0.28, g * 0.8), W / 2, 1790 + 10 * math.sin(g))
    bigger = at(0, 4)  # "SO XBOX IS GOING EVEN BIGGER"
    if t < s1:
        if t < bigger:  # the TV with a cancelled stamp
            tv(tmp, g, W / 2, 1020)
            if t > at(0, 1):
                paste_center(tmp, stamp("CANCELLED", 110, (255, 80, 80), -10), W / 2, 1000, *pop(t - at(0, 1), 0.15))
        else:  # TV drops away, a film reel rises up bigger
            lt2 = t - bigger
            y = 1020 - 40 * ease(lt2 / 0.4)
            sc = 1.0 + 0.25 * ease(lt2 / 0.5)
            paste_center(tmp, reel(420, g * 3), W / 2, y, sc)
            paste_center(tmp, E_ROCKET.resize((170, 170)), W / 2 + 330, 860 - 60 * ease(lt2 / 0.6), *pop(lt2 - 0.1))
    else:
        lt3 = t - s1
        movie = at(1, 3)
        wc = at(1, 4)
        op = min(1.0, 0.5 + 0.5 * math.sin(g * 6)) if t > movie else 0.0
        paste_center(tmp, clapper("HALO: THE MOVIE", 600, op), W / 2 - (170 if t > wc else 0) * ease((t - wc) / 0.4),
                     1090, 0.82 if t > wc else 1.0)
        if t > wc:
            lt4 = t - wc
            paste_center(tmp, E_SWORD.resize((210, 210)), W / 2 + 300, 1000, *pop(lt4))
            paste_center(tmp, E_SHIELD.resize((180, 180)), W / 2 + 300, 1210, *pop(lt4 - 0.15))
    if k > 1.0:
        big = tmp.resize((int(W * k), int(H * k)), Image.BILINEAR)
        ox, oy = (big.width - W) // 2, (big.height - H) // 2
        tmp = big.crop((ox, oy, ox + W, oy + H))
    c.paste(tmp)
    if t < s1:
        punch(c, "h1", "HALO'S TV SHOW", 560, 96, lt, color=WHITE, stroke=12)
        if t < bigger:
            punch(c, "h2", "GOT CANCELLED", 690, 100, lt - 0.05, color=(255, 120, 120), stroke=12)
        else:
            punch(c, "h3", "XBOX GOES BIGGER", 690, 96, t - bigger, color=GOLD, stroke=12)
    else:
        lt3 = t - s1
        if t < at(1, 4):
            punch(c, "o1", "FIRST EVER", 600, 110, lt3, color=WHITE, stroke=12)
            if t > at(1, 2):
                punch(c, "o2", "HALO MOVIE", 730, 120, t - at(1, 2), color=HALO_BLUE, stroke=12)
        else:
            punch(c, "o3", "+ A WARCRAFT", 600, 110, t - at(1, 4), color=WHITE, stroke=12)
            punch(c, "o4", "TV SHOW", 730, 120, t - at(1, 4) - 0.1, color=GOLD, stroke=12)


def s_fallout(c, t, g):
    c.paste(RAD_BG); sparkle(c, g, 57, 26, (255, 250, 170))
    punch(c, "fo1", "THE FALLOUT", 560, 110, t, color=WHITE, stroke=12)
    punch(c, "fo2", "PRODUCERS", 690, 110, t - 0.05, color=GOLD, stroke=12)
    floaty(c, E_RAD.resize((260, 260)), W / 2, 1060, g, 1, t - 0.15, 10)


def s_names(c, t, g):
    c.paste(GREEN_BG); grid_bg(c, g, (170, 255, 190), 20)
    punch(c, "nm1", "JONATHAN NOLAN", 640, 96, t, color=WHITE, stroke=12)
    punch(c, "nm2", "+ LISA JOY", 780, 110, t - 0.25, color=GOLD, stroke=12)
    floaty(c, E_SWORD.resize((200, 200)), W / 2 - 200, 1120, g, 1, t - 0.4, 10)
    floaty(c, E_SHIELD.resize((180, 180)), W / 2 + 200, 1120, g, 2, t - 0.55, 10)


def s_2005(c, t, g):
    c.paste(NIGHT_BG); stars(c, g, 60, 3)
    punch(c, "y1", "IN THE WORKS", 560, 104, t, color=WHITE, stroke=12)
    paste_center(c, calendar("SINCE", "2005", (60, 110, 200)), W / 2, 1040, *pop(t - 0.1))


def s_years(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (150, 200, 255), 18)
    n = 2005 + int(round(21 * ease(t / 1.0)))
    paste_center(c, T(("yr", n), str(n), 230, fill=GOLD, stroke=12), W / 2, 720)
    punch(c, "y2", "STILL NO MOVIE", 900, 90, t - 0.2, color=WHITE, stroke=12)
    floaty(c, E_HOURGLASS.resize((240, 240)), W / 2, 1180, g, 2, t - 0.3, 10)


def s_axed(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, (170, 200, 255), 22)
    punch(c, "ax1", "AXED IN 2024", 560, 104, t, color=(255, 130, 130), stroke=12)
    tv(c, g, W / 2, 1060, 720, 420, "SEASON 3?")
    if t > 0.5:
        paste_center(c, stamp("NOPE", 120, (255, 80, 80), 8), W / 2 + 230, 860, *pop(t - 0.5, 0.15))


def block(text, col, w=420, h=260):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle([0, 0, w - 1, h - 1], 30, fill=col + (255,))
    tx = r.text_img(text, 64, fill=WHITE, weight="Black")
    if tx.width > w - 40:
        tx = tx.resize((w - 40, int(tx.height * (w - 40) / tx.width)))
    im.alpha_composite(tx, ((w - tx.width) // 2, (h - tx.height) // 2))
    return im


def s_merge(c, t, g):
    c.paste(MAGENTA_BG); sparkle(c, g, 58, 24, (255, 200, 255))
    punch(c, "mg1", "NOW SKYDANCE", 560, 96, t, color=WHITE, stroke=12)
    m = ease((t - 0.3) / 0.8)
    paste_center(c, block("SKYDANCE", (70, 90, 200)), W / 2 - 250 + 40 * m, 1020)
    paste_center(c, block("PARAMOUNT", (40, 120, 220)), W / 2 + 250 - 40 * m, 1020)
    if t > 1.0:
        paste_center(c, E_HANDS.resize((190, 190)), W / 2, 1300, *pop(t - 1.0))


def s_making(c, t, g):
    c.paste(SPACE_BG); stars(c, g, 80, 11)
    punch(c, "mk1", "IS MAKING", 560, 110, t, color=WHITE, stroke=12)
    punch(c, "mk2", "THE MOVIE", 690, 120, t - 0.05, color=HALO_BLUE, stroke=12)
    paste_center(c, ring_world(700, 0.3, g), W / 2, 1120)
    paste_center(c, clapper("HALO", 420, 0.5 + 0.5 * math.sin(g * 5)), W / 2, 1040, *pop(t - 0.15))


def tomato_meter(c, t, cy=1080, val=28):
    d = ImageDraw.Draw(c)
    x0, x1 = 180, W - 180
    d.rounded_rectangle([x0, cy - 40, x1, cy + 40], 40, fill=(50, 30, 30))
    f = ease(t / 0.9) * val / 100
    d.rounded_rectangle([x0, cy - 40, x0 + (x1 - x0) * max(f, 0.08), cy + 40], 40, fill=(235, 80, 60))
    d.line([(x0 + (x1 - x0) * 0.6, cy - 70), (x0 + (x1 - x0) * 0.6, cy + 70)], fill=WHITE, width=6)
    paste_center(c, T("fresh60", "FRESH LINE 60%", 44, fill=WHITE, weight="Bold"), x0 + (x1 - x0) * 0.6, cy + 110)


def s_roasted(c, t, g):
    c.paste(EMBER_BG); sparkle(c, g, 59, 26, (255, 180, 120))
    punch(c, "rs1", "WARCRAFT 2016", 560, 104, t, color=WHITE, stroke=12)
    punch(c, "rs2", "ROASTED", 690, 130, t - 0.1, color=(255, 140, 90), stroke=12)
    tomato_meter(c, t - 0.3, 1000)
    floaty(c, E_TOMATO.resize((200, 200)), W / 2 - 220, 1290, g, 1, t - 0.4, 10)
    floaty(c, E_FIRE.resize((200, 200)), W / 2 + 220, 1290, g, 2, t - 0.5, 10)


def s_money(c, t, g):
    c.paste(GOLD_BG); spotlights(c, g, ((255, 230, 150), (255, 200, 120), (255, 255, 200)))
    punch(c, "mn1", "BUT STILL MADE", 560, 100, t, color=WHITE, stroke=12)
    counter(c, t - 0.1, 439, 760, 200, GOLD, 0.9, 0)
    for i in range(6):
        rnd = random.Random(i)
        y = 930 + ((g * 300 + rnd.randint(0, 500)) % 450)
        paste_center(c, E_MONEY.resize((110, 110)), 140 + i * 160, y, 1.0, 0.9)
    paste_center(c, T("ww", "WORLDWIDE", 70, fill=WHITE, stroke=8), W / 2, 920, alpha=ease((t - 0.6) / 0.2))


def s_nocast(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (200, 200, 220), 16)
    punch(c, "nc1", "NO CAST", 560, 130, t, color=WHITE, stroke=12)
    punch(c, "nc2", "NO DATE", 700, 130, t - 0.2, color=(255, 130, 130), stroke=12)
    for i, x in enumerate((W / 2 - 250, W / 2, W / 2 + 250)):
        floaty(c, E_CHAIR.resize((190, 190)), x, 1100, g, i, t - 0.3 - 0.12 * i, 6)


def s_ate(c, t, g):
    c.paste(RAD_BG); sparkle(c, g, 60, 30, (255, 250, 170))
    punch(c, "at1", "FALLOUT ATE", 560, 120, t, color=WHITE, stroke=12)
    punch(c, "at2", "GOOD VIBES", 700, 110, t - 0.15, color=GOLD, stroke=12)
    floaty(c, E_RAD.resize((240, 240)), W / 2, 1080, g, 1, t - 0.25, 12)


def s_q(c, t, g):
    c.paste(TEAL_BG); stars(c, g, 60, 5)
    punch(c, "qq1", "HALO MOVIE OR", 560, 100, t, color=WHITE, stroke=12)
    punch(c, "qq2", "WARCRAFT SHOW?", 700, 100, t - 0.05, color=GOLD, stroke=12)
    paste_center(c, ring_world(380, 0.32, g), W / 2 - 220, 1100, *pop(t - 0.1))
    floaty(c, E_SWORD.resize((220, 220)), W / 2 + 220, 1100, g, 2, t - 0.25, 10)


def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun57", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


# CONTINUOUS arm (57 mod 4 = 1): no scene boundary at ST[1]; first cut at ST[2].
B = [0.0, ST[2], at(2, 3), ST[3], at(3, 3), ST[4], at(4, 3), at(4, 6), ST[5], at(5, 3), ST[6], at(6, 2), ST[7], ST[8],
     DUR + 0.1]
FNS = [s_open, s_fallout, punch_in(s_names), s_2005, punch_in(s_years), s_axed, punch_in(s_merge), s_making,
       s_roasted, punch_in(s_money), s_nocast, punch_in(s_ate), s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (1.2, ST[1] - 0.1, "c1", "PARAMOUNT+ SERIES, 2022-24", None),
    (ST[1] + 1.2, ST[2] - 0.1, "c2", "XBOX + SKYDANCE, DEC 18", None),
    (ST[2] + 1.0, ST[3] - 0.1, "c3", "WARCRAFT SERIES PRODUCERS", None),
    (ST[3] + 0.8, ST[4] - 0.1, "c4", "FIRST MOVIE ATTEMPT: 2005", None),
    (ST[4] + 1.0, ST[5] - 0.1, "c5", "PARAMOUNT SKYDANCE, 2025", None),
    (ST[5] + 1.0, ST[6] - 0.1, "c6", "CRITICS: UNDER 30% ON RT", None),
    (ST[6] + 0.5, ST[7] - 0.1, "c7", "NO DIRECTOR ANNOUNCED YET", None),
]
r.TEASE = (ST[1], ST[5], "DID THE 2016 MOVIE FLOP?")
assert r.TEASE[1] - r.TEASE[0] <= 25
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s057_{s}.png")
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
