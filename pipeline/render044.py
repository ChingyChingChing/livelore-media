"""Live Lore Short 044 (Gotye sues Doechii: copyright suit filed Dec 11 2026 in federal court in Los Angeles over
the Somebody That I Used to Know (2011) sample in Anxiety; seeks at least $10M; says he never approved the sample
or got paid; per the filing his reps asked for 80% of royalties, her clearance agent countered 50-50; Doechii
thanked him at the Grammys for clearing the sample, which his side disputes; her side reportedly says it had
consent; no ruling yet. Anxiety: Hot 100 peak No. 10; video won the 2026 Grammy for Best Music Video.)
Reuses render.py and helper art from render033.py. Usage: python3 render044.py OUT.mp4 [start end]
| python3 render044.py stills t1 t2 ...
All visuals drawn in code: pies, waveforms, stamps, cards, columns, generic emoji. No photos, likenesses, cover
art, logos or award statuette shapes; names and outlets are plain text.
Music: none (strategy.md music test: 44 mod 4 is 0). Tease bar on (house style from Short 034).
Voice: bm_george 1.18 (strategy.md speed test: even Short). Spoken text respells Gotye/Doechii for Kokoro.
"""

import json, math, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, label, punch, paste_center, T, gradient
from render033 import (emoji, stamp, pop, punch_in, sparkle, grid_bg, spotlights, card, RED, DARK,
                       INK_BG, GOLD_BG, NIGHT_BG, TEAL_BG, COBALT_BG, MAGENTA_BG, NOIR_BG)

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments044.json"))
ST = [s[0] for s in SEG]
PURPLE_BG = gradient((90, 40, 140), (8, 3, 14))
GREEN_BG = gradient((40, 120, 70), (3, 12, 6))
RED_BG = gradient((150, 30, 40), (16, 3, 5))
SKY_BG = gradient((30, 120, 190), (3, 10, 22))
ORANGE_BG = gradient((200, 100, 30), (24, 8, 2))
(E_LAW, E_PRAY, E_TROPHY, E_HEAD, E_SWEAT, E_HAND, E_MIC, E_POP, E_THINK, E_CHECK, E_MONEY, E_SPARK) = (
    emoji(ch, 150) for ch in ["⚖️", "🙏", "🏆", "🎧", "😰", "🤝", "🎤", "🍿", "🤔", "✅", "💰", "✨"])


def floaty(c, im, x, y, g, k, t, amp=14):
    paste_center(c, im, x + amp * math.sin(g * 3 + k), y + amp * math.cos(g * 2.5 + k * 1.3), *pop(t))


def wave(c, g, cy=1100, col=(120, 220, 255), amp=170, width=8):
    d = ImageDraw.Draw(c)
    for k, a in enumerate((1.0, 0.6)):
        pts = [(x, cy + amp * a * math.sin(x / 70 + g * 5 + k) * math.sin(x / 300 + g)) for x in range(0, W + 12, 12)]
        d.line(pts, fill=col if k == 0 else (255, 255, 255), width=width - 3 * k, joint="curve")


def eq(c, g, base=1350, col=(255, 200, 90)):
    d = ImageDraw.Draw(c)
    n = 18
    bw = W / n
    for i in range(n):
        hh = 60 + 220 * abs(math.sin(g * 4 + i * 0.7)) * abs(math.sin(g * 1.3 + i))
        d.rounded_rectangle([i * bw + 8, base - hh, (i + 1) * bw - 8, base], 10, fill=col)


def pie(c, t, his, cx=W / 2, cy=1050, rad=300, labels=("HIM", "HER")):
    """Royalty split pie (generic chart). his = percent share for Gotye's side."""
    d = ImageDraw.Draw(c)
    k = ease(t / 0.7)
    box = [cx - rad, cy - rad, cx + rad, cy + rad]
    d.ellipse(box, fill=(70, 70, 90))
    a = 360 * his / 100 * k
    if a > 1:
        d.pieslice(box, -90, -90 + a, fill=GOLD)
    if k > 0.99:
        d.pieslice(box, -90 + a, 270, fill=(120, 190, 255))
        d.line([(cx, cy), (cx, cy - rad)], fill=DARK, width=8)
        ang = math.radians(-90 + a)
        d.line([(cx, cy), (cx + rad * math.cos(ang), cy + rad * math.sin(ang))], fill=DARK, width=8)
        for frac, lab, mid in ((his, labels[0], -90 + a / 2), (100 - his, labels[1], -90 + a + (360 - a) / 2)):
            m = math.radians(mid)
            tx = f"{frac}%"
            paste_center(c, T(("pie", tx), tx, 90, fill=WHITE, stroke=8), cx + 0.6 * rad * math.cos(m),
                         cy + 0.6 * rad * math.sin(m))
            paste_center(c, T(("pl", lab), lab, 54, fill=WHITE, stroke=6, weight="ExtraBold"),
                         cx + 0.6 * rad * math.cos(m), cy + 0.6 * rad * math.sin(m) + 80)


def doc(c, t, cx, cy, title="LAWSUIT", w=560, h=700):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 24, fill=(250, 246, 236), outline=(40, 40, 40), width=6)
    tt = T(("doc", title), title, 64, fill=DARK, weight="Black")
    im.alpha_composite(tt, ((w - tt.width) // 2, 50))
    for j in range(8):
        y = 170 + j * 58
        d.rounded_rectangle([50, y, w - 50 - (120 if j % 3 == 2 else 0), y + 20], 10, fill=(190, 185, 175))
    paste_center(c, im.rotate(-4, expand=True, resample=Image.BICUBIC), cx, cy, *pop(t))


def columns(c, t, cy=1150):
    """Generic courthouse facade."""
    d = ImageDraw.Draw(c)
    k = ease(t / 0.5)
    x0, x1 = W / 2 - 360, W / 2 + 360
    top = cy - 260 * k
    d.polygon([(x0 - 30, top), (W / 2, top - 160 * k), (x1 + 30, top)], fill=(230, 225, 210))
    for i in range(5):
        x = x0 + 30 + i * 150
        d.rectangle([x, top + 20, x + 70, cy + 200], fill=(220, 215, 200))
    d.rectangle([x0 - 50, cy + 200, x1 + 50, cy + 250], fill=(200, 195, 180))


# ---------- scenes ----------
def s_hook(c, t, g):
    c.paste(RED_BG); grid_bg(c, g, (255, 170, 170), 22)
    lt = t + 0.3  # mute-proof: hook on frame 0
    punch(c, "h1", "GOTYE", 560, 140, lt, color=WHITE, stroke=12)
    label(c, "IS SUING", 680, 56, GOLD, lt)
    punch(c, "h2", "DOECHII", 800, 140, lt - 0.05, color=WHITE, stroke=12)
    paste_center(c, stamp("$10M", 230, (255, 235, 150), -8), W / 2, 1150, *pop(lt - 0.2, 0.2))


def s_why(c, t, g):
    c.paste(PURPLE_BG); spotlights(c, g, ((255, 220, 150), (220, 160, 255), (160, 210, 255)))
    punch(c, "w1", "SO WHY THE", 590, 110, t, color=WHITE, stroke=12)
    punch(c, "w2", "THANK YOU?", 720, 130, t - 0.05, color=GOLD, stroke=12)
    floaty(c, E_PRAY.resize((240, 240)), W / 2 - 200, 1080, g, 0, t - 0.1, 10)
    floaty(c, E_TROPHY.resize((240, 240)), W / 2 + 200, 1080, g, 1, t - 0.2, 10)


def s_never(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (255, 150, 120), 22)
    doc(c, t, W / 2, 1000)
    if t > 0.35:
        paste_center(c, stamp("NEVER APPROVED", 84, (255, 110, 100), -10), W / 2, 1050, *pop(t - 0.35, 0.15))


def s_sample(c, t, g):
    c.paste(TEAL_BG); wave(c, g, 1100)
    punch(c, "sa1", "THE SAMPLE", 590, 130, t, color=WHITE, stroke=12)
    floaty(c, E_HEAD.resize((200, 200)), W / 2, 820, g, 2, t - 0.1, 8)


def s_anxiety(c, t, g):
    c.paste(MAGENTA_BG); sparkle(c, g, 141, 40, (255, 200, 240)); eq(c, g, 1880)
    label(c, "HER HIT", 580, 60, GOLD, t)
    punch(c, "ax1", "ANXIETY", 760, 170, t - 0.05, color=WHITE, stroke=14)
    floaty(c, E_SWEAT.resize((230, 230)), W / 2, 1080, g, 3, t - 0.15, 10)


def s_sbtiutk(c, t, g):
    c.paste(COBALT_BG); wave(c, g, 1280, (170, 200, 255), 120)
    label(c, "BUILT ON HIS 2011 SMASH", 570, 54, GOLD, t)
    for j, (line, col) in enumerate((("SOMEBODY", WHITE), ("THAT I USED", WHITE), ("TO KNOW", GOLD))):
        punch(c, f"sb{j}", line, 720 + j * 130, 120, t - 0.08 * j, color=col, stroke=12)


def s_top10(c, t, g):
    c.paste(GREEN_BG); grid_bg(c, g, (200, 255, 210), 22)
    label(c, "US CHART PEAK", 570, 60, GOLD, t)
    n = max(1, round(100 - 90 * ease(t / 0.9)))
    txt = f"No. {n}"
    paste_center(c, T(("t10", txt), txt, 260, fill=WHITE, stroke=14), W / 2, 900)
    if t > 0.9:
        paste_center(c, stamp("TOP 10", 140, (170, 255, 170), -8), W / 2, 1200, *pop(t - 0.9, 0.15))


def s_grammy(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 142, 60, (255, 240, 170))
    punch(c, "gr1", "THE VIDEO", 590, 120, t, color=WHITE, stroke=12)
    punch(c, "gr2", "WON A GRAMMY", 720, 120, t - 0.05, color=GOLD, stroke=12)
    floaty(c, E_TROPHY.resize((300, 300)), W / 2, 1100, g, 4, t - 0.1, 10)


def s_nodeal(c, t, g):
    c.paste(NOIR_BG); grid_bg(c, g, (255, 200, 140), 22)
    punch(c, "nd1", "NEVER LOCKED IN", 590, 92, t, color=WHITE, stroke=12)
    paste_center(c, E_HAND.resize((320, 320)), W / 2, 1050, *pop(t - 0.05))
    if t > 0.4:
        d = ImageDraw.Draw(c)
        k = ease((t - 0.4) / 0.3)
        for s_ in (-1, 1):
            d.line([(W / 2 - 200, 1050 - 200 * s_), (W / 2 - 200 + 400 * k, 1050 - 200 * s_ + 400 * s_ * k)],
                   fill=(255, 70, 70), width=30)


def s_split(c, t, g):
    c.paste(ORANGE_BG); sparkle(c, g, 143, 40, (255, 210, 160))
    punch(c, "rs1", "ROYALTY SPLIT", 590, 120, t, color=WHITE, stroke=12)
    floaty(c, E_MONEY.resize((300, 300)), W / 2, 1060, g, 5, t - 0.1, 10)


def s_pie80(c, t, g):
    c.paste(NIGHT_BG); grid_bg(c, g, (255, 220, 140), 25)
    label(c, "HIS TEAM ASKED", 570, 60, GOLD, t)
    pie(c, t, 80, labels=("HIM", "HER"))


def s_pie50(c, t, g):
    c.paste(SKY_BG); grid_bg(c, g, (200, 230, 255), 25)
    label(c, "HER SIDE OFFERED", 570, 60, GOLD, t)
    pie(c, t, 50, labels=("HIM", "HER"))


def s_stage(c, t, g):
    c.paste(NOIR_BG); spotlights(c, g, ((255, 220, 150), (255, 160, 200), (180, 200, 255)))
    punch(c, "stg", "AT THE GRAMMYS", 590, 110, t, color=WHITE, stroke=12)
    floaty(c, E_MIC.resize((320, 320)), W / 2, 1080, g, 6, t - 0.1, 8)


def s_thanks(c, t, g):
    c.paste(PURPLE_BG); sparkle(c, g, 144, 40, (230, 200, 255))
    paste_center(c, card("DOECHII SAID", "THANKS FOR CLEARING", (120, 60, 170), "THE SAMPLE"), W / 2, 960,
                 *pop(t))
    floaty(c, E_PRAY.resize((170, 170)), W / 2 + 360, 1320, g, 7, t - 0.2, 8)


def s_nottrue(c, t, g):
    c.paste(RED_BG); grid_bg(c, g, (255, 170, 170), 22)
    punch(c, "nt1", "HIS SIDE:", 590, 120, t, color=WHITE, stroke=12)
    paste_center(c, stamp("NOT TRUE", 190, (255, 235, 150), -8), W / 2, 1000, *pop(t - 0.05, 0.2))


def s_consent(c, t, g):
    c.paste(GREEN_BG); sparkle(c, g, 145, 40, (210, 255, 220))
    punch(c, "cs1", "HER TEAM:", 590, 120, t, color=WHITE, stroke=12)
    punch(c, "cs2", "WE HAD CONSENT", 730, 100, t - 0.05, color=GOLD, stroke=12)
    floaty(c, E_CHECK.resize((260, 260)), W / 2, 1100, g, 8, t - 0.1, 10)


def s_court(c, t, g):
    c.paste(INK_BG); sparkle(c, g, 146, 30, (200, 200, 220))
    punch(c, "co1", "NO RULING YET", 590, 120, t, color=WHITE, stroke=12)
    columns(c, t, 1100)
    paste_center(c, E_LAW.resize((180, 180)), W / 2, 960, *pop(t - 0.4))


def s_messy(c, t, g):
    c.paste(MAGENTA_BG); grid_bg(c, g, (255, 200, 240), 22)
    punch(c, "ms1", "LOWKEY MESSY", 600, 112, t, color=GOLD, stroke=12)
    floaty(c, E_POP.resize((300, 300)), W / 2, 1080, g, 9, t - 0.1, 10)


def s_q(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 147, 60, (255, 240, 170))
    punch(c, "q1", "GOTYE", 620, 130, t, color=WHITE, stroke=12)
    punch(c, "q2", "OR DOECHII?", 770, 130, t - 0.05, color=GOLD, stroke=12)
    floaty(c, E_THINK.resize((260, 260)), W / 2, 1100, g, 10, t - 0.1, 10)


def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun44", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


B = [0.0, at(0, 3), ST[1], at(1, 2), ST[2], at(2, 3), ST[3], at(3, 2), ST[4], at(4, 3), ST[5], at(5, 2), ST[6],
     at(6, 2), at(6, 5), ST[7], at(7, 4), ST[8], at(8, 1), ST[9], DUR + 0.1]
FNS = [s_hook, s_why, punch_in(s_never), s_sample, s_anxiety, s_sbtiutk, s_top10, s_grammy, punch_in(s_nodeal),
       s_split, s_pie80, s_pie50, s_stage, s_thanks, punch_in(s_nottrue), s_consent, s_court, s_messy, s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (at(0, 3) + 0.05, ST[1] - 0.1, "c1", "COPYRIGHT LAWSUIT", None),
    (at(1, 2) + 0.05, ST[2] - 0.1, "c2", "HIS CLAIMS, NOT A RULING", None),
    (ST[3] + 0.05, at(3, 2) - 0.1, "c3", "BILLBOARD HOT 100", None),
    (at(3, 2) + 0.05, ST[4] - 0.1, "c4", "BEST MUSIC VIDEO", None),
    (ST[4] + 0.05, at(4, 3) - 0.1, "c5", "FILED DEC 11 IN LA", None),
    (ST[5] + 0.05, ST[6] - 0.1, "c6", "PER THE FILING", None),
    (ST[7] + 0.05, at(7, 4) - 0.1, "c7", "UMG + CAPITOL ALSO NAMED", None),
]
r.TEASE = (ST[1], ST[6], "WHY THE GRAMMY THANK YOU?")
assert r.TEASE[1] - r.TEASE[0] <= 25
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s044_{s}.png")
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
