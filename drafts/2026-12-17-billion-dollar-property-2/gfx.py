"""Billion Dollar Property #2 graphics (explainer world, teal). Usage: python3 gfx.py (reads lines.json for durations)."""
import sys, os, math, json
sys.path.insert(0, "/home/claude/trueyards-media/reels/_explainer")
from explainer import *
from PIL import Image, ImageDraw, ImageFilter
ACC = "teal"; A = ACCENTS[ACC]; INK = INK_ON[ACC]
LINES = json.load(open("lines.json"))
def dur(k): return LINES[k][3] - LINES[k][2]
def seq(name, fn, seconds):
    d = f"gfx/{name}"; os.makedirs(d, exist_ok=True)
    for i in range(int(round(seconds * FPS))): fn(i / FPS).save(f"{d}/{i:04d}.png")
    return d
def shadow(box, r=26):
    x0, y0, x1, y1 = box; sh = blank(); ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + 14, x1, y1 + 24), r, fill=(0, 0, 0, 160))
    return sh.filter(ImageFilter.GaussianBlur(22))
def fade(t, a=0.0, d=0.35): return ease((t - a) / d)

# L1: map, route to Golf Course Road (full frame mp4)
write_mp4("route", route_frames(ACC, start_label="DLF THE CAMELLIAS", end_label="GOLF COURSE ROAD", seconds=dur(1)), dur(1))

# L3: size and rate panel (overlay)
def rate(t):
    im = blank(); p = fade(t, 0, 0.45); oy = int(60 * (1 - p)); al = int(255 * p)
    x0, y0, x1, y1 = 110, 700 + oy, 970, 1260 + oy
    im = Image.alpha_composite(im, shadow((x0, y0, x1, y1))); d = ImageDraw.Draw(im)
    d.rounded_rectangle((x0, y0, x1, y1), 26, fill=(26, 29, 33, int(240 * p)), outline=(70, 74, 78, al), width=2)
    d.text((x0 + 40, y0 + 34), " ".join("PENTHOUSE · DEC 2024"), font=F("Medium", 24), fill=DIM + (al,))
    n = int(16290 * ease((t - 0.2) / 1.4))
    d.text((x0 + 40, y0 + 90), f"{n:,}", font=F("Black", 110), fill=OFF + (al,))
    d.text((x0 + 40, y0 + 220), "sq ft super area", font=F("Light", 40), fill=OFF + (al,))
    q = fade(t, 2.2, 0.35)
    if q > 0:
        d.line((x0 + 40, y0 + 300, x1 - 40, y0 + 300), fill=(60, 64, 68, int(255 * q)), width=2)
        f = F("Black", 76); s = "₹1.18 lakh"; bb = d.textbbox((x0 + 40, y0 + 340), s, font=f)
        d.rectangle((bb[0] - 14, bb[1] - 12, bb[0] - 14 + (bb[2] - bb[0] + 28) * q, bb[3] + 14), fill=A + (255,))
        if q > 0.6: d.text((x0 + 40, y0 + 340), s, font=f, fill=INK + (255,))
        d.text((x0 + 40, y0 + 460), "per sq ft (reported)", font=F("Light", 36), fill=OFF + (int(255 * q),))
    return im
seq("rate", rate, dur(3))

# L5: bar chart 2014 vs 2024
def bars(t):
    im = blank(); p = fade(t, 0, 0.4); al = int(255 * p)
    x0, y0, x1, y1 = 110, 560, 970, 1330
    im = Image.alpha_composite(im, shadow((x0, y0, x1, y1))); d = ImageDraw.Draw(im)
    d.rounded_rectangle((x0, y0, x1, y1), 26, fill=(26, 29, 33, int(235 * p)), outline=(70, 74, 78, al), width=2)
    d.text((x0 + 40, y0 + 34), " ".join("RATE PER SQ FT"), font=F("Medium", 24), fill=DIM + (al,))
    base_y = y1 - 150; maxh = 470
    for i, (yr, val, lab, col) in enumerate([("2014", 22500, "₹22,500", DIM), ("2024", 118000, "₹1.18 lakh", A)]):
        g = ease((t - 0.3 - i * 0.9) / 0.9); h = maxh * val / 118000 * g; bx = x0 + 110 + i * 380
        if g > 0:
            d.rectangle((bx, base_y - h, bx + 230, base_y), fill=col + (255,))
            d.text((bx, base_y - h - 70), lab, font=F("Black", 50), fill=OFF + (int(255 * min(1, g * 2)),))
        d.text((bx + 70, base_y + 20), yr, font=F("Medium", 36), fill=OFF + (al,))
    q = fade(t, 2.4, 0.3)
    if q > 0:
        f = F("Black", 96); s = "≈5x"; d.rectangle((x0 + 330, y0 + 110, x0 + 330 + 230 * q, y0 + 230), fill=A + (255,))
        if q > 0.6: d.text((x0 + 350, y0 + 112), s, font=f, fill=INK + (255,))
    d.text((x0 + 40, y1 - 60), "2014 launch rate vs a 2024 penthouse resale", font=F("Regular", 24), fill=DIM + (al,))
    return im
seq("bars", bars, dur(4) + dur(5))

# L9: two stamp cards
def deals(t):
    im = blank(); d = ImageDraw.Draw(im)
    for i, (a, b, c) in enumerate([("AUG 2025", "₹100 cr", "1 flat, 11,416 sq ft"), ("SEP 2025", "₹270 cr", "4 flats in all")]):
        tt = t - (0.2 if i == 0 else 1.4); q = fade(tt, 0, 0.35)
        if q <= 0: continue
        s = 1.4 - 0.4 * q; card = Image.new("RGBA", (760, 300), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
        cd.rounded_rectangle((0, 0, 759, 299), 22, fill=(26, 29, 33, 240), outline=A + (255,), width=5)
        cd.text((40, 30), " ".join(a), font=F("Medium", 28), fill=A + (255,))
        cd.text((40, 80), b, font=F("Black", 110), fill=OFF + (255,))
        cd.text((40, 218), c, font=F("Light", 38), fill=OFF + (255,))
        card = card.rotate(-3 if i == 0 else 2, expand=True, resample=Image.BICUBIC)
        card = card.resize((int(card.width * s), int(card.height * s))); card.putalpha(card.getchannel("A").point(lambda v: int(v * q)))
        cx, cy = 540, 820 + i * 400; im.alpha_composite(card, (int(cx - card.width / 2), int(cy - card.height / 2)))
    return im
seq("deals", deals, dur(9))

# L11: verdict columns on the face
def verdict(t):
    im = blank(); d = ImageDraw.Draw(im)
    for i, (s, col, ink) in enumerate([("WORTH IT", A, INK), ("PAGALPAN", OFF, CHAR)]):
        q = fade(t, 0.3 + i * 0.5, 0.3)
        if q <= 0: continue
        f = F("Black", 72); x = 80 if i == 0 else 560; y = 300
        bb = d.textbbox((x, y), s, font=f); d.rectangle((bb[0] - 14, bb[1] - 12, bb[0] - 14 + (bb[2] - bb[0] + 28) * q, bb[3] + 14), fill=col + (255,))
        if q > 0.6: d.text((x, y), s, font=f, fill=ink + (255,))
    q = fade(t, 1.4, 0.3); f = F("Light", 48)
    if q > 0: d.text((82, 432), "Comment mein batao", font=f, fill=(0, 0, 0, int(150 * q))); d.text((80, 430), "Comment mein batao", font=f, fill=OFF + (int(255 * q),))
    return im
seq("verdict", verdict, dur(11))

# L12: follow card (top half of split)
def follow(t):
    im = dark_bg().crop((0, 0, W, 1120)).convert("RGBA"); d = ImageDraw.Draw(im)
    p = fade(t, 0.1, 0.5); f1 = F("Medium", 28)
    d.text((80, 230), " ".join("EVERY EVENING · 6 PM"), font=f1, fill=A + (int(255 * p),))
    d.text((80, 300 + int(30 * (1 - p))), "Follow", font=F("Light", 66), fill=OFF + (int(255 * p),))
    f3 = F("Black", 66); q = fade(t, 0.5, 0.5); w = d.textlength("@trueyards.in", font=f3)
    d.rectangle((66, 386, 66 + (w + 28) * q, 476), fill=A + (255,))
    if q > 0.6: d.text((80, 392), "@trueyards.in", font=f3, fill=INK + (255,))
    r = fade(t, 1.1, 0.5)
    d.text((80, 560), " ".join("NEXT"), font=f1, fill=DIM + (int(255 * r),))
    d.text((80, 610 + int(20 * (1 - r))), "Billion Dollar Property #3", font=F("Black", 54), fill=OFF + (int(255 * r),))
    d.text((80, 690 + int(20 * (1 - r))), "Worli ka record flat", font=F("Light", 42), fill=OFF + (int(255 * r),))
    s = fade(t, 1.6, 0.4); pulse = 1 + 0.04 * math.sin(max(0, t - 2.0) * 5)
    if s > 0:
        bw, bh = int(360 * pulse), int(96 * pulse); bx, by = 80, 830
        d.rounded_rectangle((bx, by, bx + bw, by + bh), 48, fill=OFF + (int(255 * s),))
        ft = F("Black", 40); tw = d.textlength("+ FOLLOW", font=ft); d.text((bx + (bw - tw) / 2, by + (bh - 48) / 2), "+ FOLLOW", font=ft, fill=CHAR + (int(255 * s),))
    return im
write_mp4("follow", follow, dur(12) + 0.5)
print("gfx done")
