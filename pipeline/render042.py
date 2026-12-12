"""Live Lore Short 042 (Kenshi Yonezu, who sang Chainsaw Man's theme KICK BACK - first Japanese-language song certified
RIAA Gold, Oct 2023 - drew his own cover art of Maomao for "Haru ga Tomori" (Spring Lights Up), his theme for The
Apothecary Diaries: The Late Lady's Treasure, the franchise's first anime film. Art revealed Dec 10 2026; film opened in
Japan Dec 11; fans spotted what looks like Jinshi's coat; song digital Dec 13/14; US + Canada cinemas March 26 2027.)
Reuses render.py and the helper art from render033.py. Usage: python3 render042.py OUT.mp4 [start end]
| python3 render042.py stills t1 t2 ...
All visuals drawn in code: sketchpads, discs, cards, calendars, stamps, generic emoji. No anime art, characters, photos,
footage, posters, logos or likenesses; names are plain text.
Music: lofi (strategy.md music test: 42 mod 4 is 2). Tease bar on (house style from Short 034).
Voice: bm_george 1.18 (strategy.md speed test: even Short).
"""

import json, math, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, label, punch, paste_center, T, gradient
from render033 import (emoji, stamp, pop, punch_in, sparkle, grid_bg, spotlights, card, calendar, RED, DARK,
                       INK_BG, GOLD_BG, NIGHT_BG, TEAL_BG, COBALT_BG, MAGENTA_BG, NOIR_BG)

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments042.json"))
ST = [s[0] for s in SEG]
ROSE_BG = gradient((170, 60, 110), (16, 4, 10))
PURPLE_BG = gradient((90, 40, 140), (8, 3, 14))
GREEN_BG = gradient((40, 120, 70), (3, 12, 6))
SKY_BG = gradient((30, 120, 190), (3, 10, 22))
ORANGE_BG = gradient((200, 90, 20), (18, 6, 2))
CR = (244, 117, 33)
(E_MIC, E_PENCIL, E_ART, E_DISC, E_US, E_JP, E_HERB, E_PILL, E_FILM, E_TICKET, E_EYES, E_COAT, E_SHIP, E_HEART,
 E_NOTE, E_THINK, E_TULIP) = (emoji(ch, 150) for ch in
    ["🎤", "✏️", "🎨", "💿", "🇺🇸", "🇯🇵", "🌿", "💊", "🎬", "🎟️", "👀", "🧥", "🚢", "💞", "🎵", "🤔", "🌷"])


def floaty(c, im, x, y, g, k, t, amp=14):
    paste_center(c, im, x + amp * math.sin(g * 3 + k), y + amp * math.cos(g * 2.5 + k * 1.3), *pop(t))


def sketchpad(t, w=640, h=560):
    """Blank sketchbook page; abstract pencil strokes appear over time (no character art)."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w, h], 28, fill=(252, 248, 240, 255))
    for i in range(9):
        d.ellipse([18, 30 + i * 58, 38, 50 + i * 58], fill=(60, 60, 70, 255))
    k = max(0.0, min(1.0, t / 1.4))
    pts = [(120 + 400 * (j / 60), 300 + 120 * math.sin(j / 6.0) * math.cos(j / 17.0)) for j in range(int(60 * k) + 1)]
    if len(pts) > 1:
        d.line(pts, fill=(40, 40, 50, 255), width=8, joint="curve")
    pts2 = [(320 + 160 * math.cos(j / 10.0), 260 + 140 * math.sin(j / 10.0)) for j in range(int(63 * k) + 1)]
    if len(pts2) > 1:
        d.line(pts2, fill=(200, 60, 80, 255), width=7, joint="curve")
    return im


def disc(col=(240, 200, 70), size=460):
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([0, 0, size, size], fill=col + (255,))
    for rr in range(40, size // 2 - 60, 22):
        d.ellipse([size / 2 - rr - 60, size / 2 - rr - 60, size / 2 + rr + 60, size / 2 + rr + 60],
                  outline=tuple(int(v * 0.8) for v in col) + (255,), width=3)
    d.ellipse([size / 2 - 70, size / 2 - 70, size / 2 + 70, size / 2 + 70], fill=(30, 30, 36, 255))
    d.ellipse([size / 2 - 14, size / 2 - 14, size / 2 + 14, size / 2 + 14], fill=(250, 246, 238, 255))
    return im


# ---------- scenes ----------
def s_hook(c, t, g):
    c.paste(ORANGE_BG); sparkle(c, g, 121, 60, (255, 220, 170))
    lt = t + 0.3  # mute-proof: hook on frame 0
    punch(c, "h1", "KENSHI YONEZU", 600, 104, lt, color=GOLD, stroke=12)
    label(c, "SANG CHAINSAW MAN'S THEME", 740, 50, WHITE, lt)
    floaty(c, E_MIC.resize((300, 300)), W / 2, 1080, g, 0, lt - 0.1, 10)


def s_draw(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (255, 200, 150), 22)
    punch(c, "dr1", "NOW HE DRAWS", 600, 112, t, color=WHITE, stroke=12)
    paste_center(c, sketchpad(t), W / 2, 1060, *pop(t - 0.05))
    paste_center(c, E_PENCIL.resize((170, 170)), W / 2 + 230 - 300 * min(1, t / 1.4), 1010 + 60 * math.sin(t * 6), *pop(t))


def s_kick(c, t, g):
    c.paste(NOIR_BG); spotlights(c, g, ((255, 160, 120), (255, 230, 150), (255, 120, 120)))
    punch(c, "kb1", "KICK BACK", 600, 170, t, color=GOLD, stroke=12)
    im = disc((70, 70, 80)).rotate(-g * 90, resample=Image.BICUBIC)
    paste_center(c, im, W / 2, 1080, *pop(t - 0.05))


def s_first(c, t, g):
    c.paste(PURPLE_BG); sparkle(c, g, 122, 40)
    punch(c, "fi1", "1ST EVER", 600, 170, t, color=WHITE, stroke=12)
    label(c, "JAPANESE-LANGUAGE SONG", 760, 60, GOLD, t - 0.05)
    floaty(c, E_JP.resize((260, 260)), W / 2, 1100, g, 1, t - 0.1, 10)


def s_gold(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 123, 60, (255, 240, 170))
    punch(c, "go1", "GOLD IN THE US", 600, 100, t, color=GOLD, stroke=12)
    im = disc().rotate(-g * 60, resample=Image.BICUBIC)
    paste_center(c, im, W / 2, 1060, *pop(t - 0.05))
    paste_center(c, E_US.resize((150, 150)), W / 2 + 300, 1260, *pop(t - 0.3))
    if t > 0.5:
        paste_center(c, stamp("500K UNITS", 90, (255, 245, 220), -8), W / 2 - 220, 1290, *pop(t - 0.5, 0.15))


def s_maomao(c, t, g):
    c.paste(GREEN_BG); grid_bg(c, g, (200, 255, 210), 22)
    punch(c, "mm1", "MAOMAO", 600, 180, t, color=WHITE, stroke=14)
    label(c, "THE APOTHECARY DIARIES", 770, 56, GOLD, t - 0.05)
    floaty(c, E_HERB.resize((240, 240)), W / 2 - 170, 1110, g, 2, t - 0.1, 10)
    floaty(c, E_PILL.resize((200, 200)), W / 2 + 170, 1100, g, 3, t - 0.2, 10)


def s_himself(c, t, g):
    c.paste(ROSE_BG); sparkle(c, g, 124, 50, (255, 210, 230))
    punch(c, "hs1", "ALL BY", 600, 150, t, color=WHITE, stroke=12)
    punch(c, "hs2", "HIMSELF", 760, 170, t - 0.05, color=GOLD, stroke=12)
    floaty(c, E_ART.resize((300, 300)), W / 2, 1110, g, 4, t - 0.1, 10)


def s_cover(c, t, g):
    c.paste(SKY_BG); sparkle(c, g, 125, 40, (210, 240, 255))
    label(c, "HIS COVER ART FOR", 570, 60, GOLD, t)
    paste_center(c, card("NEW THEME SONG", "HARU GA TOMORI", (200, 70, 110), "\"SPRING LIGHTS UP\""), W / 2, 980, *pop(t - 0.05))


def s_movie(c, t, g):
    c.paste(TEAL_BG); spotlights(c, g, ((200, 255, 240), (255, 200, 230), (255, 255, 200)))
    punch(c, "mv1", "1ST MOVIE", 600, 170, t, color=WHITE, stroke=12)
    label(c, "OF THE FRANCHISE", 760, 56, GOLD, t - 0.05)
    floaty(c, E_FILM.resize((300, 300)), W / 2, 1110, g, 5, t - 0.1, 10)


def s_dates(c, t, g):
    c.paste(NIGHT_BG); grid_bg(c, g, (255, 220, 140), 25)
    punch(c, "dt1", "1 DAY BEFORE", 590, 112, t, color=GOLD, stroke=12)
    paste_center(c, calendar("ART: DEC", "10", (200, 70, 110)).resize((400, 400)), W / 2 - 230, 1000, *pop(t - 0.05))
    paste_center(c, calendar("FILM: DEC", "11", RED).resize((400, 400)), W / 2 + 230, 1000, *pop(t - 0.35))


def s_japan(c, t, g):
    c.paste(MAGENTA_BG); sparkle(c, g, 126, 40, (255, 200, 240))
    punch(c, "jp1", "IN CINEMAS", 600, 150, t, color=WHITE, stroke=12)
    punch(c, "jp2", "IN JAPAN", 760, 150, t - 0.05, color=GOLD, stroke=12)
    paste_center(c, E_TICKET.resize((260, 260)), W / 2 - 160, 1110 + 6 * math.sin(g * 3), *pop(t - 0.1))
    paste_center(c, E_JP.resize((220, 220)), W / 2 + 180, 1110, *pop(t - 0.25))


def s_fans(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, (150, 190, 255), 26)
    punch(c, "fn1", "FANS SPOTTED IT", 600, 100, t, color=WHITE, stroke=12)
    floaty(c, E_EYES.resize((320, 320)), W / 2, 1090, g, 6, t - 0.1, 12)


def s_coat(c, t, g):
    c.paste(TEAL_BG); sparkle(c, g, 127, 50, (220, 255, 245))
    punch(c, "ct1", "JINSHI'S COAT?", 600, 104, t, color=GOLD, stroke=12)
    floaty(c, E_COAT.resize((380, 380)), W / 2, 1090, g, 7, t - 0.1, 10)
    floaty(c, E_THINK.resize((150, 150)), W / 2 + 330, 1260, g, 8, t - 0.3, 8)


def s_ship(c, t, g):
    c.paste(ROSE_BG); grid_bg(c, g, (255, 190, 210), 22)
    punch(c, "sh1", "SHIPPERS:", 600, 140, t, color=WHITE, stroke=12)
    punch(c, "sh2", "LOCKED IN", 760, 150, t - 0.05, color=GOLD, stroke=12)
    paste_center(c, E_SHIP.resize((260, 260)), W / 2 - 150, 1110 + 10 * math.sin(g * 4), *pop(t - 0.1))
    floaty(c, E_HEART.resize((200, 200)), W / 2 + 190, 1080, g, 9, t - 0.25, 10)


def s_outnow(c, t, g):
    c.paste(ORANGE_BG); sparkle(c, g, 128, 50, (255, 220, 170))
    punch(c, "on1", "SONG: OUT NOW", 600, 108, t, color=WHITE, stroke=12)
    im = disc((200, 70, 110)).rotate(-g * 90, resample=Image.BICUBIC)
    paste_center(c, im, W / 2, 1070, *pop(t - 0.05))
    floaty(c, E_NOTE.resize((150, 150)), W / 2 + 300, 900, g, 10, t - 0.2, 10)


def s_us(c, t, g):
    c.paste(SKY_BG); grid_bg(c, g, (200, 230, 255), 25)
    label(c, "US + CANADA CINEMAS", 570, 60, GOLD, t)
    paste_center(c, calendar("MARCH 2027", "26", CR), W / 2, 960, *pop(t - 0.05))
    floaty(c, E_US.resize((150, 150)), W / 2 + 380, 1300, g, 11, t - 0.2, 8)


def s_q(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 129, 60, (255, 240, 170))
    punch(c, "q1", "SINGER", 600, 150, t, color=WHITE, stroke=12)
    punch(c, "q2", "+ ARTIST", 760, 150, t - 0.05, color=GOLD, stroke=12)
    paste_center(c, E_MIC.resize((220, 220)), W / 2 - 170, 1100, *pop(t - 0.1))
    paste_center(c, E_ART.resize((220, 220)), W / 2 + 170, 1100 + 8 * math.sin(g * 3), *pop(t - 0.25))
    if t > 1.2:
        paste_center(c, stamp("WATCH IT?", 100, (255, 245, 220), 6), W / 2, 1300, *pop(t - 1.2, 0.15))


def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun42", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


B = [0.0, at(0, 4), ST[1], at(1, 3), at(1, 6), ST[2], at(2, 3), ST[3], at(3, 3), ST[4], at(4, 2), ST[5], at(5, 2),
     at(5, 5), ST[6], at(6, 3), ST[7], ST[8], DUR + 0.1]
FNS = [s_hook, s_draw, punch_in(s_kick), s_first, s_gold, s_maomao, punch_in(s_himself), s_cover, s_movie, s_dates,
       s_japan, s_fans, punch_in(s_coat), s_ship, s_outnow, s_us, s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (at(0, 4) + 0.05, ST[1] - 0.1, "c1", "CHAINSAW MAN OPENING, 2022", None),
    (at(1, 6) + 0.05, ST[2] - 0.1, "c2", "RIAA GOLD, OCT 2023", None),
    (at(2, 3) + 0.05, ST[3] - 0.1, "c3", "HIS OWN ILLUSTRATION", None),
    (at(3, 3) + 0.05, ST[4] - 0.1, "c4", "THE LATE LADY'S TREASURE", None),
    (ST[4] + 0.05, at(4, 2) - 0.1, "c5", "COVER REVEALED DEC 10", None),
    (at(5, 2) + 0.05, at(5, 5) - 0.1, "c6", "FANS' READ OF THE ART", None),
    (at(6, 3) + 0.05, ST[7] - 0.1, "c7", "VIA CRUNCHYROLL", None),
]
r.TEASE = (ST[1], ST[2], "WHO DID HE DRAW?")
assert r.TEASE[1] - r.TEASE[0] <= 25
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s042_{s}.png")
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
