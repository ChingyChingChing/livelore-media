"""Live Lore Short 067 (Madonna's shelved Universal biopic becomes a fake movie inside Apple TV's The Studio season 2; writers
Seth Rogen and Evan Goldberg wrote it before talking to her; she plays herself, Julia Garner plays Madonna in the fake film.)
Reuses render.py and helper art from render033.
Usage: python3 render067.py OUT.mp4 | python3 render067.py stills t1 t2 ...   (full renders run in 4 parallel chunks)
All visuals drawn in code: faceless figures, clapperboard, film reel, TV set, checklist, emoji. No show footage, trailer stills,
posters, logos or likenesses; names are text. Music: none. Tease bar on. Opening: CONTINUOUS. Ending: RECAP arm (67 mod 4 = 3).
Voice: bm_george 1.26 (mod 4 = 3).
"""

import json, math, os, random, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw, ImageFilter
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, punch, paste_center, T, gradient
from render033 import (emoji, stamp, pop, punch_in, sparkle, grid_bg, calendar, spotlights, person, book, curtains, glow,
                       DARK, INK_BG, GOLD_BG, NIGHT_BG, TEAL_BG, COBALT_BG, MAGENTA_BG, PINK_BG, STAGE_BG, SUNSET_BG)

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments067.json"))
ST = [s[0] for s in SEG]
RED_BG = gradient((150, 28, 40), (24, 4, 10))
GREEN_BG = gradient((16, 96, 66), (2, 14, 10))
DUSK = gradient((18, 26, 70), (70, 60, 120))
SOFT_RED = (255, 110, 110)
E_CLAP, E_MIC, E_TV, E_MONEY, E_SLAP, E_BOOM, E_CROWN, E_MEMO, E_CHAIR, E_FILM, E_PHONE, E_STAR, E_POP = (
    emoji(ch, 150) for ch in ["🎬", "🎤", "📺", "💸", "✋", "💥", "👑", "📝", "🪑", "🎞️", "📵", "🌟", "🍿"])


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


def big(im, s):
    return im.resize((s, int(im.height * s / im.width)), Image.LANCZOS)


def floaty(c, im, x, y, g, k, t, amp=14):
    paste_center(c, im, x + amp * math.sin(g * 3 + k), y + amp * math.cos(g * 2.5 + k * 1.3), *pop(t))


def face(p, skin=(250, 205, 175)):
    w = p.width
    ImageDraw.Draw(p).ellipse([w * .28, 6, w * .72, 6 + w * .44], fill=skin + (255,))
    return p


def bubble(text, w=560, h=230, col=WHITE, fg=DARK):
    im = Image.new("RGBA", (w, h + 60), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h], 50, fill=col + (255,))
    d.polygon([(w * .25, h - 6), (w * .42, h - 6), (w * .24, h + 58)], fill=col + (255,))
    tx = r.text_img(text, 130, fill=fg)
    if tx.width > w - 70:
        tx = tx.resize((w - 70, int(tx.height * (w - 70) / tx.width)), Image.LANCZOS)
    im.alpha_composite(tx, ((w - tx.width) // 2, (h - tx.height) // 2))
    return im


def star(col=(210, 50, 130), h=440, hair=(250, 214, 110)):
    """Generic faceless pop star: plain figure with a blonde bob and a headset mic (no likeness)."""
    p = person(col, h)
    w = p.width
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(out)
    d.rounded_rectangle([w * .22, 0, w * .78, h * .34], int(w * .24), fill=hair + (255,))
    out.alpha_composite(p)
    d.ellipse([w * .28, 6, w * .72, 6 + w * .44], fill=(250, 205, 175, 255))
    d.pieslice([w * .25, 0, w * .75, w * .44], 180, 360, fill=hair + (255,))
    d.line([(w * .74, w * .26), (w * .60, w * .38)], fill=DARK + (255,), width=6)
    d.ellipse([w * .56, w * .35, w * .62, w * .41], fill=DARK + (255,))
    return out


def tvset(w=820, h=560, col=(120, 74, 44)):
    im = Image.new("RGBA", (w, h + 90), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.line([(w * .5, 60), (w * .36, 0)], fill=(200, 200, 210, 255), width=9)
    d.line([(w * .5, 60), (w * .64, 0)], fill=(200, 200, 210, 255), width=9)
    d.rounded_rectangle([0, 50, w - 1, h + 50], 50, fill=col + (255,))
    d.rounded_rectangle([40, 90, w - 40, h + 10], 40, fill=(34, 30, 66, 255), outline=GOLD + (255,), width=8)
    d.rectangle([w * .2, h + 50, w * .26, h + 90], fill=col + (255,))
    d.rectangle([w * .74, h + 50, w * .8, h + 90], fill=col + (255,))
    return im


def slate(l1, l2, w=700, h=500, col=(250, 246, 236)):
    """Generic movie poster/title card, text only."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 26, fill=col + (255,), outline=GOLD + (255,), width=12)
    for s, size, y in ((l1, 120, .16), (l2, 86, .56)):
        tx = r.text_img(s, size, fill=DARK)
        if tx.width > w - 90:
            tx = tx.resize((w - 90, int(tx.height * (w - 90) / tx.width)), Image.LANCZOS)
        im.alpha_composite(tx, ((w - tx.width) // 2, int(h * y)))
    return im


def on_card(st, rot=-7):
    bg = Image.new("RGBA", st.size, (0, 0, 0, 0))
    ImageDraw.Draw(bg).rounded_rectangle([0, 0, bg.width - 1, bg.height - 1], 20, fill=(255, 244, 214, 255))
    bg.alpha_composite(st)
    return bg.rotate(rot, expand=True, resample=Image.BICUBIC)


STAR, STAR2 = star(), star((70, 60, 170))
SETH = face(person((70, 130, 90), 440))
WRITER = face(person((190, 100, 50), 440))
DIRECTOR = face(person((90, 60, 130), 440))
TV = tvset()
POSTER = slate("THE BIOPIC", "HER LIFE STORY")
CANCELLED = on_card(stamp("CANCELLED", 110, (200, 30, 40), 0))
FAKE = on_card(stamp("FAKE", 120, (200, 30, 40), 0), 8)


def s_open(c, t, g):
    """CONTINUOUS opening: sentences 1 and 2 share one stage; props change, slow push-in."""
    lt, s1 = t + 0.3, ST[1]
    tmp = Image.new("RGBA", (W, H))
    tmp.paste(MAGENTA_BG); spotlights(tmp, g); sparkle(tmp, g, 81, 26)
    can, show, before = at(0, 1), at(0, 2), at(1, 2)
    if t < show:
        paste_center(tmp, POSTER, 640, 960 + 6 * math.sin(g * 3))
        paste_center(tmp, STAR, 165, 1190 + 6 * math.sin(g * 5))
        if t > can:
            paste_center(tmp, CANCELLED, 640, 1090, *pop(t - can, 0.15))
        punch(tmp, "h1", "MADONNA'S BIOPIC", 520, 90, lt, color=WHITE, stroke=12)
        if t > can:
            punch(tmp, "h2", "CANCELLED?!", 650, 130, t - can, color=SOFT_RED, stroke=12)
    else:
        paste_center(tmp, TV, W / 2, 1040, *pop(t - show))
        paste_center(tmp, STAR, W / 2, 1040 + 5 * math.sin(g * 5), 0.95 * pop(t - show)[0], pop(t - show)[1])
        if t < s1:
            punch(tmp, "h3", "A COMEDY SHOW", 500, 104, t - show, color=WHITE, stroke=12)
            punch(tmp, "h4", "MADE A FAKE ONE", 620, 94, t - show - 0.3, color=GOLD, stroke=12)
            if t > at(0, 4):
                paste_center(tmp, FAKE, 800, 1240, *pop(t - at(0, 4), 0.15))
        elif t < before:
            punch(tmp, "o1", "THEY WROTE IT...", 620, 98, t - s1, color=WHITE, stroke=12)
            paste_center(tmp, big(E_MEMO, 260), 820, 1200, *pop(t - s1 - 0.2))
        else:
            punch(tmp, "o2", "BEFORE ASKING HER", 620, 84, t - before, color=GOLD, stroke=12)
            paste_center(tmp, big(E_PHONE, 260), 820, 1200, *pop(t - before))
    k = 1.0 + 0.06 * min(1, t / ST[2])
    b = tmp.resize((int(W * k), int(H * k)), Image.BILINEAR)
    ox, oy = (b.width - W) // 2, (b.height - H) // 2
    c.paste(b.crop((ox, oy, ox + W, oy + H)))


def s_yes(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 82, 40); spotlights(c, g)
    punch(c, "y1", "SHE SAID YES!", 600, 124, t, color=WHITE, stroke=12)
    if t > at(2, 2) - ST[2]:
        punch(c, "y2", "AS HERSELF", 735, 110, t - at(2, 2) + ST[2], color=GOLD, stroke=12)
    paste_center(c, STAR, W / 2, 1110 + 9 * abs(math.sin(g * 6)))


def s_slap(c, t, g):
    c.paste(RED_BG); grid_bg(c, g, (255, 190, 190), 20)
    hit = at(2, 6) - at(2, 4)
    paste_center(c, STAR, 300, 1110)
    k = ease((t - hit) / 0.18)
    im = SETH if k <= 0.02 else SETH.rotate(-14 * k, expand=True, resample=Image.BICUBIC)
    paste_center(c, im, 790 + 40 * k, 1110)
    if t < hit:
        punch(c, "sl0", "IN THE TRAILER...", 610, 104, t, color=WHITE, stroke=12)
    else:
        punch(c, "sl1", "SHE SLAPS", 580, 128, t - hit, color=WHITE, stroke=12)
        punch(c, "sl2", "SETH ROGEN!", 715, 122, t - hit - 0.2, color=GOLD, stroke=12)
        paste_center(c, big(E_BOOM, 260), 650, 930, *pop(t - hit, 0.12))
    paste_center(c, big(E_SLAP, 170), 420 + 200 * k, 960)


def s_garner(c, t, g):
    c.paste(COBALT_BG); spotlights(c, g)
    punch(c, "ga0", "THE REAL MOVIE:", 580, 92, t, color=WHITE, stroke=12)
    j = at(3, 1) - ST[3]
    if t > j:
        punch(c, "ga1", "JULIA GARNER", 700, 116, t - j, color=GOLD, stroke=12)
    paste_center(c, STAR2, 400, 1100 + 6 * math.sin(g * 5))
    paste_center(c, big(E_CLAP, 280), 750, 1100, *pop(t - 0.15))


def s_money(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (200, 210, 255), 16)
    m = at(3, 5) - at(3, 3)
    punch(c, "mo1", "WHY IT DIED:", 600, 116, t, color=WHITE, stroke=12)
    if t > m:
        punch(c, "mo2", "MONEY", 745, 170, t - m, color=SOFT_RED, stroke=12)
    for i in range(6):
        y = 840 + (g * 170 + i * 97) % 480
        paste_center(c, big(E_MONEY, 130), 160 + i * 152, y, alpha=min(1, (1320 - y) / 120))


def s_life(c, t, g):
    c.paste(NIGHT_BG); sparkle(c, g, 84, 40); spotlights(c, g)
    paste_center(c, STAR, 270, 1130 + 5 * math.sin(g * 4))
    q = at(4, 1) - ST[4]
    if t > q:
        paste_center(c, bubble("A HUGE LIFE", 620, 240), 690, 830, *pop(t - q))
    punch(c, "li1", "MADONNA SAYS:", 580, 104, t, color=GOLD, stroke=12)


def s_budget(c, t, g):
    c.paste(GREEN_BG); sparkle(c, g, 85, 30)
    d = ImageDraw.Draw(c)
    p = ease(t / 1.1)
    for i in range(6):
        h = (90 + i * 85) * min(1, max(0, p * 6 - i + 0.4))
        if h > 0:
            d.rounded_rectangle([150 + i * 133, 1330 - h, 255 + i * 133, 1330], 16, fill=GOLD if i == 5 else (70, 180, 120))
    punch(c, "bu1", "HUGE LIFE =", 560, 110, t, color=WHITE, stroke=12)
    punch(c, "bu2", "BIG BUDGET", 690, 126, t - 0.35, color=GOLD, stroke=12)


def s_iconic(c, t, g):
    c.paste(PINK_BG); sparkle(c, g, 86, 40)
    punch(c, "ic1", "ICONIC", 620, 180, t, color=WHITE, stroke=14)
    floaty(c, big(E_CROWN, 340), W / 2, 1040, g, 1, t)


def s_studio(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (170, 255, 240), 18)
    punch(c, "st1", "THE STUDIO", 580, 134, t, color=WHITE, stroke=12)
    paste_center(c, TV, W / 2, 1040, 0.95)
    paste_center(c, SETH, W / 2, 1035 + 5 * math.sin(g * 5), 0.95)


def s_makes(c, t, g):
    c.paste(SUNSET_BG); spotlights(c, g)
    im = slate("GREENLIT!", "BY A FAKE STUDIO", 740, 460)
    paste_center(c, im, W / 2, 1080, *pop(t))
    punch(c, "mk1", "THEY MAKE IT!", 610, 118, t, color=WHITE, stroke=12)


def s_part(c, t, g):
    c.paste(MAGENTA_BG); curtains(c, g); sparkle(c, g, 88, 40)
    punch(c, "pa1", "JULIA GARNER", 560, 104, t, color=WHITE, stroke=12)
    f = at(5, 7) - at(5, 6)
    if t > f:
        punch(c, "pa2", "GETS THE PART!", 690, 96, t - f, color=GOLD, stroke=12)
    paste_center(c, STAR2, W / 2, 1100 + 10 * abs(math.sin(g * 7)))
    paste_center(c, big(E_STAR, 170), 790, 930, *pop(t - f))


def s_demands(c, t, g):
    c.paste(RED_BG); spotlights(c, g)
    punch(c, "de1", "BUT...", 580, 130, t, color=WHITE, stroke=12)
    punch(c, "de2", "SHE HAD DEMANDS", 715, 98, t - 0.45, color=GOLD, stroke=12)
    paste_center(c, STAR, W / 2, 1110)


def s_rules(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g)
    q, a, b_ = (at(6, x) - at(6, 2) for x in (4, 6, 8))
    if t < q:
        punch(c, "ru1", "WRITERS SAY:", 590, 120, t, color=WHITE, stroke=12)
        paste_center(c, SETH, 330, 1100 + 6 * math.sin(g * 5)); paste_center(c, WRITER, 750, 1100 + 6 * math.cos(g * 5))
        paste_center(c, big(E_MEMO, 190), W / 2, 1060, *pop(t - 0.1))
    else:
        punch(c, "ru2", "SAME RULES", 590, 130, t - q, color=GOLD, stroke=12)
    for x, l, t0, col in ((300, "FAKE MOVIE", a, (255, 226, 236)), (780, "REAL ONE", b_, (226, 240, 255))):
        im = RULES[l]
        paste_center(c, im, x, 1010, *pop(t - t0))


def rules_card(title, col, w=440, h=560):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 26, fill=col + (255,))
    tx = r.text_img(title, 58, fill=DARK)
    if tx.width > w - 50:
        tx = tx.resize((w - 50, int(tx.height * (w - 50) / tx.width)), Image.LANCZOS)
    im.alpha_composite(tx, ((w - tx.width) // 2, 34))
    for k in range(4):
        y = 150 + k * 96
        d.rounded_rectangle([40, y, 96, y + 56], 10, outline=DARK + (255,), width=6)
        d.line([(50, y + 28), (64, y + 44), (90, y + 8)], fill=(30, 160, 80, 255), width=11, joint="curve")
        d.rounded_rectangle([122, y + 16, w - 50 - (k % 2) * 50, y + 38], 10, fill=(150, 150, 170, 255))
    return im


RULES = {"FAKE MOVIE": rules_card("FAKE MOVIE", (255, 226, 236)), "REAL ONE": rules_card("REAL ONE", (226, 240, 255))}


def s_boxes(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 89, 30)
    punch(c, "bx1", "EVEN THE FAKE", 570, 108, t, color=WHITE, stroke=12)
    punch(c, "bx2", "DIRECTOR?!", 700, 130, t - 0.3, color=GOLD, stroke=12)
    paste_center(c, DIRECTOR, 320, 1110 + 4 * math.sin(g * 4))
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([540, 850, 980, 1320], 26, fill=(250, 246, 236))
    for k in range(4):
        y = 885 + k * 105
        d.rounded_rectangle([580, y, 650, y + 70], 12, outline=DARK, width=7)
        d.rounded_rectangle([680, y + 22, 930 - (k % 2) * 50, y + 48], 12, fill=(150, 150, 170))
        if t > 0.8 + k * 0.32:
            d.line([(592, y + 36), (612, y + 58), (646, y + 8)], fill=(30, 160, 80), width=14, joint="curve")


def s_date(c, t, g):
    c.paste(INK_BG); sparkle(c, g, 90, 34)
    punch(c, "dt1", "THE STUDIO S2", 560, 110, t, color=WHITE, stroke=12)
    paste_center(c, calendar("MARCH", "17", (190, 40, 50)), W / 2, 1010, *pop(t))


def s_q(c, t, g):
    c.paste(MAGENTA_BG); spotlights(c, g)
    f = at(8, 2) - ST[8]
    punch(c, "qq1", "REAL MOVIE?", 560, 122, t, color=WHITE, stroke=12)
    if t > f:
        punch(c, "qq2", "OR FAKE ONE?", 700, 122, t - f, color=GOLD, stroke=12)
    paste_center(c, STAR, 330, 1110 + 7 * math.sin(g * 5)); paste_center(c, STAR2, 750, 1110 + 7 * math.cos(g * 5), *pop(t - f + 0.1))


def s_outro(c, t, g):
    c.paste(r.NIGHT); sparkle(c, g, 91, 40)
    punch(c, "fo1", "FULL BREAKDOWN", 680, 96, t, color=WHITE, stroke=12)
    punch(c, "fo2", "SUNDAY'S RECAP", 820, 108, t - 0.5, color=GOLD, stroke=12)
    paste_center(c, big(E_POP, 260), W / 2, 1100, *pop(t - 0.3))
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


# CONTINUOUS opening: sentences 1+2 share s_open, first cut at ST[2].
B = [0.0, ST[2], at(2, 4), ST[3], at(3, 3), ST[4], at(4, 3), at(4, 5), ST[5], at(5, 5), at(5, 6), ST[6], at(6, 2), at(6, 9),
     ST[7], ST[8], ST[9], DUR + 0.1]
FNS = [s_open, s_yes, punch_in(s_slap), s_garner, punch_in(s_money), s_life, s_budget, punch_in(s_iconic), s_studio,
       punch_in(s_makes), s_part, s_demands, s_rules, punch_in(s_boxes), s_date, s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (at(1, 2) + 0.2, ST[2] - 0.1, "c1", "BOLD MOVE", None),
    (at(2, 2) + 0.2, at(2, 4) - 0.05, "c2", "MADONNA AS MADONNA", None),
    (at(3, 1) + 0.2, at(3, 3) - 0.05, "c3", "CAST AS MADONNA", None),
    (at(3, 5) + 0.1, ST[4] - 0.1, "c4", "ACCORDING TO MADONNA", None),
    (at(4, 3) + 0.4, at(4, 5) - 0.05, "c5", "HER WORDS", None),
    (at(5, 2) + 0.1, at(5, 5) - 0.05, "c6", "SETH ROGEN'S COMEDY", None),
    (at(5, 7) + 0.2, ST[6] - 0.1, "c7", "IN THE FAKE MOVIE", None),
    (at(6, 11) + 0.1, ST[7] - 0.1, "c8", "HER CHECKLIST", None),
    (at(7, 1) + 0.2, ST[8] - 0.1, "c9", "ON APPLE TV", None),
]
r.TEASE = (ST[1], ST[6], "WHAT DID SHE DEMAND?")
assert r.TEASE[1] - r.TEASE[0] <= 25, r.TEASE
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58

ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-maxrate", "10M", "-bufsize", "20M", "-pix_fmt", "yuv420p"]


def chunk(path, a, b):
    """Render frames a..b-1 (video only)."""
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", *ENC, "-threads", "1", path], stdin=subprocess.PIPE)
    for i in range(a, b):
        p.stdin.write(r.frame(i / FPS).tobytes())
    p.stdin.close()
    return p.wait()


if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s067_{s}.png")
        sys.exit(0)
    if sys.argv[1] == "chunk":
        sys.exit(chunk(sys.argv[2], int(sys.argv[3]), int(sys.argv[4])))
    n, k = int(round(DUR * FPS)), 4
    cuts = [n * i // k for i in range(k + 1)]
    parts = [f"in/part067_{i}.mp4" for i in range(k)]
    procs = [subprocess.Popen([sys.executable, __file__, "chunk", parts[i], str(cuts[i]), str(cuts[i + 1])]) for i in range(k)]
    assert all([p.wait() == 0 for p in procs]), "a chunk failed"
    open("in/parts067.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
    os.makedirs(os.path.dirname(sys.argv[1]) or ".", exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", "in/parts067.txt", "-i", AUDIO, "-map", "0:v",
                    "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
                    "-movflags", "+faststart", sys.argv[1]], check=True)
    for p in parts + ["in/parts067.txt"]:
        os.remove(p)
