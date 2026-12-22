"""Live Lore Short 062 (My Hero Academia: a fifth, all-new movie announced at Jump Festa 2027 on Dec 19 2026, after the
manga ended in Aug 2024, the anime in Dec 2025 and an extra episode in May 2026; creator Kohei Horikoshi is chief
executive producer for the first time; story set at U.A. High as Deku's power fades; no release date.)
Reuses render.py and helper art from render033.
Usage: python3 render062.py OUT.mp4 | python3 render062.py stills t1 t2 ...   (full renders run in 4 parallel chunks)
All visuals drawn in code: a generic faceless caped hero (no character design from the series), curtains, end cards,
books, a TV, a school building, emoji. No anime footage, manga panels, logos, posters or likenesses; names are text.
Music: none. Tease bar on. Opening cut test: 62 mod 4 = 2 -> CONTINUOUS. Voice: bm_george 1.26 (mod 4 = 2).
"""

import json, math, os, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, punch, paste_center, T, gradient
from render033 import (emoji, stamp, pop, punch_in, sparkle, grid_bg, calendar, spotlights, person, book, curtains, glow,
                       DARK, INK_BG, GOLD_BG, NIGHT_BG, TEAL_BG, COBALT_BG, MAGENTA_BG, PINK_BG, STAGE_BG, SUNSET_BG)

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments062.json"))
ST = [s[0] for s in SEG]
SKY_BG = gradient((60, 150, 235), (190, 230, 255))
SOFT_RED = (255, 110, 110)
MINT = (120, 240, 190)
E_WAVE, E_CLAP, E_POP, E_TV, E_BOLT, E_SHAKE, E_TICKET, E_HEART, E_PEN, E_CRY, E_BUS = (
    emoji(ch, 150) for ch in ["👋", "🎬", "🍿", "📺", "⚡", "🤝", "🎟️", "💛", "✍️", "😭", "🚌"])


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


def big(im, s):
    return im.resize((s, int(im.height * s / im.width)), Image.LANCZOS)


def floaty(c, im, x, y, g, k, t, amp=14):
    paste_center(c, im, x + amp * math.sin(g * 3 + k), y + amp * math.cos(g * 2.5 + k * 1.3), *pop(t))


def hero(h=460, suit=(235, 120, 40), cape=(120, 50, 200)):
    """Generic faceless caped hero, original colours; no character from any series."""
    p = person(suit, h)
    im = Image.new("RGBA", (int(p.width * 1.7), h + 20), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cx, w = im.width / 2, p.width
    d.polygon([(cx - w * .34, h * .38), (cx + w * .34, h * .38), (cx + w * .8, h + 10), (cx - w * .8, h + 10)],
              fill=cape + (255,))
    im.alpha_composite(p, (int(cx - w / 2), 0))
    d.ellipse([cx - w * .22, 6, cx + w * .22, 6 + w * .44], fill=(250, 205, 175, 255))
    d.rounded_rectangle([cx - w * .23, 6 + w * .13, cx + w * .23, 6 + w * .24], 8, fill=(40, 30, 70, 255))
    d.polygon([(cx - w * .16, h * .5), (cx + w * .16, h * .5), (cx, h * .68)], fill=GOLD + (255,))
    return im


def end_card(text="THE END", w=620, h=300, col=WHITE, fg=DARK):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 30, fill=col + (255,), outline=GOLD + (255,), width=12)
    tx = r.text_img(text, 130, fill=fg, weight="Black")
    if tx.width > w - 70:
        tx = tx.resize((w - 70, int(tx.height * (w - 70) / tx.width)), Image.LANCZOS)
    im.alpha_composite(tx, ((w - tx.width) // 2, (h - tx.height) // 2))
    return im


def tv(w=700, h=460, scr=(40, 80, 170)):
    im = Image.new("RGBA", (w, h + 50), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h], 34, fill=(18, 18, 26, 255), outline=(120, 120, 140, 255), width=10)
    d.rounded_rectangle([30, 30, w - 31, h - 30], 20, fill=scr + (255,))
    d.rectangle([w * .3, h, w * .7, h + 40], fill=(60, 60, 76, 255))
    return im


def school(c, base=1330):
    d = ImageDraw.Draw(c)
    d.rectangle([0, base, W, H], fill=(70, 130, 80))
    d.rectangle([130, base - 420, 950, base], fill=(240, 232, 215))
    d.rectangle([430, base - 540, 650, base], fill=(225, 212, 190))
    d.polygon([(410, base - 540), (670, base - 540), (540, base - 630)], fill=(170, 70, 60))
    d.ellipse([495, base - 515, 585, base - 425], fill=WHITE, outline=DARK, width=7)
    d.line([(540, base - 470), (540, base - 500)], fill=DARK, width=7)
    d.line([(540, base - 470), (562, base - 460)], fill=DARK, width=7)
    for row in range(3):
        for x in list(range(165, 420, 88)) + list(range(675, 930, 88)):
            d.rectangle([x, base - 385 + row * 125, x + 60, base - 305 + row * 125], fill=(110, 175, 225))
    d.rectangle([485, base - 150, 595, base], fill=(120, 70, 50))


HERO, HERO_S = hero(), hero(400)
END1, END2 = end_card().rotate(7, expand=True, resample=Image.BICUBIC), end_card().rotate(-6, expand=True, resample=Image.BICUBIC)
NEW = end_card("NEW MOVIE", 700, 280, GOLD)
MANGA = book((210, 60, 70), 300, 400)
CREATOR, DIRECTOR = person((70, 110, 220), 430), person((220, 90, 70), 430)
for im_ in (CREATOR, DIRECTOR):
    w_ = im_.width
    ImageDraw.Draw(im_).ellipse([w_ * .28, 6, w_ * .72, 6 + w_ * .44], fill=(250, 205, 175, 255))


def s_open(c, t, g):
    """CONTINUOUS opening: sentences 1 and 2 share this stage; only words and props change."""
    lt, s1 = t + 0.3, ST[1]
    tmp = Image.new("RGBA", (W, H))
    tmp.paste(STAGE_BG)
    spotlights(tmp, g)
    d = ImageDraw.Draw(tmp)
    d.rectangle([0, 1330, W, H], fill=(70, 34, 24))
    twice, back = at(0, 3), at(0, 4)
    manga = at(1, 3)
    if t < back:
        paste_center(tmp, END1, 390, 840, *pop(lt))
        if t > twice - 0.55:
            paste_center(tmp, END2, 700, 930, *pop(t - twice + 0.55))
        x = 540 + max(0, t - 0.8) * 230  # walks off, waving
        paste_center(tmp, HERO_S, x, 1210 + 10 * abs(math.sin(g * 9)), 0.8)
        paste_center(tmp, E_WAVE, x - 150, 1130 + 16 * math.sin(g * 12), 0.85)
    else:
        l2 = t - back
        x = W / 2 + (W * 0.8) * (1 - ease(l2 / 0.4))
        if t < s1:
            paste_center(tmp, HERO, x, 1110 + 12 * abs(math.sin(g * 10)))
        else:
            paste_center(tmp, HERO, 290, 1110 + 6 * math.sin(g * 4))
            if t < manga:
                paste_center(tmp, big(E_CLAP, 330), 740, 1090, *pop(t - s1 - 0.1))
            else:
                paste_center(tmp, MANGA, 750, 1080, *pop(t - manga))
                if t > at(1, 4):
                    paste_center(tmp, stamp("NOT IN HERE", 74, (255, 235, 90), -10), 750, 1090, *pop(t - at(1, 4), 0.15))
    if t > s1:
        k = 1.0 + 0.05 * ease((t - s1) / 4.5)
        b = tmp.resize((int(W * k), int(H * k)), Image.BILINEAR)
        ox, oy = (b.width - W) // 2, (b.height - H) // 2
        tmp = b.crop((ox, oy, ox + W, oy + H))
    c.paste(tmp)
    if t < back:
        punch(c, "h1", "MY HERO ACADEMIA", 500, 84, lt, color=WHITE, stroke=12)
        if t <= twice - 0.55:
            punch(c, "h2", "ENDED", 620, 124, lt - 0.05, color=SOFT_RED, stroke=12)
        else:
            punch(c, "h2b", "ENDED TWICE", 620, 112, t - twice + 0.55, color=SOFT_RED, stroke=12)
    elif t < s1:
        punch(c, "h3", "NOW IT'S BACK", 510, 112, t - back, color=WHITE, stroke=12)
        punch(c, "h4", "AGAIN?!", 640, 140, t - back - 0.15, color=GOLD, stroke=12)
    elif t < manga:
        punch(c, "o1", "BRAND NEW", 590, 116, t - s1, color=WHITE, stroke=12)
        punch(c, "o2", "MOVIE", 720, 140, t - s1 - 0.3, color=GOLD, stroke=12)
    else:
        punch(c, "o3", "STORY NEVER", 590, 108, t - manga, color=WHITE, stroke=12)
        punch(c, "o4", "IN THE MANGA", 715, 108, t - manga - 0.12, color=GOLD, stroke=12)


def s_first(c, t, g):
    c.paste(COBALT_BG); sparkle(c, g, 61, 30, (190, 210, 255))
    punch(c, "f1", "FIRST TIME", 640, 124, t, color=WHITE, stroke=12)
    punch(c, "f2", "IN 5 MOVIES", 780, 116, t - 0.2, color=GOLD, stroke=12)
    floaty(c, big(E_PEN, 330), W / 2, 1080, g, 1, t - 0.1)


def s_creator(c, t, g):
    c.paste(MAGENTA_BG); spotlights(c, g)
    punch(c, "cr1", "KOHEI HORIKOSHI", 610, 90, t, color=WHITE, stroke=12)
    paste_center(c, CREATOR, W / 2, 980 + 5 * math.sin(g * 4))
    if t > 0.7:
        paste_center(c, end_card("CHIEF EXEC PRODUCER", 760, 190), W / 2, 1240, *pop(t - 0.7))


def tally(c, n, t):
    for i in range(3):
        x = 300 + i * 240
        paste_center(c, big(E_WAVE, 120), x, 1260, alpha=1.0 if i < n - 1 else 0.18)
        if i == n - 1:
            paste_center(c, big(E_WAVE, 150), x, 1260, *pop(t - 0.35))


def s_count(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (255, 170, 190), 18)
    punch(c, "co1", "COUNT THE", 700, 120, t, color=WHITE, stroke=12)
    punch(c, "co2", "GOODBYES", 850, 150, t - 0.15, color=GOLD, stroke=12)
    tally(c, 0, t)


def s_manga(c, t, g):
    c.paste(SUNSET_BG); grid_bg(c, g, (255, 220, 180), 16)
    punch(c, "mg1", "MANGA: 2024", 600, 112, t, color=WHITE, stroke=12)
    for i in range(10):
        lt = t - 0.1 - i * 0.07
        col = [(210, 60, 70), (60, 120, 210), (50, 160, 110), (230, 160, 50), (140, 80, 200)][i % 5]
        paste_center(c, book(col, 78, 330), 160 + i * 84, 930, *pop(lt))
    tally(c, 1, t)


def s_anime(c, t, g):
    c.paste(COBALT_BG); sparkle(c, g, 63, 24, (200, 220, 255))
    punch(c, "an1", "ANIME: DEC 2025", 590, 100, t, color=WHITE, stroke=12)
    paste_center(c, tv(), W / 2, 930)
    paste_center(c, end_card("FINALE", 440, 200), W / 2, 900, *pop(t - 0.25))
    tally(c, 2, t)


def s_may(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (170, 255, 240), 18)
    punch(c, "my1", "MAY 2026:", 570, 104, t, color=WHITE, stroke=12)
    paste_center(c, tv(scr=(20, 120, 110)), W / 2, 930)
    paste_center(c, T("p1", "+1", 260, fill=GOLD, stroke=14), W / 2, 895, *pop(t - 0.3))
    tally(c, 3, t)


def s_tour(c, t, g):
    c.paste(PINK_BG); sparkle(c, g, 64, 36, (255, 230, 250))
    punch(c, "tr1", "FAREWELL", 620, 130, t, color=WHITE, stroke=12)
    punch(c, "tr2", "TOUR", 760, 150, t - 0.12, color=GOLD, stroke=12)
    paste_center(c, big(E_BUS, 380), W + 100 - t * 480, 1100 + 6 * math.sin(g * 14))


def s_school(c, t, g):
    c.paste(SKY_BG); school(c, 1370)
    punch(c, "sc1", "MOVIE 5:", 560, 96, t, color=WHITE, stroke=12)
    punch(c, "sc2", "BACK TO SCHOOL", 670, 90, t - 0.4, color=GOLD, stroke=12)
    paste_center(c, HERO_S, -120 + 420 * ease(t / 1.2), 1210 + 8 * abs(math.sin(g * 9)), 0.75)


def s_power(c, t, g):
    c.paste(NIGHT_BG); sparkle(c, g, 65, 40, MINT)
    fade = max(0.12, 1 - t / 2.0)
    aura = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(aura).ellipse([200, 760, 880, 1360], fill=MINT + (int(110 * fade),))
    from PIL import ImageFilter
    c.alpha_composite(aura.resize((W // 4, H // 4)).filter(ImageFilter.GaussianBlur(18)).resize((W, H)))
    paste_center(c, HERO, W / 2, 1130)
    for i in range(6):
        a = i * math.pi / 3 + g
        paste_center(c, E_BOLT, W / 2 + 330 * math.cos(a), 1060 + 220 * math.sin(a), 0.8, alpha=fade)
    punch(c, "pw1", "DEKU'S POWER", 580, 108, t, color=WHITE, stroke=12)
    punch(c, "pw2", "FADES AWAY", 705, 116, t - 0.4, color=MINT, stroke=12)


def s_why(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 66, 26)
    punch(c, "wy1", "SO WHY", 720, 150, t, color=WHITE, stroke=12)
    punch(c, "wy2", "COME BACK?", 890, 126, t - 0.15, color=GOLD, stroke=12)


def s_ask(c, t, g):
    c.paste(COBALT_BG); spotlights(c, g, ((120, 160, 255), (255, 255, 255), (255, 200, 120)))
    paste_center(c, DIRECTOR, 270, 1080 + 5 * math.sin(g * 4)); paste_center(c, CREATOR, 810, 1080 + 5 * math.cos(g * 4))
    paste_center(c, T("dl", "DIRECTOR", 44, fill=WHITE, stroke=6), 270, 1335)
    paste_center(c, T("cl", "CREATOR", 44, fill=WHITE, stroke=6), 810, 1335)
    if t > at(7, 4) - at(7, 2):
        punch(c, "as1", "ONE MORE", 560, 124, t - (at(7, 4) - at(7, 2)), color=WHITE, stroke=12)
        punch(c, "as2", "TOGETHER?", 690, 124, t - (at(7, 4) - at(7, 2)) - 0.15, color=GOLD, stroke=12)
        floaty(c, big(E_CLAP, 190), W / 2, 1050, g, 1, t - 1.0, 8)
    else:
        punch(c, "as0", "THE DIRECTOR ASKED", 600, 84, t, color=WHITE, stroke=12)


def s_whole(c, t, g):
    c.paste(PINK_BG); sparkle(c, g, 67, 36, (255, 230, 250))
    punch(c, "wh1", "WHOLESOME", 590, 126, t, color=WHITE, stroke=12)
    paste_center(c, big(E_SHAKE, 420), W / 2, 960, *pop(t))
    floaty(c, E_HEART, 240, 800, g, 1, t - 0.2); floaty(c, E_HEART, 840, 1160, g, 3, t - 0.3)


def s_date(c, t, g):
    c.paste(INK_BG); sparkle(c, g, 68, 40, WHITE)
    punch(c, "da1", "RELEASE DATE?", 540, 108, t, color=WHITE, stroke=12)
    paste_center(c, calendar("MOVIE 5", "?", (120, 50, 200)), W / 2, 980, *pop(t - 0.05))


def s_q(c, t, g):
    c.paste(STAGE_BG); spotlights(c, g)
    ImageDraw.Draw(c).rectangle([0, 1330, W, H], fill=(70, 34, 24))
    fin = at(9, 2) - ST[9]
    punch(c, "qq1", "ONE MORE = W?", 480, 108, t, color=GOLD, stroke=12)
    if t > fin:
        punch(c, "qq2", "OR STAY FINISHED?", 610, 90, t - fin, color=WHITE, stroke=12)
    paste_center(c, HERO, 300, 1090 + 6 * math.sin(g * 4))
    paste_center(c, big(E_POP, 260), 770, 940, *pop(t - 0.1))
    if t > fin:
        paste_center(c, end_card("THE END", 420, 200), 770, 1200, *pop(t - fin))


def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun62", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


# CONTINUOUS arm (62 mod 4 = 2): no scene boundary at ST[1]; first cut at ST[2].
B = [0.0, ST[2], at(2, 2), ST[3], at(3, 2), ST[4], ST[5], at(5, 3), ST[6], at(6, 3), ST[7], at(7, 2), at(7, 7), ST[8],
     ST[9], ST[10], DUR + 0.1]
FNS = [s_open, s_first, punch_in(s_creator), s_count, punch_in(s_manga), s_anime, s_may, punch_in(s_tour), s_school,
       punch_in(s_power), s_why, s_ask, punch_in(s_whole), s_date, s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (1.0, ST[1] - 0.1, "c1", "THE ANIME GIANT", None),
    (ST[1] + 0.8, ST[2] - 0.1, "c2", "MOVIE NO. 5 IS OFFICIAL", None),
    (at(2, 2) + 0.4, ST[3] - 0.1, "c3", "HE CREATED THE MANGA", None),
    (at(3, 2) + 0.4, ST[4] - 0.1, "c4", "10 YEARS OF MANGA", None),
    (ST[4] + 0.5, ST[5] - 0.1, "c5", "SERIES FINALE", None),
    (ST[5] + 0.4, at(5, 3) - 0.05, "c6", "BONUS EPISODE", None),
    (ST[6] + 0.6, ST[7] - 0.1, "c7", "SET AT U.A. HIGH", None),
    (at(7, 2) + 0.3, ST[8] - 0.1, "c8", "KENJI NAGASAKI DIRECTS", None),
]
r.TEASE = (ST[1], ST[7], "WHY IS IT BACK AGAIN?")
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
            r.frame(float(s)).save(f"stills/s062_{s}.png")
        sys.exit(0)
    if sys.argv[1] == "chunk":
        sys.exit(chunk(sys.argv[2], int(sys.argv[3]), int(sys.argv[4])))
    n, k = int(round(DUR * FPS)), 4
    cuts = [n * i // k for i in range(k + 1)]
    parts = [f"in/part062_{i}.mp4" for i in range(k)]
    procs = [subprocess.Popen([sys.executable, __file__, "chunk", parts[i], str(cuts[i]), str(cuts[i + 1])]) for i in range(k)]
    assert all([p.wait() == 0 for p in procs]), "a chunk failed"
    open("in/parts062.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
    os.makedirs(os.path.dirname(sys.argv[1]) or ".", exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", "in/parts062.txt", "-i", AUDIO, "-map", "0:v",
                    "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
                    "-movflags", "+faststart", sys.argv[1]], check=True)
    for p in parts + ["in/parts062.txt"]:
        os.remove(p)
