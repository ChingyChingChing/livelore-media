"""Live Lore Short 068 (Disney's Oswald: first trailer Dec 25 2026 for the Disney+ show; Disney lost the rabbit in 1928, made
Mickey, and got him back in 2006 in the deal that let sportscaster Al Michaels move to NBC.)
Reuses render.py and helper art from render033.
Usage: python3 render068.py OUT.mp4 | python3 render068.py stills t1 t2 ...   (full renders run in 4 parallel chunks)
All visuals drawn in code: a generic cream cartoon rabbit (own design, not Disney's), faceless figures, signs, emoji. No show
footage, trailer stills, posters, logos or likenesses; names are text. Music: none. Tease bar on. Opening: CONTINUOUS.
Ending: RECAP arm (68 mod 4 = 0). Voice: bm_george 1.18 (mod 4 = 0).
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
SEG = json.load(open("segments068.json"))
ST = [s[0] for s in SEG]
RED_BG = gradient((150, 28, 40), (24, 4, 10))
GREEN_BG = gradient((16, 96, 66), (2, 14, 10))
DUSK = gradient((18, 26, 70), (70, 60, 120))
SOFT_RED = (255, 110, 110)
E_CLAP, E_MIC, E_MOUSE, E_SWAP, E_SAD, E_CROWN, E_POP, E_BRAIN, E_SHAKE = (
    emoji(ch, 170) for ch in ["🎬", "🎙️", "🐭", "🔄", "💔", "👑", "🍿", "🧠", "🤝"])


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


def rabbit(h=560, fur=(248, 232, 206), inner=(240, 150, 160), tie=(214, 40, 60), sad=False):
    """Own-design cartoon rabbit: cream fur, tall ears, red bow tie."""
    s = h / 560
    im = Image.new("RGBA", (int(400 * s), h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    e = lambda b, c: d.ellipse([v * s for v in b], fill=c + (255,))
    for x, f in ((92, 1), (228, -1)):
        ear = Image.new("RGBA", (int(100 * s), int(250 * s)), (0, 0, 0, 0))
        q = ImageDraw.Draw(ear)
        q.ellipse([8 * s, 4 * s, 88 * s, 244 * s], fill=fur + (255,))
        q.ellipse([28 * s, 34 * s, 68 * s, 214 * s], fill=inner + (255,))
        ear = ear.rotate(f * (34 if sad else 9), expand=True, resample=Image.BICUBIC)
        im.alpha_composite(ear, (max(0, int((x - (54 if sad and f == 1 else 12)) * s)), 0 if not sad else int(20 * s)))
    e((110, 360, 290, 556), fur); e((140, 400, 260, 550), WHITE)
    e((50, 400, 140, 470), fur); e((260, 400, 350, 470), fur)
    e((80, 180, 320, 400), fur)
    for x in (140, 214):
        e((x, 235, x + 46, 305), WHITE); e((x + 14, 255, x + 38, 297), DARK)
    e((182, 305, 218, 331), inner)
    box = [160 * s, 325 * s, 240 * s, 375 * s]
    if sad:
        d.arc([box[0], box[1] + 20 * s, box[2], box[3] + 20 * s], 200, 340, fill=DARK + (255,), width=int(7 * s))
    else:
        d.arc(box, 15, 165, fill=DARK + (255,), width=int(7 * s))
    d.polygon([(200 * s, 412 * s), (135 * s, 380 * s), (135 * s, 444 * s)], fill=tie + (255,))
    d.polygon([(200 * s, 412 * s), (265 * s, 380 * s), (265 * s, 444 * s)], fill=tie + (255,))
    e((184, 396, 216, 428), (255, 90, 100))
    return im


def host(h=520):
    """Generic faceless sports commentator: suit, tie, headset."""
    p = face(person((40, 70, 130), h))
    w = p.width
    d = ImageDraw.Draw(p)
    d.polygon([(w * .5, h * .40), (w * .42, h * .46), (w * .5, h * .72), (w * .58, h * .46)], fill=(220, 50, 60, 255))
    d.arc([w * .26, 2, w * .74, w * .48], 180, 360, fill=DARK + (255,), width=14)
    for x in (.24, .68):
        d.rounded_rectangle([w * x, w * .17, w * (x + .09), w * .35], 9, fill=DARK + (255,))
    d.line([(w * .74, w * .33), (w * .58, w * .42)], fill=DARK + (255,), width=8)
    return p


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


def on_card(st, rot=-7):
    bg = Image.new("RGBA", st.size, (0, 0, 0, 0))
    ImageDraw.Draw(bg).rounded_rectangle([0, 0, bg.width - 1, bg.height - 1], 20, fill=(255, 244, 214, 255))
    bg.alpha_composite(st)
    return bg.rotate(rot, expand=True, resample=Image.BICUBIC)


def sign(text, col, w=420, h=150):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle([0, 0, w - 1, h - 1], 30, fill=col + (255,), outline=WHITE + (255,), width=8)
    tx = r.text_img(text, 84, fill=WHITE)
    if tx.width > w - 60:
        tx = tx.resize((w - 60, int(tx.height * (w - 60) / tx.width)), Image.LANCZOS)
    im.alpha_composite(tx, ((w - tx.width) // 2, (h - tx.height) // 2))
    return im


RAB, RABS, SAD = rabbit(), rabbit(430), rabbit(560, sad=True)
OLD = Image.merge("RGBA", [*[RAB.convert("L")] * 3, RAB.getchannel("A")])
HOST, HOSTS = host(), host(430)
WALT = face(person((120, 90, 60), 440))
TV = tvset()
S_DIS, S_NBC, S_UNI = sign("DISNEY", (40, 80, 190)), sign("NBC", (120, 50, 160)), sign("UNIVERSAL", (30, 120, 90), 520)
LOST = on_card(stamp("LOST", 130, (200, 30, 40), 0))


def s_open(c, t, g):
    """CONTINUOUS opening: sentences 1 and 2 share one stage; props change, slow push-in."""
    lt, s1 = t + 0.3, ST[1]
    tmp = Image.new("RGBA", (W, H))
    tmp.paste(COBALT_BG); spotlights(tmp, g); sparkle(tmp, g, 81, 26)
    lost, trade, back, tr = at(0, 2), at(0, 5), at(0, 7), at(1, 1)
    if t < trade:
        paste_center(tmp, SAD if t > lost else RAB, W / 2, 1050 + 8 * math.sin(g * 5))
        if t > lost:
            paste_center(tmp, LOST, 760, 1230, *pop(t - lost, 0.15))
        punch(tmp, "h1", "BEFORE MICKEY...", 530, 104, lt, color=WHITE, stroke=12)
        if t > lost:
            punch(tmp, "h2", "DISNEY LOST HIM", 660, 104, t - lost, color=GOLD, stroke=12)
    elif t < s1:
        k = ease((t - trade) / 0.6)
        paste_center(tmp, HOST, 60 + 230 * k, 1070 + 5 * math.sin(g * 6))
        paste_center(tmp, RAB, W - 60 - 230 * k, 1050 + 5 * math.cos(g * 6))
        paste_center(tmp, big(E_SWAP, 190), W / 2, 960, *pop(t - trade - 0.15))
        punch(tmp, "h3", "THEN TRADED", 530, 110, t - trade, color=WHITE, stroke=12)
        punch(tmp, "h4", "A HUMAN?!", 670, 144, t - at(0, 6), color=GOLD, stroke=12)
    else:
        paste_center(tmp, TV, W / 2, 1050, *pop(t - s1))
        paste_center(tmp, RABS, W / 2, 1050 + 8 * abs(math.sin(g * 6)), 0.98)
        punch(tmp, "o1", "HIS OWN SHOW", 610, 104, t - s1, color=WHITE, stroke=12)
        if t > tr:
            punch(tmp, "o2", "TRAILER'S OUT!", 725, 104, t - tr, color=GOLD, stroke=12)
    k = 1.0 + 0.06 * min(1, t / ST[2])
    b = tmp.resize((int(W * k), int(H * k)), Image.BILINEAR)
    ox, oy = (b.width - W) // 2, (b.height - H) // 2
    c.paste(b.crop((ox, oy, ox + W, oy + H)))


def s_name(c, t, g):
    c.paste(SUNSET_BG); sparkle(c, g, 82, 40); spotlights(c, g)
    punch(c, "n1", "A RABBIT NAMED", 570, 100, t, color=WHITE, stroke=12)
    j = at(2, 1) - ST[2]
    if t > j:
        punch(c, "n2", "OSWALD", 700, 160, t - j, color=GOLD, stroke=12)
    paste_center(c, RAB, W / 2, 1070 + 12 * abs(math.sin(g * 6)))


def s_why(c, t, g):
    c.paste(RED_BG); grid_bg(c, g, (255, 190, 190), 20)
    m = at(2, 4) - at(2, 2)
    punch(c, "w1", "NO LOST RABBIT...", 570, 92, t, color=WHITE, stroke=12)
    paste_center(c, SAD, 310, 1070)
    if t > m - 0.3:
        punch(c, "w2", "NO MICKEY!", 700, 134, t - m + 0.3, color=GOLD, stroke=12)
        paste_center(c, big(E_MOUSE, 400), 750, 1080, *pop(t - m + 0.3))


def s_1927(c, t, g):
    c.paste(r.SEPIA); spotlights(c, g)
    j = at(3, 1) - ST[3]
    punch(c, "y1", "WALT'S STUDIO", 570, 108, t, color=WHITE, stroke=12)
    if t > j:
        punch(c, "y2", "1927", 710, 170, t - j, color=GOLD, stroke=12)
    paste_center(c, WALT, 320, 1100 + 5 * math.sin(g * 4)); paste_center(c, OLD, 740, 1070 + 8 * abs(math.sin(g * 5)))


def s_owned(c, t, g):
    c.paste(GREEN_BG); grid_bg(c, g, (190, 255, 220), 18)
    punch(c, "ow1", "BUT THE OWNER?", 590, 94, t, color=WHITE, stroke=12)
    paste_center(c, S_UNI, W / 2, 740, *pop(t))
    paste_center(c, RAB, W / 2, 1090 + 5 * math.sin(g * 4))


def s_lost(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (200, 210, 255), 16)
    k = ease(t / 1.2)
    punch(c, "lo1", "WALT LOSES HIM", 590, 104, t, color=SOFT_RED, stroke=12)
    paste_center(c, WALT, 250, 1100)
    paste_center(c, SAD, 640 + 190 * k, 1070, alpha=1 - 0.35 * k)
    paste_center(c, big(E_SAD, 190), 500, 860, *pop(t - 0.3))


def s_mouse(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 84, 44); spotlights(c, g)
    punch(c, "mo1", "SO HE MADE A...", 570, 96, t, color=WHITE, stroke=12)
    j = at(4, 3) - at(4, 2)
    if t > j:
        punch(c, "mo2", "MOUSE", 710, 170, t - j, color=GOLD, stroke=12)
        paste_center(c, big(E_MOUSE, 460), W / 2, 1080 + 10 * abs(math.sin(g * 7)), *pop(t - j))


def s_w(c, t, g):
    c.paste(MAGENTA_BG); sparkle(c, g, 85, 44)
    punch(c, "mw", "MASSIVE W", 620, 150, t, color=WHITE, stroke=14)
    floaty(c, big(E_CROWN, 380), W / 2, 1040, g, 1, t)


def s_78(c, t, g):
    c.paste(NIGHT_BG); grid_bg(c, g, (120, 170, 255), 24)
    punch(c, "se1", str(int(1928 + 78 * ease(t / 1.2))), 720, 300, t, color=GOLD, stroke=14)
    paste_center(c, OLD, W / 2, 1090 + 4 * math.sin(g * 4))


def s_wantd(c, t, g):
    c.paste(COBALT_BG); spotlights(c, g)
    punch(c, "wd", "WANTS HIM BACK", 590, 104, t, color=WHITE, stroke=12)
    paste_center(c, S_DIS, 280, 1000, *pop(t)); paste_center(c, RAB, 750, 1070 + 6 * math.sin(g * 5))


def s_wantn(c, t, g):
    c.paste(STAGE_BG); curtains(c, g, (90, 40, 150))
    j, k = at(5, 5) - at(5, 3), at(5, 6) - at(5, 3)
    paste_center(c, S_NBC, W / 2, 600, *pop(t))
    if t > j:
        punch(c, "wn", "AL MICHAELS", 760, 116, t - j, color=GOLD, stroke=12)
    paste_center(c, HOST, W / 2, 1090 + 5 * math.sin(g * 5))
    paste_center(c, big(E_MIC, 200), 800, 1130, *pop(t - k))


def s_deal(c, t, g):
    c.paste(TEAL_BG); spotlights(c, g)
    punch(c, "dl", "DEAL!", 620, 190, t - 0.25, color=WHITE, stroke=14)
    paste_center(c, S_DIS, 270, 860, *pop(t)); paste_center(c, S_NBC, 810, 860, *pop(t))
    paste_center(c, big(E_SHAKE, 340), W / 2, 1140, *pop(t - 0.2))


def s_swap(c, t, g):
    c.paste(INK_BG); d = ImageDraw.Draw(c)
    d.rectangle([0, 0, W // 2, H], fill=(70, 26, 100, 255)); d.rectangle([W // 2, 0, W, H], fill=(20, 48, 130, 255))
    grid_bg(c, g, (255, 255, 255), 14)
    j = at(6, 4) - at(6, 2)
    paste_center(c, S_NBC, 270, 620); paste_center(c, S_DIS, 810, 620)
    a, b = ease(t / 0.5), ease((t - j) / 0.5)
    paste_center(c, HOST, 810 - 540 * a, 1060)
    if t > 0.5:
        punch(c, "sw1", "THE MAN", 760, 84, t - 0.5, color=WHITE, stroke=10) if t < j else None
    if t > j:
        paste_center(c, RAB, 270 + 540 * b, 1050)
        punch(c, "sw2", "THE RABBIT", 760, 100, t - j - 0.3, color=GOLD, stroke=12)


def s_nocap(c, t, g):
    c.paste(PINK_BG); sparkle(c, g, 88, 44)
    punch(c, "nc1", "THIS IS REAL", 590, 118, t, color=WHITE, stroke=12)
    paste_center(c, RAB, W / 2, 1040 + 16 * abs(math.sin(g * 8)), *pop(t))


def s_trivia(c, t, g):
    c.paste(NIGHT_BG); spotlights(c, g); sparkle(c, g, 89, 30)
    j = at(7, 3) - ST[7]
    paste_center(c, HOST, 270, 1090 + 5 * math.sin(g * 5))
    if t > j - 0.9:
        paste_center(c, bubble("TRIVIA ANSWER", 620, 230), 700, 850, *pop(t - j + 0.9))
    punch(c, "tr", "HE CALLED IT", 600, 116, t, color=GOLD, stroke=12)
    paste_center(c, big(E_BRAIN, 230), 760, 1190, *pop(t - 0.3))


def s_date(c, t, g):
    c.paste(COBALT_BG); sparkle(c, g, 90, 34)
    punch(c, "dt1", "OSWALD'S SHOW", 560, 98, t, color=WHITE, stroke=12)
    paste_center(c, calendar("FEBRUARY", "17", (190, 40, 50)), W / 2 - 130, 1010, *pop(t))
    paste_center(c, RABS, 860, 1110 + 8 * abs(math.sin(g * 6)), *pop(t - 0.2))


def s_q(c, t, g):
    c.paste(MAGENTA_BG); spotlights(c, g)
    f, k = at(9, 2) - ST[9], at(9, 3) - ST[9]
    punch(c, "qq1", "WHO WON", 540, 130, t, color=WHITE, stroke=12)
    punch(c, "qq2", "THE TRADE?", 680, 124, t - 0.3, color=GOLD, stroke=12)
    paste_center(c, RABS, 290, 1130 + 7 * math.sin(g * 5)); paste_center(c, HOSTS, 790, 1130 + 7 * math.cos(g * 5))
    paste_center(c, S_DIS, 290, 830, *pop(t - f)); paste_center(c, S_NBC, 790, 830, *pop(t - k))


def s_outro(c, t, g):
    c.paste(r.NIGHT); sparkle(c, g, 91, 40)
    punch(c, "fo1", "FULL BREAKDOWN", 680, 96, t, color=WHITE, stroke=12)
    punch(c, "fo2", "SUNDAY'S RECAP", 820, 108, t - 0.5, color=GOLD, stroke=12)
    paste_center(c, big(E_POP, 260), W / 2, 1100, *pop(t - 0.3))
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


# CONTINUOUS opening: sentences 1+2 share s_open, first cut at ST[2].
B = [0.0, ST[2], at(2, 2), ST[3], at(3, 3), ST[4], at(4, 2), at(4, 5), ST[5], at(5, 1), at(5, 3), ST[6], at(6, 2), at(6, 6),
     ST[7], ST[8], ST[9], ST[10], DUR + 0.1]
FNS = [s_open, s_name, punch_in(s_why), s_1927, punch_in(s_owned), s_lost, punch_in(s_mouse), s_w, s_78, s_wantd, s_wantn,
       punch_in(s_deal), s_swap, punch_in(s_nocap), s_trivia, s_date, s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (at(1, 3), ST[2] - 0.1, "c1", "ON DISNEY+", None),
    (at(2, 1) + 0.2, at(2, 2) - 0.05, "c2", "OLDER THAN MICKEY", None),
    (at(3, 3) + 0.2, ST[4] - 0.1, "c3", "NOT DISNEY!", None),
    (at(4, 0) + 0.2, at(4, 2) - 0.05, "c4", "1928", None),
    (at(5, 0) + 0.5, at(5, 1) - 0.05, "c5", "78 YEARS LATER", None),
    (at(5, 6) + 0.1, ST[6] - 0.1, "c6", "DISNEY'S COMMENTATOR", None),
    (at(6, 1), at(6, 2) - 0.05, "c7", "FEBRUARY 2006", None),
    (at(6, 5) + 0.1, at(6, 6) - 0.05, "c8", "BACK AFTER 78 YEARS", None),
    (at(7, 3), ST[8] - 0.1, "c9", "HIS OWN JOKE", None),
    (at(8, 2) + 0.2, ST[9] - 0.1, "c10", "2027, ON DISNEY+", None),
]
r.TEASE = (ST[1], ST[5], "WHO DID DISNEY TRADE?")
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
            r.frame(float(s)).save(f"stills/s068_{s}.png")
        sys.exit(0)
    if sys.argv[1] == "chunk":
        sys.exit(chunk(sys.argv[2], int(sys.argv[3]), int(sys.argv[4])))
    n, k = int(round(DUR * FPS)), 4
    cuts = [n * i // k for i in range(k + 1)]
    parts = [f"in/part068_{i}.mp4" for i in range(k)]
    procs = [subprocess.Popen([sys.executable, __file__, "chunk", parts[i], str(cuts[i]), str(cuts[i + 1])]) for i in range(k)]
    assert all([p.wait() == 0 for p in procs]), "a chunk failed"
    open("in/parts068.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
    os.makedirs(os.path.dirname(sys.argv[1]) or ".", exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", "in/parts068.txt", "-i", AUDIO, "-map", "0:v",
                    "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
                    "-movflags", "+faststart", sys.argv[1]], check=True)
    for p in parts + ["in/parts068.txt"]:
        os.remove(p)
