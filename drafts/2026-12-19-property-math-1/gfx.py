"""Property Math #1 graphics (explainer world, teal). Usage: python3 gfx.py (reads lines.json and words.json)."""
import sys, os, math, json
sys.path.insert(0, "/home/claude/trueyards-media/reels/_explainer")
from explainer import *
from PIL import Image, ImageDraw, ImageFilter
A = ACCENTS["teal"]; INK = INK_ON["teal"]; RS = "\u20b9"
LINES = json.load(open("lines.json")); WORDS = json.load(open("words.json"))
def dur(k): return LINES[k][3] - LINES[k][2]
def at(k, word, n=0):
    """seconds into line k when a word starts (n-th match)"""
    s, e = LINES[k][2], LINES[k][3]
    return [w[1] - s for w in WORDS if s - 0.01 <= w[1] < e and w[0].lower().strip(".,?!") == word][n]
def seq(name, fn, seconds):
    d = f"gfx/{name}"; os.makedirs(d, exist_ok=True)
    for f in os.listdir(d): os.remove(f"{d}/{f}")
    for i in range(int(round(seconds * FPS))): fn(i / FPS).save(f"{d}/{i:04d}.png", compress_level=1)
def fade(t, a=0.0, d=0.35): return ease((t - a) / d)
def panel(im, box, p):
    x0, y0, x1, y1 = box; sh = blank(); ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + 14, x1, y1 + 24), 26, fill=(0, 0, 0, int(150 * p)))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(22))); d = ImageDraw.Draw(im)
    d.rounded_rectangle(box, 26, fill=(24, 27, 31, int(238 * p)), outline=(70, 74, 78, int(255 * p)), width=2); return im, d
def sp(s): return " ".join(s)
def block(d, x, y, s, size, q, accent=True):
    f = F("Black", size); bb = d.textbbox((x, y), s, font=f)
    d.rectangle((bb[0] - 16, bb[1] - 14, bb[0] - 16 + (bb[2] - bb[0] + 32) * q, bb[3] + 16), fill=(A if accent else OFF) + (255,))
    if q > 0.6: d.text((x, y), s, font=f, fill=(INK if accent else CHAR) + (255,))

# L1 face: price bar, bank part
t75 = at(1, "75")
def loan(t):
    im = blank(); p = fade(t); im, d = panel(im, (80, 230, 1000, 540), p); al = int(255 * p)
    d.text((120, 262), sp("FLAT"), font=F("Medium", 24), fill=DIM + (al,)); d.text((960 - d.textlength(RS + "1 crore", font=F("Black", 44)), 250), RS + "1 crore", font=F("Black", 44), fill=OFF + (al,))
    d.rounded_rectangle((120, 330, 960, 410), 10, fill=(52, 57, 63, al))
    g = fade(t, max(0.3, t75 - 0.6), 0.9)
    if g > 0: d.rounded_rectangle((120, 330, 120 + 630 * g, 410), 10, fill=OFF + (255,))
    if g > 0.7:
        d.text((146, 346), "BANK: max " + RS + "75 lakh", font=F("Black", 38), fill=CHAR + (255,))
    d.text((120, 450), sp("RBI MASTER CIRCULAR, HOUSING FINANCE"), font=F("Medium", 22), fill=DIM + (al,))
    return im
seq("loan", loan, dur(1))

# L2: 25 + 7 = 32, stacking
t25, t7, tn, t32 = at(2, "25"), at(2, "7"), at(2, "nahi"), at(2, "32")
def own(t):
    im = blank(); p = fade(t); im, d = panel(im, (80, 620, 1000, 1330), p); al = int(255 * p)
    d.text((124, 656), sp("APNA PAISA"), font=F("Medium", 26), fill=A + (al,))
    for i, (lab, sub, val, t0) in enumerate([("Down payment", "Flat ka 25%", "25 lakh", t25), ("Stamp duty 7%", "UP, Haryana city, mard ke naam", "7 lakh", t7)]):
        q = fade(t, t0 - 0.1, 0.4); y = 730 + i * 150 + int(24 * (1 - q)); a = int(255 * q)
        if q <= 0: continue
        d.text((124, y), lab, font=F("Regular", 46), fill=OFF + (a,)); d.text((124, y + 60), sub, font=F("Regular", 26), fill=DIM + (a,))
        v = RS + val; f = F("Black", 62); d.text((956 - d.textlength(v, font=f), y - 6), v, font=f, fill=OFF + (a,))
    d.line((124, 1040, 956, 1040), fill=(90, 94, 98, al), width=2)
    q = fade(t, t32 - 0.15, 0.5)
    tot = 0 if t < t25 else 25 if t < t7 else 32 if t >= t7 + 0.3 else 25 + int(7 * (t - t7) / 0.3)
    d.text((124, 1100), "Total", font=F("Light", 56), fill=OFF + (al,))
    s = f"{RS}{tot} lakh"; f = F("Black", 110); x = 950 - d.textlength(s, font=f)
    if q > 0:
        bb = d.textbbox((x, 1066), s, font=f); d.rectangle((bb[2] + 16 - (bb[2] - bb[0] + 32) * q, bb[1] - 14, bb[2] + 16, bb[3] + 16), fill=A + (255,))
    d.text((x, 1066), s, font=f, fill=(INK if q > 0.6 else OFF) + (al,))
    q2 = fade(t, tn - 0.8, 0.4)
    if q2 > 0: d.text((124, 1250), "Bank ise flat ki keemat mein nahi ginta", font=F("Regular", 30), fill=OFF + (int(230 * q2),))
    return im
seq("own", own, dur(2))

# L3: EMI counter
te = at(3, "emi")
def emi(t):
    im = blank(); p = fade(t); im, d = panel(im, (80, 640, 1000, 1290), p); al = int(255 * p)
    for i, (lab, val, w) in enumerate([("Loan", RS + "75 lakh", "75"), ("Rate", "8.5%", "8.5"), ("Time", "20 saal", "20")]):
        q = fade(t, at(3, w) - 0.1, 0.35); a = int(255 * q); y = 690 + i * 90
        d.text((124, y), lab, font=F("Light", 46), fill=OFF + (int(255 * p),)); f = F("Black", 50); d.text((956 - d.textlength(val, font=f), y - 4), val, font=f, fill=OFF + (a,))
    d.line((124, 975, 956, 975), fill=(90, 94, 98, al), width=2); d.text((124, 1004), sp("EMI HAR MAHINE"), font=F("Medium", 26), fill=A + (al,))
    g = fade(t, te - 0.1, 0.6); s = f"{RS}{int(65087 * g):,}"; f = F("Black", 150); d.text((118, 1050), s, font=f, fill=OFF + (al,))
    return im
seq("emi", emi, dur(3) )

# L4: salary bar split in half
ta, tm = at(4, "aadha"), at(4, "1")
def salary(t):
    im = blank(); p = fade(t); im, d = panel(im, (80, 640, 1000, 1270), p); al = int(255 * p)
    d.text((124, 676), sp("TAKE-HOME SALARY"), font=F("Medium", 26), fill=DIM + (al,))
    d.rounded_rectangle((124, 740, 956, 880), 12, fill=(58, 63, 69, al)); g = fade(t, ta - 0.1, 0.6)
    if g > 0: d.rounded_rectangle((124, 740, 124 + 416 * g, 880), 12, fill=A + (255,))
    if g > 0.7: d.text((150, 764), "AADHA", font=F("Black", 36), fill=INK + (255,)); d.text((150, 810), "EMI " + RS + "65,000", font=F("Black", 42), fill=INK + (255,)); d.text((572, 786), "Ghar kharcha", font=F("Regular", 42), fill=OFF + (255,))
    q = fade(t, tm - 0.15, 0.5)
    if q > 0:
        d.text((124, 950), "Chahiye", font=F("Light", 54), fill=OFF + (int(255 * q),)); block(d, 136, 1034, RS + "1.3 lakh", 124, q)
        d.text((124, 1200), "haath mein, har mahine", font=F("Regular", 36), fill=OFF + (int(255 * q),))
    return im
seq("salary", salary, dur(4))

# L5 face: car EMI pushes salary
tc, t1 = at(5, "15,000"), at(5, "1")
def car(t):
    im = blank(); p = fade(t); im, d = panel(im, (80, 230, 1000, 560), p); al = int(255 * p); q = fade(t, tc - 0.1, 0.4)
    d.text((124, 262), "Flat EMI", font=F("Light", 42), fill=OFF + (al,)); f = F("Black", 44); s = RS + "65,000"; d.text((956 - d.textlength(s, font=f), 258), s, font=f, fill=OFF + (al,))
    a = int(255 * q); d.text((124, 330), "+ Car EMI", font=F("Light", 42), fill=OFF + (a,)); s = RS + "15,000"; d.text((956 - d.textlength(s, font=f), 326), s, font=f, fill=A + (a,))
    d.line((124, 402, 956, 402), fill=(90, 94, 98, al), width=2); d.text((124, 450), "Salary chahiye", font=F("Light", 46), fill=OFF + (al,))
    g = fade(t, t1 - 0.2, 0.9); v = 1.3 + 0.3 * g; s = f"{RS}{v:.1f} lakh"; f2 = F("Black", 76); x = 950 - d.textlength(s, font=f2); bb = d.textbbox((x, 428), s, font=f2)
    if g > 0: d.rectangle((bb[0] - 14, bb[1] - 12, bb[2] + 14, bb[3] + 14), fill=A + (int(255 * min(1, g * 2)),))
    d.text((x, 428), s, font=f2, fill=(INK if g > 0.3 else OFF) + (al,)); return im
seq("car", car, dur(5))

# L7 face: 30 / 40 / 50
def vote(t):
    im = blank(); d = ImageDraw.Draw(im)
    for i, s in enumerate(("30%", "40%", "50%")):
        q = fade(t, 0.5 + i * 0.4, 0.3)
        if q > 0: block(d, 96 + i * 320, 290, s, 110, q, accent=i == 2)
    return im
seq("vote", vote, dur(7))

def follow(t):
    im = dark_bg().crop((0, 0, W, 1120)).convert("RGBA"); d = ImageDraw.Draw(im); p = fade(t, 0.1, 0.5); f1 = F("Medium", 28)
    d.text((80, 230), sp("EVERY EVENING · 6 PM"), font=f1, fill=A + (int(255 * p),)); d.text((80, 300 + int(30 * (1 - p))), "Follow", font=F("Light", 66), fill=OFF + (int(255 * p),))
    f3 = F("Black", 66); q = fade(t, 0.5, 0.5); w = d.textlength("@trueyards.in", font=f3); d.rectangle((66, 386, 66 + (w + 28) * q, 476), fill=A + (255,))
    if q > 0.6: d.text((80, 392), "@trueyards.in", font=f3, fill=INK + (255,))
    r = fade(t, 1.1, 0.5); a = int(255 * r); d.text((80, 560), sp("SATURDAY"), font=f1, fill=DIM + (a,))
    d.text((80, 610 + int(20 * (1 - r))), "Property Math #2", font=F("Black", 54), fill=OFF + (a,)); d.text((80, 690 + int(20 * (1 - r))), RS + "1 crore loan ka asli kharcha", font=F("Light", 42), fill=OFF + (a,))
    s = fade(t, 1.6, 0.4); pu = 1 + 0.04 * math.sin(max(0, t - 2.0) * 5)
    if s > 0:
        bw, bh = int(360 * pu), int(96 * pu); d.rounded_rectangle((80, 830, 80 + bw, 830 + bh), 48, fill=OFF + (int(255 * s),)); ft = F("Black", 40)
        d.text((80 + (bw - d.textlength("+ FOLLOW", font=ft)) / 2, 830 + (bh - 48) / 2), "+ FOLLOW", font=ft, fill=CHAR + (int(255 * s),))
    return im
write_mp4("follow", follow, dur(8) + 0.5)
print("gfx done")
