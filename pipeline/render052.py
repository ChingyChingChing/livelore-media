"""Live Lore Short 052 (South Park drops its 'South America' title: Comedy Central's South Park, renamed 'South
America' for season 29 (Sept 2026) as a jab at map renamings, returns to its original name for season 30. Matt Stone
and Trey Parker's satirical release says 'using SuperIntelligence' they found a title with three fewer letters, and that
the change helps Skydance with its push for $6 billion in post-merger savings. Season 30: 10 episodes, spring and fall
2027.) Reuses render.py and helper art from render033.py. Usage: python3 render052.py OUT.mp4 [start end]
| python3 render052.py stills t1 t2 ...
All visuals drawn in code: generic snowy mountains, road signs, letter tiles, a chip-brain, a generic map with pins, a
press-release sheet, coins, an office tower, a TV set, a mountain peak. No show footage, characters, logos or photos;
names are plain text only.
Music: none (strategy.md: no music from Short 46). Tease bar on. Opening cut test: 52 mod 4 = 0 -> CUT at ST[1].
Voice: bm_george 1.18 (strategy.md speed test re-assigned 2026-12-17: mod 4 = 0 -> 1.18).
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
SEG = json.load(open("segments052.json"))
ST = [s[0] for s in SEG]
SKY_BG = gradient((90, 150, 220), (225, 238, 250))
DUSK_BG = gradient((40, 60, 120), (150, 110, 170))
GREEN_BG = gradient((30, 120, 80), (3, 12, 6))
ORANGE_BG = gradient((200, 100, 30), (24, 8, 2))
SIGN_GREEN = (20, 110, 60)
E_BRAIN, E_FIRE, E_MONEY, E_EYES, E_TV, E_DEVIL, E_PIN = (emoji(ch, 150) for ch in
                                                          ["🧠", "🔥", "💰", "👀", "📺", "😈", "📍"])


def floaty(c, im, x, y, g, k, t, amp=14):
    paste_center(c, im, x + amp * math.sin(g * 3 + k), y + amp * math.cos(g * 2.5 + k * 1.3), *pop(t))


def mountains(c, g, base=1250, col=(70, 90, 130), snow=(250, 252, 255)):
    """Generic snowy mountain range + falling snow, drawn in code."""
    d = ImageDraw.Draw(c)
    for k, (x, h, w_) in enumerate([(150, 520, 420), (520, 640, 520), (900, 560, 460), (1150, 420, 380)]):
        pk = (x, base - h)
        d.polygon([(x - w_, base), pk, (x + w_, base)], fill=tuple(max(0, v - 12 * k) for v in col))
        d.polygon([(pk[0] - w_ * 0.28, pk[1] + h * 0.28), pk, (pk[0] + w_ * 0.28, pk[1] + h * 0.28),
                   (pk[0] + w_ * 0.12, pk[1] + h * 0.22), (pk[0], pk[1] + h * 0.3),
                   (pk[0] - w_ * 0.12, pk[1] + h * 0.22)], fill=snow)
    d.rectangle([0, base, W, H], fill=(236, 242, 250))
    for i in range(70):
        rnd = random.Random(i)
        x = (rnd.randint(0, W) + 40 * math.sin(g + i)) % W
        y = (rnd.randint(0, H) + g * (120 + rnd.randint(0, 120))) % H
        s = rnd.randint(4, 9)
        d.ellipse([x - s, y - s, x + s, y + s], fill=(255, 255, 255))


def road_sign(text, w=880, sub=None):
    """Green highway-style sign on two posts."""
    h = 300 if sub is None else 380
    im = Image.new("RGBA", (w, h + 360), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for px in (w * 0.25, w * 0.75):
        d.rectangle([px - 16, h - 10, px + 16, h + 360], fill=(150, 150, 160))
    d.rounded_rectangle([0, 0, w, h], 30, fill=SIGN_GREEN, outline=WHITE, width=12)
    tx = r.text_img(text, 110 if len(text) < 12 else 84, fill=WHITE, weight="Black")
    if tx.width > w - 80:
        tx = tx.resize((w - 80, int(tx.height * (w - 80) / tx.width)))
    im.alpha_composite(tx, (int((w - tx.width) / 2), 50 if sub else int((h - tx.height) / 2)))
    if sub:
        sx = r.text_img(sub, 60, fill=(220, 240, 225), weight="ExtraBold", spacing=4)
        im.alpha_composite(sx, (int((w - sx.width) / 2), h - 110))
    return im


def flip(im, t, d=0.35):
    """Horizontal flip-in (card turning) scale on x."""
    k = ease(t / d)
    sx = max(0.02, k)
    return im.resize((max(2, int(im.width * sx)), im.height))


def tiles(c, word, cy, t, col=GOLD, size=120, gap=14, strike=False):
    n = len(word)
    tw = min(size, (W - 120 - gap * (n - 1)) // n)
    x0 = W / 2 - (n * tw + (n - 1) * gap) / 2
    d = ImageDraw.Draw(c)
    for i, ch in enumerate(word):
        lt = t - 0.06 * i
        if lt <= 0:
            continue
        y = cy - 60 * (1 - ease(lt / 0.2))
        x = x0 + i * (tw + gap)
        d.rounded_rectangle([x, y - tw / 2, x + tw, y + tw / 2], 16, fill=col, outline=DARK, width=5)
        tx = T(("tile", ch, tw), ch, int(tw * 0.7), fill=DARK)
        c.alpha_composite(tx, (int(x + (tw - tx.width) / 2), int(y - tx.height / 2)))
    if strike and t > 0.06 * n + 0.2:
        d.line([(x0 - 20, cy), (x0 + n * (tw + gap) + 6, cy)], fill=RED, width=16)


def chip_brain(c, g, cx=W / 2, cy=1050, s=1.0):
    """Circuit-board 'brain' chip with pulsing traces."""
    d = ImageDraw.Draw(c)
    R = int(220 * s)
    for i in range(16):
        a = i * math.pi / 8
        L = R + 60 + 30 * math.sin(g * 4 + i)
        x1, y1 = cx + R * 0.8 * math.cos(a), cy + R * 0.8 * math.sin(a)
        x2, y2 = cx + L * math.cos(a), cy + L * math.sin(a)
        d.line([(x1, y1), (x2, y2)], fill=(120, 230, 255), width=8)
        d.ellipse([x2 - 14, y2 - 14, x2 + 14, y2 + 14], fill=(255, 230, 150))
    d.rounded_rectangle([cx - R, cy - R, cx + R, cy + R], 40, fill=(25, 30, 50), outline=(120, 230, 255), width=10)
    paste_center(c, E_BRAIN.resize((int(260 * s), int(260 * s))), cx, cy)


def map_card(c, g, t, cy=1050):
    """Generic map: blue sea, abstract land blobs, pins whose labels flip to AMERICA."""
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([90, cy - 360, W - 90, cy + 360], 36, fill=(70, 140, 210), outline=WHITE, width=10)
    for k, (x, y, rx, ry) in enumerate([(330, cy - 120, 220, 170), (760, cy + 90, 230, 200), (420, cy + 220, 140, 90)]):
        d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=(120, 190, 110))
    for i, (x, y) in enumerate([(300, cy - 180), (760, cy + 40), (560, cy - 260)]):
        lt = t - 0.3 * i
        if lt <= 0:
            continue
        paste_center(c, E_PIN.resize((110, 110)), x, y - 50, *pop(lt))
        lab = "LAKE ???" if lt < 0.4 else "...AMERICA"
        paste_center(c, T(("mp", lab), lab, 48, fill=WHITE, stroke=7), x, y + 40, alpha=ease(lt / 0.2))


def press_release(t, w=760, h=900):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w, h], 24, fill=(250, 248, 242), outline=(200, 200, 210), width=6)
    hd = r.text_img("PRESS RELEASE", 70, fill=DARK, weight="Black")
    im.alpha_composite(hd, (int((w - hd.width) / 2), 50))
    d.line([(60, 160), (w - 60, 160)], fill=RED, width=8)
    for i in range(9):
        y = 220 + i * 70
        ww = w - 120 - (i * 53) % 180
        d.rounded_rectangle([60, y, 60 + ww, y + 26], 12, fill=(190, 192, 200))
    hl = r.text_img("$6 BILLION", 76, fill=RED, weight="Black")
    if t > 0.4:
        d.rounded_rectangle([50, 480, w - 50, 600], 18, fill=(255, 240, 120))
        im.alpha_composite(hl, (int((w - hl.width) / 2), 498))
    return im


def coins(c, g, t):
    for i in range(16):
        rnd = random.Random(i)
        x = rnd.randint(80, W - 80)
        y = 780 + ((g * (420 + rnd.randint(0, 200)) + rnd.randint(0, 900)) % 700)
        if y > 1340:
            continue
        d = ImageDraw.Draw(c)
        w = 70 * abs(math.cos(g * 4 + i))
        d.ellipse([x - w, y - 70, x + w, y + 70], fill=GOLD, outline=(160, 110, 10), width=6)


def tower(c, g, cx=W / 2, base=1340, h=760, w=360):
    d = ImageDraw.Draw(c)
    d.rectangle([cx - w / 2, base - h, cx + w / 2, base], fill=(30, 36, 56), outline=(120, 140, 190), width=6)
    for row in range(14):
        for col in range(5):
            on = (row * 7 + col * 3 + int(g * 3)) % 5 != 0
            x = cx - w / 2 + 30 + col * 64
            y = base - h + 40 + row * 50
            d.rectangle([x, y, x + 40, y + 30], fill=(255, 220, 130) if on else (60, 70, 100))
    d.rectangle([cx - w / 2 - 40, base, cx + w / 2 + 40, base + 30], fill=(80, 90, 120))


def tv_set(c, g, t, cy=1060, w=760, h=520):
    d = ImageDraw.Draw(c)
    x0, y0 = W / 2 - w / 2, cy - h / 2
    d.line([(W / 2 - 120, y0 - 130), (W / 2, y0)], fill=(200, 200, 210), width=10)
    d.line([(W / 2 + 120, y0 - 130), (W / 2, y0)], fill=(200, 200, 210), width=10)
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], 40, fill=(70, 50, 40), outline=(30, 20, 16), width=10)
    d.rounded_rectangle([x0 + 40, y0 + 40, x0 + w - 160, y0 + h - 40], 30, fill=(30, 60, 120))
    for k in range(2):
        d.ellipse([x0 + w - 120, y0 + 90 + k * 140, x0 + w - 50, y0 + 160 + k * 140], fill=(200, 180, 120))
    tx = T(("tv30",), "SEASON 30", 86, fill=GOLD, stroke=8)
    paste_center(c, tx, x0 + (w - 120) / 2, cy - 60, *pop(t - 0.1))
    n = min(10, int(10 * ease((t - 0.3) / 0.9))) if t > 0.3 else 0
    tx2 = T(("tvep", n), f"{n} EPISODES", 64, fill=WHITE, stroke=7)
    paste_center(c, tx2, x0 + (w - 120) / 2, cy + 70)


def peak_flag(c, g, t):
    d = ImageDraw.Draw(c)
    base, pk = 1380, (W / 2, 640)
    d.polygon([(W / 2 - 560, base), pk, (W / 2 + 560, base)], fill=(80, 100, 140))
    d.polygon([(pk[0] - 150, pk[1] + 260), pk, (pk[0] + 150, pk[1] + 260), (pk[0], pk[1] + 200)], fill=(250, 252, 255))
    k = ease(t / 0.4)
    top = pk[1] - 230 * k
    d.line([pk, (pk[0], top)], fill=(220, 220, 230), width=10)
    wave = 20 * math.sin(g * 6)
    d.polygon([(pk[0], top), (pk[0] + 220, top + 50 + wave), (pk[0], top + 110)], fill=GOLD)


# ---------- scenes ----------
def s_hook(c, t, g):
    c.paste(SKY_BG); mountains(c, g)
    lt = t + 0.3  # mute-proof: hook on frame 0
    punch(c, "h1", "SOUTH PARK", 560, 130, lt, color=WHITE, stroke=12)
    punch(c, "h2", "RENAMED ITSELF", 700, 90, lt - 0.05, color=GOLD, stroke=12)
    paste_center(c, road_sign("SOUTH AMERICA", 860), W / 2, 1140, *pop(lt - 0.1))


def s_back(c, t, g):
    c.paste(DUSK_BG); mountains(c, g, col=(60, 70, 110))
    punch(c, "bk1", "NOW IT'S", 560, 110, t, color=WHITE, stroke=12)
    punch(c, "bk2", "CHANGING BACK", 690, 110, t - 0.05, color=GOLD, stroke=12)
    sign = road_sign("SOUTH AMERICA", 860) if t < 0.35 else road_sign("SOUTH PARK", 860)
    paste_center(c, flip(sign, t if t < 0.35 else t - 0.35, 0.2) if t > 0.0 else sign, W / 2, 1140)
    if t > 0.7:
        paste_center(c, stamp("BACK!", 120, (255, 235, 150), -10), W / 2 + 260, 930, *pop(t - 0.7, 0.15))


def s_brain(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (120, 230, 255), 26)
    punch(c, "br1", "SUPERINTELLIGENCE", 580, 84, t, color=WHITE, stroke=10)
    chip_brain(c, g, cy=1060)


def s_fewer(c, t, g):
    c.paste(MAGENTA_BG); spotlights(c, g, ((255, 230, 150), (255, 170, 220), (200, 180, 255)))
    punch(c, "fw1", "3 FEWER", 580, 150, t, color=GOLD, stroke=14)
    punch(c, "fw2", "LETTERS", 740, 130, t - 0.05, color=WHITE, stroke=12)
    for i in range(3):
        paste_center(c, stamp("-1", 110, (255, 235, 150), -10 + 10 * i), W / 2 + (i - 1) * 290, 1080,
                     *pop(t - 0.2 - 0.15 * i, 0.15))


def s_count(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, (170, 200, 255), 24)
    label(c, "4 LETTERS", 560, 64, WHITE, t)
    tiles(c, "PARK", 700, t, GOLD, 150)
    label(c, "7 LETTERS", 900, 64, WHITE, t - 0.3)
    tiles(c, "AMERICA", 1040, t - 0.3, (200, 210, 230), 120, strike=True)
    if t > 1.4:
        floaty(c, E_BRAIN.resize((140, 140)), W - 150, 1220, g, 1, t - 1.4, 8)


def s_sept(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (180, 255, 240), 22)
    punch(c, "sp1", "SEASON 29", 580, 120, t, color=WHITE, stroke=12)
    paste_center(c, calendar("SEPT", "2026", RED).resize((460, 460)), W / 2 - 200, 1030, *pop(t - 0.05))
    paste_center(c, road_sign("SOUTH AMERICA", 520).resize((420, 386)), W / 2 + 230, 1060, *pop(t - 0.2))


def s_map(c, t, g):
    c.paste(NIGHT_BG); sparkle(c, g, 52, 30, (200, 230, 255))
    punch(c, "mp1", "A JAB AT MAP", 560, 100, t, color=WHITE, stroke=12)
    punch(c, "mp2", "RENAMINGS", 680, 100, t - 0.05, color=GOLD, stroke=12)
    map_card(c, g, t, 1120)


def s_release(c, t, g):
    c.paste(ORANGE_BG); grid_bg(c, g, (255, 220, 170), 22)
    punch(c, "rl1", "THEIR RELEASE", 560, 100, t, color=WHITE, stroke=12)
    paste_center(c, press_release(t).resize((640, 758)), W / 2, 1060, *pop(t - 0.05))


def s_savings(c, t, g):
    c.paste(GOLD_BG); coins(c, g, t)
    punch(c, "sv1", "HELP SKYDANCE", 560, 100, t, color=WHITE, stroke=12)
    punch(c, "sv2", "SAVE $6 BILLION", 700, 110, t - 0.05, color=GOLD, stroke=14)
    floaty(c, E_MONEY.resize((280, 280)), W / 2, 1040, g, 1, t - 0.1)


def s_troll(c, t, g):
    c.paste(DUSK_BG); sparkle(c, g, 53, 30, (255, 220, 160))
    punch(c, "tr1", "TROLLING", 560, 130, t, color=WHITE, stroke=12)
    punch(c, "tr2", "THEIR OWN BOSSES", 700, 90, t - 0.05, color=GOLD, stroke=12)
    tower(c, g, base=1360, h=560)
    floaty(c, E_DEVIL.resize((200, 200)), W / 2 + 300, 900, g, 2, t - 0.2, 10)


def s_s30(c, t, g):
    c.paste(GREEN_BG); sparkle(c, g, 54, 40, (220, 255, 220))
    punch(c, "s301", "COMING 2027", 560, 110, t, color=WHITE, stroke=12)
    tv_set(c, g, t, 1080)


def s_peak(c, t, g):
    c.paste(SKY_BG)
    peak_flag(c, g, t)
    punch(c, "pk1", "PEAK", 560, 170, t, color=GOLD, stroke=14)
    punch(c, "pk2", "SOUTH PARK", 740, 100, t - 0.05, color=WHITE, stroke=12)
    floaty(c, E_FIRE.resize((160, 160)), W / 2 - 330, 1000, g, 3, t - 0.2, 10)


def s_q(c, t, g):
    c.paste(NIGHT_BG); spotlights(c, g, ((255, 220, 150), (150, 230, 255), (255, 170, 200)))
    punch(c, "q1", "WHICH NAME", 560, 110, t, color=WHITE, stroke=12)
    punch(c, "q2", "HITS HARDER?", 690, 110, t - 0.05, color=GOLD, stroke=12)
    paste_center(c, road_sign("SOUTH PARK", 520).resize((390, 362)), W / 2 - 235, 1100, *pop(t - 0.1))
    paste_center(c, road_sign("SOUTH AMERICA", 520).resize((390, 362)), W / 2 + 235, 1100, *pop(t - 0.2))
    paste_center(c, T("vs", "VS", 90, fill=WHITE, stroke=10), W / 2, 870)


def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun52", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


# CUT arm (52 mod 4 = 0): hard scene change at ST[1].
B = [0.0, at(0, 3), ST[1], at(1, 2), ST[2], ST[3], at(3, 3), ST[4], at(4, 2), ST[5], ST[6], ST[7], ST[8], ST[9],
     DUR + 0.1]
FNS = [s_hook, s_back, s_brain, punch_in(s_fewer), s_count, s_sept, s_map, s_release, s_savings, s_troll,
       s_s30, s_peak, s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (at(0, 3) + 0.05, ST[1] - 0.1, "c1", "COMEDY CENTRAL, SEASON 30", None),
    (at(1, 2) + 0.05, ST[2] - 0.1, "c2", "PER PARKER & STONE'S RELEASE", None),
    (at(3, 3) + 0.05, ST[4] - 0.1, "c3", "RENAMED SEPT 2026", None),
    (at(4, 2) + 0.05, ST[5] - 0.1, "c4", "SATIRICAL PRESS RELEASE", None),
    (ST[6] + 0.05, ST[7] - 0.1, "c5", "SPRING + FALL 2027", None),
]
r.TEASE = (ST[1], ST[5], "WHY CHANGE IT BACK?")
assert r.TEASE[1] - r.TEASE[0] <= 25
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s052_{s}.png")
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
