"""Live Lore Short 056 (Mariah Carey's All I Want for Christmas Is You holds No. 1 on the Billboard Hot 100 dated
Dec 19 2026 for a 24th cumulative week; the whole top 10 is holiday songs (Wham!'s Last Christmas No. 2, Jingle Bell
Rock No. 3, 1950s hits); released 1994, No. 1 every December since 2019; it held the all-time record (22 weeks) until
Ella Langley's Choosin' Texas reached 30 weeks in 2026; Mariah is now No. 2 all-time and a 25th week is possible.)
Reuses render.py and helper art from render033.
Usage: python3 render056.py OUT.mp4 [start end] | python3 render056.py stills t1 t2 ...
All visuals drawn in code: snow, a drawn chart board of ten rows with tree emoji, a gold "No. 1" medal, a retro radio,
a cassette, calendars, record bars, a silver medal, a clock and gift emoji. No photos, album art, logos (no Billboard
mark), artists or footage; names are plain text.
Music: none (strategy.md: no music from Short 46). Tease bar on. Opening cut test: 56 mod 4 = 0 -> CUT at ST[1].
Voice: bm_george 1.18 (speed test: mod 4 = 0 -> 1.18).
"""

import json, math, random, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, punch, paste_center, T, gradient
from render033 import (emoji, stamp, pop, punch_in, sparkle, grid_bg, calendar, clock_face, hbars, RED, DARK,
                       INK_BG, GOLD_BG, NIGHT_BG, TEAL_BG, COBALT_BG, MAGENTA_BG, PAPER)

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments056.json"))
ST = [s[0] for s in SEG]
XMAS_RED = gradient((170, 28, 40), (20, 3, 6))
PINE_BG = gradient((24, 110, 70), (3, 16, 10))
SILVER = (205, 212, 225)
GREEN = (60, 190, 100)
E_TREE, E_GIFT, E_BELL, E_SNOW, E_RADIO, E_CROWN, E_Q, E_EYES, E_CLOCK, E_SANTA, E_STAR, E_COWBOY = (
    emoji(ch, 150) for ch in ["🎄", "🎁", "🔔", "❄️", "📻", "👑", "❓", "👀", "⏰", "🎅", "⭐", "🤠"])


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


def floaty(c, im, x, y, g, k, t, amp=14):
    paste_center(c, im, x + amp * math.sin(g * 3 + k), y + amp * math.cos(g * 2.5 + k * 1.3), *pop(t))


_rnd = random.Random(56)
FLAKES = [(_rnd.uniform(0, W), _rnd.uniform(0, H), _rnd.uniform(3, 9), _rnd.uniform(40, 110)) for _ in range(90)]


def snow(c, g, a=200):
    d = ImageDraw.Draw(c)
    for x, y, s, v in FLAKES:
        yy = (y + v * g) % H
        xx = x + 18 * math.sin(g * 1.3 + y)
        d.ellipse([xx - s, yy - s, xx + s, yy + s], fill=(255, 255, 255, a))


def medal(text, col, w=420):
    im = Image.new("RGBA", (w, int(w * 1.35)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.polygon([(w * 0.3, 0), (w * 0.45, 0), (w * 0.55, w * 0.5), (w * 0.4, w * 0.5)], fill=(200, 30, 40, 255))
    d.polygon([(w * 0.7, 0), (w * 0.55, 0), (w * 0.45, w * 0.5), (w * 0.6, w * 0.5)], fill=(30, 140, 70, 255))
    cy = w * 0.85
    d.ellipse([w * 0.08, cy - w * 0.42, w * 0.92, cy + w * 0.42], fill=col + (255,))
    d.ellipse([w * 0.16, cy - w * 0.34, w * 0.84, cy + w * 0.34], outline=(255, 255, 255, 160), width=8)
    tx = r.text_img(text, int(w * 0.3), fill=DARK, weight="Black")
    if tx.width > w * 0.6:
        tx = tx.resize((int(w * 0.6), int(tx.height * w * 0.6 / tx.width)))
    im.alpha_composite(tx, (int((w - tx.width) / 2), int(cy - tx.height / 2)))
    return im


ROWS = ["MARIAH CAREY", "WHAM!", "BOBBY HELMS", "BRENDA LEE", "ANDY WILLIAMS", "ARIANA GRANDE", "KELLY CLARKSON",
        "THE RONETTES", "NAT KING COLE", "JOSE FELICIANO"]


def chart_board(c, t, top=560, n_show=10, hl=None):
    """Plain drawn top-10 board: rank, artist name, tree emoji on each row."""
    d = ImageDraw.Draw(c)
    rh = 72
    tree = E_TREE.resize((60, 66))
    for i, name in enumerate(ROWS[:n_show]):
        a = ease((t - i * 0.07) / 0.25)
        if a <= 0:
            continue
        y = top + i * rh
        x0 = 90 - 60 * (1 - a)
        col = (60, 20, 26) if i != hl else (120, 88, 10)
        d.rounded_rectangle([x0, y, x0 + 900, y + rh - 12], 16, fill=col + (int(235 * a),))
        paste_center(c, T(("rk", i), str(i + 1), 46, fill=GOLD, weight="Black"), x0 + 55, y + 35, alpha=a)
        paste_center(c, T(("rn", name), name, 42, fill=WHITE, weight="ExtraBold"), x0 + 400, y + 35, alpha=a)
        if t - i * 0.07 > 0.35:
            paste_center(c, tree, x0 + 840, y + 35, *pop(t - i * 0.07 - 0.35, 0.15))


def s_open(c, t, g):
    """CUT arm hook: gold No. 1 medal, '24 WEEKS', then a 'NOT THE RECORD' stamp."""
    lt = t + 0.3  # hook text on frame 0 (mute-proof)
    c.paste(XMAS_RED); snow(c, g)
    paste_center(c, medal("NO. 1", GOLD, 400), W / 2, 1010 + 8 * math.sin(g * 2))
    floaty(c, E_TREE.resize((180, 200)), 170, 1040, g, 1, lt - 0.2, 10)
    floaty(c, E_GIFT.resize((160, 160)), W - 170, 1060, g, 2, lt - 0.3, 10)
    punch(c, "h1", "MARIAH CAREY", 560, 100, lt, color=WHITE, stroke=12)
    punch(c, "h2", "24 WEEKS AT NO. 1", 690, 92, lt - 0.05, color=GOLD, stroke=12)
    nr = at(0, 4)  # "AND IT'S STILL NOT THE RECORD"
    if t > nr:
        paste_center(c, stamp("NOT THE RECORD?!", 70, (255, 90, 90)), W / 2, 1290, *pop(t - nr, 0.15))


def s_top10(c, t, g):
    c.paste(PINE_BG); snow(c, g, 140)
    punch(c, "tp1", "HOT 100 TOP 10", 540, 70, t, color=WHITE, stroke=10)
    chart_board(c, t - 0.1, top=620)


def s_all(c, t, g):
    c.paste(XMAS_RED); snow(c, g)
    punch(c, "al1", "10 OUT OF 10", 600, 128, t, color=GOLD, stroke=14)
    punch(c, "al2", "CHRISTMAS SONGS", 760, 96, t - 0.1, color=WHITE, stroke=12)
    for k in range(5):
        floaty(c, [E_TREE, E_BELL, E_SANTA, E_GIFT, E_STAR][k].resize((150, 150)), 150 + k * 195, 1120 + 50 * (k % 2),
               g, k, t - 0.15 - 0.08 * k, 12)


def s_wham(c, t, g):
    c.paste(NIGHT_BG); snow(c, g, 150)
    punch(c, "wh1", "NO. 2", 560, 150, t, color=SILVER, stroke=12)
    punch(c, "wh2", "LAST CHRISTMAS", 730, 96, t - 0.1, color=WHITE, stroke=12)
    punch(c, "wh3", "WHAM!", 850, 80, t - 0.2, color=GOLD, stroke=10)
    paste_center(c, medal("NO. 2", SILVER, 300), W / 2, 1220 + 6 * math.sin(g * 2), *pop(t - 0.25))


def s_fifties(c, t, g):
    c.paste(GOLD_BG); grid_bg(c, g, (255, 220, 150), 22)
    paste_center(c, calendar("DECADE", "1950s", (190, 40, 50)), W / 2, 1070, *pop(t))
    floaty(c, E_RADIO.resize((200, 180)), 200, 1420, g, 1, t - 0.2, 10)
    floaty(c, E_BELL.resize((170, 170)), W - 200, 1420, g, 2, t - 0.3, 10)
    punch(c, "ff1", "STILL CHARTING", 560, 90, t - 0.1, color=WHITE, stroke=12)


def s_1994(c, t, g):
    c.paste(MAGENTA_BG); sparkle(c, g, 21, 30, (255, 200, 240))
    punch(c, "y1", "RELEASED", 560, 90, t, color=WHITE, stroke=12)
    punch(c, "y2", "1994", 760, 260, t - 0.1, color=GOLD, stroke=16)
    floaty(c, E_SNOW.resize((180, 180)), 240, 1170, g, 1, t - 0.2, 12)
    floaty(c, E_GIFT.resize((180, 180)), W - 240, 1170, g, 2, t - 0.3, 12)


def s_dec(c, t, g):
    c.paste(COBALT_BG); snow(c, g, 140)
    punch(c, "dc1", "NO. 1 EVERY DECEMBER", 560, 64, t, color=WHITE, stroke=10)
    yrs = list(range(2019, 2027))
    for i, y in enumerate(yrs):
        lt = t - 0.1 - i * 0.12
        if lt <= 0:
            continue
        cx = 180 + (i % 4) * 240
        cy = 830 + (i // 4) * 300
        cal = calendar("DEC", str(y), (190, 40, 50)).resize((200, 200))
        paste_center(c, cal, cx, cy, *pop(lt, 0.15))
        if lt > 0.2:
            paste_center(c, E_CROWN.resize((80, 70)), cx, cy - 120, *pop(lt - 0.2, 0.12))


def s_record(c, t, g):
    c.paste(INK_BG)
    punch(c, "rc1", "OLD RECORD", 560, 96, t, color=WHITE, stroke=12)
    punch(c, "rc2", "22 WEEKS", 720, 170, t - 0.1, color=GOLD, stroke=14)
    paste_center(c, medal("22", GOLD, 300), W / 2, 1180 + 6 * math.sin(g * 2), *pop(t - 0.2))


def s_texas(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (160, 255, 240), 20)
    punch(c, "tx1", "MOST WEEKS AT NO. 1", 560, 76, t, color=WHITE, stroke=10)
    hbars(c, t - 0.1, [("1", 30, GOLD, "30"), ("2", 24, (220, 60, 70), "24")],
          top=760, row=230, maxv=34)
    punch(c, "txn1", "CHOOSIN' TEXAS (ELLA LANGLEY)", 905, 48, t - 0.4, color=WHITE, stroke=8)
    punch(c, "txn2", "ALL I WANT FOR CHRISTMAS IS YOU", 1135, 48, t - 0.55, color=WHITE, stroke=8)
    floaty(c, E_COWBOY.resize((140, 140)), 260, 1290, g, 1, t - 0.4, 10)
    floaty(c, E_TREE.resize((130, 145)), W - 260, 1290, g, 2, t - 0.5, 10)


def s_rank(c, t, g):
    c.paste(NIGHT_BG); snow(c, g, 150)
    punch(c, "rk1", "MARIAH:", 560, 100, t, color=WHITE, stroke=12)
    punch(c, "rk2", "NO. 2 ALL-TIME", 700, 110, t - 0.1, color=SILVER, stroke=12)
    paste_center(c, medal("NO. 2", SILVER, 340), W / 2, 1170 + 6 * math.sin(g * 2), *pop(t - 0.2))


def s_25(c, t, g):
    c.paste(XMAS_RED); snow(c, g)
    punch(c, "q25a", "NEXT CHART:", 560, 90, t, color=WHITE, stroke=12)
    v = 24 if t < 0.6 else 25
    paste_center(c, T(("w", v), f"{v} WEEKS?", 150, fill=GOLD, stroke=14), W / 2, 820, *pop(t - (0 if v == 24 else 0.6), 0.15))
    floaty(c, E_EYES.resize((200, 160)), W / 2, 1160, g, 1, t - 0.2, 10)


def s_clock(c, t, g):
    c.paste(PINE_BG); snow(c, g)
    paste_center(c, clock_face(t, 420), W / 2, 1110, *pop(t))
    floaty(c, E_SANTA.resize((170, 170)), 210, 1380, g, 1, t - 0.2, 10)
    floaty(c, E_SNOW.resize((150, 150)), W - 210, 1380, g, 2, t - 0.3, 10)
    punch(c, "cl1", "NOT DEFROSTING", 560, 90, t, color=WHITE, stroke=12)
    punch(c, "cl2", "CLOCKING IN", 690, 110, t - 0.3, color=GOLD, stroke=12)


def s_q(c, t, g):
    c.paste(TEAL_BG); snow(c, g, 130)
    punch(c, "qq1", "CAN SHE CATCH", 560, 100, t, color=WHITE, stroke=12)
    punch(c, "qq2", "30 WEEKS?", 720, 150, t - 0.05, color=GOLD, stroke=14)
    floaty(c, E_TREE.resize((220, 240)), W / 2 - 180, 1110, g, 1, t - 0.1, 10)
    floaty(c, E_Q.resize((200, 200)), W / 2 + 190, 1100, g, 2, t - 0.25, 10)


def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun56", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


# CUT arm (56 mod 4 = 0): hard cut at ST[1] as house style.
B = [0.0, ST[1], at(1, 3), ST[2], at(2, 3), ST[3], at(3, 2), ST[4], at(4, 4), ST[5], at(5, 2), ST[6], ST[7], ST[8],
     DUR + 0.1]
FNS = [s_open, s_top10, punch_in(s_all), s_wham, punch_in(s_fifties), s_1994, punch_in(s_dec), s_record,
       punch_in(s_texas), s_rank, punch_in(s_25), s_clock, s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (1.2, ST[1] - 0.1, "c1", "BILLBOARD HOT 100, DEC 19", None),
    (ST[1] + 1.2, ST[2] - 0.1, "c2", "ALL 10 ARE HOLIDAY SONGS", None),
    (ST[2] + 1.0, ST[3] - 0.1, "c3", "NO. 3: JINGLE BELL ROCK", None),
    (ST[3] + 1.0, ST[4] - 0.1, "c4", "FIRST HIT NO. 1 IN 2019", None),
    (at(4, 4) + 0.05, ST[5] - 0.1, "c5", "RECORD: 30 WEEKS (2026)", None),
    (ST[5] + 1.0, ST[6] - 0.1, "c6", "25TH WEEK? NOT YET KNOWN", None),
]
r.TEASE = (ST[1], ST[5], "WHO HOLDS THE RECORD?")
assert r.TEASE[1] - r.TEASE[0] <= 25
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s056_{s}.png")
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
