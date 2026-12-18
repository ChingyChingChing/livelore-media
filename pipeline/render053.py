"""Live Lore Short 053 (Cameron Diaz's Netflix comedy Bad Day (out Dec 11 2026) debuted at No. 1 on Netflix's global
English film list for Dec 7-13 with 23.5M views in 3 days, despite a ~33% Rotten Tomatoes critics score; her films
have reportedly been Rotten since The Holiday (2006), last Fresh In Her Shoes (2005); next: Fiona in Shrek 5, and
Shrek + Shrek 2 were Fresh.) Reuses render.py and helper art from render033.py.
Usage: python3 render053.py OUT.mp4 [start end] | python3 render053.py stills t1 t2 ...
All visuals drawn in code: a generic TV with a play button, a view counter, a generic score gauge, a storm cloud, a
timeline of thumbs-down cards, a pair of shoes (emoji), a castle (emoji), a W/L scoreboard. No film footage, posters,
logos (no Netflix or Rotten Tomatoes marks), characters or photos; names are plain text only.
Music: none (strategy.md: no music from Short 46). Tease bar on. Opening cut test: 53 mod 4 = 1 -> CONTINUOUS
(sentences 1 and 2 share one scene; first cut at ST[2]). Voice: bm_george 1.18 (speed test: mod 4 = 1 -> 1.18).
"""

import json, math, random, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, label, punch, paste_center, T, gradient
from render033 import (emoji, stamp, pop, punch_in, sparkle, grid_bg, spotlights, calendar, RED, DARK, INK_BG,
                       GOLD_BG, NIGHT_BG, TEAL_BG, COBALT_BG, MAGENTA_BG)

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments053.json"))
ST = [s[0] for s in SEG]
CRIMSON_BG = gradient((120, 14, 24), (10, 2, 4))
STORM_BG = gradient((60, 70, 90), (12, 14, 20))
SWAMP_BG = gradient((50, 110, 50), (6, 16, 6))
PINK_BG = gradient((200, 90, 140), (30, 8, 20))
GREEN = (60, 200, 110)
E_DOWN, E_UP, E_FIRE, E_SHOE, E_CASTLE, E_POP, E_CAR, E_BALL, E_TIRED, E_EYES = (
    emoji(ch, 150) for ch in ["👎", "👍", "🔥", "👠", "🏰", "🍿", "🚗", "⚽", "😩", "👀"])


def floaty(c, im, x, y, g, k, t, amp=14):
    paste_center(c, im, x + amp * math.sin(g * 3 + k), y + amp * math.cos(g * 2.5 + k * 1.3), *pop(t))


def tv(c, g, cx=W / 2, cy=1080, w=820, h=500, badge_t=None):
    """Generic flat-screen TV with a pulsing play button; optional gold No. 1 ribbon."""
    d = ImageDraw.Draw(c)
    d.rectangle([cx - 20, cy + h / 2, cx + 20, cy + h / 2 + 90], fill=(60, 60, 70))
    d.rounded_rectangle([cx - 180, cy + h / 2 + 80, cx + 180, cy + h / 2 + 110], 12, fill=(60, 60, 70))
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], 30, fill=(20, 20, 26), outline=(90, 90, 110),
                        width=10)
    d.rounded_rectangle([cx - w / 2 + 26, cy - h / 2 + 26, cx + w / 2 - 26, cy + h / 2 - 26], 18, fill=(40, 30, 60))
    for i in range(6):  # moving light bands on screen
        x = cx - w / 2 + 40 + ((g * 160 + i * 140) % (w - 80))
        d.rectangle([x, cy - h / 2 + 40, x + 40, cy + h / 2 - 40], fill=(60, 45, 90))
    s = 90 + 8 * math.sin(g * 5)
    d.ellipse([cx - s, cy - s, cx + s, cy + s], fill=(250, 250, 255))
    d.polygon([(cx - s * 0.3, cy - s * 0.45), (cx - s * 0.3, cy + s * 0.45), (cx + s * 0.5, cy)], fill=(40, 30, 60))
    if badge_t is not None and badge_t > 0:
        paste_center(c, stamp("NO. 1", 110, GOLD, -12), cx + w / 2 - 120, cy - h / 2 + 10, *pop(badge_t, 0.2))


def rain(c, g, im, n=12, seed=0):
    for i in range(n):
        rnd = random.Random(seed + i)
        x = rnd.randint(60, W - 60)
        y = 760 + ((g * (260 + rnd.randint(0, 160)) + rnd.randint(0, 800)) % 700)
        if y < 1400:
            paste_center(c, im, x, y, 0.5 + 0.3 * rnd.random(), 0.85)


def views_counter(c, t, cy, size=130):
    v = 23.5 * ease(t / 1.0)
    txt = f"{v:.1f}M VIEWS"
    paste_center(c, T(("vc", txt, size), txt, size, fill=GOLD, stroke=10), W / 2, cy)


def gauge(c, t, cx=W / 2, cy=1150, R=300, val=33):
    """Generic semicircle score gauge (no brand marks)."""
    d = ImageDraw.Draw(c)
    d.pieslice([cx - R, cy - R, cx + R, cy + R], 180, 360, fill=(60, 60, 70))
    d.pieslice([cx - R, cy - R, cx + R, cy + R], 180, 180 + 180 * 0.6, fill=(200, 60, 60))
    d.pieslice([cx - R, cy - R, cx + R, cy + R], 180 + 180 * 0.6, 360, fill=GREEN)
    d.pieslice([cx - R + 70, cy - R + 70, cx + R - 70, cy + R - 70], 180, 360, fill=(20, 20, 26))
    k = ease(t / 0.9) * val / 100
    a = math.pi + math.pi * k
    d.line([(cx, cy), (cx + (R - 30) * math.cos(a), cy + (R - 30) * math.sin(a))], fill=WHITE, width=16)
    d.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], fill=WHITE)
    n = int(round(val * ease(t / 0.9)))
    paste_center(c, T(("gv", n), f"{n}%", 150, fill=WHITE, stroke=10), cx, cy + 130)


def cloud(c, g, cx, cy, s=1.0):
    d = ImageDraw.Draw(c)
    for dx, dy, rr in [(-150, 20, 120), (0, -40, 160), (150, 20, 120), (-60, 60, 110), (80, 60, 110)]:
        rr *= s
        d.ellipse([cx + dx * s - rr, cy + dy * s - rr, cx + dx * s + rr, cy + dy * s + rr], fill=(90, 96, 115))
    for i in range(14):
        x = cx - 200 * s + i * 30 * s
        y = cy + 150 * s + ((g * 600 + i * 70) % 260)
        d.line([(x, y), (x - 10, y + 40)], fill=(150, 190, 255), width=6)


def card_tl(year, good, w=150, h=190):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 18, fill=(40, 40, 52), outline=GREEN if good else (200, 60, 60), width=6)
    e = (E_UP if good else E_DOWN).resize((90, 90))
    im.alpha_composite(e, ((w - 90) // 2, 18))
    tx = r.text_img(year, 40, fill=WHITE, weight="Black")
    im.alpha_composite(tx, ((w - tx.width) // 2, h - tx.height - 18))
    return im


def scoreboard(c, t, cy=1080):
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([110, cy - 280, W - 110, cy + 280], 40, fill=(16, 16, 22), outline=GOLD, width=10)
    d.line([(W / 2, cy - 240), (W / 2, cy + 240)], fill=(80, 80, 100), width=6)
    for i, (who, mark, col) in enumerate([("CRITICS", "L", (230, 80, 80)), ("VIEWERS", "W", GREEN)]):
        x = W / 2 + (-1 if i == 0 else 1) * 215
        lt = t - 0.6 * i
        paste_center(c, T(("sbw", who), who, 64, fill=WHITE), x, cy - 180, alpha=ease(lt / 0.2) if lt > 0 else 0)
        if lt > 0.1:
            paste_center(c, T(("sbm", mark), mark, 300, fill=col, stroke=12), x, cy + 50, *pop(lt - 0.1, 0.2))


# ---------- scenes ----------
def s_open(c, t, g):
    """CONTINUOUS opening (53 mod 4 = 1): sentences 1 and 2 share this scene; only the words and props change."""
    c.paste(CRIMSON_BG); sparkle(c, g, 53, 30, (255, 200, 200))
    lt = t + 0.3  # hook on frame 0 (mute-proof)
    s1 = ST[1]
    k = 1.0 + 0.05 * ease((t - s1) / 4.0) if t > s1 else 1.0  # slow push-in during sentence 2
    tmp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    tv(tmp, g, cy=1100, badge_t=(t - (s1 + 0.2)) if t > s1 + 0.2 else None)
    if t < s1:
        rain(tmp, g, E_DOWN.resize((110, 110)), 10, 3)
    else:
        rain(tmp, g, E_UP.resize((110, 110)), 10, 7)
    if k > 1.0:
        big = tmp.resize((int(W * k), int(H * k)), Image.BILINEAR)
        ox, oy = (big.width - W) // 2, (big.height - H) // 2
        tmp = big.crop((ox, oy, ox + W, oy + H))
    c.alpha_composite(tmp)
    if t < s1:
        punch(c, "h1", "CAMERON DIAZ", 560, 120, lt, color=WHITE, stroke=12)
        sw = at(0, 4)
        if t < sw:
            punch(c, "h2", "ROASTED...", 690, 110, lt - 0.05, color=(255, 120, 120), stroke=12)
        else:
            punch(c, "h3", "STILL WINNING", 690, 110, t - sw, color=GOLD, stroke=12)
    else:
        views_counter(c, t - s1 + 0.1, 600)
        if t > at(1, 2):
            punch(c, "d3", "IN 3 DAYS", 740, 90, t - at(1, 2), color=WHITE, stroke=10)


def s_score(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (255, 130, 130), 22)
    punch(c, "sc1", "CRITICS", 560, 120, t, color=WHITE, stroke=12)
    gauge(c, t - 0.1, cy=1150)
    if t > 1.4:
        paste_center(c, stamp("OUCH", 110, (255, 120, 120), -10), W - 230, 760, *pop(t - 1.4, 0.15))


def s_badday(c, t, g):
    c.paste(STORM_BG)
    cloud(c, g, W / 2, 900, 1.1)
    punch(c, "bd1", "BAD DAY", 560, 150, t, color=GOLD, stroke=14)
    for i, (e, x) in enumerate([(E_CAR, 250), (E_TIRED, W / 2), (E_BALL, W - 250)]):
        floaty(c, e.resize((170, 170)), x, 1260, g, i, t - 0.2 - 0.25 * i, 10)


def s_since(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, (170, 200, 255), 22)
    punch(c, "sn1", "ROTTEN", 560, 140, t, color=(255, 120, 120), stroke=12)
    punch(c, "sn2", "SINCE 2006", 700, 110, t - 0.05, color=WHITE, stroke=12)
    years = ["2006", "2008", "2010", "2011", "2014", "2025", "2026"]
    for i, y in enumerate(years):
        lt = t - 0.3 - 0.18 * i
        if lt > 0:
            x = 140 + i * 133
            paste_center(c, card_tl(y, False).resize((124, 157)), x, 1060 + (i % 2) * 120, *pop(lt, 0.15))


def s_streak(c, t, g):
    c.paste(MAGENTA_BG); spotlights(c, g, ((255, 230, 150), (255, 170, 220), (200, 180, 255)))
    punch(c, "sk1", "20 YEARS", 600, 160, t, color=GOLD, stroke=14)
    punch(c, "sk2", "NO FRESH SCORE", 760, 90, t - 0.05, color=WHITE, stroke=12)
    floaty(c, E_EYES.resize((220, 220)), W / 2, 1120, g, 1, t - 0.15)


def s_shoes(c, t, g):
    c.paste(PINK_BG); sparkle(c, g, 55, 30, (255, 220, 240))
    punch(c, "sh1", "LAST FRESH ONE", 560, 100, t, color=WHITE, stroke=12)
    punch(c, "sh2", "IN HER SHOES", 690, 120, t - 0.05, color=GOLD, stroke=12)
    floaty(c, E_SHOE.resize((260, 260)), W / 2 - 150, 1060, g, 1, t - 0.1, 10)
    paste_center(c, card_tl("2005", True).resize((230, 291)), W / 2 + 200, 1080, *pop(t - 0.3))


def s_shrek(c, t, g):
    c.paste(SWAMP_BG); sparkle(c, g, 56, 30, (220, 255, 200))
    punch(c, "sr1", "NEXT UP", 560, 100, t, color=WHITE, stroke=12)
    punch(c, "sr2", "SHREK 5", 700, 150, t - 0.05, color=GOLD, stroke=14)
    floaty(c, E_CASTLE.resize((300, 300)), W / 2, 1090, g, 2, t - 0.15, 10)
    paste_center(c, T("fiona", "AS FIONA", 70, fill=WHITE, stroke=8), W / 2, 1310, alpha=ease((t - 0.4) / 0.2))


def s_fresh(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (180, 255, 220), 22)
    punch(c, "fr1", "SHREK 1 + 2", 560, 120, t, color=WHITE, stroke=12)
    punch(c, "fr2", "BOTH FRESH", 700, 120, t - 0.05, color=GREEN, stroke=12)
    for i in range(2):
        paste_center(c, card_tl(["2001", "2004"][i], True).resize((240, 304)), W / 2 + (i * 2 - 1) * 170, 1100,
                     *pop(t - 0.2 - 0.2 * i))


def s_lw(c, t, g):
    c.paste(NIGHT_BG); spotlights(c, g, ((255, 220, 150), (150, 230, 255), (255, 170, 200)))
    punch(c, "lw1", "LOWKEY...", 560, 110, t, color=GOLD, stroke=12)
    scoreboard(c, t - 0.2, 1080)


def s_q(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 57, 30, (255, 230, 160))
    punch(c, "q1", "WATCHING IT", 560, 110, t, color=WHITE, stroke=12)
    punch(c, "q2", "OR SKIPPING IT?", 690, 100, t - 0.05, color=GOLD, stroke=12)
    floaty(c, E_POP.resize((240, 240)), W / 2 - 200, 1080, g, 1, t - 0.1, 10)
    floaty(c, E_DOWN.resize((200, 200)), W / 2 + 200, 1080, g, 2, t - 0.25, 10)
    paste_center(c, T("vs53", "OR", 90, fill=WHITE, stroke=10), W / 2, 1080)


def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun53", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


# CONTINUOUS arm (53 mod 4 = 1): no scene boundary at ST[1]; first cut at ST[2].
B = [0.0, ST[2], ST[3], ST[4], at(4, 2), ST[5], ST[6], at(6, 3), ST[7], ST[8], ST[9], DUR + 0.1]
FNS = [s_open, s_score, s_badday, s_since, punch_in(s_streak), s_shoes, s_shrek, s_fresh, s_lw, s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (1.2, ST[1] - 0.1, "c1", "BAD DAY, NETFLIX, OUT DEC 11", None),
    (at(1, 3) + 0.05, ST[2] - 0.1, "c2", "NETFLIX TOP 10, DEC 7-13", None),
    (ST[2] + 0.9, ST[3] - 0.1, "c3", "SCORES CAN CHANGE", None),
    (at(4, 2) + 0.05, ST[5] - 0.1, "c4", "PER SCREEN RANT, FANDOMWIRE", None),
    (ST[6] + 0.8, at(6, 3) - 0.1, "c5", "VOICE ROLE, DREAMWORKS", None),
]
r.TEASE = (ST[1], ST[4], "HER 20-YEAR STREAK?")
assert r.TEASE[1] - r.TEASE[0] <= 25
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s053_{s}.png")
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
