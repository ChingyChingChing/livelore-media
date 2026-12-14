"""Live Lore Short 045 (Meta outage, Dec 13-14 2026: Instagram, Facebook and WhatsApp down for thousands of users,
per Downdetector via Reuters (reportedly 32,900+ Instagram reports by 11:36 p.m. ET Sunday Dec 13); Instagram feeds
and stories failed to refresh; WhatsApp texts went through but photos and voice notes failed (ynet, Business Today);
Meta gave no cause (Reuters: no comment; Business Standard). Google Trends daily feeds (pulled 2026-12-14 05:40 UTC):
HK "whatsapp" 10,000+, "whatsapp send唔到相" 5,000+; JP "インスタ" 5,000+, "meta 障害" 200+; US "instagram crash".
Context: Oct 4 2021 outage, ~6 hours, Facebook blamed a faulty configuration change.)
Reuses render.py and helper art from render033.py. Usage: python3 render045.py OUT.mp4 [start end]
| python3 render045.py stills t1 t2 ...
All visuals drawn in code: generic phones, chat bubbles, spike charts, search bars, clocks, plain coloured tiles,
generic emoji. No app logos, icons or brand marks; app and company names are plain text only.
Music: lofi (strategy.md music test: 45 mod 4 is 1). Tease bar on (house style from Short 034).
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

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments045.json"))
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


# ---------- scenes ----------
def s_hook(c, t, g):
    c.paste(RED_BG); grid_bg(c, g, (255, 170, 170), 22)
    lt = t + 0.3  # mute-proof: hook on frame 0
    punch(c, "h1", "INSTAGRAM", 560, 130, lt, color=WHITE, stroke=12)
    v = int(32000 * ease(lt / 1.2))
    txt = f"{v:,}+"
    paste_center(c, T(("hn", txt), txt, 200, fill=GOLD, stroke=12), W / 2, 760)
    label(c, "OUTAGE REPORTS IN ONE NIGHT", 900, 50, WHITE, lt)
    spike(c, lt, base=1360, top=1000)


def s_wa_too(c, t, g):
    c.paste(GREEN_BG); grid_bg(c, g, (190, 255, 210), 22)
    punch(c, "wt1", "WHATSAPP", 580, 110, t, color=WHITE, stroke=12)
    punch(c, "wt2", "BROKE TOO", 720, 110, t - 0.05, color=GOLD, stroke=12)
    paste_center(c, phone_img(340, 520), W / 2, 1080, *pop(t - 0.1))
    paste_center(c, E_X.resize((180, 180)), W / 2, 1080, *pop(t - 0.3, 0.15))


def s_silent(c, t, g):
    c.paste(INK_BG); spotlights(c, g, ((255, 220, 150), (200, 160, 255), (160, 210, 255)))
    punch(c, "sl1", "META'S EXPLANATION:", 580, 68, t, color=WHITE, stroke=12)
    dots = "." * (1 + int(t * 3) % 3)
    paste_center(c, T(("dots", dots), dots, 300, fill=GOLD, stroke=10), W / 2, 880)
    if t > 0.5:
        paste_center(c, stamp("NO CAUSE GIVEN", 100, (255, 120, 110), -8), W / 2, 1180, *pop(t - 0.5, 0.15))


def s_feeds(c, t, g):
    c.paste(MAGENTA_BG); grid_bg(c, g, (255, 200, 240), 22)
    paste_center(c, phone_img(), W / 2, 1050, *pop(t))
    d = ImageDraw.Draw(c)
    for j in range(3):
        y = 760 + j * 190
        d.rounded_rectangle([W / 2 - 200, y, W / 2 + 200, y + 150], 24, fill=(60, 62, 75))
    spinner(c, W / 2, 1000, g)
    if t > 0.4:
        paste_center(c, T("swr", "SOMETHING WENT WRONG", 50, fill=WHITE, stroke=6, weight="ExtraBold"), W / 2, 1300,
                     alpha=ease((t - 0.4) / 0.2))
    punch(c, "fd1", "FEEDS FROZE", 560, 110, t, color=WHITE, stroke=12)


def s_fb(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, (170, 200, 255), 22)
    punch(c, "fb1", "FACEBOOK TOO", 580, 120, t, color=WHITE, stroke=12)
    for i, (nm, col) in enumerate(APPS):
        lt = t - 0.15 * i
        im = tile(nm, col)
        if i == 0 and t > 0.5:
            im = im.rotate(-20 * ease((t - 0.5) / 0.3), expand=True, resample=Image.BICUBIC)
        paste_center(c, im, W / 2 + (i - 1) * 320, 1050, *pop(lt))
    if t > 0.6:
        paste_center(c, E_X.resize((140, 140)), W / 2 - 320, 1250, *pop(t - 0.6, 0.15))


def s_texts(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (180, 255, 240), 22)
    label(c, "ON WHATSAPP", 570, 60, GOLD, t)
    bubble(c, W / 2 - 60, 820, "you up? lol", False, t)
    bubble(c, W / 2 - 60, 1020, "texts work fine", True, t - 0.2, E_CHECK)


def s_photos(c, t, g):
    c.paste(RED_BG); grid_bg(c, g, (255, 170, 170), 22)
    punch(c, "ph1", "PHOTOS + VOICE NOTES", 580, 64, t, color=WHITE, stroke=12)
    floaty(c, E_CAM.resize((230, 230)), W / 2 - 220, 950, g, 1, t - 0.05, 8)
    floaty(c, E_MIC.resize((230, 230)), W / 2 + 220, 950, g, 2, t - 0.15, 8)
    if t > 0.45:
        paste_center(c, stamp("NOT SENT", 150, (255, 235, 150), -8), W / 2, 1250, *pop(t - 0.45, 0.15))


def s_hk(c, t, g):
    c.paste(NIGHT_BG); sparkle(c, g, 151, 40, (200, 220, 255))
    punch(c, "hk1", "HONG KONG", 580, 130, t, color=WHITE, stroke=12)
    search_bar(c, t - 0.2, 900, "whatsapp send唔到相")
    label(c, '= "WHATSAPP CAN\'T SEND PHOTOS"', 1060, 44, GOLD, t - 0.6)


def s_hk_trend(c, t, g):
    c.paste(GREEN_BG); grid_bg(c, g, (200, 255, 210), 22)
    label(c, "GOOGLE TRENDS, HONG KONG", 570, 52, GOLD, t)
    punch(c, "hk2", "10,000+", 760, 180, t - 0.05, color=WHITE, stroke=12)
    label(c, 'SEARCHES FOR "WHATSAPP"', 900, 50, WHITE, t - 0.1)
    trend_arrow(c, t - 0.1, cy=1230)


def s_jp(c, t, g):
    c.paste(PURPLE_BG); sparkle(c, g, 152, 40, (230, 200, 255))
    punch(c, "jp1", "JAPAN", 580, 150, t, color=WHITE, stroke=12)
    search_bar(c, t - 0.15, 860, "インスタ")
    search_bar(c, t - 0.75, 1080, "meta 障害")
    label(c, '"INSTA"  +  "META OUTAGE"', 1240, 46, GOLD, t - 1.0)


def s_jp_spike(c, t, g):
    c.paste(ORANGE_BG); grid_bg(c, g, (255, 220, 170), 22)
    punch(c, "jp2", "SPIKED TOO", 580, 130, t, color=WHITE, stroke=12)
    spike(c, t, base=1380, top=780, col=(255, 240, 160))


def s_2021(c, t, g):
    c.paste(INK_BG); sparkle(c, g, 153, 30, (200, 200, 220))
    punch(c, "y21", "BACK IN 2021", 580, 120, t, color=GOLD, stroke=12)
    paste_center(c, calendar("OCT 2021", "4"), W / 2, 1050, *pop(t - 0.05))


def s_vanish(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, (170, 200, 255), 22)
    punch(c, "vn1", "ALL 3 VANISHED", 580, 96, t, color=WHITE, stroke=12)
    for i, (nm, col) in enumerate(APPS):
        a = 1 - ease(max(0, t - 0.3 - 0.2 * i) / 0.4) * 0.85
        paste_center(c, tile(nm, col), W / 2 + (i - 1) * 320, 1050, 1.0, a)


def s_6h(c, t, g):
    c.paste(SKY_BG); grid_bg(c, g, (200, 230, 255), 22)
    punch(c, "6h", "ABOUT 6 HOURS", 560, 100, t, color=WHITE, stroke=12)
    clock(c, t, W / 2, 1060)


def s_one(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 154, 50, (255, 240, 170))
    punch(c, "on1", "1 COMPANY", 560, 130, t, color=WHITE, stroke=12)
    d = ImageDraw.Draw(c)
    k = ease(t / 0.5)
    d.rounded_rectangle([W / 2 - 200, 700, W / 2 + 200, 860], 40, fill=(250, 246, 236))
    paste_center(c, T("meta", "META", 90, fill=DARK, weight="Black"), W / 2, 780)
    for i, (nm, col) in enumerate(APPS):
        x = W / 2 + (i - 1) * 320
        d.line([(W / 2, 860), (W / 2 + (x - W / 2) * k, 860 + 200 * k)], fill=WHITE, width=10)
        if k > 0.95:
            paste_center(c, tile(nm, col, 240), x, 1190, *pop(t - 0.5 - 0.1 * i, 0.15))


def s_glitch(c, t, g):
    c.paste(NIGHT_BG)
    glitch(c, g)
    off = 12 * math.sin(g * 40)
    paste_center(c, T("g1", "ONE GLITCH", 140, fill=(60, 220, 255), stroke=0), W / 2 - off, 760)
    paste_center(c, T("g1r", "ONE GLITCH", 140, fill=(255, 60, 90), stroke=0), W / 2 + off, 760)
    punch(c, "g2", "ONE GLITCH", 760, 140, t, color=WHITE, stroke=10)
    punch(c, "g3", "HITS EVERYTHING", 920, 96, t - 0.1, color=GOLD, stroke=10)
    floaty(c, E_SKULL.resize((220, 220)), W / 2, 1200, g, 3, t - 0.2, 10)


def s_nocap(c, t, g):
    c.paste(MAGENTA_BG); grid_bg(c, g, (255, 200, 240), 22)
    paste_center(c, stamp("NO CAP", 200, (255, 235, 150), -8), W / 2, 950, *pop(t, 0.15))


def s_q(c, t, g):
    c.paste(TEAL_BG); sparkle(c, g, 155, 60, (200, 255, 240))
    punch(c, "q1", "DID YOUR", 600, 120, t, color=WHITE, stroke=12)
    punch(c, "q2", "WHATSAPP BREAK?", 740, 82, t - 0.05, color=GOLD, stroke=12)
    floaty(c, E_EYES.resize((240, 240)), W / 2, 1080, g, 4, t - 0.1, 10)


def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun45", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


B = [0.0, at(0, 5), ST[1], ST[2], at(2, 3), ST[3], at(3, 2), ST[4], at(4, 3), ST[5], at(5, 3), ST[6], at(6, 2),
     at(6, 4), ST[7], at(7, 4), at(7, 6), ST[8], ST[9], DUR + 0.1]
FNS = [s_hook, s_wa_too, punch_in(s_silent), s_feeds, s_fb, s_texts, punch_in(s_photos), s_hk, s_hk_trend, s_jp,
       s_jp_spike, s_2021, s_vanish, s_6h, s_one, s_glitch, punch_in(s_nocap), s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (at(0, 2) + 0.05, at(0, 5) - 0.1, "c1", "DOWNDETECTOR, PER REUTERS", None),
    (ST[1] + 0.05, ST[2] - 0.1, "c2", "AS OF MON DEC 14", None),
    (ST[2] + 0.05, at(2, 3) - 0.1, "c3", "SUN DEC 13, US TIME", None),
    (ST[4] + 0.05, at(4, 3) - 0.1, "c4", "MONDAY, HK TIME", None),
    (ST[5] + 0.05, at(5, 3) - 0.1, "c5", "GOOGLE TRENDS JAPAN", None),
    (at(6, 2) + 0.05, at(6, 4) - 0.1, "c6", "OCT 4, 2021 OUTAGE", None),
    (at(6, 4) + 0.05, ST[7] - 0.1, "c7", "FACEBOOK BLAMED A CONFIG CHANGE", None),
]
r.TEASE = (ST[1], ST[4], "DID IT HIT ASIA TOO?")
assert r.TEASE[1] - r.TEASE[0] <= 25
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s045_{s}.png")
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
