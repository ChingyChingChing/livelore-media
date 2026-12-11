"""Live Lore Short 040 (NBC100: The Live Celebration, Dec 10 2026, Dolby Theatre LA, host Seth Meyers: Seinfeld,
Cheers, The Office, Parks and Rec and Family Ties reunions, but no surviving Friends cast member appeared; the Friends
tribute was Brandi Carlile singing an acoustic I'll Be There for You by a replica Central Perk couch, with photos of the
cast including Matthew Perry on screen; Page Six reports the five stars refused to reunite without Perry; some fans said
it felt like a memorial; last time all six were together: Friends: The Reunion, HBO Max, 2021.)
Reuses render.py and the helper art from render033.py. Usage: python3 render040.py OUT.mp4 [start end]
| python3 render040.py stills t1 t2 ...
All visuals drawn in code: a birthday cake, an orange couch drawn with shapes, cards, a calendar, generic emoji.
No photos, footage, show art, logos or likenesses; names are plain text.
Music: none (strategy.md music test: 40 mod 4 is 0). Tease bar on (house style from Short 034).
Voice: bm_george 1.18 (strategy.md speed test: even Short).
"""

import json, math, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, label, punch, paste_center, T, gradient
from render033 import (emoji, stamp, pop, punch_in, sparkle, grid_bg, spotlights, card, calendar, RED, DARK,
                       INK_BG, GOLD_BG, NIGHT_BG, TEAL_BG, COBALT_BG, MAGENTA_BG, STAGE_BG, NOIR_BG)

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments040.json"))
ST = [s[0] for s in SEG]
CAFE_BG = gradient((120, 70, 30), (14, 6, 2))
PURPLE_BG = gradient((90, 40, 140), (8, 3, 14))
GREEN_BG = gradient((30, 110, 60), (3, 12, 6))
CANDLE_BG = gradient((40, 30, 20), (3, 2, 1))
ORANGE = (230, 120, 40)
(E_CAKE, E_CHAIR, E_MIC, E_GUITAR, E_COFFEE, E_CANDLE, E_STAR, E_FRAME, E_CLIP, E_TREE, E_HANDS, E_THINK, E_HEART,
 E_PARTY) = (emoji(ch, 150) for ch in ["🎂", "🪑", "🎤", "🎸", "☕", "💐", "⭐", "🖼️", "📎", "🌳", "🤝", "🤔", "💔", "🎉"])


def floaty(c, im, x, y, g, k, t, amp=14):
    paste_center(c, im, x + amp * math.sin(g * 3 + k), y + amp * math.cos(g * 2.5 + k * 1.3), *pop(t))


def couch(w=760, h=380):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    dark = (170, 80, 25, 255)
    d.rounded_rectangle([60, 0, w - 60, 200], 50, fill=ORANGE + (255,))           # back
    d.rounded_rectangle([0, 110, 140, 320], 50, fill=dark)                        # left arm
    d.rounded_rectangle([w - 140, 110, w, 320], 50, fill=dark)                    # right arm
    d.rounded_rectangle([100, 170, w - 100, 300], 30, fill=ORANGE + (255,))       # seat
    for x in (w // 3, 2 * w // 3):
        d.line([(x, 180), (x, 290)], fill=dark, width=6)
    for x in (60, w - 90):
        d.rectangle([x, 300, x + 30, h], fill=(60, 30, 10, 255))                  # legs
    return im


# ---------- scenes ----------
def s_hook(c, t, g):
    c.paste(PURPLE_BG); sparkle(c, g, 101, 60, (255, 230, 255))
    lt = t + 0.3  # mute-proof: hook on frame 0
    punch(c, "h1", "NBC TURNED 100", 600, 104, lt, color=GOLD, stroke=12)
    label(c, "SEINFELD + CHEERS SHOWED UP", 740, 46, WHITE, lt)
    floaty(c, E_CAKE.resize((340, 340)), W / 2, 1060, g, 0, lt - 0.1, 10)


def s_noshow(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (255, 140, 140), 22)
    punch(c, "ns1", "0 FRIENDS", 600, 170, t, color=WHITE, stroke=12)
    punch(c, "ns2", "STARS", 770, 140, t - 0.05, color=RED, stroke=12)
    for i in range(3):
        paste_center(c, E_CHAIR.resize((190, 190)), W / 2 + (i - 1) * 260, 1080 + 6 * math.sin(g * 3 + i), *pop(t - 0.1 - i * 0.07))
    if t > 0.5:
        paste_center(c, stamp("NO-SHOW", 100, GOLD, -8), W / 2, 1290, *pop(t - 0.5, 0.15))


def s_tribute(c, t, g):
    c.paste(STAGE_BG); spotlights(c, g)
    label(c, "INSTEAD, THE", 570, 60, GOLD, t)
    punch(c, "tr1", "FRIENDS", 700, 170, t - 0.04, color=WHITE, stroke=12)
    punch(c, "tr2", "TRIBUTE", 870, 140, t - 0.08, color=GOLD, stroke=12)
    floaty(c, E_MIC.resize((260, 260)), W / 2, 1150, g, 1, t - 0.12, 10)


def s_couch(c, t, g):
    c.paste(CAFE_BG); sparkle(c, g, 102, 40, (255, 220, 170))
    punch(c, "co1", "A FAKE COUCH", 590, 120, t, color=WHITE, stroke=12)
    paste_center(c, couch(), W / 2, 960 + 4 * math.sin(g * 3), *pop(t - 0.05))
    paste_center(c, E_COFFEE.resize((160, 160)), W / 2 + 330, 1230, *pop(t - 0.2))
    paste_center(c, E_GUITAR.resize((200, 200)).rotate(-15, resample=Image.BICUBIC, expand=True), W / 2 - 330, 1220, *pop(t - 0.25))


def s_memorial(c, t, g):
    c.paste(CANDLE_BG)
    punch(c, "me1", "FELT LIKE", 600, 120, t, color=WHITE, stroke=12)
    punch(c, "me2", "A MEMORIAL", 750, 130, t - 0.05, color=GOLD, stroke=12)
    for i in range(3):
        paste_center(c, E_CANDLE.resize((170, 170)), W / 2 + (i - 1) * 240, 1100 + 5 * math.sin(g * 6 + i * 2), *pop(t - 0.1 - i * 0.06))
    label(c, "SOME FANS SAID", 1290, 50, WHITE, t - 0.3)


def s_refused(c, t, g):
    c.paste(NOIR_BG); grid_bg(c, g, (210, 170, 255), 22)
    punch(c, "rf1", "5 STARS", 600, 170, t, color=WHITE, stroke=12)
    for i in range(5):
        paste_center(c, E_STAR.resize((130, 130)), W / 2 + (i - 2) * 170, 820, *pop(t - 0.05 - i * 0.05))
    if t > 0.35:
        paste_center(c, stamp("REFUSED", 150, RED, -8), W / 2, 1110, *pop(t - 0.35, 0.15))


def s_perry(c, t, g):
    c.paste(MAGENTA_BG); sparkle(c, g, 103, 40, (255, 200, 240))
    label(c, "REPORTEDLY: NO REUNION", 570, 58, GOLD, t)
    paste_center(c, card("WITHOUT", "MATTHEW PERRY", (110, 40, 140), "1969 - 2023"), W / 2, 960, *pop(t - 0.05))


def s_brandi(c, t, g):
    c.paste(TEAL_BG); spotlights(c, g, ((200, 255, 240), (150, 220, 255), (255, 255, 200)))
    label(c, "SINGING THE THEME", 570, 60, GOLD, t)
    paste_center(c, card("PERFORMED BY", "BRANDI CARLILE", (20, 110, 120), "ACOUSTIC"), W / 2, 960, *pop(t - 0.05))


def s_photos(c, t, g):
    c.paste(INK_BG); sparkle(c, g, 104, 40)
    punch(c, "ph1", "CAST PHOTOS", 590, 120, t, color=WHITE, stroke=12)
    for i in range(6):
        x = W / 2 + (i % 3 - 1) * 290
        y = 860 + (i // 3) * 270
        paste_center(c, E_FRAME.resize((210, 210)), x, y + 5 * math.sin(g * 3 + i), *pop(t - 0.05 - i * 0.05))
    label(c, "PERRY INCLUDED", 1300, 56, GOLD, t - 0.35)


def s_office(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, (150, 190, 255), 26)
    label(c, "MEANWHILE...", 570, 60, GOLD, t)
    punch(c, "of1", "THE OFFICE", 720, 150, t - 0.04, color=WHITE, stroke=12)
    floaty(c, E_CLIP.resize((280, 280)), W / 2, 1090, g, 2, t - 0.1, 10)


def s_parks(c, t, g):
    c.paste(GREEN_BG); sparkle(c, g, 105, 40, (220, 255, 200))
    punch(c, "pk1", "PARKS AND REC", 620, 120, t, color=WHITE, stroke=12)
    punch(c, "pk2", "REUNITED", 780, 140, t - 0.05, color=GOLD, stroke=12)
    floaty(c, E_TREE.resize((280, 280)), W / 2 - 150, 1110, g, 3, t - 0.1, 10)
    floaty(c, E_PARTY.resize((240, 240)), W / 2 + 170, 1110, g, 4, t - 0.15, 10)


def s_2021(c, t, g):
    c.paste(NIGHT_BG); grid_bg(c, g, (255, 220, 140), 25)
    label(c, "ALL 6 TOGETHER, LAST TIME", 570, 56, GOLD, t)
    paste_center(c, calendar("REUNION", "2021"), W / 2, 960, *pop(t - 0.05))


def s_six(c, t, g):
    c.paste(CAFE_BG); sparkle(c, g, 106, 40, (255, 220, 170))
    punch(c, "sx1", "6 FRIENDS", 600, 160, t, color=WHITE, stroke=12)
    for i in range(6):
        x = W / 2 + (i % 3 - 1) * 260
        y = 900 + (i // 3) * 240
        paste_center(c, E_COFFEE.resize((170, 170)), x, y + 5 * math.sin(g * 4 + i), *pop(t - 0.05 - i * 0.05))


def s_loyal(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 107, 60, (255, 240, 170))
    punch(c, "ly1", "LOYALTY", 640, 190, t, color=WHITE, stroke=14)
    punch(c, "ly2", "HITS DIFFERENT", 820, 100, t - 0.06, color=GOLD, stroke=12)
    floaty(c, E_HANDS.resize((300, 300)), W / 2, 1120, g, 5, t - 0.12, 12)


def s_q(c, t, g):
    c.paste(PURPLE_BG); sparkle(c, g, 108, 50)
    punch(c, "q1", "RIGHT CALL?", 620, 140, t, color=GOLD, stroke=12)
    floaty(c, E_THINK.resize((300, 300)), W / 2, 1060, g, 6, t - 0.1, 10)


def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun40", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


B = [0.0, at(0, 4), ST[1], at(1, 3), ST[2], ST[3], at(3, 3), ST[4], at(4, 3), ST[5], at(5, 3), ST[6], at(6, 2), ST[7],
     ST[8], ST[9], DUR + 0.1]
FNS = [s_hook, s_noshow, punch_in(s_tribute), s_couch, s_memorial, s_refused, s_perry, s_brandi, s_photos,
       punch_in(s_office), s_parks, s_2021, s_six, punch_in(s_loyal), s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (at(0, 4) + 0.05, ST[1] - 0.1, "c1", "NBC100: THE LIVE CELEBRATION", None),
    (at(1, 3) + 0.05, ST[2] - 0.1, "c2", "BRANDI CARLILE, ACOUSTIC THEME", None),
    (ST[2] + 0.05, ST[3] - 0.1, "c3", "FAN REACTIONS ONLINE", None),
    (at(3, 2) + 0.05, ST[4] - 0.1, "c4", "REPORTEDLY, PER PAGE SIX", None),
    (at(4, 2) + 0.05, ST[5] - 0.1, "c5", "DEC 10, DOLBY THEATRE, LA", None),
    (at(5, 3) + 0.05, ST[6] - 0.1, "c6", "PLUS CHEERS + FAMILY TIES", None),
    (at(6, 2) + 0.05, ST[7] - 0.1, "c7", "FRIENDS: THE REUNION, HBO MAX", None),
]
r.TEASE = (ST[1], ST[3], "WHY DID THEY SKIP IT?")
assert r.TEASE[1] - r.TEASE[0] <= 25
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s040_{s}.png")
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
