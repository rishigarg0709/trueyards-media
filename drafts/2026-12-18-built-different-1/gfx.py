"""Built Different #1 graphics (explainer world, teal). Usage: python3 gfx.py (reads lines.json for durations)."""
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


# L1: dark map with a pin, then 1,021 sq ft
def pinmap(t):
    im = dark_bg().convert("RGBA"); d = ImageDraw.Draw(im)
    z = 1 + 0.06 * t
    for k in range(-20, 40): d.line((k * 70 * z, 0, k * 70 * z - 900, H), fill=(38, 42, 46), width=2); d.line((k * 70 * z - 900, 0, k * 70 * z, H), fill=(34, 38, 42), width=2)
    d.line((-50, 1330, 300, 1180, 760, 1130, 1130, 800), fill=(78, 82, 88), width=12, joint="curve")
    cx, cy = 540, 900; p = fade(t, 0.1, 0.5)
    for r in (0, 0.5): 
        q = ((t * 0.8 + r) % 1); R = 40 + 180 * q; d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=A + (int(200 * (1 - q) * p),), width=4)
    d.ellipse((cx - 26 * p, cy - 26 * p, cx + 26 * p, cy + 26 * p), fill=A + (255,))
    f = F("Medium", 30); s = " ".join("CAMBRIDGE LAYOUT"); d.text((cx - d.textlength(s, font=f) / 2, cy + 60), s, font=f, fill=OFF + (int(255 * p),))
    s = " ".join("BENGALURU"); d.text((cx - d.textlength(s, font=f) / 2, cy + 106), s, font=f, fill=DIM + (int(255 * p),))
    return im
write_mp4("pinmap", pinmap, dur(1))

# L2: 43 din vs 6 to 8 mahine (over face, low chest-safe band at the top)
def bars(t):
    im = blank(); p = fade(t, 0, 0.35); al = int(255 * p); x0, y0, x1, y1 = 80, 230, 1000, 560
    im = Image.alpha_composite(im, shadow((x0, y0, x1, y1))); d = ImageDraw.Draw(im)
    d.rounded_rectangle((x0, y0, x1, y1), 26, fill=(26, 29, 33, int(238 * p)), outline=(70, 74, 78, al), width=2)
    for i, (lab, val, w, col) in enumerate([("PRINTED", "43 din", 43 / 240, A), ("NORMAL", "6 se 8 mahine", 1.0, DIM)]):
        g = ease((t - 0.15 - i * 0.4) / 1.0); y = y0 + 34 + i * 145
        d.text((x0 + 40, y), " ".join(lab), font=F("Medium", 24), fill=DIM + (al,))
        d.text((x1 - 40 - d.textlength(val, font=F("Black", 44)), y - 10), val, font=F("Black", 44), fill=(A if i == 0 else OFF) + (al,))
        if g > 0: d.rounded_rectangle((x0 + 40, y + 52, x0 + 40 + max(12, 840 * w * g), y + 92), 8, fill=col + (255,))
    return im
seq("bars", bars, dur(2))

# L3: code-drawn printer laying beads, layer by layer (the key picture of the reel)
def printer(t):
    im = dark_bg().convert("RGBA"); d = ImageDraw.Draw(im)
    x0, x1, base, lh = 210, 870, 1330, 42; per = 0.62; tt = t / per; n = int(tt); fr = tt - n; maxl = 13
    d.rectangle((120, base, 960, base + 46), fill=(58, 62, 66)); d.line((60, base + 46, 1020, base + 46), fill=DIM, width=3)
    n0 = n
    if n >= maxl: n, fr = maxl - 1, 1.0
    def bead(i, a, b):
        y = base - (i + 1) * lh; sh = 168 + (i % 2) * 14; hot = i == n
        c = A if hot and fr < 1 else (sh, sh - 3, sh - 8)
        d.rounded_rectangle((a, y, b, y + lh - 3), 19, fill=c + (255,)); d.line((a + 20, y + 7, max(a + 21, b - 20), y + 7), fill=(255, 255, 255, 70), width=3)
    for i in range(n): bead(i, x0, x1)
    L2R = n % 2 == 0; xn = x0 + (x1 - x0) * fr if L2R else x1 - (x1 - x0) * fr
    if abs(xn - (x0 if L2R else x1)) > 40: bead(n, x0 if L2R else xn, xn if L2R else x1)
    y = base - (n + 1) * lh
    d.rectangle((60, 600, 1020, 626), fill=(70, 74, 80)); d.rectangle((60, 600, 84, base + 46), fill=(52, 56, 61)); d.rectangle((996, 600, 1020, base + 46), fill=(52, 56, 61))
    d.rectangle((xn - 70, 585, xn + 70, 645), fill=(96, 101, 108)); d.rectangle((xn - 17, 645, xn + 17, y - 62), fill=(120, 126, 133))
    d.polygon([(xn - 42, y - 64), (xn + 42, y - 64), (xn + 15, y - 2), (xn - 15, y - 2)], fill=OFF + (255,))
    lab = f"LAYER {n + 1:02d}"; d.text((80, 1420), " ".join(lab.split()[0]) , font=F("Medium", 28), fill=DIM + (255,)); d.text((300, 1392), f"{n + 1:02d}", font=F("Black", 66), fill=A + (255,))
    return im
write_mp4("printer", printer, dur(3) + 0.3)

# L4: labels over the wall section image
def wall(t):
    im = blank(); d = ImageDraw.Draw(im)
    for i, (s, x, y, t0) in enumerate([("3 PARAT", 96, 570, 0.2), ("REINFORCEMENT", 96, 800, 1.2), ("CONCRETE FOOTING", 96, 1070, 2.4)]):
        q = fade(t, t0, 0.35)
        if q <= 0: continue
        f = F("Black", 40); bb = d.textbbox((x, y), s, font=f)
        d.rectangle((bb[0] - 16, bb[1] - 14, bb[0] - 16 + (bb[2] - bb[0] + 32) * q, bb[3] + 14), fill=A + (255,))
        if q > 0.6: d.text((x, y), s, font=f, fill=INK + (255,))
    return im
seq("wall", wall, dur(4))

# L5: cost card
def cost(t):
    im = blank(); p = fade(t, 0, 0.4); al = int(255 * p); x0, y0, x1, y1 = 110, 640, 970, 1230
    im = Image.alpha_composite(im, shadow((x0, y0, x1, y1))); d = ImageDraw.Draw(im)
    d.rounded_rectangle((x0, y0, x1, y1), 26, fill=(26, 29, 33, int(240 * p)), outline=(70, 74, 78, al), width=2)
    d.text((x0 + 40, y0 + 36), " ".join("REPORTED COST"), font=F("Medium", 24), fill=DIM + (al,))
    d.text((x0 + 40, y0 + 86), "\u20b923 se 26 lakh", font=F("Black", 92), fill=OFF + (al,))
    for i, (lab, w, col) in enumerate([("Normal", 1.0, DIM), ("Printed", 0.65, A)]):
        g = ease((t - 0.8 - i * 0.6) / 0.8); y = y0 + 250 + i * 92
        d.text((x0 + 40, y + 10), lab, font=F("Light", 36), fill=OFF + (al,))
        if g > 0: d.rounded_rectangle((x0 + 210, y, x0 + 210 + 610 * w * g, y + 60), 8, fill=col + (255,))
    q = fade(t, 2.3, 0.3)
    if q > 0: d.text((x0 + 40, y0 + 455), "30 se 40% kam", font=F("Black", 72), fill=A + (int(255 * q),))
    return im
seq("cost", cost, dur(5))

# L8: HAAN / NA blocks on the face
def vote(t):
    im = blank(); d = ImageDraw.Draw(im); t0 = max(0.4, dur(8) - 1.5)
    for i, (s, x) in enumerate([("HAAN", 80), ("NA", 470)]):
        q = fade(t, t0 + i * 0.35, 0.25)
        if q <= 0: continue
        f = F("Black", 110); bb = d.textbbox((x, 260), s, font=f); d.rectangle((bb[0] - 20, bb[1] - 18, bb[0] - 20 + (bb[2] - bb[0] + 40) * q, bb[3] + 20), fill=(A if i == 0 else OFF) + (255,))
        if q > 0.6: d.text((x, 260), s, font=f, fill=(INK if i == 0 else CHAR) + (255,))
    return im
seq("vote", vote, dur(8))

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
    d.text((80, 610 + int(20 * (1 - r))), "Built Different #2", font=F("Black", 54), fill=OFF + (int(255 * r),))
    d.text((80, 690 + int(20 * (1 - r))), "Burj Khalifa hawa mein kaise khada hai", font=F("Light", 42), fill=OFF + (int(255 * r),))
    s = fade(t, 1.6, 0.4); pulse = 1 + 0.04 * math.sin(max(0, t - 2.0) * 5)
    if s > 0:
        bw, bh = int(360 * pulse), int(96 * pulse); bx, by = 80, 830
        d.rounded_rectangle((bx, by, bx + bw, by + bh), 48, fill=OFF + (int(255 * s),))
        ft = F("Black", 40); tw = d.textlength("+ FOLLOW", font=ft); d.text((bx + (bw - tw) / 2, by + (bh - 48) / 2), "+ FOLLOW", font=ft, fill=CHAR + (int(255 * s),))
    return im
write_mp4("follow", follow, dur(9) + 0.5)
print("gfx done")
