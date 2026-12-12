"""Live Lore Short 041 (You Deserve Each Other, Prime Video rom-com starring Penn Badgley and Meghann Fahy, adapted from
Sarah Hogle's 2020 novel: first trailer Dec 9 2026; on Dec 11 Hogle posted that it is "not a true adaptation" and "almost
everything of mine was erased, and I'll never understand why"; reportedly keeps the title and premise; the two stars ran a
fake online feud in June 2025 to promote it ("temu Pedro Pascal"); streams on Prime Video Jan 6 2027.)
Reuses render.py and the helper art from render033.py. Usage: python3 render041.py OUT.mp4 [start end]
| python3 render041.py stills t1 t2 ...
All visuals drawn in code: a book, cards, calendars, stamps, generic emoji. No photos, footage, posters, logos or
likenesses; names are plain text.
Music: lofi (strategy.md music test: 41 mod 4 is 1). Tease bar on (house style from Short 034).
Voice: bm_george 1.26 (strategy.md speed test: odd Short).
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
SEG = json.load(open("segments041.json"))
ST = [s[0] for s in SEG]
ROSE_BG = gradient((170, 50, 90), (16, 4, 10))
PURPLE_BG = gradient((90, 40, 140), (8, 3, 14))
GREEN_BG = gradient((30, 110, 60), (3, 12, 6))
SKY_BG = gradient((30, 120, 190), (3, 10, 22))
PRIME = (20, 150, 230)
(E_BOOK, E_RING, E_BROKEN, E_ERASE, E_PHONE, E_FIGHT, E_CART, E_TV, E_COOK, E_CHURCH, E_CHECK, E_X, E_PEN, E_FLOWER,
 E_THINK) = (emoji(ch, 150) for ch in ["📖", "💍", "💔", "🧽", "💬", "🥊", "🛒", "📺", "🍳", "💒", "✅", "❌", "✍️", "🌺", "🤔"])


def floaty(c, im, x, y, g, k, t, amp=14):
    paste_center(c, im, x + amp * math.sin(g * 3 + k), y + amp * math.cos(g * 2.5 + k * 1.3), *pop(t))


def book(w=620, h=420, faded=0.0):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 20, w, h], 26, fill=(120, 40, 60, 255))
    d.rectangle([20, 0, w // 2 - 6, h - 30], fill=(252, 247, 236, 255))
    d.rectangle([w // 2 + 6, 0, w - 20, h - 30], fill=(252, 247, 236, 255))
    a = int(200 * (1 - faded))
    for i in range(11):
        y = 40 + i * 30
        for x0, x1 in ((50, w // 2 - 36), (w // 2 + 36, w - 50)):
            d.line([(x0, y), (x1 - (i * 37 % 60), y)], fill=(70, 70, 80, a), width=8)
    return im


# ---------- scenes ----------
def s_hook(c, t, g):
    c.paste(ROSE_BG); sparkle(c, g, 111, 60, (255, 220, 235))
    lt = t + 0.3  # mute-proof: hook on frame 0
    punch(c, "h1", "PENN BADGLEY'S", 600, 104, lt, color=GOLD, stroke=12)
    label(c, "NEW ROM-COM, FROM A HIT BOOK", 740, 46, WHITE, lt)
    floaty(c, E_BOOK.resize((300, 300)), W / 2 - 150, 1060, g, 0, lt - 0.1, 10)
    floaty(c, E_RING.resize((240, 240)), W / 2 + 170, 1080, g, 1, lt - 0.15, 10)


def s_upset(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (255, 150, 170), 22)
    punch(c, "up1", "THE AUTHOR", 600, 150, t, color=WHITE, stroke=12)
    punch(c, "up2", "IS UPSET", 770, 150, t - 0.05, color=RED, stroke=12)
    floaty(c, E_BROKEN.resize((300, 300)), W / 2, 1100, g, 2, t - 0.1, 10)


def s_almost(c, t, g):
    c.paste(PURPLE_BG); sparkle(c, g, 112, 40)
    punch(c, "al1", "ALMOST", 600, 150, t, color=WHITE, stroke=12)
    punch(c, "al2", "EVERYTHING", 760, 118, t - 0.05, color=GOLD, stroke=12)
    paste_center(c, book(), W / 2, 1120 + 4 * math.sin(g * 3), *pop(t - 0.1))


def s_erased(c, t, g):
    c.paste(NOIR_BG)
    fade = min(1.0, max(0.0, t / 1.0))
    paste_center(c, book(faded=fade), W / 2, 900, *pop(t))
    x = W / 2 - 250 + 500 * min(1.0, t / 1.0)
    paste_center(c, E_ERASE.resize((200, 200)), x, 820, *pop(t))
    if t > 0.5:
        paste_center(c, stamp("ERASED", 150, RED, -8), W / 2, 1260, *pop(t - 0.5, 0.15))


def s_twodays(c, t, g):
    c.paste(NIGHT_BG); grid_bg(c, g, (255, 220, 140), 25)
    punch(c, "td1", "2 DAYS LATER", 590, 120, t, color=GOLD, stroke=12)
    paste_center(c, calendar("TRAILER", "9", PRIME).resize((400, 400)), W / 2 - 230, 1000, *pop(t - 0.05))
    paste_center(c, calendar("HER POST", "11", RED).resize((400, 400)), W / 2 + 230, 1000, *pop(t - 0.35))


def s_title(c, t, g):
    c.paste(SKY_BG); sparkle(c, g, 113, 40, (210, 240, 255))
    label(c, "THE MOVIE", 570, 60, GOLD, t)
    paste_center(c, card("PRIME VIDEO", "YOU DESERVE EACH OTHER", PRIME, "BASED ON THE 2020 NOVEL"), W / 2, 980, *pop(t - 0.05))


def s_fahy(c, t, g):
    c.paste(TEAL_BG); spotlights(c, g, ((200, 255, 240), (255, 200, 230), (255, 255, 200)))
    label(c, "CO-STARRING", 570, 60, GOLD, t)
    paste_center(c, card("FROM THE WHITE LOTUS", "MEGHANN FAHY", (20, 110, 120), "VS PENN BADGLEY"), W / 2, 960, *pop(t - 0.05))
    floaty(c, E_FLOWER.resize((170, 170)), W / 2 + 380, 1290, g, 3, t - 0.2, 8)


def s_engaged(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 114, 60, (255, 240, 170))
    punch(c, "en1", "ENGAGED", 620, 180, t, color=WHITE, stroke=14)
    floaty(c, E_RING.resize((320, 320)), W / 2, 1080, g, 4, t - 0.1, 12)


def s_calloff(c, t, g):
    c.paste(ROSE_BG); grid_bg(c, g, (255, 190, 210), 22)
    punch(c, "cf1", "CALL IT OFF?", 600, 140, t, color=GOLD, stroke=12)
    paste_center(c, E_CHURCH.resize((300, 300)), W / 2, 1000 + 5 * math.sin(g * 3), *pop(t - 0.05))
    if t > 0.45:
        paste_center(c, stamp("SABOTAGE", 110, RED, 8), W / 2, 1250, *pop(t - 0.45, 0.15))


def s_hogle(c, t, g):
    c.paste(MAGENTA_BG); sparkle(c, g, 115, 40, (255, 200, 240))
    label(c, "THE AUTHOR", 570, 60, GOLD, t)
    paste_center(c, card("NOVELIST", "SARAH HOGLE", (130, 40, 90), "WROTE THE BOOK, 2020"), W / 2, 960, *pop(t - 0.05))
    floaty(c, E_PEN.resize((170, 170)), W / 2 - 380, 1290, g, 5, t - 0.2, 8)


def s_nottrue(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (200, 200, 255), 22)
    punch(c, "nt1", "\"NOT A TRUE", 600, 118, t, color=WHITE, stroke=12)
    punch(c, "nt2", "ADAPTATION\"", 750, 110, t - 0.05, color=GOLD, stroke=12)
    floaty(c, E_THINK.resize((280, 280)), W / 2, 1110, g, 6, t - 0.1, 10)


def s_kept(c, t, g):
    c.paste(GREEN_BG); sparkle(c, g, 116, 40, (220, 255, 200))
    label(c, "REPORTEDLY KEPT:", 570, 60, GOLD, t)
    for i, word in enumerate(["TITLE", "PREMISE"]):
        y = 820 + i * 260
        lt = t - 0.1 - i * 0.3
        paste_center(c, E_CHECK.resize((170, 170)), W / 2 - 300, y, *pop(lt))
        paste_center(c, T(f"kp{i}", word, 130, fill=WHITE), W / 2 + 90, y, *pop(lt))


def s_else(c, t, g):
    c.paste(NOIR_BG)
    punch(c, "el1", "EVERYTHING", 620, 125, t, color=WHITE, stroke=12)
    punch(c, "el2", "ELSE?", 790, 170, t - 0.05, color=RED, stroke=12)
    floaty(c, E_X.resize((300, 300)), W / 2, 1120, g, 7, t - 0.1, 10)


def s_feud(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, (150, 190, 255), 26)
    punch(c, "fd1", "FAKE FEUD", 600, 170, t, color=WHITE, stroke=12)
    paste_center(c, E_PHONE.resize((230, 230)), W / 2 - 250, 1020, *pop(t - 0.05))
    paste_center(c, E_FIGHT.resize((230, 230)), W / 2, 1050 + 8 * math.sin(g * 8), *pop(t - 0.15))
    paste_center(c, E_PHONE.resize((230, 230)), W / 2 + 250, 1020, *pop(t - 0.25))
    label(c, "TO HYPE THE MOVIE", 1290, 54, GOLD, t - 0.35)


def s_temu(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 117, 60, (255, 240, 170))
    punch(c, "tm1", "\"TEMU", 600, 170, t, color=WHITE, stroke=14)
    punch(c, "tm2", "PEDRO PASCAL\"", 780, 98, t - 0.05, color=GOLD, stroke=12)
    floaty(c, E_CART.resize((300, 300)), W / 2, 1120, g, 8, t - 0.1, 12)


def s_stream(c, t, g):
    c.paste(SKY_BG); grid_bg(c, g, (200, 230, 255), 25)
    label(c, "STREAMING ON PRIME VIDEO", 570, 56, GOLD, t)
    paste_center(c, calendar("JANUARY", "6", PRIME), W / 2, 960, *pop(t - 0.05))
    floaty(c, E_TV.resize((170, 170)), W / 2 + 380, 1300, g, 9, t - 0.2, 8)


def s_q(c, t, g):
    c.paste(PURPLE_BG); sparkle(c, g, 118, 50)
    punch(c, "q1", "ALREADY", 600, 140, t, color=WHITE, stroke=12)
    punch(c, "q2", "COOKED?", 760, 170, t - 0.05, color=GOLD, stroke=12)
    floaty(c, E_COOK.resize((300, 300)), W / 2, 1110, g, 10, t - 0.1, 10)


def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun41", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


B = [0.0, at(0, 4), ST[1], at(1, 2), ST[2], ST[3], at(3, 3), ST[4], at(4, 3), ST[5], at(5, 2), ST[6], at(6, 4), ST[7],
     at(7, 5), ST[8], at(8, 3), ST[9], DUR + 0.1]
FNS = [s_hook, s_upset, punch_in(s_almost), s_erased, s_twodays, s_title, s_fahy, punch_in(s_engaged), s_calloff,
       s_hogle, punch_in(s_nottrue), s_kept, s_else, s_feud, punch_in(s_temu), s_stream, s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (at(0, 4) + 0.05, ST[1] - 0.1, "c1", "YOU DESERVE EACH OTHER", None),
    (at(1, 2) + 0.05, ST[2] - 0.1, "c2", "AUTHOR SARAH HOGLE, DEC 11", None),
    (ST[2] + 0.05, ST[3] - 0.1, "c3", "TRAILER OUT DEC 9", None),
    (at(3, 3) + 0.05, ST[4] - 0.1, "c4", "PENN BADGLEY: YOU, GOSSIP GIRL", None),
    (at(4, 3) + 0.05, ST[5] - 0.1, "c5", "PRANKS + SABOTAGE", None),
    (at(5, 2) + 0.05, ST[6] - 0.1, "c6", "HER OWN WORDS, ON SOCIAL MEDIA", None),
    (ST[7] + 0.05, ST[8] - 0.1, "c7", "JUNE 2025, ONLINE", None),
]
r.TEASE = (ST[1], ST[7], "WHAT'S LEFT OF THE BOOK?")
assert r.TEASE[1] - r.TEASE[0] <= 25
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s041_{s}.png")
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
