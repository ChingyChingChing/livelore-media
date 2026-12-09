"""Live Lore Short 036 (BTS tops Billboard's 2026 year-end Top Tours chart, published Dec 8 2026: the ARIRANG tour
grossed $586.3M from 48 shows, about 3M tickets - the highest annual gross in Boxscore history, past Beyonce's $570.5M
(2023); first Korean act to lead the year-end Top Tours chart; Bad Bunny 2nd, The Weeknd 3rd; first world tour with
all 7 members after military service (opened in Goyang, April 2026); Billboard expects it in the all-time top 5;
Taylor Swift's Eras Tour figures reportedly were not submitted to this chart.)
Reuses render.py and the helper art from render033.py. Usage: python3 render036.py OUT.mp4 [start end]
| python3 render036.py stills t1 t2 ...
All visuals drawn in code: money stacks, bars, tickets, a podium, a generic chart card, a globe emoji, seven plain
stars, stadium spotlights. No photos, footage, logos, album art or likenesses; names are plain text.
Music: none (strategy.md music test: 36 mod 4 is 0). Tease bar on (house style from Short 034).
"""

import json, math, random, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, label, punch, paste_center, T, gradient
from render033 import (emoji, stamp, pop, punch_in, sparkle, grid_bg, spotlights, ticket, crowd, RED, DARK,
                       INK_BG, GOLD_BG, NIGHT_BG, TEAL_BG, COBALT_BG, MAGENTA_BG, STAGE_BG, NOIR_BG)

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments036.json"))
ST = [s[0] for s in SEG]
PURPLE = (140, 80, 230)
GREEN = (60, 190, 110)
PURPLE_BG = gradient((90, 40, 170), (8, 3, 20))
LILAC_BG = gradient((150, 90, 210), (14, 6, 24))
CASH_BG = gradient((20, 100, 60), (2, 12, 6))
E_MONEY, E_TROPHY, E_CROWN, E_MIC, E_GLOBE, E_EYES, E_BAG, E_HEART, E_TICKET, E_STAR, E_CHART = (
    emoji(ch, 150) for ch in ["💸", "🏆", "👑", "🎤", "🌍", "👀", "💰", "💜", "🎟️", "⭐", "📊"])


def cash_stack(c, t, n=12, cx=W / 2, base=1300, w=420, h=34):
    """Stack of plain green bills growing upward."""
    d = ImageDraw.Draw(c)
    k = int(n * ease(t / 0.9))
    for i in range(k):
        y = base - i * (h + 6)
        off = 14 * math.sin(i * 1.7)
        d.rounded_rectangle([cx - w / 2 + off, y - h, cx + w / 2 + off, y], 8, fill=(70, 170, 90, 255),
                            outline=(200, 240, 200, 255), width=3)
        d.ellipse([cx + off - 18, y - h + 6, cx + off + 18, y - 6], outline=(200, 240, 200, 255), width=3)


def money_counter(c, t, val, cy, size=230, d=1.2, col=GOLD):
    v = val * ease(t / d)
    txt = f"${v:.0f}M" if v < val else f"${val:g}M"
    paste_center(c, T(("mc", txt, size), txt, size, fill=col, stroke=12), W / 2, cy)


def hbar_list(c, t, items, top=640, row=260):
    d = ImageDraw.Draw(c)
    maxv = max(v for _, v, _, _ in items)
    for i, (lab, v, col, txt) in enumerate(items):
        y = top + i * row
        a = ease((t - i * 0.25) / 0.6)
        lt = T(("hb36", lab), lab, 54, fill=WHITE, weight="Black")
        c.alpha_composite(lt, (80, int(y - 76)))
        ww = (W - 420) * (v / maxv) * a
        d.rounded_rectangle([80, y, 80 + max(ww, 1), y + 110], 22, fill=col + (255,))
        if a > 0.4:
            vt = T(("hv36", txt), txt, 64, fill=WHITE, stroke=6)
            paste_center(c, vt, min(80 + ww + vt.width / 2 + 20, W - vt.width / 2 - 10), y + 55,
                         alpha=ease((t - i * 0.25 - 0.3) / 0.2))


def chart_card(c, t, rows, cy=1000, hl=0):
    """Generic year-end chart card: numbered rows, highlighted No. 1. No real chart branding."""
    w, h = 900, 120 + 130 * len(rows)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w, h], 36, fill=(250, 246, 238, 255))
    d.rounded_rectangle([0, 0, w, 110], 36, fill=DARK + (255,))
    d.rectangle([0, 70, w, 110], fill=DARK + (255,))
    hd = r.text_img("TOP TOURS 2026", 60, fill=GOLD, weight="Black", spacing=6)
    im.alpha_composite(hd, ((w - hd.width) // 2, 22))
    for i, name in enumerate(rows):
        y = 130 + i * 130
        if i == hl:
            d.rounded_rectangle([20, y, w - 20, y + 115], 24, fill=PURPLE + (255,))
        col = WHITE if i == hl else DARK
        n = r.text_img(str(i + 1), 80, fill=GOLD if i == hl else (120, 120, 130))
        im.alpha_composite(n, (60, y + (115 - n.height) // 2))
        nm = r.text_img(name, 64, fill=col, weight="Black")
        im.alpha_composite(nm, (170, y + (115 - nm.height) // 2))
    paste_center(c, im, W / 2, cy, *pop(t))


def podium(c, t, names, base=1330):
    d = ImageDraw.Draw(c)
    spec = [(1, W / 2, 420, PURPLE), (0, W / 2 - 330, 300, (90, 100, 130)), (2, W / 2 + 330, 220, (90, 100, 130))]
    for k, (idx, x, hh, col) in enumerate(spec):
        a = ease((t - k * 0.15) / 0.45)
        top = base - hh * a
        d.rounded_rectangle([x - 150, top, x + 150, base], 18, fill=col + (255,))
        if a > 0.6:
            rank = ["2", "1", "3"][idx]
            paste_center(c, T(("pr", rank), rank, 130, fill=GOLD if rank == "1" else WHITE), x, top + 90)
            nm = names[int(rank) - 1]
            lt = T(("pn", nm), nm, 50, fill=WHITE, weight="Black", stroke=5)
            if lt.width > 330:
                lt = lt.resize((330, int(lt.height * 330 / lt.width)))
            paste_center(c, lt, x, top - 50, alpha=ease((t - k * 0.15 - 0.3) / 0.2))


def seven_stars(c, t, g, cy=1050):
    for k in range(7):
        ang = -math.pi / 2 + 2 * math.pi * k / 7
        x, y = W / 2 + math.cos(ang) * 290, cy + math.sin(ang) * 290
        lit = t > 0.15 + k * 0.12
        star = E_STAR.resize((150, 150)) if lit else E_STAR.resize((150, 150)).convert("LA").convert("RGBA")
        paste_center(c, star, x, y + 6 * math.sin(g * 4 + k), *(pop(t - 0.15 - k * 0.12) if lit else (0.8, 0.35)))
    if t > 1.1:
        paste_center(c, T("all7", "7/7", 150, fill=GOLD, stroke=10), W / 2, cy, *pop(t - 1.1))


# ---------- scenes ----------
def s_hook(c, t, g):
    c.paste(PURPLE_BG); spotlights(c, g)
    lt = t + 0.3  # mute-proof: hook on frame 0
    punch(c, "h1", "BTS", 640, 260, lt, color=WHITE, stroke=14)
    punch(c, "h2", "$586 MILLION", 860, 130, lt - 0.06, color=GOLD, stroke=12)
    paste_center(c, E_MONEY.resize((230, 230)), W / 2, 1120 + 10 * math.sin(g * 4), *pop(lt - 0.1))


def s_cash(c, t, g):
    c.paste(CASH_BG); sparkle(c, g, 61, 40, (200, 255, 200))
    money_counter(c, t, 586, 640, 210)
    label(c, "ON TOUR", 790, 72, WHITE, t - 0.1)
    cash_stack(c, t, n=10, base=1330)


def s_ever(c, t, g):
    c.paste(STAGE_BG); spotlights(c, g)
    punch(c, "ev1", "BIGGEST TOURING", 600, 100, t, color=WHITE, stroke=10)
    punch(c, "ev2", "YEAR EVER", 750, 140, t - 0.06, color=GOLD, stroke=12)
    paste_center(c, E_TROPHY.resize((280, 280)), W / 2, 1080 + 10 * math.sin(g * 4), *pop(t - 0.12))


def s_old(c, t, g):
    c.paste(NOIR_BG); sparkle(c, g, 62, 25, (255, 220, 180))
    punch(c, "ol1", "OLD RECORD", 600, 110, t, color=WHITE, stroke=10)
    paste_center(c, E_CROWN.resize((220, 220)), W / 2, 820, *pop(t - 0.05))
    punch(c, "ol2", "BEYONCÉ", 1030, 140, t - 0.1, color=GOLD, stroke=12)
    label(c, "2023", 1180, 70, WHITE, t - 0.2)


def s_vs(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (190, 150, 255), 28)
    hbar_list(c, t, [("BTS 2026", 586.3, PURPLE, "$586.3M"), ("BEYONCÉ 2023", 570.5, (200, 150, 60), "$570.5M")],
              top=760, row=300)


def s_48(c, t, g):
    c.paste(MAGENTA_BG); spotlights(c, g)
    n = min(48, int(1 + 48 * ease(t / 0.8)))
    paste_center(c, T(("n48", n), str(n), 380, fill=GOLD, stroke=16), W / 2, 820)
    punch(c, "sh2", "SHOWS", 1080, 140, t, color=WHITE, stroke=10)
    paste_center(c, E_MIC.resize((170, 170)), W / 2, 1260, *pop(t - 0.2))


def s_chart(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g)
    label(c, "BILLBOARD YEAR-END", 560, 64, WHITE, t)
    chart_card(c, t - 0.1, ["BTS", "BAD BUNNY", "THE WEEKND"], cy=1000, hl=-1 if t < 0.8 else 0)


def s_no1(c, t, g):
    c.paste(PURPLE_BG); spotlights(c, g)
    paste_center(c, T("no1", "#1", 360, fill=GOLD, stroke=16), W / 2, 760, *pop(t))
    punch(c, "ar1", "ARIRANG TOUR", 1030, 120, t - 0.08, color=WHITE, stroke=10)
    paste_center(c, E_HEART.resize((170, 170)), W / 2, 1220 + 8 * math.sin(g * 4), *pop(t - 0.2))


def s_box(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 63, 60, (255, 240, 170))
    punch(c, "bx1", "BOXSCORE", 600, 130, t, color=WHITE, stroke=12)
    punch(c, "bx2", "HISTORY", 760, 130, t - 0.06, color=GOLD, stroke=12)
    if t > 0.4:
        paste_center(c, stamp("RECORD YEAR", 100, GOLD, -7), W / 2, 1060, *pop(t - 0.4, 0.15))


def s_tickets(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (150, 255, 240), 30)
    for k in range(3):
        tk = ticket("ADMIT 1", [(230, 90, 150), (60, 150, 230), PURPLE][k], w=430, h=220)
        tk = tk.rotate((k - 1) * -10, expand=True)
        paste_center(c, tk, W / 2 + (k - 1) * 60, 930 + k * 140, *pop(t - k * 0.1))
    punch(c, "tk1", "~3 MILLION", 620, 150, t, color=GOLD, stroke=12)
    label(c, "TICKETS", 780, 72, WHITE, t - 0.1)


def s_korea(c, t, g):
    c.paste(NIGHT_BG); spotlights(c, g, cols=((255, 255, 255), (230, 60, 80), (60, 110, 230)))
    punch(c, "kr1", "FIRST", 620, 170, t, color=GOLD, stroke=12)
    punch(c, "kr2", "KOREAN ACT", 800, 120, t - 0.06, color=WHITE, stroke=10)
    if t > 0.5:
        paste_center(c, stamp("EVER", 120, GOLD, -8), W / 2, 1100, *pop(t - 0.5, 0.15))


def s_podium(c, t, g):
    c.paste(STAGE_BG); spotlights(c, g)
    label(c, "TOP TOURS 2026", 580, 72, GOLD, t)
    podium(c, t, ["BTS", "BAD BUNNY", "THE WEEKND"], base=1330)


def s_world(c, t, g):
    c.paste(COBALT_BG); sparkle(c, g, 64, 40, (180, 220, 255))
    punch(c, "wr1", "FIRST WORLD TOUR", 600, 100, t, color=WHITE, stroke=10)
    paste_center(c, E_GLOBE.resize((380, 380)).rotate(-g * 20, resample=Image.BICUBIC), W / 2, 1000, *pop(t - 0.1))


def s_seven(c, t, g):
    c.paste(LILAC_BG)
    punch(c, "sv1", "ALL 7 BACK", 560, 110, t, color=WHITE, stroke=10)
    seven_stars(c, t, g, cy=1040)


def s_alltime(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (255, 220, 140), 25)
    punch(c, "at1", "ALL-TIME", 580, 120, t, color=WHITE, stroke=10)
    punch(c, "at2", "TOP 5", 740, 170, t - 0.06, color=GOLD, stroke=12)
    d = ImageDraw.Draw(c)
    for k in range(5):
        y = 900 + k * 95
        a = ease((t - 0.2 - k * 0.08) / 0.3)
        w = 560 - k * 40
        d.rounded_rectangle([W / 2 - w / 2, y, W / 2 - w / 2 + w * a, y + 70], 16,
                            fill=(PURPLE if k == 4 else (70, 74, 96)) + (255,))
    if t > 1.0:
        paste_center(c, T("btsq", "BTS?", 64, fill=WHITE, stroke=6), W / 2, 900 + 4 * 95 + 35, *pop(t - 1.0))


def s_taylor(c, t, g):
    c.paste(MAGENTA_BG); sparkle(c, g, 65, 40, (255, 200, 240))
    punch(c, "ty1", "AND TAYLOR?", 700, 140, t, color=WHITE, stroke=12)
    paste_center(c, E_EYES.resize((260, 260)), W / 2, 1020 + 8 * math.sin(g * 5), *pop(t - 0.1))


def s_eras(c, t, g):
    c.paste(NOIR_BG); grid_bg(c, g, (255, 180, 220), 22)
    punch(c, "er1", "ERAS TOUR", 600, 130, t, color=WHITE, stroke=12)
    paste_center(c, E_CHART.resize((200, 200)), W / 2, 830, *pop(t - 0.05))
    if t > 0.4:
        paste_center(c, stamp("NOT COUNTED", 96, RED, -8), W / 2, 1080, *pop(t - 0.4, 0.15))
    label(c, "(REPORTEDLY NOT SUBMITTED)", 1260, 46, WHITE, t - 0.6)


def s_bag(c, t, g):
    c.paste(CASH_BG); sparkle(c, g, 66, 50, (200, 255, 200))
    punch(c, "bg1", "7 GUYS", 580, 110, t, color=WHITE, stroke=10)
    punch(c, "bg2", "1 COMEBACK", 720, 110, t - 0.08, color=GOLD, stroke=10)
    paste_center(c, E_BAG.resize((300, 300)), W / 2, 1060 + 10 * math.sin(g * 5), *pop(t - 0.15))


def s_w(c, t, g):
    c.paste(PURPLE_BG); spotlights(c, g)
    paste_center(c, T("bigw", "W", 520, fill=GOLD, stroke=16), W / 2, 900, *pop(t))


def s_q(c, t, g):
    c.paste(LILAC_BG); sparkle(c, g, 67, 40)
    punch(c, "q1", "DID YOU GO?", 600, 120, t, color=WHITE, stroke=10)
    paste_center(c, ticket("ARIRANG", PURPLE), W / 2 - 40, 920, *pop(t - 0.1))
    paste_center(c, E_HEART.resize((200, 200)), W / 2, 1200 + 10 * math.sin(g * 5), *pop(t - 0.25))


def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun36", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


# 0 hook | 1 Beyonce | 2 48 shows | 3 chart #1 | 4 boxscore/tickets | 5 Korean | 6 podium | 7 world tour/7 |
# 8 all-time | 9 Taylor | 10 take | 11 question | 12 outro
B = [0.0, at(0, 2), at(0, 4), ST[1], at(1, 2), ST[2], ST[3], at(3, 3), ST[4], at(4, 3), ST[5], ST[6], ST[7],
     at(7, 2), ST[8], ST[9], at(9, 1), ST[10], at(10, 3), ST[11], ST[12], DUR + 0.1]
FNS = [s_hook, s_cash, punch_in(s_ever), s_old, s_vs, punch_in(s_48), s_chart, s_no1, s_box, s_tickets, s_korea,
       s_podium, s_world, s_seven, s_alltime, s_taylor, s_eras, s_bag, s_w, s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (at(0, 1) + 0.05, ST[1] - 0.1, "c1", "BILLBOARD YEAR-END, DEC 8", None),
    (at(3, 1) + 0.05, ST[4] - 0.1, "c2", "TOUR OPENED APRIL 2026", None),
    (at(6, 0) + 0.05, ST[7] - 0.1, "c3", "RANKED BY TOTAL GROSS", None),
    (at(8, 0) + 0.05, ST[9] - 0.1, "c4", "THE TOUR IS STILL GOING", None),
]
r.TEASE = (ST[1], ST[5], "HOW MANY TICKETS SOLD?")
assert r.TEASE[1] - r.TEASE[0] <= 25
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s036_{s}.png")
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
