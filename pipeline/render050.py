"""Live Lore Short 050 (Japan's Kanji of the Year 2026): the Japan Kanji Aptitude Testing Foundation named
嵐 (arashi, "storm") the 2026 Kanji of the Year, unveiled Dec 14 2026 by the chief priest at Kiyomizu-dera, Kyoto
(NHK, Kumamoto Nichinichi/Kyodo, nippon.com, Tokyo Weekender, toy-people). Votes: 嵐 45,473 vs 2nd place 高 17,076
(nippon.com, HK01). Reasons: Arashi (J-pop group) ending its activities + typhoons / heavy rain (Kumamoto Nichinichi,
nippon.com, toy-people). Arashi's last concert: Tokyo Dome, May 31 2026, after 26 years (Tonbori Day, Kaori
Nusantara, toy-people, GMA). IFPI Global Album of 2019: ARASHI 5x20 All the BEST!! 1999-2019, 3.3M units vs Taylor
Swift's Lover 3.2M (IFPI, Music Week, Jakarta Post/AFP, SoraNews24).
Usage: python3 render050.py OUT.mp4 [start end] | python3 render050.py stills t1 t2 ...
All visuals drawn in code: a kanji brushed in a system font on a paper sheet, storm/rain art, generic silhouettes,
bars, emoji, plain text. No photos of the group, no logos, album art or concert footage; names are plain text only.
Music: none (strategy.md). Tease bar on. Voice: bm_george 1.18 (even Short). Opening cut test: 50 mod 4 = 2 ->
CONTINUOUS opening (sentences 1 and 2 share the hook scene; first hard cut at ST[2]).
"""

import json, math, random, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, label, punch, paste_center, T
from render033 import (emoji, stamp, pop, punch_in, sparkle, grid_bg, spotlights, calendar, person, cjk, RED, DARK,
                       INK_BG, GOLD_BG, NIGHT_BG, TEAL_BG, COBALT_BG, MAGENTA_BG, STAGE_BG)
from render046 import floaty, PURPLE_BG, GREEN_BG, SKY_BG, ORANGE_BG

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments050.json"))
ST = [s[0] for s in SEG]
(E_BALLOT, E_EYES, E_CYCLONE, E_RAIN, E_STORM, E_MIC, E_DISC, E_GLOBE, E_TROPHY, E_TEMPLE, E_SOB, E_ZAP) = (
    emoji(ch, 150) for ch in ["🗳️", "👀", "🌀", "🌧️", "⛈️", "🎤", "💿", "🌍", "🏆", "⛩️", "😭", "⚡"])
PAPER = (246, 240, 226)
INKC = (18, 16, 20)
_K = {}


def kanji_sheet(w=560, h=700, ch="嵐"):
    if (w, h, ch) not in _K:
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rectangle([0, 0, w - 1, h - 1], fill=PAPER + (255,))
        d.rectangle([0, 0, w - 1, 26], fill=(150, 110, 60, 255))
        d.rectangle([0, h - 27, w - 1, h - 1], fill=(150, 110, 60, 255))
        k = cjk(ch, int(w * 0.82), INKC + (255,))
        im.alpha_composite(k, ((w - k.width) // 2, (h - k.height) // 2 + 10))
        _K[(w, h, ch)] = im
    return _K[(w, h, ch)]


def rain(c, g, n=90, col=(170, 200, 255, 150), speed=1900, seed=5):
    d = ImageDraw.Draw(c)
    rnd = random.Random(seed)
    for _ in range(n):
        x0, y0, v = rnd.uniform(-100, W), rnd.uniform(0, H), rnd.uniform(0.8, 1.2)
        y = (y0 + g * speed * v) % (H + 200) - 100
        x = x0 + (y - y0) * 0.18
        d.line([(x, y), (x + 14, y + 70)], fill=col, width=4)


def hbar(c, t, items, top=760, row=250, maxv=None):
    d = ImageDraw.Draw(c)
    maxv = maxv or max(v for _, v, _, _ in items)
    for i, (lab, v, col, txt) in enumerate(items):
        y = top + i * row
        lt = cjk(lab, 120, WHITE + (255,)) if ord(lab[0]) > 0x3000 else T(("hb", lab), lab, 56, fill=WHITE)
        if lt.width > 240:
            lt = lt.resize((240, int(lt.height * 240 / lt.width)))
        paste_center(c, lt, 150, y + 50)
        ww = 640 * (v / maxv) * ease((t - i * 0.2) / 0.5)
        d.rounded_rectangle([300, y, 300 + max(ww, 20), y + 100], 20, fill=col + (255,))
        paste_center(c, T(("hv", txt), txt, 60, fill=WHITE, stroke=6), 300 + max(ww, 20) - 100, y + 165,
                     alpha=ease((t - i * 0.2 - 0.3) / 0.2))


# ---------- scenes ----------
def s_open(c, t, g):
    """Continuous opening (open_cut test arm): one scene for sentences 1 and 2."""
    r.storm_base(c, t, flash_times=(0.0, 2.6, ST[1] - 0.05))
    lt = t + 0.3  # mute-proof: hook on frame 0
    s2 = ST[1]
    punch(c, "o1", "JAPAN'S WORD", 560, 96, lt, color=WHITE, stroke=12)
    punch(c, "o1b", "OF THE YEAR", 670, 80, lt - 0.05, color=WHITE, stroke=12)
    sheet = kanji_sheet(400, 480)
    if t < s2:
        paste_center(c, sheet, W / 2 - 200, 1060, *pop(lt, 0.3))
        floaty(c, E_BALLOT.resize((200, 200)), W / 2 + 250, 960, g, 1, lt - 0.3, 10)
        punch(c, "o2", "= A BOY BAND'S NAME", 780, 70, lt - 0.1, color=GOLD, stroke=12)
        if t > 1.6:
            paste_center(c, stamp("45,473 VOTES", 48, (255, 235, 150), -7), W / 2 + 250, 1200, *pop(t - 1.6, 0.15))
    else:
        u = t - s2
        paste_center(c, sheet, W / 2 - 200, 1060, 1.0, 1.0)
        punch(c, "o3", "OUTSOLD TAYLOR SWIFT", 780, 62, u, color=GOLD, stroke=12)
        floaty(c, E_DISC.resize((230, 230)), W / 2 + 230, 1000, g, 1, u - 0.2, 10)
        if u > 2.2:
            paste_center(c, stamp("2019: NO. 1 ALBUM", 54, (255, 235, 150), 6), W / 2 + 200, 1230, *pop(u - 2.2, 0.15))


def open_scene(c, t, g):
    tmp = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    s_open(tmp, t, g)
    s = 1.0 + 0.05 * min(1, t / max(ST[2], 1))
    big = tmp.resize((int(W * s), int(H * s)), Image.BILINEAR)
    ox, oy = (big.width - W) // 2, (big.height - H) // 2
    c.paste(big.crop((ox, oy, ox + W, oy + H)))


def s_meaning(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (170, 200, 255), 22)
    paste_center(c, kanji_sheet(440, 560), W / 2 - 220, 960, *pop(t, 0.2))
    label(c, "READ: ARASHI", 590, 66, GOLD, t)
    paste_center(c, T("m=", "=", 160, fill=WHITE, stroke=8), W / 2 + 70, 960, *pop(t - 0.2))
    floaty(c, E_STORM.resize((240, 240)), W / 2 + 270, 900, g, 2, t - 0.3, 10)
    paste_center(c, T("mst", "STORM", 84, fill=WHITE, stroke=8), W / 2 + 270, 1080, alpha=ease((t - 0.4) / 0.2))


def s_votes(c, t, g):
    c.paste(COBALT_BG); sparkle(c, g, 181, 40, (190, 210, 255))
    label(c, "VOTES, 2026", 580, 60, GOLD, t)
    hbar(c, t, [("嵐", 45473, (90, 150, 255), "45,473"), ("高", 17076, (130, 130, 150), "17,076")], top=760, row=300)
    if t > 1.0:
        paste_center(c, stamp("~3 TO 1", 90, (255, 235, 150), -6), W / 2 + 140, 1380 - 10, *pop(t - 1.0, 0.15))


def s_temple(c, t, g):
    c.paste(MAGENTA_BG); spotlights(c, g, ((255, 220, 150), (255, 160, 200), (200, 180, 255)))
    punch(c, "tp1", "2 REASONS", 590, 130, t, color=WHITE, stroke=12)
    floaty(c, E_TEMPLE.resize((240, 240)), W / 2 - 200, 1000, g, 3, t - 0.1, 10)
    paste_center(c, kanji_sheet(300, 380), W / 2 + 200, 1000, *pop(t - 0.25))


def s_typhoon(c, t, g):
    r.storm_base(c, t + 3, flash_times=(0.2, 1.1))
    rain(c, g)
    punch(c, "ty1", "TYPHOONS", 600, 130, t, color=WHITE, stroke=12)
    punch(c, "ty2", "+ HEAVY RAIN", 750, 100, t - 0.1, color=GOLD, stroke=12)
    floaty(c, E_CYCLONE.resize((260, 260)), W / 2 - 180, 1100, g, 4, t - 0.2, 12)
    floaty(c, E_RAIN.resize((230, 230)), W / 2 + 200, 1130, g, 5, t - 0.35, 12)


def s_band(c, t, g):
    c.paste(STAGE_BG); spotlights(c, g, ((255, 230, 150), (255, 160, 200), (160, 210, 255)))
    punch(c, "bd1", "...AND ARASHI", 590, 110, t, color=GOLD, stroke=12)
    label(c, "THE J-POP GROUP", 730, 60, WHITE, t - 0.1)
    for i in range(5):
        p = person((236, 228, 240), 330)
        paste_center(c, p, W / 2 + (i - 2) * 180, 1120 + 8 * math.sin(g * 4 + i), alpha=ease((t - 0.2 - i * 0.08) / 0.2))
    floaty(c, E_MIC.resize((150, 150)), W / 2, 880, g, 6, t - 0.5, 8)


def s_end(c, t, g):
    c.paste(NIGHT_BG); sparkle(c, g, 182, 60, (255, 230, 160))
    punch(c, "en1", "26 YEARS", 600, 150, t, color=GOLD, stroke=12)
    paste_center(c, stamp("ENDED IN MAY", 80, WHITE, -6), W / 2, 830, *pop(t - 0.2, 0.15))
    from render033 import crowd
    crowd(c, t - 0.3, n_rows=3, top=1020, col=(120, 140, 200))
    floaty(c, E_SOB.resize((150, 150)), W / 2 + 330, 1050, g, 7, t - 0.6, 8)


def s_album(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 183, 50, (255, 240, 170))
    label(c, "2019 HITS ALBUM", 580, 62, WHITE, t)
    v = 3.3 * ease(t / 0.9)
    txt = f"{v:.1f}M"
    paste_center(c, T(("am", txt), txt, 220, fill=GOLD, stroke=10), W / 2, 820)
    label(c, "SOLD", 960, 60, WHITE, t - 0.3)
    floaty(c, E_DISC.resize((230, 230)), W / 2, 1180, g, 8, t - 0.4, 10)


def s_world(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (190, 255, 240), 22)
    label(c, "WORLD'S BEST-SELLER, 2019", 580, 56, GOLD, t)
    hbar(c, t, [("ARASHI", 3.3, (240, 190, 70), "3.3M"), ("LOVER", 3.2, (170, 170, 190), "3.2M")], top=760, row=300)
    if t > 0.9:
        paste_center(c, E_TROPHY.resize((170, 170)), W / 2 + 380, 700, *pop(t - 0.9))


def s_take(c, t, g):
    c.paste(PURPLE_BG); sparkle(c, g, 184, 50, (230, 200, 255))
    paste_center(c, stamp("WEATHER REPORT", 84, (170, 210, 255), -6), W / 2, 740, *pop(t, 0.15))
    floaty(c, E_STORM.resize((170, 170)), W / 2 - 330, 900, g, 2, t - 0.2, 8)
    if t > 1.4:
        paste_center(c, stamp("BOY BAND FAREWELL", 72, (255, 235, 150), 5), W / 2, 1060, *pop(t - 1.4, 0.15))
        floaty(c, E_MIC.resize((160, 160)), W / 2 + 330, 1230, g, 6, t - 1.6, 8)


def s_q(c, t, g):
    c.paste(SKY_BG); grid_bg(c, g, (200, 230, 255), 22)
    punch(c, "q1", "STORM", 600, 120, t, color=WHITE, stroke=12)
    punch(c, "q2", "OR BOY BAND?", 740, 110, t - 0.05, color=GOLD, stroke=12)
    floaty(c, E_CYCLONE.resize((240, 240)), W / 2 - 180, 1060, g, 4, t - 0.1, 10)
    floaty(c, E_MIC.resize((240, 240)), W / 2 + 180, 1060, g, 6, t - 0.2, 10)


def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun50", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


B = [0.0, ST[2], at(2, 3), ST[3], at(3, 2), ST[4], at(4, 2), ST[5], at(5, 3), ST[6], ST[7], ST[8], DUR + 0.1]
FNS = [open_scene, s_meaning, s_votes, s_temple, s_typhoon, s_band, s_end, s_album, s_world, punch_in(s_take), s_q,
       s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (at(0, 2) + 0.05, ST[1] - 0.1, "c1", "2026 KANJI OF THE YEAR", None),
    (at(1, 2) + 0.05, ST[2] - 0.1, "c2", "IFPI GLOBAL ALBUM CHART, 2019", None),
    (at(2, 3) + 0.05, ST[3] - 0.1, "c3", "2ND PLACE: KO, 'HIGH (PRICES)'", None),
    (ST[3] + 0.05, ST[4] - 0.1, "c4", "UNVEILED DEC 14, KIYOMIZU-DERA", None),
    (at(4, 2) + 0.05, ST[5] - 0.1, "c5", "FINAL SHOW: TOKYO DOME, MAY 31", None),
    (at(5, 3) + 0.05, ST[6] - 0.1, "c6", "5x20 ALL THE BEST!! VS LOVER", None),
]
r.TEASE = (ST[1], ST[3], "WHY DID JAPAN PICK IT?")
assert r.TEASE[1] - r.TEASE[0] <= 25
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s050_{s}.png")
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
