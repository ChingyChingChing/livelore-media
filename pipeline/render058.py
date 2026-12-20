"""Live Lore Short 058 (Avril Lavigne's 2002 single I'm With You goes viral again on TikTok, Dec 2026: the trend began
with an Oct 4 2026 TikTok by Brazilian creator Boy Marinho recreating the video on a theme-park ride (~39M views,
reportedly); US on-demand streams reportedly up ~130% in 8 weeks (Luminate via Billboard); the sound is in 1.8M+
TikToks (Billboard Canada); Avril joined in pushing a stroller after welcoming her first child, a daughter, on Nov 13
2026; original peak No. 4 on the Billboard Hot 100 in 2003.)
Reuses render.py and helper art from render033.
Usage: python3 render058.py OUT.mp4 [start end] | python3 render058.py stills t1 t2 ...
All visuals drawn in code: a generic phone with a vertical feed, a rollercoaster track with a cart, a rising stream
line, a drawn stroller, a vinyl record with a No. 4 badge, a calendar, a wall of video tiles, emoji. No photos of the
artist, no album art, no music video footage, no TikTok logo; names are text only.
Music: none (strategy.md: no music from Short 46). Tease bar on. Opening cut test: 58 mod 4 = 2 -> CONTINUOUS.
Voice: bm_george 1.26 (speed test: mod 4 = 2 -> 1.26).
"""

import json, math, random, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, punch, paste_center, T, gradient
from render033 import (emoji, stamp, pop, punch_in, sparkle, grid_bg, calendar, spotlights, RED, DARK,
                       INK_BG, GOLD_BG, NIGHT_BG, TEAL_BG, COBALT_BG, MAGENTA_BG)

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments058.json"))
ST = [s[0] for s in SEG]
PUNK_BG = gradient((120, 20, 70), (10, 2, 10))
PINK = (255, 120, 190)
LIME = (170, 255, 120)
SKY_BG = gradient((40, 120, 200), (6, 14, 40))
E_COASTER, E_BABY, E_MIC, E_FIRE, E_EYES, E_PHONE, E_BOW, E_HEART, E_CHART = (
    emoji(ch, 150) for ch in ["🎢", "👶", "🎤", "🔥", "👀", "📱", "🎀", "💖", "📈"])


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


def floaty(c, im, x, y, g, k, t, amp=14):
    paste_center(c, im, x + amp * math.sin(g * 3 + k), y + amp * math.cos(g * 2.5 + k * 1.3), *pop(t))


def track(c, g, y0=1180, amp=150, col=(255, 230, 240), cart=True, phase=0.0):
    """A plain rollercoaster track (sine curve with supports) and a little cart riding it."""
    d = ImageDraw.Draw(c)
    pts = [(x, y0 - amp * math.sin(x / 170.0 + phase)) for x in range(-20, W + 40, 12)]
    for x, y in pts[::6]:
        d.line([(x, y), (x, H)], fill=(255, 255, 255, 60) if False else (90, 60, 110), width=6)
    d.line(pts, fill=col, width=14)
    d.line([(x, y + 26) for x, y in pts], fill=col, width=8)
    if cart:
        x = (g * 260) % (W + 200) - 100
        y = y0 - amp * math.sin(x / 170.0 + phase)
        d.rounded_rectangle([x - 70, y - 90, x + 70, y - 8], 20, fill=PINK, outline=WHITE, width=5)
        d.ellipse([x - 26, y - 150, x + 26, y - 98], fill=(255, 220, 190))  # rider head (generic)
        d.line([(x - 20, y - 100), (x - 60, y - 170)], fill=(255, 220, 190), width=12)  # arms up
        d.line([(x + 20, y - 100), (x + 60, y - 170)], fill=(255, 220, 190), width=12)


def phone(w=440, h=700):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 60, fill=(20, 20, 26, 255), outline=(200, 200, 215, 255), width=8)
    d.rounded_rectangle([22, 22, w - 23, h - 23], 44, fill=(40, 18, 60, 255))
    d.rounded_rectangle([w / 2 - 60, 34, w / 2 + 60, 56], 11, fill=(20, 20, 26, 255))
    for k, y in enumerate((h * 0.42, h * 0.52, h * 0.62)):  # right-side action dots (generic)
        d.ellipse([w - 90, y, w - 40, y + 50], fill=(255, 255, 255, 200))
    return im


def stream_line(c, t, x0=150, x1=W - 150, y0=1340, y1=880, col=LIME):
    d = ImageDraw.Draw(c)
    d.line([(x0, y0), (x1, y0)], fill=(255, 255, 255), width=4)
    d.line([(x0, y0), (x0, y1 - 40)], fill=(255, 255, 255), width=4)
    f = ease(t / 1.2)
    n = 40
    pts = []
    for i in range(int(n * f) + 1):
        u = i / n
        v = u ** 1.6
        pts.append((x0 + (x1 - x0) * u, y0 - (y0 - y1) * v + 12 * math.sin(u * 20)))
    if len(pts) > 1:
        d.line(pts, fill=col, width=14)
        x, y = pts[-1]
        d.ellipse([x - 20, y - 20, x + 20, y + 20], fill=WHITE)
    paste_center(c, T("wk0", "OCT", 40, fill=WHITE, weight="Bold"), x0 + 40, y0 + 50)
    paste_center(c, T("wk8", "DEC", 40, fill=WHITE, weight="Bold"), x1 - 40, y0 + 50)


def stroller(w=520, col=PINK):
    h = int(w * 0.9)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cx, cy = w * 0.45, h * 0.45
    d.pieslice([cx - w * 0.36, cy - h * 0.36, cx + w * 0.36, cy + h * 0.36], 180, 270, fill=col + (255,))
    d.rounded_rectangle([cx - w * 0.36, cy - 10, cx + w * 0.36, cy + h * 0.2], 40, fill=col + (255,),
                        outline=(255, 255, 255, 255), width=6)
    d.line([(cx + w * 0.36, cy), (w - 20, cy - h * 0.3)], fill=(240, 240, 250, 255), width=14)
    d.line([(w - 60, cy - h * 0.3), (w - 10, cy - h * 0.3)], fill=(240, 240, 250, 255), width=18)
    for x in (cx - w * 0.26, cx + w * 0.26):
        y = cy + h * 0.36
        d.ellipse([x - 50, y - 50, x + 50, y + 50], fill=(30, 30, 40, 255), outline=(240, 240, 250, 255), width=10)
    return im


def vinyl(size=520, spin=0.0):
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c0 = size / 2
    d.ellipse([4, 4, size - 4, size - 4], fill=(18, 18, 22, 255))
    for k in range(6):
        rr = size * (0.2 + 0.045 * k)
        d.ellipse([c0 - rr, c0 - rr, c0 + rr, c0 + rr], outline=(50, 50, 60, 255), width=3)
    d.ellipse([c0 - size * 0.17, c0 - size * 0.17, c0 + size * 0.17, c0 + size * 0.17], fill=PINK + (255,))
    x, y = c0 + size * 0.1 * math.cos(spin), c0 + size * 0.1 * math.sin(spin)
    d.ellipse([x - 10, y - 10, x + 10, y + 10], fill=(255, 255, 255, 255))
    d.ellipse([c0 - 12, c0 - 12, c0 + 12, c0 + 12], fill=(18, 18, 22, 255))
    return im


def badge(text, col=GOLD, size=230):
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    pts = []
    for k in range(24):
        a = k * math.pi / 12
        rr = size / 2 - (0 if k % 2 == 0 else 16)
        pts.append((size / 2 + rr * math.cos(a), size / 2 + rr * math.sin(a)))
    d.polygon(pts, fill=col + (255,))
    tx = r.text_img(text, 70, fill=DARK, weight="Black")
    im.alpha_composite(tx, ((size - tx.width) // 2, (size - tx.height) // 2))
    return im


def s_open(c, t, g):
    """CONTINUOUS opening (58 mod 4 = 2): sentences 1 and 2 share this coaster/phone scene; first cut at ST[2]."""
    lt = t + 0.3  # hook on frame 0 (mute-proof)
    s1 = ST[1]
    k = 1.0 + 0.05 * ease((t - s1) / 4.0) if t > s1 else 1.0
    tmp = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    tmp.paste(PUNK_BG)
    sparkle(tmp, g, 58, 26, (255, 200, 230))
    track(tmp, g, 1650, 90, cart=False)
    ph = phone()
    paste_center(tmp, ph, W / 2, 1040)
    # inside the phone: a mini coaster clip (generic drawing), or the stream line during sentence 2
    scr = Image.new("RGBA", (384, 640), (40, 18, 60, 255))
    if t < s1:
        sd = ImageDraw.Draw(scr)
        for i in range(12):
            y = (i * 70 + g * 90) % 640
            sd.line([(0, y), (384, y)], fill=(60, 30, 85, 255), width=2)
        pts = [(x, 400 - 100 * math.sin(x / 70.0 + g)) for x in range(0, 392, 8)]
        sd.line(pts, fill=(255, 230, 240, 255), width=10)
        x = 192
        y = 400 - 100 * math.sin(x / 70.0 + g)
        sd.rounded_rectangle([x - 55, y - 70, x + 55, y - 6], 16, fill=PINK + (255,))
        sd.ellipse([x - 20, y - 118, x + 20, y - 78], fill=(255, 220, 190, 255))
        sd.line([(x - 15, y - 80), (x - 50, y - 135 - 10 * math.sin(g * 6))], fill=(255, 220, 190, 255), width=10)
        sd.line([(x + 15, y - 80), (x + 50, y - 135 - 10 * math.cos(g * 6))], fill=(255, 220, 190, 255), width=10)
    paste_center(tmp, scr, W / 2, 1040)
    if t >= s1:
        stream_line(tmp, t - s1 - 0.2, W / 2 - 150, W / 2 + 150, 1290, 860)
        paste_center(tmp, T("x2", "2X+", 110, fill=LIME, stroke=10), W / 2 - 40, 940, *pop(t - at(1, 3)))
    if at(0, 4) < t < s1:
        paste_center(tmp, E_COASTER.resize((200, 200)), W / 2 + 330, 820, *pop(t - at(0, 4)))
        paste_center(tmp, E_FIRE.resize((160, 160)), W / 2 - 330, 900, *pop(t - at(0, 4) - 0.15))
    if t >= s1:
        paste_center(tmp, E_CHART.resize((190, 190)), W / 2 + 340, 860, *pop(t - s1 - 0.2))
    if k > 1.0:
        big = tmp.resize((int(W * k), int(H * k)), Image.BILINEAR)
        ox, oy = (big.width - W) // 2, (big.height - H) // 2
        tmp = big.crop((ox, oy, ox + W, oy + H))
    c.paste(tmp)
    if t < s1:
        punch(c, "h1", "AVRIL LAVIGNE'S", 520, 96, lt, color=WHITE, stroke=12)
        punch(c, "h2", "OLD HIT IS VIRAL", 640, 96, lt - 0.05, color=PINK, stroke=12)
    else:
        punch(c, "o1", "US STREAMS", 600, 104, t - s1, color=WHITE, stroke=12)
        punch(c, "o2", "MORE THAN DOUBLED", 720, 88, t - at(1, 3), color=LIME, stroke=12)


def s_stroller(c, t, g):
    c.paste(MAGENTA_BG); sparkle(c, g, 59, 26, (255, 200, 255))
    punch(c, "st1", "EVEN AVRIL", 600, 116, t, color=WHITE, stroke=12)
    punch(c, "st2", "JOINED IN", 725, 110, t - 0.1, color=GOLD, stroke=12)
    x = W / 2 - 300 + 300 * ease((t - 0.2) / 1.2)
    paste_center(c, stroller(500), x, 1120 + 6 * math.sin(g * 8), *pop(t - 0.2))
    if t > at(2, 2) - ST[2]:
        paste_center(c, E_MIC.resize((170, 170)), W / 2 + 330, 870, *pop(t - (at(2, 2) - ST[2])))


def s_song(c, t, g):
    c.paste(NIGHT_BG); spotlights(c, g, ((255, 150, 200), (200, 120, 255), (255, 230, 150)))
    punch(c, "sg1", "\"I'M WITH YOU\"", 600, 104, t, color=WHITE, stroke=12)
    paste_center(c, vinyl(520, g * 4), W / 2, 1100, *pop(t - 0.1))
    tt = at(3, 3) - ST[3]
    if t > tt:
        paste_center(c, badge("NO. 4"), W / 2 + 270, 920, *pop(t - tt, 0.2))


def s_2003(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, (170, 200, 255), 22)
    punch(c, "y1", "HOT 100 PEAK", 600, 104, t, color=WHITE, stroke=12)
    paste_center(c, calendar("BACK IN", "2003", (220, 70, 140)), W / 2, 1090, *pop(t - 0.1))


def s_coaster(c, t, g):
    c.paste(SKY_BG); sparkle(c, g, 60, 18, (255, 255, 255))
    punch(c, "co1", "OCTOBER 2026", 600, 100, t, color=WHITE, stroke=12)
    punch(c, "co2", "ONE COASTER CLIP", 725, 92, t - 0.1, color=GOLD, stroke=12)
    track(c, g, 1160, 170)
    floaty(c, E_COASTER.resize((190, 190)), W / 2 + 330, 900, g, 1, t - 0.3, 8)


def s_views(c, t, g):
    c.paste(GOLD_BG); spotlights(c, g, ((255, 230, 150), (255, 200, 120), (255, 255, 200)))
    punch(c, "vw1", "REPORTEDLY", 600, 96, t, color=WHITE, stroke=12)
    v = 40 * ease((t - 0.1) / 0.9)
    txt = f"~{v:.0f}M"
    paste_center(c, T(("vc", txt), txt, 240, fill=GOLD, stroke=12), W / 2, 900)
    paste_center(c, T("vws", "VIEWS", 100, fill=WHITE, stroke=10), W / 2, 1080, alpha=ease((t - 0.5) / 0.2))
    for i in range(5):
        floaty(c, E_EYES.resize((120, 120)), 160 + i * 190, 1260 + 30 * (i % 2), g, i, t - 0.4 - 0.08 * i, 10)


def tile(col):
    im = Image.new("RGBA", (120, 200), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 119, 199], 18, fill=col + (255,), outline=(255, 255, 255, 255), width=4)
    d.polygon([(45, 70), (45, 130), (90, 100)], fill=(255, 255, 255, 230))
    return im


TILES = [tile(col) for col in ((200, 60, 130), (120, 60, 200), (60, 120, 220), (230, 110, 60))]


def s_tiktoks(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (255, 150, 200), 18)
    punch(c, "tk1", "1.8 MILLION+", 600, 116, t, color=PINK, stroke=12)
    punch(c, "tk2", "VIDEOS USE IT", 725, 96, t - 0.1, color=WHITE, stroke=12)
    n = int(30 * ease((t - 0.2) / 1.4))
    for i in range(n):
        x = 110 + (i % 6) * 172
        y = 920 + (i // 6) * 100
        paste_center(c, TILES[i % 4].resize((100, 166)), x, y + 40 * math.sin(g * 2 + i), 1.0, 0.95)


def s_why(c, t, g):
    c.paste(PUNK_BG); sparkle(c, g, 61, 26, (255, 200, 230))
    punch(c, "wy1", "AND THE", 600, 110, t, color=WHITE, stroke=12)
    punch(c, "wy2", "STROLLER?", 725, 130, t - 0.1, color=PINK, stroke=12)
    paste_center(c, stroller(460), W / 2, 1130 + 6 * math.sin(g * 8), *pop(t - 0.2))


def s_baby(c, t, g):
    c.paste(TEAL_BG); sparkle(c, g, 62, 30, (255, 230, 240))
    punch(c, "bb1", "HER FIRST BABY", 600, 100, t, color=WHITE, stroke=12)
    punch(c, "bb2", "A LITTLE GIRL", 725, 100, t - 0.15, color=PINK, stroke=12)
    floaty(c, E_BABY.resize((260, 260)), W / 2, 1060, g, 1, t - 0.2, 10)
    floaty(c, E_BOW.resize((150, 150)), W / 2 - 270, 960, g, 2, t - 0.35, 10)
    floaty(c, E_HEART.resize((150, 150)), W / 2 + 270, 960, g, 3, t - 0.45, 10)


def s_q(c, t, g):
    c.paste(MAGENTA_BG); sparkle(c, g, 63, 24, (255, 200, 255))
    punch(c, "qq1", "HOP ON THE TREND", 600, 92, t, color=WHITE, stroke=12)
    punch(c, "qq2", "OR NAH?", 725, 130, t - 0.05, color=GOLD, stroke=12)
    floaty(c, E_COASTER.resize((240, 240)), W / 2 - 200, 1080, g, 1, t - 0.1, 10)
    floaty(c, E_MIC.resize((220, 220)), W / 2 + 200, 1080, g, 2, t - 0.25, 10)


def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun58", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


def rel(fn, t0):
    return lambda c, t, g: fn(c, t, g)


# CONTINUOUS arm (58 mod 4 = 2): no scene boundary at ST[1]; first cut at ST[2].
B = [0.0, ST[2], ST[3], at(3, 3), ST[4], at(4, 5), ST[5], ST[6], at(6, 1), ST[7], ST[8], DUR + 0.1]
FNS = [s_open, s_stroller, s_song, punch_in(s_2003), s_coaster, punch_in(s_views), s_tiktoks, s_why,
       punch_in(s_baby), s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (1.2, ST[1] - 0.1, "c1", "TIKTOK TREND, DEC 2026", None),
    (ST[1] + 1.2, ST[2] - 0.1, "c2", "LUMINATE VIA BILLBOARD", None),
    (ST[2] + 0.8, ST[3] - 0.1, "c3", "LIP-SYNCED ON TIKTOK", None),
    (ST[3] + 0.8, ST[4] - 0.1, "c4", "SINGLE RELEASED IN 2002", None),
    (ST[4] + 0.8, ST[5] - 0.1, "c5", "STARTED OCT 4, BRAZIL", None),
    (ST[5] + 0.6, ST[6] - 0.1, "c6", "PLUS 100K+ INSTAGRAM REELS", None),
    (ST[6] + 1.2, ST[7] - 0.1, "c7", "BORN NOV 2026", None),
]
r.TEASE = (ST[1], ST[6], "WHY A BABY STROLLER?")
assert r.TEASE[1] - r.TEASE[0] <= 25
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s058_{s}.png")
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
