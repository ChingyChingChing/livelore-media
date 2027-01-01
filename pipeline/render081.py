"""Live Lore Short 081 (Disney pulls the official Star Wars app in the franchise's 50th year; the original 1977 cut returns to
theaters.) Reuses render.py and helper art from render033. Structure copied from render081.
Usage: python3 render081.py OUT.mp4 | python3 render081.py stills t1 t2 ...   (full renders run in 4 parallel chunks)
All visuals drawn in code: starfield, made-up phone and app icon, generic glowing swords, film reel, calendar, emoji. No footage,
photos, logos, characters or film designs; names are plain text. Music: none. Tease bar on. Opening: CONTINUOUS. Ending: FOLLOW arm.
Voice: bm_george 1.18.
"""

import json, math, os, random, subprocess, sys
import soundfile as sf
from PIL import Image, ImageDraw, ImageFilter
import render as r
import timing as tm
from render import W, H, FPS, GOLD, WHITE, ease, punch, paste_center, T, gradient
from render033 import (emoji, stamp, pop, punch_in, sparkle, grid_bg, calendar, spotlights, person, gamepad, glow,
                       DARK, INK_BG, GOLD_BG, NIGHT_BG, TEAL_BG, COBALT_BG, MAGENTA_BG, PINK_BG, STAGE_BG, SUNSET_BG)

AUDIO = "in/vo.wav"
DUR = round(sf.info(AUDIO).duration, 2)
SEG = json.load(open("segments081.json"))
ST = [s[0] for s in SEG]
RED_BG = gradient((150, 28, 40), (24, 4, 10))
GREEN_BG = gradient((16, 96, 66), (2, 14, 10))
SOFT_RED = (255, 110, 110)


def at(i, j):
    s, e, ch = SEG[i]
    tot = sum(w for _, w in ch)
    return s + (e - s) * sum(w for _, w in ch[:j]) / tot


def big(im, s):
    return im.resize((s, int(im.height * s / im.width)), Image.LANCZOS)


def fit(text, size, w, fill=WHITE):
    tx = r.text_img(text, size, fill=fill)
    return tx if tx.width <= w else tx.resize((w, int(tx.height * w / tx.width)), Image.LANCZOS)


def on_card(st, rot=-8):
    bg = Image.new("RGBA", st.size, (0, 0, 0, 0))
    ImageDraw.Draw(bg).rounded_rectangle([0, 0, bg.width - 1, bg.height - 1], 20, fill=(255, 244, 214, 255))
    bg.alpha_composite(st)
    return bg.rotate(rot, expand=True, resample=Image.BICUBIC)


(E_PHONE, E_ROBOT, E_RAIN, E_SUN, E_MOON, E_SNOW, E_WAVE, E_CAKE, E_POP, E_TICKET, E_THINK, E_GIFT, E_SCIS, E_SPK) = (
    emoji(ch, 170) for ch in ["\U0001F4F1", "\U0001F916", "\u26C8", "\U0001F31E", "\U0001F31B", "\u2744", "\U0001F44B", "\U0001F382",
                              "\U0001F37F", "\U0001F3AB", "\U0001F914", "\U0001F381", "\u2702", "\U0001F50A"])
MINT, CORAL, ICY = (120, 240, 160), (255, 120, 110), (150, 215, 255)
PURPLE_BG = gradient((84, 48, 150), (10, 6, 30))
SPACE_BG = gradient((26, 32, 92), (4, 4, 16))


def stars(c, g, seed=1, n=90, speed=.35):
    """Original flying-starfield background."""
    d, rnd = ImageDraw.Draw(c), random.Random(seed)
    for _ in range(n):
        a, p = rnd.uniform(0, math.tau), (rnd.random() + g * speed) % 1
        q = p * p * 1250 + 60
        x, y = W / 2 + math.cos(a) * q, 930 + math.sin(a) * q
        x2, y2 = W / 2 + math.cos(a) * q * (1 + .07 * p), 930 + math.sin(a) * q * (1 + .07 * p)
        d.line([(x, y), (x2, y2)], fill=(225, 235, 255, int(70 + 185 * p)), width=int(2 + 5 * p))


def app_icon(s=300):
    """Made-up app icon: a ringed planet (not the real icon)."""
    im = gradient((70, 90, 220), (26, 18, 84), s, s).convert("RGBA")
    d = ImageDraw.Draw(im)
    d.ellipse([s * .3, s * .3, s * .7, s * .7], fill=(255, 196, 96, 255))
    ring = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    ImageDraw.Draw(ring).ellipse([s * .1, s * .4, s * .9, s * .6], outline=(255, 244, 214, 255), width=max(5, s // 26))
    im.alpha_composite(ring.rotate(20, resample=Image.BICUBIC))
    m = Image.new("L", (s, s), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, s - 1, s - 1], int(s * .23), fill=255)
    im.putalpha(m)
    return im


ICON, ICON_S = app_icon(300), app_icon(150)


def phone(w=430, h=800, icon=True, body=(24, 26, 36)):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 62, fill=body + (255,), outline=(176, 184, 210, 255), width=9)
    scr = gradient((52, 62, 130), (16, 14, 48), w - 44, h - 44).convert("RGBA")
    m = Image.new("L", scr.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, scr.width - 1, scr.height - 1], 44, fill=255)
    im.paste(scr, (22, 22), m)
    d.rounded_rectangle([w / 2 - 62, 38, w / 2 + 62, 64], 13, fill=(10, 10, 16, 255))
    cols = [(90, 190, 140), (240, 150, 90), (220, 100, 140), (110, 160, 240), (180, 130, 230), (230, 200, 90)]
    for i, (x, y) in enumerate([(x, y) for y in (h - 300, h - 170) for x in (66, 168, 270)]):
        d.rounded_rectangle([x, y, x + 84, y + 84], 22, fill=cols[i] + (200,))
    if icon:
        im.alpha_composite(ICON.resize((230, 230), Image.LANCZOS), ((w - 230) // 2, 180))
    return im


PH, PH_E = phone(), phone(icon=False)
PH_M = PH.resize((322, 600), Image.LANCZOS)


def blade(w=640, col=(90, 230, 150)):
    """Generic glowing energy sword."""
    im = Image.new("RGBA", (w, 120), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle([150, 40, w - 20, 80], 20, fill=col + (255,))
    im = im.filter(ImageFilter.GaussianBlur(9))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([150, 47, w - 26, 73], 13, fill=(240, 255, 246, 255))
    d.rounded_rectangle([6, 40, 160, 80], 10, fill=(150, 156, 172, 255), outline=(60, 64, 80, 255), width=5)
    return im


BL_G, BL_P = blade(), blade(col=(190, 110, 255))


def reel(w=440, col=(196, 202, 218)):
    im = Image.new("RGBA", (w, w), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([0, 0, w - 1, w - 1], fill=col + (255,), outline=(90, 94, 112, 255), width=10)
    for k in range(5):
        a = k * math.tau / 5 - math.pi / 2
        x, y, q = w / 2 + math.cos(a) * w * .29, w / 2 + math.sin(a) * w * .29, w * .125
        d.ellipse([x - q, y - q, x + q, y + q], fill=(34, 32, 60, 255))
    d.ellipse([w * .44, w * .44, w * .56, w * .56], fill=(34, 32, 60, 255))
    return im


REEL = reel(430)


def spin(im, g, v=60):
    return im.rotate(-g * v, resample=Image.BICUBIC)


def s_open(c, t, g):
    """CONTINUOUS opening: sentences 1+2 share the starfield + phone; the app icon drops off the phone."""
    dis, app, two, yrs, why = at(0, 3), at(0, 4), ST[1], at(1, 2), at(1, 4)
    tmp = Image.new("RGBA", (W, H)); tmp.paste(SPACE_BG); stars(tmp, g, 1)
    paste_center(tmp, PH if t < app else PH_E, W / 2, 1030 + 5 * math.sin(g * 5), .84)
    if t >= app:
        p = t - app
        if p < 1.1:
            paste_center(tmp, ICON.rotate(-170 * p, expand=True, resample=Image.BICUBIC), W / 2 + 300 * p, 942 - 420 * p + 1500 * p * p, .7)
        d = ImageDraw.Draw(tmp)
        d.rounded_rectangle([W / 2 - 97, 845, W / 2 + 97, 1039], 44, outline=(255, 255, 255, int(120 + 90 * math.sin(g * 6))), width=7)
    if t < dis:
        punch(tmp, "h1", "STAR WARS", 490, 150, t + .3, color=GOLD, stroke=14)
        if t > at(0, 1):
            paste_center(tmp, big(E_CAKE, 210), 880, 800, *pop(t - at(0, 1)))
            paste_center(tmp, T("f5", "50", 190, fill=WHITE, stroke=14), 190, 800, *pop(t - at(0, 1)))
    elif t < two:
        punch(tmp, "h2", "APP PULLED?!", 490, 126, t - dis, color=CORAL, stroke=14)
    elif t < yrs:
        punch(tmp, "h3", "PULLED", 590, 140, t - two, color=CORAL, stroke=14)
    elif t < why:
        punch(tmp, "h4", "11 YEARS", 590, 140, t - yrs, color=GOLD, stroke=14)
    else:
        punch(tmp, "h5", "BUT WHY?", 590, 140, t - why, color=WHITE, stroke=14)
        for i, x in enumerate((180, 900)):
            paste_center(tmp, T("qm", "?", 300, fill=GOLD, stroke=14), x, 980 + 24 * math.sin(g * 5 + i * 2), *pop(t - why - .1 * i))
    k = 1.0 + 0.06 * min(1, t / ST[2])
    b = tmp.resize((int(W * k), int(H * k)), Image.BILINEAR)
    ox, oy = (b.width - W) // 2, (b.height - H) // 2
    c.paste(b.crop((ox, oy, ox + W, oy + H)))


def s_saber(c, t, g):
    c.paste(NIGHT_BG); stars(c, g, 2, 50, .15)
    a = 38 + 10 * math.sin(g * 7)
    paste_center(c, BL_G.rotate(a, expand=True, resample=Image.BICUBIC), W / 2, 960, 1.2 * pop(t)[0], pop(t)[1])
    paste_center(c, BL_P.rotate(180 - a, expand=True, resample=Image.BICUBIC), W / 2, 960, 1.2 * pop(t)[0], pop(t)[1])
    punch(c, "sb", "SWORD GAME", 600, 130, t, color=MINT, stroke=14)


def s_sound(c, t, g):
    c.paste(PURPLE_BG); grid_bg(c, g, (200, 170, 255), 18)
    d = ImageDraw.Draw(c)
    punch(c, "so", "BEEP BOOP", 600, 140, t, color=GOLD, stroke=14)
    paste_center(c, big(E_ROBOT, 330), W / 2, 900, *pop(t))
    for i in range(15):
        h = 30 + 90 * abs(math.sin(g * 9 + i * 1.3))
        d.rounded_rectangle([120 + i * 58, 1230 - h, 154 + i * 58, 1230 + h], 16, fill=ICY + (255,))


def s_weather(c, t, g):
    c.paste(TEAL_BG); sparkle(c, g, 73, 40)
    punch(c, "we", "SPACE WEATHER", 610, 104, t, color=WHITE, stroke=14)
    for i, (e, lab, col) in enumerate(((E_SUN, "DESERT", (200, 120, 40)), (E_SNOW, "ICE", (70, 130, 200)), (E_RAIN, "SWAMP", (50, 110, 70)))):
        q = t - .13 * i
        if q > 0:
            card = Image.new("RGBA", (300, 440), (0, 0, 0, 0))
            ImageDraw.Draw(card).rounded_rectangle([0, 0, 299, 439], 40, fill=col + (255,), outline=WHITE + (255,), width=6)
            ic = big(e, 190); card.alpha_composite(ic, ((300 - ic.width) // 2, 70))
            l = T(("wl", lab), lab, 56, fill=WHITE, stroke=6); card.alpha_composite(l, ((300 - l.width) // 2, 320))
            paste_center(c, card, 210 + 330 * i, 980 + 10 * math.sin(g * 4 + i), *pop(q))


def s_store(c, t, g):
    c.paste(COBALT_BG); grid_bg(c, g, a=20)
    punch(c, "st", "NOT FOUND", 600, 140, t, color=CORAL, stroke=14)
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([110, 760, 970, 900], 70, fill=(245, 247, 255, 255))
    txt = "star wars app"[:int(t * 16)]
    if txt:
        paste_center(c, r.text_img(txt, 64, fill=(30, 34, 60), weight="ExtraBold"), W / 2, 830)
    for i in range(2):
        y = 950 + i * 180
        d.rounded_rectangle([110, y, 970, y + 150], 36, fill=(38, 54, 120, 255))
        d.rounded_rectangle([140, y + 25, 240, y + 125], 26, fill=(74, 92, 168, 255))
        d.rounded_rectangle([270, y + 40, 700, y + 66], 12, fill=(74, 92, 168, 255))
        d.rounded_rectangle([270, y + 88, 560, y + 110], 11, fill=(60, 78, 150, 255))


def s_both(c, t, g):
    c.paste(RED_BG); spotlights(c, g)
    punch(c, "bo", "BOTH GONE", 560, 130, t, color=WHITE, stroke=14)
    and_ = at(3, 4) - at(3, 3)
    for x, lab, q in ((290, "IPHONE", t), (790, "ANDROID", t - and_)):
        if q > 0:
            paste_center(c, PH_M, x, 960, *pop(q))
            paste_center(c, GONE, x, 940, *pop(q - .2))
            paste_center(c, T(("pl", lab), lab, 58, fill=WHITE, stroke=8), x, 1310, *pop(q))


GONE = on_card(stamp("GONE", 76, (200, 30, 40), 0), -12)


def s_bye(c, t, g):
    c.paste(MAGENTA_BG); spotlights(c, g)
    punch(c, "by", "GOODBYE?", 600, 150, t, color=GOLD, stroke=14)
    paste_center(c, big(E_WAVE, 430).rotate(18 * math.sin(g * 10), resample=Image.BICUBIC), W / 2, 980, *pop(t))


def notice():
    im = Image.new("RGBA", (860, 420), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 859, 419], 50, fill=(246, 247, 252, 255))
    im.alpha_composite(ICON_S, (40, 50))
    a = r.text_img("IN-APP NOTICE", 58, fill=(40, 44, 70)); im.alpha_composite(a, (225, 85))
    b = fit("NO MORE UPDATES", 84, 770, (200, 30, 40)); im.alpha_composite(b, (45, 250))
    return im


NOTE = notice()


def s_note(c, t, g):
    c.paste(INK_BG); sparkle(c, g, 74, 30)
    paste_center(c, NOTE, W / 2, 1300 - 370 * ease(t / .35))
    lk = at(4, 5) - at(4, 1)
    if t > lk:
        paste_center(c, COLD, W / 2, 1230, *pop(t - lk))
        paste_center(c, big(E_SNOW, 180), 190, 640 + 10 * math.sin(g * 5), *pop(t - lk))
        paste_center(c, big(E_SNOW, 180), 890, 640 - 10 * math.sin(g * 5), *pop(t - lk - .1))


COLD = on_card(stamp("KINDA COLD", 96, (40, 100, 200), 0), -7)


def s_still(c, t, g):
    c.paste(GREEN_BG); stars(c, g, 4, 40, .1)
    paste_center(c, PH, W / 2, 1010, .8 * pop(t)[0], pop(t)[1])
    fn = at(5, 4) - ST[5]
    if t > at(5, 2) - ST[5]:
        if t < fn:
            punch(c, "sw", "STILL WORKS", 600, 128, t - at(5, 2) + ST[5], color=MINT, stroke=14)
        else:
            punch(c, "sn", "FOR NOW...", 600, 128, t - fn, color=CORAL, stroke=14)
    else:
        punch(c, "sh", "GOT IT?", 600, 150, t, color=WHITE, stroke=14)


def s_twist(c, t, g):
    c.paste(GOLD_BG); spotlights(c, g); sparkle(c, g, 75, 50)
    wb = at(6, 4) - ST[6]
    paste_center(c, big(E_GIFT, 470).rotate(9 * math.sin(g * 11), resample=Image.BICUBIC), W / 2, 980, *pop(t))
    if t < wb:
        punch(c, "tw", "PLOT TWIST", 600, 140, t, color=WHITE, stroke=14)
    else:
        punch(c, "wb", "WAY BETTER", 600, 140, t - wb, color=GOLD, stroke=14)


def s_1977(c, t, g):
    c.paste(SPACE_BG); stars(c, g, 5)
    paste_center(c, spin(REEL, g, 120), W / 2, 1020, 1.15 * pop(t)[0], pop(t)[1])
    punch(c, "77", "1977", 620, 260, t, color=GOLD, stroke=18)


def s_screen(c, t, g):
    c.paste(RED_BG)
    d = ImageDraw.Draw(c)
    q = .9 + .1 * ease(t / .4)
    d.polygon([(W / 2, 1500), (W / 2 - 430 * q, 620), (W / 2 + 430 * q, 620)], fill=(255, 240, 200, 40))
    d.rounded_rectangle([W / 2 - 440 * q, 560, W / 2 + 440 * q, 1040], 18, fill=(250, 246, 232, 255), outline=(30, 20, 24, 255), width=12)
    paste_center(c, T("bt", "BACK IN", 110, fill=(40, 24, 60)), W / 2, 710, *pop(t))
    paste_center(c, T("bt2", "THEATERS", 130, fill=(190, 30, 50)), W / 2, 870, *pop(t - .15))
    for row in range(2):
        for i in range(7):
            x, y = 90 + i * 160 - 40 * row, 1200 + 110 * row
            d.ellipse([x - 42, y - 50, x + 42, y + 34], fill=(20, 8, 16, 255)); d.rounded_rectangle([x - 70, y + 24, x + 70, y + 190], 36, fill=(20, 8, 16, 255))


CAL_F = calendar("FEBRUARY", "19", (190, 40, 60))


def s_date(c, t, g):
    c.paste(COBALT_BG); sparkle(c, g, 76, 50)
    paste_center(c, CAL_F.rotate(3 * math.sin(g * 5), expand=True, resample=Image.BICUBIC), W / 2, 880, *pop(t))
    paste_center(c, big(E_TICKET, 190), 880, 1200, *pop(t - .2))
    paste_center(c, big(E_POP, 190), 200, 1200, *pop(t - .3))


def s_edits(c, t, g):
    c.paste(MAGENTA_BG); grid_bg(c, g, (255, 190, 255), 16)
    punch(c, "ed", "NO EDITS", 600, 160, t, color=MINT, stroke=16)
    d = ImageDraw.Draw(c)
    off = (g * 190) % 200
    d.rectangle([0, 850, W, 1090], fill=(18, 18, 28, 255))
    for i in range(-1, 7):
        x = i * 200 + off
        d.rounded_rectangle([x, 896, x + 180, 1044], 10, fill=(255, 226, 160, 255))
        for k in (0, 50, 100, 150):
            d.rounded_rectangle([x + k, 862, x + k + 26, 884], 5, fill=(230, 230, 240, 255)); d.rounded_rectangle([x + k, 1056, x + k + 26, 1078], 5, fill=(230, 230, 240, 255))
    paste_center(c, big(E_SCIS, 210), W / 2, 1220, *pop(t))
    q = ease((t - .25) / .2)
    if q > 0:
        d.line([(W / 2 - 130, 1100), (W / 2 - 130 + 260 * q, 1100 + 240 * q)], fill=(255, 60, 60, 255), width=26)


def s_han(c, t, g):
    c.paste(SUNSET_BG); spotlights(c, g)
    hw = at(8, 3) - ST[8]
    d = ImageDraw.Draw(c)
    paste_center(c, P_A, 210, 1110); paste_center(c, P_B, 870, 1110)
    sh = at(8, 1) - ST[8] + .15
    if t > sh:
        p = min(1, (t - sh) / .25)
        if t < hw + .1:
            x = 330 + 400 * (((t - sh) * 2.2) % 1)
            d.rounded_rectangle([x, 1030, x + 130, 1052], 11, fill=(255, 70, 60, 255))
    if t < hw:
        punch(c, "ha", "HAN SHOOTS 1ST", 620, 102, t, color=GOLD, stroke=14)
    else:
        punch(c, "hw", "HUGE W", 620, 190, t - hw, color=MINT, stroke=16)


P_A, P_B = person((60, 110, 230), 420), person((60, 190, 90), 420)


def s_q(c, t, g):
    c.paste(gradient((40, 70, 170), (8, 10, 34)))
    c.paste(gradient((190, 120, 30), (30, 14, 4)), (0, 0), HALF)
    a, b = at(9, 1) - ST[9], at(9, 2) - ST[9]
    if t > a:
        paste_center(c, ICON, 270, 930, *pop(t - a))
        paste_center(c, T("qa", "THE APP", 72, fill=WHITE, stroke=10), 270, 1190, *pop(t - a))
    if t > b:
        paste_center(c, spin(REEL, g, 110), 805, 930, .8 * pop(t - b)[0], pop(t - b)[1])
        paste_center(c, T("qb", "1977 MOVIE", 72, fill=WHITE, stroke=10), 805, 1190, *pop(t - b))
    punch(c, "qq", "PICK ONE", 600, 150, t, color=GOLD, stroke=16)
    paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - .4) / .3))


HALF = Image.new("L", (W, H), 0)
ImageDraw.Draw(HALF).polygon([(W / 2 + 60, 0), (W, 0), (W, H), (W / 2 - 60, H)], fill=255)


def s_outro(c, t, g):
    c.paste(r.NIGHT); sparkle(c, g, 81, 40)
    punch(c, "fo1", "FOLLOW", 660, 170, t, color=GOLD, stroke=12)
    if t > at(10, 1) - ST[10]:
        punch(c, "fo2", "2 STORIES A DAY", 840, 96, t - at(10, 1) + ST[10], color=WHITE, stroke=12)
    paste_center(c, big(E_SUN, 200), 370, 1120, *pop(t - at(10, 3) + ST[10]))
    paste_center(c, big(E_MOON, 190), 710, 1120, *pop(t - at(10, 4) + ST[10]))
    paste_center(c, T("brand", "LIVE LORE", 96, fill=WHITE, spacing=14), W / 2, 1640, alpha=ease((t - 0.4) / 0.3))


# CONTINUOUS opening: sentences 1+2 share s_open, first cut at ST[2].
B = [0.0, ST[2], at(2, 2), at(2, 3), ST[3], at(3, 3), ST[4], at(4, 1), ST[5], ST[6], ST[7], at(7, 2), at(7, 3), at(7, 4), ST[8], ST[9],
     ST[10], DUR + 0.1]
FNS = [s_open, s_saber, punch_in(s_sound), s_weather, punch_in(s_store), s_both, s_bye, s_note, punch_in(s_still), s_twist,
       punch_in(s_1977), s_screen, punch_in(s_date), s_edits, s_han, s_q, s_outro]
assert len(B) == len(FNS) + 1, (len(B), len(FNS))
r.SCENES = [(B[i], B[i + 1], FNS[i]) for i in range(len(FNS))]
r.CALLOUTS = [
    (0.4, at(0, 3) - 0.05, "c1", "50 YEARS OLD IN 2027", None),
    (at(0, 3) + 0.2, ST[1] - 0.05, "c1b", "OFFICIAL APP", None),
    (at(1, 2) + 0.2, ST[2] - 0.1, "c2", "LAUNCHED IN 2015", None),
    (ST[2] + 0.2, at(2, 2) - 0.05, "c3", "IPHONE MINI-GAME", None),
    (at(2, 3) + 0.2, ST[3] - 0.1, "c4", "YES, REALLY", None),
    (ST[3] + 0.2, at(3, 3) - 0.05, "c5", "US APP STORES", None),
    (at(4, 1) + 0.2, at(4, 5) - 0.05, "c6", "AFTER DEC 14, 2026", None),
    (ST[5] + 0.2, ST[6] - 0.1, "c7", "ALREADY INSTALLED", None),
    (ST[7] + 0.2, at(7, 2) - 0.05, "c8", "THE ORIGINAL CUT", None),
    (at(7, 3) + 0.2, at(7, 4) - 0.05, "c9", "LIMITED TIME", None),
    (at(7, 4) + 0.2, ST[8] - 0.1, "c10", "NEWLY RESTORED", None),
]
r.TEASE = (ST[1], ST[7], "WHAT DO FANS GET?")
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
            r.frame(float(s)).save(f"stills/s081_{s}.png")
        sys.exit(0)
    if sys.argv[1] == "chunk":
        sys.exit(chunk(sys.argv[2], int(sys.argv[3]), int(sys.argv[4])))
    n, k = int(round(DUR * FPS)), 4
    cuts = [n * i // k for i in range(k + 1)]
    parts = [f"in/part081_{i}.mp4" for i in range(k)]
    procs = [subprocess.Popen([sys.executable, __file__, "chunk", parts[i], str(cuts[i]), str(cuts[i + 1])]) for i in range(k)]
    assert all([p.wait() == 0 for p in procs]), "a chunk failed"
    open("in/parts081.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
    os.makedirs(os.path.dirname(sys.argv[1]) or ".", exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", "in/parts081.txt", "-i", AUDIO, "-map", "0:v",
                    "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
                    "-movflags", "+faststart", sys.argv[1]], check=True)
    for p in parts + ["in/parts081.txt"]:
        os.remove(p)
