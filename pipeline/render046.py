"""Live Lore Short 046 (US box office, weekend of Dec 11-13 2026, Sunday studio estimates): Angel Studios'
Zero A.D.: The Birth of Christ opened No. 1 with about $14.0M from ~3,355 theaters (THR, Gold Derby, The Numbers;
TheWrap Saturday estimate ~$15M), Angel's first No. 1 opening (THR, Gold Derby, TheWrap). Jim Caviezel, who played
Jesus in The Passion of the Christ (2004), plays Herod the Great (TheWrap, Gold Derby, FandomWire). The Hunger Games:
Sunrise on the Reaping (Lionsgate) fell to No. 2 in its 4th weekend with ~$13.1M, down ~40%, after 3 straight
weekends at No. 1; ~$289M domestic, ~$554.8M worldwide (Variety, Deadline, NBC News, Screen Rant, The Numbers,
Koimoi). Dune: Part Three and Avengers: Doomsday open Dec 18 (see Short 043 sources).
Reuses render.py and helper art from render033.py / render045.py. Usage: python3 render046.py OUT.mp4 [start end]
| python3 render046.py stills t1 t2 ...
All visuals drawn in code: generic marquee, star, crowns, bars, calendars, globe/storm emoji, plain text titles.
No posters, logos, film footage or photos of actors; film and studio names are plain text only.
Music: none (strategy.md: no music from Short 46). Tease bar on (house style from Short 034).
Voice: bm_george 1.26 (strategy.md speed test: odd Short). Opening cut test: 46 mod 4 = 2 -> CONTINUOUS opening
(sentences 1 and 2 share the hook scene; first hard cut at ST[2]).
"""

import json, math, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, label, punch, paste_center, T, gradient
from render033 import (emoji, stamp, pop, punch_in, sparkle, grid_bg, spotlights, cjk, calendar, counter, bars, RED, DARK,
                       INK_BG, GOLD_BG, NIGHT_BG, TEAL_BG, COBALT_BG, MAGENTA_BG)

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments046.json"))
ST = [s[0] for s in SEG]
PURPLE_BG = gradient((90, 40, 140), (8, 3, 14))
GREEN_BG = gradient((30, 120, 80), (3, 12, 6))
RED_BG = gradient((150, 30, 40), (16, 3, 5))
SKY_BG = gradient((30, 120, 190), (3, 10, 22))
ORANGE_BG = gradient((200, 100, 30), (24, 8, 2))
(E_PHONE, E_SHRUG, E_CAM, E_MIC, E_FIRE, E_CLOCK, E_ZZZ, E_THINK, E_SKULL, E_EYES, E_X, E_CHECK) = (
    emoji(ch, 150) for ch in ["📱", "🤷", "📷", "🎙️", "🔥", "⏰", "😴", "🤔", "💀", "👀", "❌", "✅"])
GREY = (150, 150, 165)


def floaty(c, im, x, y, g, k, t, amp=14):
    paste_center(c, im, x + amp * math.sin(g * 3 + k), y + amp * math.cos(g * 2.5 + k * 1.3), *pop(t))


def phone_img(w=520, h=900, screen=(24, 26, 34)):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 70, fill=(235, 238, 245))
    d.rounded_rectangle([22, 22, w - 23, h - 23], 54, fill=screen)
    d.rounded_rectangle([w / 2 - 70, 40, w / 2 + 70, 72], 16, fill=(10, 10, 12))
    return im


def spinner(c, cx, cy, g, rad=70, col=WHITE):
    d = ImageDraw.Draw(c)
    for k in range(10):
        a = g * 8 + k * 0.63
        al = int(40 + 21 * k)
        x, y = cx + rad * math.cos(a), cy + rad * math.sin(a)
        d.ellipse([x - 14, y - 14, x + 14, y + 14], fill=col[:3] + (al,) if len(col) == 3 else col)


def spike(c, t, x0=110, x1=W - 110, base=1350, top=640, col=(255, 90, 90), n=60, peak=0.72):
    """Generic outage-report line chart: flat, then a spike."""
    d = ImageDraw.Draw(c)
    d.line([(x0, base), (x1, base)], fill=(255, 255, 255), width=6)
    d.line([(x0, base), (x0, top - 40)], fill=(255, 255, 255), width=6)
    k = ease(t / 1.0)
    pts = []
    for i in range(int(n * k) + 1):
        f = i / n
        v = 0.04 + 0.03 * math.sin(i * 1.7) + 0.95 * math.exp(-((f - peak) / 0.06) ** 2)
        pts.append((x0 + (x1 - x0) * f, base - (base - top) * v))
    if len(pts) > 1:
        d.line(pts, fill=col, width=14, joint="curve")


def bubble(c, cx, cy, text, me=True, t=1.0, status=None, w=600):
    im = Image.new("RGBA", (w, 150), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, 149], 40, fill=(70, 190, 120) if me else (235, 235, 240))
    tt = T(("bub", text), text, 56, fill=DARK if not me else WHITE, weight="ExtraBold")
    im.alpha_composite(tt, (40, (150 - tt.height) // 2))
    paste_center(c, im, cx, cy, *pop(t))
    if status and t > 0.25:
        paste_center(c, status.resize((90, 90)), cx + w / 2 + 70, cy, *pop(t - 0.25, 0.15))


def search_bar(c, t, cy, text, jp=False, w=900):
    d = ImageDraw.Draw(c)
    x0 = W / 2 - w / 2
    d.rounded_rectangle([x0, cy - 80, x0 + w, cy + 80], 80, fill=(250, 250, 252))
    d.ellipse([x0 + 45, cy - 30, x0 + 95, cy + 20], outline=GREY, width=8)
    d.line([(x0 + 88, cy + 13), (x0 + 112, cy + 37)], fill=GREY, width=9)
    n = int(len(text) * min(1, max(0, t) / 0.8))
    shown = text[:n]
    if shown:
        im = cjk(shown, 62, DARK)
        c.alpha_composite(im, (int(x0 + 140), int(cy - im.height / 2)))
    if (t * 2) % 1 < 0.5 and n < len(text):
        xx = x0 + 145 + (cjk(shown, 62).width if shown else 0)
        d.rectangle([xx, cy - 36, xx + 6, cy + 36], fill=DARK)


def trend_arrow(c, t, cx=W / 2, cy=1200, col=(120, 255, 160)):
    d = ImageDraw.Draw(c)
    k = ease(t / 0.6)
    pts = [(cx - 380, cy + 200), (cx - 150, cy + 60), (cx - 20, cy + 120), (cx + 330, cy - 200)]
    seg = [pts[0]]
    tot = len(pts) - 1
    for i in range(tot):
        f = min(1, max(0, k * tot - i))
        if f <= 0:
            break
        a, b = pts[i], pts[i + 1]
        seg.append((a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f))
    d.line(seg, fill=col, width=24, joint="curve")
    if k > 0.98:
        x, y = pts[-1]
        d.polygon([(x + 40, y - 40), (x - 60, y - 20), (x + 20, y + 60)], fill=col)


def tile(name, col, w=280):
    im = Image.new("RGBA", (w, w), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, w - 1], 64, fill=col)
    tt = T(("tile", name), name, 46, fill=WHITE, weight="Black", stroke=4)
    if tt.width > w - 30:
        tt = tt.resize((w - 30, int(tt.height * (w - 30) / tt.width)))
    im.alpha_composite(tt, ((w - tt.width) // 2, (w - tt.height) // 2))
    return im


APPS = (("FACEBOOK", (60, 100, 210)), ("INSTAGRAM", (210, 60, 130)), ("WHATSAPP", (40, 170, 90)))


def clock(c, t, cx, cy, rad=300, hours=6):
    d = ImageDraw.Draw(c)
    d.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], fill=(250, 246, 236), outline=DARK, width=14)
    k = ease(t / 1.4)
    a = 360 * hours / 12 * k
    if a > 1:
        d.pieslice([cx - rad + 30, cy - rad + 30, cx + rad - 30, cy + rad - 30], -90, -90 + a, fill=(255, 120, 110))
    for i in range(12):
        m = math.radians(i * 30)
        d.line([(cx + (rad - 50) * math.sin(m), cy - (rad - 50) * math.cos(m)),
                (cx + (rad - 20) * math.sin(m), cy - (rad - 20) * math.cos(m))], fill=DARK, width=10)
    m = math.radians(a)
    d.line([(cx, cy), (cx + (rad - 70) * math.sin(m), cy - (rad - 70) * math.cos(m))], fill=DARK, width=16)
    d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=DARK)


def glitch(c, g, n=10, seed=7):
    d = ImageDraw.Draw(c)
    for i in range(n):
        y = int((math.sin(g * 9 + i * seed) * 0.5 + 0.5) * (H - 900)) + 500
        x = int((math.cos(g * 7 + i * 3) * 0.5 + 0.5) * W * 0.6)
        col = [(255, 60, 90), (60, 220, 255), (255, 255, 255)][i % 3]
        d.rectangle([x, y, x + 200 + 120 * (i % 3), y + 10 + 8 * (i % 2)], fill=col)



(E_STAR, E_BOW, E_CROWN2, E_DOWN, E_GLOBE, E_STORM, E_EYES2, E_POP, E_US2, E_SKULL2) = (
    emoji(ch, 150) for ch in ["⭐", "🏹", "👑", "📉", "🌍", "⛈️", "👀", "🍿", "🇺🇸", "💀"])


def marquee(c, t, g, line1, line2, cy=1080, w=880, h=420):
    """Generic cinema marquee board with chasing bulbs."""
    d = ImageDraw.Draw(c)
    x0, y0 = W / 2 - w / 2, cy - h / 2
    d.rounded_rectangle([x0 - 30, y0 - 30, x0 + w + 30, y0 + h + 30], 40, fill=(150, 30, 40))
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], 24, fill=(250, 246, 236))
    n = 22
    for k in range(n):
        on = (k + int(g * 8)) % 3 == 0
        col = (255, 230, 140) if on else (120, 90, 60)
        f = k / n
        per = 2 * (w + h + 120)
        p = f * per
        ww, hh = w + 60, h + 60
        if p < ww: x, y = x0 - 30 + p, y0 - 30
        elif p < ww + hh: x, y = x0 + w + 30, y0 - 30 + (p - ww)
        elif p < 2 * ww + hh: x, y = x0 + w + 30 - (p - ww - hh), y0 + h + 30
        else: x, y = x0 - 30, y0 + h + 30 - (p - 2 * ww - hh)
        d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=col)
    for i, (txt, col) in enumerate(((line1, DARK), (line2, (170, 30, 40)))):
        im = T(("mq", txt), txt, 78, fill=col, weight="Black")
        if im.width > w - 60:
            im = im.resize((w - 60, int(im.height * (w - 60) / im.width)))
        paste_center(c, im, W / 2, cy - 80 + i * 160, alpha=ease((t - 0.15 * i) / 0.3))


def crown_hop(c, t, cx0, cx1, cy, d=0.8):
    k = ease(t / d)
    x = cx0 + (cx1 - cx0) * k
    y = cy - 160 * math.sin(math.pi * k)
    paste_center(c, E_CROWN2.resize((170, 170)), x, y)


# ---------- scenes ----------
HOOK_BG = None


def s_open(c, t, g):
    """Continuous opening (open_cut test arm): one scene for sentences 1 and 2."""
    c.paste(NIGHT_BG); spotlights(c, g, ((255, 220, 150), (255, 150, 150), (160, 210, 255)))
    lt = t + 0.3  # mute-proof: hook on frame 0
    s2 = ST[1]
    if t < s2:
        punch(c, "o1", "HUNGER GAMES", 560, 108, lt, color=WHITE, stroke=12)
        punch(c, "o2", "LOST NO. 1", 700, 120, lt - 0.1, color=GOLD, stroke=12)
        # two contenders, crown hops from the arrow to the star
        paste_center(c, E_BOW.resize((230, 230)), W / 2 - 250, 1120, *pop(lt - 0.2))
        paste_center(c, E_STAR.resize((230, 230)), W / 2 + 250, 1120, *pop(lt - 0.4))
        crown_hop(c, t - 1.4, W / 2 - 250, W / 2 + 250, 930)
        if t > 2.6:
            label(c, "TO A NATIVITY MOVIE", 1340, 60, WHITE, t - 2.6)
    else:
        u = t - s2
        punch(c, "o3", "PLAYED JESUS", 560, 110, u, color=WHITE, stroke=12)
        paste_center(c, (E_STAR if u < 2.2 else E_CROWN2).resize((200, 200)), W / 2, 830, *pop(u - 0.1 if u < 2.2 else u - 2.2, 0.15))
        if u > 1.6:
            paste_center(c, T("arrow46", "↓", 150, fill=GOLD, stroke=8), W / 2, 1000, *pop(u - 1.6, 0.15))
        if u > 2.2:
            punch(c, "o4", "NOW PLAYS HEROD", 1180, 100, u - 2.2, color=GOLD, stroke=12)


def open_scene(c, t, g):
    # slow push-in across both sentences, no hard cut at ST[1]
    tmp = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    s_open(tmp, t, g)
    s = 1.0 + 0.05 * min(1, t / max(ST[2], 1))
    big = tmp.resize((int(W * s), int(H * s)), Image.BILINEAR)
    ox, oy = (big.width - W) // 2, (big.height - H) // 2
    c.paste(big.crop((ox, oy, ox + W, oy + H)))


def s_zero(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 161, 50, (255, 240, 170))
    punch(c, "z1", "ZERO A.D.", 580, 150, t, color=WHITE, stroke=12)
    marquee(c, t - 0.1, g, "NOW SHOWING", "ZERO A.D.")


def s_14(c, t, g):
    c.paste(GREEN_BG); grid_bg(c, g, (190, 255, 210), 22)
    label(c, "OPENING WEEKEND", 580, 60, GOLD, t)
    counter(c, t, 14.0, 820, 220, col=WHITE, d=0.9, dec=1)
    paste_center(c, E_CROWN2.resize((180, 180)), W / 2 - 170, 1080, *pop(t - 0.5))
    if t > 0.7:
        paste_center(c, stamp("NO. 1", 110, (255, 235, 150), -8), W / 2 + 130, 1100, *pop(t - 0.7, 0.15))


def s_reaping(c, t, g):
    c.paste(RED_BG); grid_bg(c, g, (255, 170, 170), 22)
    punch(c, "rp1", "SUNRISE ON", 580, 120, t, color=WHITE, stroke=12)
    punch(c, "rp2", "THE REAPING", 720, 120, t - 0.05, color=GOLD, stroke=12)
    floaty(c, E_BOW.resize((260, 260)), W / 2, 1090, g, 2, t - 0.1, 10)


def s_13(c, t, g):
    c.paste(INK_BG); spotlights(c, g, ((255, 220, 150), (200, 160, 255), (160, 210, 255)))
    label(c, "THE WEEKEND, $ MILLIONS", 570, 50, GOLD, t)
    bars(c, t, [("ZERO A.D.", 14.0, (230, 180, 60)), ("HUNGER GAMES", 13.1, (200, 60, 70))],
         top=700, bottom=1300, maxv=14.0)
    if t > 0.8:
        paste_center(c, stamp("-40%", 100, (255, 120, 110), -8), W / 2, 930, *pop(t - 0.8, 0.15))


def s_run(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, (170, 200, 255), 22)
    punch(c, "rn1", "3 WEEKENDS AT NO. 1", 580, 84, t, color=WHITE, stroke=12)
    for i in range(3):
        paste_center(c, E_CROWN2.resize((190, 190)), W / 2 + (i - 1) * 300, 860, *pop(t - 0.15 * i))
    if t > 0.7:
        paste_center(c, E_X.resize((150, 150)), W / 2, 1060, *pop(t - 0.7, 0.15))
        label(c, "WEEKEND 4: NO. 2", 1220, 56, GOLD, t - 0.8)


def s_cooked(c, t, g):
    c.paste(MAGENTA_BG); grid_bg(c, g, (255, 200, 240), 22)
    paste_center(c, stamp("COOKED?", 170, (255, 235, 150), -8), W / 2, 820, *pop(t, 0.15))
    if t > 0.7:
        paste_center(c, stamp("NOT REALLY", 140, WHITE, 6), W / 2, 1150, *pop(t - 0.7, 0.15))


def s_us(c, t, g):
    c.paste(SKY_BG); grid_bg(c, g, (200, 230, 255), 22)
    label(c, "HUNGER GAMES PREQUEL, SO FAR", 570, 48, GOLD, t)
    counter(c, t, 289, 820, 220, col=WHITE, d=0.9, dec=0)
    paste_center(c, E_US2.resize((220, 220)), W / 2, 1130, *pop(t - 0.4))
    label(c, "IN THE US", 1320, 64, WHITE, t - 0.5)


def s_world(c, t, g):
    c.paste(TEAL_BG); sparkle(c, g, 162, 50, (200, 255, 240))
    punch(c, "wd1", "$550M+", 640, 200, t, color=GOLD, stroke=12)
    label(c, "WORLDWIDE", 800, 64, WHITE, t - 0.1)
    floaty(c, E_GLOBE.resize((280, 280)), W / 2, 1120, g, 5, t - 0.15, 10)


def s_calm(c, t, g):
    c.paste(NIGHT_BG); sparkle(c, g, 163, 40, (200, 220, 255))
    punch(c, "cm1", "CALM BEFORE", 580, 120, t, color=WHITE, stroke=12)
    punch(c, "cm2", "THE STORM", 720, 120, t - 0.05, color=GOLD, stroke=12)
    floaty(c, E_STORM.resize((300, 300)), W / 2, 1100, g, 6, t - 0.1, 12)


def s_dec18(c, t, g):
    c.paste(ORANGE_BG); grid_bg(c, g, (255, 220, 170), 22)
    paste_center(c, calendar("DEC", "18"), W / 2, 840, *pop(t))
    label(c, "DUNE: PART THREE", 1210, 62, WHITE, t - 0.2)
    label(c, "+ AVENGERS: DOOMSDAY", 1300, 62, GOLD, t - 0.35)


def s_q(c, t, g):
    c.paste(PURPLE_BG); sparkle(c, g, 164, 60, (230, 200, 255))
    punch(c, "q1", "WHICH ONE", 600, 120, t, color=WHITE, stroke=12)
    punch(c, "q2", "FIRST?", 740, 130, t - 0.05, color=GOLD, stroke=12)
    floaty(c, E_POP.resize((240, 240)), W / 2 - 170, 1080, g, 4, t - 0.1, 10)
    floaty(c, E_EYES2.resize((240, 240)), W / 2 + 170, 1080, g, 7, t - 0.2, 10)


def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun46", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


B = [0.0, ST[2], at(2, 2), ST[3], at(3, 3), ST[4], at(4, 3), ST[5], at(5, 3), ST[6], at(6, 5), ST[7], ST[8],
     DUR + 0.1]
FNS = [open_scene, s_zero, s_14, s_reaping, s_13, s_run, punch_in(s_cooked), s_us, s_world, s_calm, s_dec18, s_q,
       s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (at(0, 2) + 0.05, ST[1] - 0.1, "c1", "US BOX OFFICE, DEC 11-13", None),
    (at(1, 2) + 0.05, ST[2] - 0.1, "c2", "THE PASSION OF THE CHRIST, 2004", None),
    (at(2, 2) + 0.05, ST[3] - 0.1, "c3", "ANGEL STUDIOS' FIRST NO. 1 OPENING", None),
    (ST[3] + 0.05, at(3, 3) - 0.1, "c4", "WEEKEND 4, LIONSGATE", None),
    (at(3, 3) + 0.05, ST[4] - 0.1, "c5", "SUNDAY ESTIMATES", None),
    (ST[5] + 0.05, ST[6] - 0.1, "c6", "PER VARIETY / THE NUMBERS", None),
    (ST[6] + 0.05, ST[7] - 0.1, "c7", "DEC 18 = \"DUNESDAY\"", None),
]
r.TEASE = (ST[1], ST[4], "HOW CLOSE WAS IT?")
assert r.TEASE[1] - r.TEASE[0] <= 25
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s046_{s}.png")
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
