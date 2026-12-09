"""Live Lore Short 035 (Spider-Man: Beyond the Spider-Verse first trailer, online Dec 7 2026: Sony says 272.5M views in
24 hours per WaveMetrix - the biggest animated-film trailer launch ever, past Moana 2 (173.7M) and Inside Out 2 (~153M);
final film of the Miles Morales trilogy; in theaters June 18 2027; originally dated March 29 2024, delayed after the
2023 strikes.)
Reuses render.py and the helper art from render033.py. Usage: python3 render035.py OUT.mp4 [start end]
| python3 render035.py stills t1 t2 ...
All visuals drawn in code: generic spider webs, a generic play button, a view counter, calendars, bars, waves, tickets,
emoji. No stills, footage, posters, logos or likenesses (no Spider-Man suit or mask, no Moana, no studio marks);
names are plain text.
Music: none (strategy.md music test: 35 mod 4 is 3). Tease bar on (house style from Short 034).
"""

import json, math, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, label, punch, paste_center, T, gradient
from render033 import (emoji, stamp, pop, punch_in, sparkle, grid_bg, waves, calendar, spotlights, clock_face,
                       ticket, RED, DARK, PAPER, INK_BG, GOLD_BG, NIGHT_BG, TEAL_BG, COBALT_BG, MAGENTA_BG,
                       SEA_BG, STAGE_BG, NOIR_BG)

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments035.json"))
ST = [s[0] for s in SEG]
SPIDER_RED = (210, 30, 50)
WEB_BG = gradient((120, 10, 30), (8, 2, 10))
INDIGO_BG = gradient((30, 20, 110), (4, 2, 16))
E_SPIDER, E_WAVE, E_FIRE, E_POP, E_EYES, E_TROPHY, E_CLOCK, E_FILM, E_W = (
    emoji(ch, 150) for ch in ["🕷️", "🌊", "🔥", "🍿", "👀", "🏆", "⏰", "🎬", "🏆"])


def web(c, g, cx=W / 2, cy=880, rad=620, col=(255, 255, 255), a=70, spokes=14, rings=7):
    """Generic spider web: radial spokes plus sagging rings, slowly rotating."""
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    rot = g * 0.08
    angs = [rot + 2 * math.pi * k / spokes for k in range(spokes)]
    for an in angs:
        d.line([(cx, cy), (cx + math.cos(an) * rad, cy + math.sin(an) * rad)], fill=col + (a,), width=4)
    for j in range(1, rings + 1):
        rr = rad * j / rings
        for k in range(spokes):
            a0, a1 = angs[k], angs[(k + 1) % spokes]
            p0 = (cx + math.cos(a0) * rr, cy + math.sin(a0) * rr)
            p1 = (cx + math.cos(a1) * rr, cy + math.sin(a1) * rr)
            mid = ((a0 + a1) / 2) if k < spokes - 1 else (a0 + math.pi / spokes)
            pm = (cx + math.cos(mid) * rr * 0.9, cy + math.sin(mid) * rr * 0.9)
            d.line([p0, pm, p1], fill=col + (a,), width=3)
    c.alpha_composite(lay)


def play_button(w=420, col=SPIDER_RED):
    """Generic round play symbol (white ring, red triangle) - not any platform's logo."""
    im = Image.new("RGBA", (w, w), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([0, 0, w, w], fill=(255, 255, 255, 40), outline=WHITE + (255,), width=max(8, w // 28))
    tw = w * 0.42
    d.polygon([(w / 2 - tw * 0.38, w / 2 - tw / 2), (w / 2 - tw * 0.38, w / 2 + tw / 2), (w / 2 + tw * 0.55, w / 2)],
              fill=col + (255,))
    return im


def views_counter(c, t, val, cy, size=230, d=1.2, col=GOLD):
    v = val * ease(t / d)
    txt = f"{v:.1f}M" if v < val else f"{val:g}M"
    paste_center(c, T(("vc", txt, size), txt, size, fill=col, stroke=12), W / 2, cy)


def hbar_list(c, t, items, top=640, row=230):
    d = ImageDraw.Draw(c)
    maxv = max(v for _, v, _, _ in items)
    for i, (lab, v, col, txt) in enumerate(items):
        y = top + i * row
        a = ease((t - i * 0.18) / 0.55)
        lt = T(("hbl", lab), lab, 50, fill=WHITE, weight="Black")
        c.alpha_composite(lt, (80, int(y - 70)))
        ww = (W - 360) * (v / maxv) * a
        d.rounded_rectangle([80, y, 80 + max(ww, 1), y + 100], 22, fill=col + (255,))
        if a > 0.4:
            vt = T(("hbv", txt), txt, 62, fill=WHITE, stroke=6)
            paste_center(c, vt, min(80 + ww + vt.width / 2 + 20, W - vt.width / 2 - 10), y + 50,
                         alpha=ease((t - i * 0.18 - 0.3) / 0.2))


def trilogy(c, t, cy=1020):
    for k in range(3):
        x = W / 2 + (k - 1) * 300
        w_, h_ = 250, 330
        im = Image.new("RGBA", (w_, h_), (0, 0, 0, 0))
        dd = ImageDraw.Draw(im)
        last = k == 2
        dd.rounded_rectangle([0, 0, w_, h_], 26, fill=(SPIDER_RED if last else (60, 64, 84)) + (255,),
                             outline=(GOLD + (255,)) if last else None, width=8)
        tx = r.text_img(str(k + 1), 170, fill=WHITE)
        im.alpha_composite(tx, ((w_ - tx.width) // 2, (h_ - tx.height) // 2 - 10))
        paste_center(c, im, x, cy, *pop(t - k * 0.15))
    if t > 0.6:
        paste_center(c, stamp("FINAL", 90, GOLD, -8), W / 2 + 300, cy - 210, *pop(t - 0.6, 0.15))


# ---------- scenes ----------
def s_hook(c, t, g):
    c.paste(WEB_BG); web(c, g)
    lt = t + 0.3  # mute-proof: hook on frame 0
    punch(c, "h1", "SPIDER-MAN", 620, 150, lt, color=WHITE, stroke=12)
    punch(c, "h2", "TRAILER", 780, 110, lt - 0.06, color=GOLD, stroke=10)
    paste_center(c, play_button(330), W / 2, 1090, *pop(lt - 0.1))


def s_moana(c, t, g):
    c.paste(SEA_BG); waves(c, g, base=1250)
    punch(c, "mo1", "BEAT", 600, 130, t, color=WHITE, stroke=12)
    punch(c, "mo2", "MOANA'S RECORD", 760, 110, t - 0.06, color=GOLD, stroke=10)
    paste_center(c, E_WAVE.resize((240, 240)), W / 2, 1050 + 12 * math.sin(g * 3), *pop(t - 0.1))


def s_100m(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 31, 60, (255, 240, 170))
    paste_center(c, T("plus", "+100M", 260, fill=GOLD, stroke=14), W / 2, 820, *pop(t))
    label(c, "MORE VIEWS (ALMOST)", 1010, 64, WHITE, t - 0.15)
    paste_center(c, E_EYES.resize((200, 200)), W / 2, 1200, *pop(t - 0.2))


def s_wait(c, t, g):
    c.paste(INDIGO_BG); grid_bg(c, g, (170, 150, 255), 30)
    paste_center(c, calendar("JUNE 2027", "18", SPIDER_RED), W / 2, 920, *pop(t))
    punch(c, "wt1", "STILL 6 MONTHS AWAY", 560, 76, t, color=WHITE, stroke=8)


def s_months(c, t, g):
    c.paste(NIGHT_BG); sparkle(c, g, 32, 30)
    n = min(6, int(1 + 6 * ease(t / 0.9)))
    paste_center(c, T(("mn", n), str(n), 340, fill=GOLD, stroke=14), W / 2, 760)
    punch(c, "mn2", "MONTHS", 1000, 130, t, color=WHITE, stroke=10)
    paste_center(c, clock_face(t, 260), W / 2, 1210, *pop(t - 0.2))


def s_2024(c, t, g):
    c.paste(NOIR_BG); sparkle(c, g, 33, 20, (200, 180, 255))
    punch(c, "y1", "FIRST DATE:", 560, 84, t, color=WHITE, stroke=8)
    paste_center(c, calendar("MARCH", "2024", (90, 90, 110)), W / 2, 900, *pop(t))
    if t > 0.5:
        paste_center(c, stamp("DELAYED", 110, RED, -8), W / 2, 1270, *pop(t - 0.5, 0.15))


def s_title(c, t, g):
    c.paste(WEB_BG); web(c, g, cy=900, a=60)
    punch(c, "ti1", "BEYOND THE", 680, 110, t, color=WHITE, stroke=10)
    punch(c, "ti2", "SPIDER-VERSE", 840, 130, t - 0.06, color=GOLD, stroke=12)
    paste_center(c, E_SPIDER.resize((200, 200)), W / 2, 1100 + 16 * math.sin(g * 3), *pop(t - 0.15))


def s_trilogy(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g)
    punch(c, "tr1", "MILES MORALES", 580, 100, t, color=WHITE, stroke=10)
    label(c, "TRILOGY: FINAL CHAPTER", 700, 60, GOLD, t - 0.1)
    trilogy(c, t, cy=1050)


def s_sony(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (255, 120, 120), 25)
    paste_center(c, play_button(240), W / 2, 680, *pop(t))
    views_counter(c, t - 0.1, 272, 1000, 240, d=1.4)
    label(c, "VIEWS", 1170, 70, WHITE, t - 0.2)


def s_24h(c, t, g):
    c.paste(MAGENTA_BG); sparkle(c, g, 34, 40, (255, 200, 240))
    punch(c, "hr1", "IN JUST", 580, 90, t, color=WHITE, stroke=8)
    punch(c, "hr2", "24 HOURS", 740, 160, t - 0.06, color=GOLD, stroke=12)
    paste_center(c, clock_face(t, 360), W / 2, 1090, *pop(t - 0.1))


def s_bars(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (150, 255, 240), 30)
    hbar_list(c, t, [("SPIDER-VERSE", 272.5, SPIDER_RED, "272.5M"), ("MOANA 2", 173.7, (40, 140, 220), "173.7M"),
                     ("INSIDE OUT 2", 153, (120, 90, 220), "153M")], top=640, row=230)


def s_record(c, t, g):
    c.paste(STAGE_BG); spotlights(c, g)
    paste_center(c, E_TROPHY.resize((300, 300)), W / 2, 1020 + 10 * math.sin(g * 4), *pop(t))
    punch(c, "rc1", "ANIMATION", 600, 120, t, color=WHITE, stroke=10)
    punch(c, "rc2", "RECORD", 760, 150, t - 0.06, color=GOLD, stroke=12)


def s_cook(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 35, 60, (255, 240, 170))
    punch(c, "ck1", "6 MONTHS EARLY", 580, 100, t, color=WHITE, stroke=10)
    punch(c, "ck2", "ALREADY COOKING", 740, 100, t - 0.08, color=GOLD, stroke=10)
    paste_center(c, E_FIRE.resize((260, 260)), W / 2, 1060 + 10 * math.sin(g * 6), *pop(t - 0.15))


def s_w(c, t, g):
    c.paste(INDIGO_BG); spotlights(c, g)
    paste_center(c, T("bigw", "W", 520, fill=GOLD, stroke=16), W / 2, 900, *pop(t))


def s_q(c, t, g):
    c.paste(WEB_BG); web(c, g, a=45)
    punch(c, "q1", "OPENING WEEKEND?", 580, 88, t, color=WHITE, stroke=10)
    paste_center(c, ticket("JUNE 18", SPIDER_RED), W / 2 - 40, 900, *pop(t - 0.1))
    paste_center(c, E_POP.resize((220, 220)), W / 2, 1180 + 10 * math.sin(g * 5), *pop(t - 0.25))


def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun35", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


# sentence 0: hook | 1: 6 months | 2: 2024 | 3: title | 4: 272M/24h | 5: record vs Moana 2 | 6: take | 7: question | 8: outro
B = [0.0, at(0, 3), at(0, 5), ST[1], at(1, 5), ST[2], ST[3], at(3, 2), ST[4], at(4, 4), ST[5], at(5, 3),
     ST[6], at(6, 3), ST[7], ST[8], DUR + 0.1]
FNS = [s_hook, s_moana, s_100m, punch_in(s_wait), s_months, s_2024, s_title, s_trilogy, s_sony, s_24h, s_record,
       s_bars, s_cook, s_w, s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (at(0, 1) + 0.05, ST[1] - 0.1, "c1", "FIRST TRAILER: DEC 7", None),
    (at(3, 1) + 0.05, ST[4] - 0.1, "c2", "IN THEATERS JUNE 18, 2027", None),
    (at(4, 1) + 0.05, ST[5] - 0.1, "c3", "PER WAVEMETRIX, VIA SONY", None),
    (at(5, 3) + 0.05, ST[6] - 0.1, "c4", "ANIMATED TRAILER RECORD", None),
]
r.TEASE = (ST[1], ST[4], "WHAT'S THE NEW RECORD?")
assert r.TEASE[1] - r.TEASE[0] <= 25
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s035_{s}.png")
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
