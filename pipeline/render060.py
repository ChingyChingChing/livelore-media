"""Live Lore Short 060 (YouTuber Dani / DaniDev revealed on Dec 18 2026 that he is vedinad, the anonymous developer of
the indie hit Megabonk (Steam, Sept 18 2025), in his first main-channel video in ~4 years; he made it in secret after a
commenter said his games only succeed because he is famous; vedinad = danidev backwards; 1M copies in 2 weeks
(Oct 2025, dev-confirmed); peak 117,336 concurrent players, above Hades II; Megabonk withdrawn from The Game Awards
2025 Best Debut Indie Game ("not my debut game"); Dani says ~4M copies sold now.)
Reuses render.py and helper art from render033.
Usage: python3 render060.py OUT.mp4 [start end] | python3 render060.py stills t1 t2 ...
All visuals drawn in code: a hooded silhouette (no face, no likeness), a generic comment bubble, a generic play-button
channel card (not the YouTube logo), letter tiles, a counter, a generic star award, calendars. No game footage,
screenshots, key art, logos, thumbnails or photos; names are plain text.
Music: none (strategy.md: no music from Short 46). Tease bar on. Opening cut test: 60 mod 4 = 0 -> CUT at ST[1].
Voice: bm_george 1.18 (speed test: mod 4 = 0 -> 1.18).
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
SEG = json.load(open("segments060.json"))
ST = [s[0] for s in SEG]
LIME_BG = gradient((40, 110, 30), (4, 14, 4))
PURPLE_BG = gradient((70, 30, 140), (8, 3, 18))
E_GAME, E_Q, E_EYES, E_FIRE, E_MASK, E_TROPHY, E_MONEY, E_CHECK = (
    emoji(ch, 150) for ch in ["🎮", "❓", "👀", "🔥", "🥸", "🏆", "💰", "✅"])


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


def floaty(c, im, x, y, g, k, t, amp=14):
    paste_center(c, im, x + amp * math.sin(g * 3 + k), y + amp * math.cos(g * 2.5 + k * 1.3), *pop(t))


def hoodie(h=600, col=(18, 18, 26), rimc=(120, 255, 120)):
    """Generic hooded figure, face hidden in shadow, glowing '?'."""
    from PIL import ImageFilter
    w = int(h * 0.75)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([w * 0.05, h * 0.45, w * 0.95, h], int(w * 0.2), fill=col + (255,))
    d.ellipse([w * 0.2, h * 0.02, w * 0.8, h * 0.6], fill=col + (255,))
    d.ellipse([w * 0.31, h * 0.16, w * 0.69, h * 0.52], fill=(2, 2, 4, 255))
    q = r.text_img("?", int(h * 0.22), fill=rimc, weight="Black")
    im.alpha_composite(q, (int((w - q.width) / 2), int(h * 0.2)))
    m = im.split()[3].filter(ImageFilter.GaussianBlur(20))
    g = Image.new("RGBA", im.size, rimc + (0,))
    g.putalpha(m.point(lambda v: min(255, int(v * 1.3))))
    out = Image.new("RGBA", im.size, (0, 0, 0, 0))
    out.alpha_composite(g)
    out.alpha_composite(im)
    return out


def bubble(lines, w=900):
    h = 120 + 90 * len(lines)
    im = Image.new("RGBA", (w, h + 60), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w, h], 40, fill=(245, 245, 250, 255))
    d.polygon([(120, h - 2), (220, h - 2), (110, h + 58)], fill=(245, 245, 250, 255))
    d.ellipse([40, 36, 110, 106], fill=(150, 150, 170, 255))
    tag = r.text_img("@random_commenter", 40, fill=(110, 110, 130), weight="Bold")
    im.alpha_composite(tag, (130, 50))
    for k, ln in enumerate(lines):
        tx = r.text_img(ln, 58, fill=DARK, weight="ExtraBold")
        im.alpha_composite(tx, (60, 120 + 90 * k))
    return im


def channel_card(w=760, subs="3.7M SUBSCRIBERS", name="DANIDEV"):
    """Generic channel card with a gold play button (not a platform logo)."""
    h = 300
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w, h], 40, fill=(24, 26, 36, 255), outline=GOLD + (255,), width=6)
    d.rounded_rectangle([40, 70, 240, 230], 40, fill=GOLD + (255,))
    d.polygon([(115, 105), (115, 195), (185, 150)], fill=(24, 26, 36, 255))
    t1 = r.text_img(name, 76, fill=WHITE, weight="Black")
    t2 = r.text_img(subs, 44, fill=GOLD, weight="ExtraBold")
    im.alpha_composite(t1, (275, 70))
    im.alpha_composite(t2, (280, 170))
    return im


def tile(ch, col=(30, 34, 50), fg=WHITE, s=118):
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, s, s], 20, fill=col + (255,), outline=(255, 255, 255, 90), width=4)
    tx = r.text_img(ch, int(s * 0.66), fill=fg, weight="Black")
    im.alpha_composite(tx, ((s - tx.width) // 2, (s - tx.height) // 2))
    return im


HOOD = hoodie()
HOOD_S = hoodie(420)
CHAN = channel_card()
CHAN_Q = channel_card(name="???????")
BUB = bubble(["\"YOUR GAMES ONLY", "BLEW UP BECAUSE", "YOU'RE FAMOUS\""])
TROPHY = r.award()
WORD = "VEDINAD"
TILES_A = [tile(ch) for ch in WORD]
TILES_B = [tile(ch, col=(120, 84, 10), fg=WHITE) for ch in WORD[::-1]]


def s_open(c, t, g):
    """CUT arm hook: MEGABONK + hooded mystery dev; channel card slides in; 'ON PURPOSE?!' stamp."""
    lt = t + 0.3  # hook text on frame 0 (mute-proof)
    c.paste(LIME_BG); grid_bg(c, g, (160, 255, 140), 22)
    punch(c, "h1", "MEGABONK'S SECRET DEV", 560, 64, lt, color=WHITE, stroke=12)
    punch(c, "h2", "= A YOUTUBER", 680, 96, lt - 0.05, color=GOLD, stroke=12)
    b = at(0, 2)
    if t < b:
        paste_center(c, HOOD, W / 2, 1080 + 6 * math.sin(g * 2))
    else:
        k = ease((t - b) / 0.35)
        paste_center(c, HOOD, W / 2, 1050 + 6 * math.sin(g * 2), 1 - 0.45 * k)
        paste_center(c, CHAN_Q, W / 2 + 700 * (1 - k), 1210)
    if t > at(0, 5):
        paste_center(c, stamp("ON PURPOSE?!", 74, (255, 90, 90)), W / 2, 830, *pop(t - at(0, 5), 0.15))


def s_comment(c, t, g):
    c.paste(INK_BG); sparkle(c, g, 60, 20, (200, 200, 255))
    punch(c, "cm1", "A COMMENTER SAID", 690, 86, t, color=WHITE, stroke=12)
    paste_center(c, BUB, W / 2, 1060 + 5 * math.sin(g * 2), *pop(t - 0.1))
    floaty(c, E_EYES.resize((130, 130)), W - 160, 1290, g, 1, t - 0.4, 10)


def s_secret(c, t, g):
    c.paste(PURPLE_BG); grid_bg(c, g, (200, 160, 255), 20)
    punch(c, "sc1", "SO HE MADE ONE", 690, 92, t, color=WHITE, stroke=12)
    punch(c, "sc2", "IN SECRET", 810, 120, t - 0.05, color=GOLD, stroke=12)
    paste_center(c, HOOD_S, W / 2 - 180, 1130 + 6 * math.sin(g * 2), *pop(t - 0.1))
    paste_center(c, gamepad(340), W / 2 + 220, 1180, *pop(t - 0.25))
    floaty(c, E_MASK.resize((130, 130)), W / 2 + 220, 960, g, 2, t - 0.35, 10)


def s_dani(c, t, g):
    c.paste(NIGHT_BG); sparkle(c, g, 12, 26, (255, 230, 160))
    punch(c, "dn1", "IT'S DANIDEV", 690, 110, t, color=GOLD, stroke=12)
    paste_center(c, CHAN, W / 2, 1000, *pop(t - 0.1))
    paste_center(c, stamp("UNMASKED", 80, (255, 90, 90)), W / 2, 1230, *pop(t - 0.4, 0.15))


def s_reverse(c, t, g):
    """VEDINAD tiles flip one by one into DANIDEV (reversed)."""
    c.paste(TEAL_BG); grid_bg(c, g, (160, 255, 240), 18)
    punch(c, "rv1", "HIS FAKE NAME", 690, 92, t, color=WHITE, stroke=12)
    n = len(WORD); gap = 132; x0 = W / 2 - gap * (n - 1) / 2
    for i in range(n):
        ft = t - 0.5 - 0.12 * i
        im = TILES_A[i] if ft < 0.12 else TILES_B[i]
        sy = abs(1 - 2 * min(1, max(0, ft / 0.24)))  # squash to 0 then back
        if sy < 0.05:
            continue
        sq = im.resize((im.width, max(1, int(im.height * sy))))
        paste_center(c, sq, x0 + i * gap, 1000)
    if t > 1.6:
        paste_center(c, stamp("= DANIDEV BACKWARDS", 66, GOLD), W / 2, 1220, *pop(t - 1.6, 0.15))


def s_zero(c, t, g):
    c.paste(INK_BG)
    punch(c, "zh1", "ZERO HELP", 690, 120, t, color=WHITE, stroke=12)
    paste_center(c, CHAN.resize((600, 237)), W / 2, 1000, *pop(t - 0.1))
    if t > 0.35:
        d = ImageDraw.Draw(c)
        a = ease((t - 0.35) / 0.2)
        d.line([(W / 2 - 330, 870), (W / 2 - 330 + 660 * a, 870 + 260 * a)], fill=(255, 80, 80, 255), width=22)
    paste_center(c, stamp("FROM HIS CHANNEL", 64, (255, 90, 90)), W / 2, 1230, *pop(t - 0.5, 0.15))


def s_million(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 1, 30, (255, 230, 160))
    punch(c, "ml1", "COPIES SOLD", 690, 96, t, color=WHITE, stroke=12)
    v = int(1_000_000 * ease(t / 0.9))
    txt = f"{v:,}"
    paste_center(c, T(("cnt", txt), txt, 150, fill=GOLD, stroke=12), W / 2, 950)
    paste_center(c, stamp("IN 2 WEEKS", 84, WHITE), W / 2, 1150, *pop(t - 0.9, 0.15))
    for k in range(4):
        floaty(c, E_GAME.resize((120, 88)), 180 + k * 240, 1280, g, k, t - 0.3 - 0.08 * k, 10)


def s_awards(c, t, g):
    c.paste(NIGHT_BG); sparkle(c, g, 25, 26, (255, 230, 160))
    punch(c, "aw1", "THE GAME AWARDS", 690, 90, t, color=WHITE, stroke=12)
    paste_center(c, TROPHY.resize((380, 468)), W / 2, 1050, *pop(t - 0.1))
    paste_center(c, stamp("BEST DEBUT", 74, GOLD), W / 2, 1290, *pop(t - 0.3, 0.15))


def s_notfirst(c, t, g):
    c.paste(MAGENTA_BG); grid_bg(c, g, (255, 180, 230), 18)
    punch(c, "nf1", "HE PULLED IT:", 690, 92, t, color=WHITE, stroke=12)
    punch(c, "nf2", "\"NOT MY DEBUT\"", 830, 96, t - 0.05, color=GOLD, stroke=12)
    paste_center(c, TROPHY.resize((280, 345)), W / 2, 1080, *pop(t - 0.1))
    if t > 0.4:
        paste_center(c, T("x2", "X", 300, fill=(255, 90, 90), stroke=12), W / 2, 1080, *pop(t - 0.4, 0.12))
    if t > at(4, 6) - at(4, 4):
        paste_center(c, stamp("NOW WE KNOW WHY", 64, WHITE), W / 2, 1290, *pop(t - (at(4, 6) - at(4, 4)), 0.15))


def s_dec18(c, t, g):
    c.paste(COBALT_BG); sparkle(c, g, 18, 24, (180, 210, 255))
    punch(c, "d1", "HE CAME CLEAN", 690, 96, t, color=WHITE, stroke=12)
    paste_center(c, calendar("DEC", "18", RED).resize((400, 400)), W / 2, 1040, *pop(t - 0.1))


def s_4m(c, t, g):
    c.paste(GOLD_BG); grid_bg(c, g, (255, 220, 150), 20)
    punch(c, "fm1", "HE SAYS IT'S SOLD", 690, 86, t, color=WHITE, stroke=12)
    v = int(4_000_000 * ease(t / 0.8))
    txt = f"{v:,}"
    paste_center(c, T(("cnt", txt), txt, 150, fill=GOLD, stroke=12), W / 2, 960)
    floaty(c, E_MONEY.resize((150, 150)), 220, 1200, g, 1, t - 0.3, 10)
    floaty(c, E_FIRE.resize((140, 160)), W - 220, 1200, g, 2, t - 0.35, 10)


def s_done(c, t, g):
    c.paste(LIME_BG); sparkle(c, g, 4, 30, (200, 255, 180))
    punch(c, "dn2", "EXPERIMENT", 690, 120, t, color=WHITE, stroke=12)
    punch(c, "dn3", "COMPLETE", 830, 130, t - 0.05, color=GOLD, stroke=14)
    paste_center(c, E_CHECK.resize((220, 220)), W / 2, 1110, *pop(t - 0.2))


def s_q(c, t, g):
    c.paste(PURPLE_BG); sparkle(c, g, 9, 24, (220, 200, 255))
    punch(c, "qq1", "WOULD YOU", 690, 110, t, color=WHITE, stroke=12)
    punch(c, "qq2", "HAVE GUESSED?", 830, 100, t - 0.05, color=GOLD, stroke=12)
    paste_center(c, HOOD_S, W / 2, 1150 + 6 * math.sin(g * 2), *pop(t - 0.1))


def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun60", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


# CUT arm (60 mod 4 = 0): hard cut at ST[1] as house style.
B = [0.0, ST[1], at(1, 5), ST[2], at(2, 3), ST[3], at(3, 2), ST[4], at(4, 4), ST[5], at(5, 3), at(5, 5),
     ST[6], ST[7], DUR + 0.1]
FNS = [s_open, s_comment, punch_in(s_secret), s_dani, punch_in(s_reverse), s_zero, punch_in(s_million), s_awards,
       punch_in(s_notfirst), s_dec18, punch_in(s_4m), s_done, s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (1.2, ST[1] - 0.1, "c1", "MEGABONK: STEAM HIT, 2025", None),
    (ST[1] + 1.2, ST[2] - 0.1, "c2", "PER DANI'S REVEAL VIDEO", None),
    (ST[2] + 1.0, ST[3] - 0.1, "c3", "STEAM NOW LISTS DANI", None),
    (ST[3] + 1.0, ST[4] - 0.1, "c4", "DEV-CONFIRMED, OCT 2025", None),
    (ST[4] + 1.0, ST[5] - 0.1, "c5", "THE GAME AWARDS 2025", None),
    (ST[5] + 1.0, ST[6] - 0.1, "c6", "HIS FIGURE, PER HIS VIDEO", None),
]
r.TEASE = (ST[1], ST[2], "WHO IS THE SECRET DEV?")
assert r.TEASE[1] - r.TEASE[0] <= 25
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s060_{s}.png")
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
