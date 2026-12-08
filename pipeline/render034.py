"""Live Lore Short 034 (2027 Golden Globe nominations, announced Dec 7 2026: Christopher Nolan's The Odyssey leads with 9,
incl. Best Motion Picture - Drama, Best Director, Matt Damon and Anne Hathaway; Nolan left out of Best Screenplay and Tom
Holland shut out of the acting categories; Nolan is credited on the lyrics of the Best Original Song nominee "When I'm Home"
with James Blake, Ludwig Goransson and Travis Scott (Scott plays a bard; his lines reportedly helped shape the song); the
song is up against Taylor Swift and Jack Antonoff's "I Knew It, I Knew You" from Toy Story 5; ceremony Jan 10 2027.)
Reuses render.py and the helper art from render033.py. Usage: python3 render034.py OUT.mp4 [start end]
| python3 render034.py stills t1 t2 ...
All visuals drawn in code: generic trophies, a script page, music notes, a lyre, a generic ship, waves, name cards, emoji.
No stills, footage, posters, logos or likenesses (no Golden Globes statuette, studio or film marks); names are plain text.
Music: original lofi from music.py (strategy.md music test: 34 mod 4 is 2). Tease bar on (house style from Short 034).
"""

import json, math, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, label, punch, paste_center, T, gradient
import render033 as h  # helper art (module-level scene setup there is overwritten below)
from render033 import (emoji, stamp, pop, card, punch_in, sparkle, glow, grid_bg, waves, paper, calendar, spotlights,
                       person, RED, GREEN, DARK, PAPER, INK_BG, GOLD_BG, NIGHT_BG, TEAL_BG, COBALT_BG, MAGENTA_BG,
                       SEA_BG, STAGE_BG, PINK_BG, NOIR_BG)

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments034.json"))
ST = [s[0] for s in SEG]
PURPLE = (150, 90, 230)
BRONZE_BG = gradient((120, 80, 30), (14, 8, 4))
WINE_BG = gradient((110, 20, 50), (12, 2, 6))
E_NOTE, E_NOTES, E_TROPHY, E_CLAP, E_MIC, E_CHECK, E_X, E_NO, E_FIRE, E_THINK, E_BEAR, E_SHIP, E_SCROLL, E_EYES = (
    emoji(ch, 150) for ch in ["🎵", "🎶", "🏆", "🎬", "🎤", "✅", "❌", "🚫", "🔥", "🤔", "🧸", "⛵", "📜", "👀"])


def lyre(w=420, col=GOLD):
    """Generic ancient lyre: two curved arms, a crossbar and strings."""
    hh = int(w * 1.15)
    im = Image.new("RGBA", (w, hh), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c4 = col + (255,)
    d.arc([0, hh * 0.05, w * 0.6, hh * 0.95], 100, 260, fill=c4, width=26)
    d.arc([w * 0.4, hh * 0.05, w, hh * 0.95], -80, 80, fill=c4, width=26)
    d.rounded_rectangle([w * 0.08, hh * 0.1, w * 0.92, hh * 0.16], 10, fill=c4)
    d.rounded_rectangle([w * 0.22, hh * 0.8, w * 0.78, hh * 0.95], 24, fill=(150, 100, 40, 255))
    for k in range(6):
        x = w * (0.3 + k * 0.08)
        d.line([(x, hh * 0.16), (x, hh * 0.82)], fill=(255, 250, 230, 230), width=5)
    return im


def vs_card(left, right, lcol, rcol, t, cy=900, size=86):
    for i, (txt, col, x) in enumerate(((left, lcol, W * 0.25), (right, rcol, W * 0.75))):
        w_, h_ = 380, 420
        im = Image.new("RGBA", (w_, h_), (0, 0, 0, 0))
        ImageDraw.Draw(im).rounded_rectangle([0, 0, w_, h_], 34, fill=col + (255,))
        lines = txt.split("\n")
        y = (h_ - len(lines) * size * 1.15) / 2
        for ln in lines:
            tx = r.text_img(ln, size, fill=WHITE, weight="Black")
            if tx.width > w_ - 40:
                tx = tx.resize((w_ - 40, int(tx.height * (w_ - 40) / tx.width)))
            im.alpha_composite(tx, ((w_ - tx.width) // 2, int(y)))
            y += size * 1.15
        paste_center(CANVAS[0], im, x, cy, *pop(t - i * 0.12))
    paste_center(CANVAS[0], T("vs", "VS", 100, fill=GOLD, stroke=10), W / 2, cy, *pop(t - 0.25, 0.2))


CANVAS = [None]


def trophy_row(c, t, n=9, cy=1060, size=150):
    per = 5
    for k in range(n):
        row, col = divmod(k, per)
        cnt = per if row == 0 else n - per
        x = W / 2 + (col - (cnt - 1) / 2) * (size + 20)
        a = ease((t - 0.15 - k * 0.07) / 0.15)
        if a > 0:
            paste_center(c, E_TROPHY.resize((size, size)), x, cy + row * (size + 30), scale=0.6 + 0.4 * a, alpha=a)


def check_list(c, t, items, top=600, row=170):
    for i, (txt, ok) in enumerate(items):
        lt = t - i * 0.2
        if lt <= 0:
            continue
        y = top + i * row
        paste_center(c, (E_CHECK if ok else E_X).resize((110, 110)), 170, y, *pop(lt))
        tx = T(("cl", txt), txt, 84, fill=WHITE, weight="Black", stroke=6)
        if tx.width > W - 330:
            tx = tx.resize((W - 330, int(tx.height * (W - 330) / tx.width)))
        c.alpha_composite(tx, (260, int(y - tx.height / 2)))


def name_card(head, name, col, w=880, h=340):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w, h], 36, fill=(250, 246, 238, 255))
    d.rounded_rectangle([0, 0, w, 110], 36, fill=col + (255,))
    d.rectangle([0, 80, w, 110], fill=col + (255,))
    hd = r.text_img(head, 50, fill=WHITE, weight="ExtraBold", spacing=4)
    im.alpha_composite(hd, ((w - hd.width) // 2, (110 - hd.height) // 2 + 2))
    ns = 120
    nm = r.text_img(name, ns, fill=DARK)
    while nm.width > w - 70:
        ns -= 6
        nm = r.text_img(name, ns, fill=DARK)
    im.alpha_composite(nm, ((w - nm.width) // 2, 110 + (h - 110 - nm.height) // 2))
    return im


def eq_bars(c, g, cy=1180, n=15, col=GOLD):
    d = ImageDraw.Draw(c)
    bw = 44
    x0 = W / 2 - n * (bw + 14) / 2
    for k in range(n):
        hh = 40 + 140 * abs(math.sin(g * 5 + k * 0.7)) * (0.6 + 0.4 * math.sin(k))
        x = x0 + k * (bw + 14)
        d.rounded_rectangle([x, cy - hh, x + bw, cy + hh], 18, fill=col + (230,))


# ---------- scenes ----------
def s_hook(c, t, g):
    c.paste(INK_BG); sparkle(c, g, 21, 30)
    lt = t + 0.3  # mute-proof: hook on frame 0
    punch(c, "h1", "NOLAN", 560, 170, lt, color=WHITE, stroke=12)
    paste_center(c, paper([("THE ODYSSEY", 74), (None, 0), ("SCREENPLAY", 64), (None, 0)], title="SCRIPT", w=620, h=560),
                 W / 2, 1010, *pop(lt))
    if lt > 0.5:
        paste_center(c, stamp("NO NOD", 120, RED, -10), W / 2, 1040, *pop(lt - 0.5, 0.15))


def s_song(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 22, 60, (255, 240, 170))
    punch(c, "so1", "A SONG", 480, 190, t, color=GOLD, stroke=14)
    punch(c, "so2", "NOMINATION?!", 650, 110, t - 0.08, color=WHITE, stroke=10)
    for k, (dx, ph) in enumerate(((-260, 0), (0, 1.3), (260, 2.4))):
        paste_center(c, (E_NOTE if k != 1 else E_NOTES).resize((230, 230)), W / 2 + dx,
                     1020 + 30 * math.sin(g * 4 + ph), *pop(t - 0.1 - k * 0.08))


def s_vs(c, t, g):
    CANVAS[0] = c
    c.paste(WINE_BG); spotlights(c, g)
    punch(c, "vsh", "UP AGAINST...", 560, 96, t, color=WHITE, stroke=10)
    vs_card("NOLAN", "TAYLOR\nSWIFT", (40, 60, 140), (200, 60, 130), t, cy=950)


def s_swift(c, t, g):
    c.paste(PINK_BG); sparkle(c, g, 23, 50, (255, 210, 240))
    paste_center(c, E_MIC.resize((300, 300)), W / 2, 1000 + 10 * math.sin(g * 5), *pop(t))
    punch(c, "sw1", "TAYLOR SWIFT", 640, 116, t, color=WHITE, stroke=12)


def s_odyssey(c, t, g):
    c.paste(SEA_BG); waves(c, g, base=1250)
    paste_center(c, E_SHIP.resize((330, 330)), W / 2 + 30 * math.sin(g * 1.5), 1060 + 18 * math.sin(g * 2.5), *pop(t))
    punch(c, "od1", "THE ODYSSEY", 640, 116, t, color=WHITE, stroke=12)
    label(c, "CHRISTOPHER NOLAN", 780, 60, GOLD, t - 0.2)


def s_nine(c, t, g):
    c.paste(BRONZE_BG); sparkle(c, g, 24, 40)
    n = min(9, int(1 + 9 * ease(t / 0.9)))
    paste_center(c, T(("nine", n), str(n), 300, fill=GOLD, stroke=14), W / 2, 680)
    trophy_row(c, t, cy=1000, size=140)


def s_cats(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g)
    check_list(c, t, [("BEST DRAMA", True), ("BEST DIRECTOR", True)], top=760, row=220)


def s_actors(c, t, g):
    c.paste(TEAL_BG); grid_bg(c, g, (150, 255, 240), 30)
    paste_center(c, name_card("BEST ACTOR NOD", "MATT DAMON", (40, 60, 140)), W / 2, 760, *pop(t))
    paste_center(c, name_card("ACTING NOD", "ANNE HATHAWAY", (170, 60, 110)), W / 2, 1140, *pop(t - 0.2))


def s_snub(c, t, g):
    c.paste(NOIR_BG); sparkle(c, g, 25, 20, (200, 180, 255))
    check_list(c, t, [("SCREENPLAY", False)], top=720)
    paste_center(c, E_SCROLL.resize((300, 300)), W / 2, 1050, *pop(t - 0.1))
    if t > 0.45:
        paste_center(c, stamp("SNUBBED", 120, RED, -10), W / 2, 1060, *pop(t - 0.45, 0.15))


def s_holland(c, t, g):
    c.paste(INK_BG); grid_bg(c, g, (255, 120, 120), 25)
    punch(c, "ho1", "TOM HOLLAND", 640, 130, t, color=WHITE, stroke=12)
    paste_center(c, E_NO.resize((300, 300)), W / 2, 980, *pop(t - 0.1))
    label(c, "SHUT OUT", 1210, 90, GOLD, t - 0.25)


def s_title(c, t, g):
    c.paste(NIGHT_BG); eq_bars(c, g, cy=1130)
    punch(c, "ti0", "THE SONG:", 600, 90, t, color=GOLD, stroke=8)
    punch(c, "ti1", "WHEN I'M HOME", 760, 106, t - 0.06, color=WHITE, stroke=12)


def s_credits(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 26, 30)
    names = ["CHRISTOPHER NOLAN", "JAMES BLAKE", "LUDWIG GÖRANSSON", "TRAVIS SCOTT"]
    ImageDraw.Draw(c).rounded_rectangle([90, 540, W - 90, 1300], 36, fill=PAPER + (255,))
    hd = T("crh", "WRITTEN BY", 64, fill=RED, weight="Black", spacing=6)
    paste_center(c, hd, W / 2, 620)
    for i, n in enumerate(names):
        a = ease((t - 0.1 - i * 0.18) / 0.2)
        if a > 0:
            tx = T(("crn", n), n, 80 if i else 72, fill=DARK, weight="Black")
            paste_center(c, tx, W / 2, 770 + i * 140, scale=0.8 + 0.2 * a, alpha=a)


def s_bard(c, t, g):
    c.paste(BRONZE_BG); sparkle(c, g, 27, 30)
    paste_center(c, lyre(380), W / 2, 1000 + 8 * math.sin(g * 3), *pop(t))
    punch(c, "ba1", "TRAVIS SCOTT", 580, 120, t, color=WHITE, stroke=12)
    label(c, "PLAYS A BARD", 720, 72, GOLD, t - 0.2)


def s_lines(c, t, g):
    c.paste(MAGENTA_BG); grid_bg(c, g, (255, 160, 230), 30)
    paste_center(c, E_MIC.resize((240, 240)), W / 2 - 260, 900, *pop(t))
    paste_center(c, T("arr", "→", 200, fill=GOLD, stroke=10), W / 2, 890, *pop(t - 0.15))
    paste_center(c, E_NOTES.resize((240, 240)), W / 2 + 260, 900 + 10 * math.sin(g * 5), *pop(t - 0.3))
    label(c, "HIS LINES  →  THE SONG", 1160, 70, WHITE, t - 0.35)


def s_comp(c, t, g):
    c.paste(STAGE_BG); spotlights(c, g)
    punch(c, "cp1", "BEST ORIGINAL", 600, 110, t, color=WHITE, stroke=10)
    punch(c, "cp2", "SONG", 760, 170, t - 0.08, color=GOLD, stroke=12)
    trophy_row(c, t, n=1, cy=1060, size=280)


def s_vs2(c, t, g):
    CANVAS[0] = c
    c.paste(WINE_BG); sparkle(c, g, 28, 40)
    vs_card("WHEN\nI'M\nHOME", "I KNEW IT,\nI KNEW\nYOU", (40, 60, 140), (200, 60, 130), t, cy=860, size=70)
    for k, (nm, x) in enumerate((("THE ODYSSEY", W * 0.25), ("TOY STORY 5", W * 0.75))):
        paste_center(c, T(("fn", nm), nm, 50, fill=GOLD, weight="Black"), x, 1110, alpha=ease((t - 0.3) / 0.2))


def s_toys(c, t, g):
    c.paste(PINK_BG); grid_bg(c, g, (255, 200, 230), 30)
    paste_center(c, E_BEAR.resize((260, 260)), W / 2, 1090 + 10 * math.sin(g * 4), *pop(t))
    label(c, "THE COMPETITION", 560, 64, WHITE, t)
    punch(c, "ty1", "TAYLOR SWIFT", 700, 116, t, color=WHITE, stroke=10)
    punch(c, "ty2", "+ JACK ANTONOFF", 850, 90, t - 0.08, color=GOLD, stroke=10)


def s_take(c, t, g):
    CANVAS[0] = c
    c.paste(COBALT_BG); grid_bg(c, g)
    punch(c, "tk0", "SONGWRITING BATTLE", 560, 84, t, color=GOLD, stroke=8)
    vs_card("DIRECTOR", "POP\nSTAR", (40, 60, 140), (200, 60, 130), t, cy=950, size=76)


def s_iconic(c, t, g):
    c.paste(GOLD_BG); sparkle(c, g, 29, 60, (255, 240, 170))
    punch(c, "ic1", "LOWKEY", 560, 150, t, color=WHITE, stroke=12)
    punch(c, "ic2", "ICONIC", 740, 190, t - 0.08, color=GOLD, stroke=14)
    paste_center(c, E_FIRE.resize((260, 260)), W / 2, 1060 + 10 * math.sin(g * 6), *pop(t - 0.15))


def s_q(c, t, g):
    CANVAS[0] = c
    c.paste(TEAL_BG); grid_bg(c, g, (150, 255, 240), 30)
    punch(c, "q1", "WHO TAKES IT?", 560, 120, t, color=WHITE, stroke=10)
    vs_card("NOLAN", "TAYLOR", (40, 60, 140), (200, 60, 130), t, cy=950, size=86)


def s_outro(c, t, g):
    c.paste(r.NIGHT)
    punch(c, "sun34", "SUNDAY RECAP", 760, 100, t, color=GOLD)
    if t > 0.4:
        paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


B = [0.0, at(0, 5), ST[1], at(1, 3), ST[2], at(2, 4), ST[3], at(3, 3), ST[4], at(4, 3), ST[5], at(5, 6), ST[6],
     at(6, 4), ST[7], at(7, 3), ST[8], at(8, 4), ST[9], ST[10], DUR + 0.1]
FNS = [s_hook, s_song, punch_in(s_vs), s_swift, s_odyssey, s_nine, s_cats, s_actors, s_snub, s_holland, s_title,
       s_credits, s_bard, s_lines, s_toys, s_vs2, s_take, s_iconic, s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (at(0, 1) + 0.05, ST[1] - 0.1, "c1", "2027 GOLDEN GLOBE NOMINATIONS", None),
    (at(2, 4) + 0.05, ST[3] - 0.1, "c2", "MOST OF ANY FILM", None),
    (at(5, 6) + 0.05, ST[6] - 0.1, "c3", "BEST ORIGINAL SONG NOMINEE", None),
    (ST[8] + 0.05, ST[9] - 0.1, "c4", "WINNERS: JAN 10, 2027", None),
]
r.TEASE = (ST[1], ST[5], "WHY A SONG NOMINATION?")
assert r.TEASE[1] - r.TEASE[0] <= 25
tm.SEGMENTS = SEG
r.CAPS = tm.captions()
assert all(a[1] <= b[0] + 1e-6 for a, b in zip(r.CAPS, r.CAPS[1:])), "caption overlap"
assert all(a[1] <= b[0] for a, b in zip(r.SCENES, r.SCENES[1:])) and DUR < 58
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2:]:
            r.frame(float(s)).save(f"stills/s034_{s}.png")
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
