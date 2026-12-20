"""Real Estate Disasters #1 graphics (explainer world, red). Usage: python3 gfx.py (reads lines.json and words.json)."""
import sys, os, math, json
sys.path.insert(0, "/home/claude/trueyards-media/reels/_explainer")
from explainer import *
from PIL import Image, ImageDraw, ImageFilter
A = ACCENTS["red"]; INK = INK_ON["red"]; RS = "\u20b9"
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


# L2: flats booked counter
tc = at(2, "chhiyalees")
def booked(t):
    im = blank(); p = fade(t); im, d = panel(im, (80, 700, 1000, 1080), p); al = int(255 * p)
    d.text((124, 738), sp("FLATS BOOK HUE"), font=F("Medium", 26), fill=A + (al,))
    g = fade(t, max(0, tc - 0.2), 0.9); d.text((118, 800), f"{int(46575 * g):,}", font=F("Black", 170), fill=OFF + (al,))
    d.text((124, 1004), "Amrapali, 28 projects, Noida aur Greater Noida", font=F("Regular", 32), fill=DIM + (al,))
    return im
seq("booked", booked, dur(2))

# L3: the three prices
tp = [at(3, "ek"), at(3, "paanch"), at(3, "gyarah")]
def prices(t):
    im = blank(); p = fade(t); im, d = panel(im, (80, 680, 1000, 1250), p); al = int(255 * p)
    d.text((124, 718), sp("FORENSIC AUDIT, SUPREME COURT"), font=F("Medium", 26), fill=A + (al,))
    q0 = fade(t, at(3, "500") - 0.1, 0.4)
    if q0 > 0: d.text((124, 776), "500+ naam", font=F("Black", 76), fill=OFF + (int(255 * q0),))
    for i, (s, t0) in enumerate(zip(("1", "5", "11"), tp)):
        q = fade(t, t0 - 0.1, 0.35)
        if q > 0: block(d, 140 + i * 270, 940, RS + s, 150, q, accent=i == 0)
    q = fade(t, tp[2] + 0.4, 0.4)
    if q > 0: d.text((124, 1166), "per sq ft, January 2019 ki report", font=F("Regular", 36), fill=OFF + (int(255 * q),))
    return im
seq("prices", prices, dur(3))

# L4: registration cancelled, NBCC
tx, tn = at(4, "cancel"), at(4, "nbcc")
def cancel(t):
    im = blank(); p = fade(t, 0.2); im, d = panel(im, (80, 700, 1000, 1220), p); al = int(255 * p)
    d.text((124, 738), sp("SUPREME COURT · 23 JULY 2019"), font=F("Medium", 26), fill=A + (al,))
    d.text((124, 806), "RERA registration", font=F("Light", 58), fill=OFF + (al,))
    q = fade(t, tx - 0.1, 0.35)
    if q > 0: block(d, 140, 900, "CANCELLED", 92, q)
    q = fade(t, tn - 0.5, 0.4); a = int(255 * q)
    if q > 0: d.text((124, 1076), "Adhoore flats ab poore karega", font=F("Light", 44), fill=OFF + (a,)); d.text((124, 1134), "NBCC", font=F("Black", 60), fill=OFF + (a,))
    return im
seq("cancel", cancel, dur(4))

# L5: delivered vs waiting
tw = at(5, "hazaaron")
def handed(t):
    im = blank(); p = fade(t); im, d = panel(im, (80, 700, 1000, 1200), p); al = int(255 * p)
    d.text((124, 738), sp("AB TAK GHAR MILE"), font=F("Medium", 26), fill=DIM + (al,))
    d.text((120, 782), "22,000 se 24,000", font=F("Black", 92), fill=OFF + (al,))
    q = fade(t, tw - 0.1, 0.4)
    if q > 0:
        d.line((124, 930, 124 + 832 * q, 930), fill=(90, 94, 98, 255), width=2)
        d.text((124, 964), sp("ABHI BHI WAIT"), font=F("Medium", 26), fill=DIM + (int(255 * q),)); block(d, 140, 1030, "Hazaaron log", 92, q)
    return im
seq("handed", handed, dur(5))

# L6 face: what to look for on the RERA site
ts = [at(6, "rera"), at(6, "project"), at(6, "quarterly")]
def check(t):
    im = blank(); p = fade(t); im, d = panel(im, (80, 230, 1000, 620), p); al = int(255 * p)
    d.text((124, 262), sp("BOOKING SE PEHLE"), font=F("Medium", 26), fill=A + (al,))
    for i, (s, t0) in enumerate(zip(("State ki RERA site kholo", "Project ka naam search karo", "Quarterly progress dekho"), ts)):
        q = fade(t, t0 - 0.1, 0.35); a = int(255 * q); y = 326 + i * 92
        d.rectangle((124, y + 8, 164, y + 48), outline=(120, 124, 128, al), width=3)
        if q > 0:
            d.rectangle((124, y + 8, 164, y + 48), fill=A + (a,)); d.line((132, y + 28, 141, y + 38, 157, y + 17), fill=(255, 255, 255, a), width=5)
            d.text((192, y), s, font=F("Black" if i == 2 else "Regular", 46), fill=OFF + (a,))
    return im
seq("check", check, dur(6))

# L8 face: vote
def vote(t):
    im = blank(); d = ImageDraw.Draw(im)
    for i, s in enumerate(("LOGE", "NAHI")):
        q = fade(t, 0.9 + i * 0.35, 0.3)
        if q > 0: block(d, 110 + i * 480, 290, s, 130, q, accent=i == 0)
    return im
seq("vote", vote, dur(8))

def follow(t):
    im = dark_bg().crop((0, 0, W, 1120)).convert("RGBA"); d = ImageDraw.Draw(im); p = fade(t, 0.1, 0.5); f1 = F("Medium", 28)
    d.text((80, 230), sp("EVERY EVENING · 6 PM"), font=f1, fill=A + (int(255 * p),)); d.text((80, 300 + int(30 * (1 - p))), "Follow", font=F("Light", 66), fill=OFF + (int(255 * p),))
    f3 = F("Black", 66); q = fade(t, 0.5, 0.5); w = d.textlength("@trueyards.in", font=f3); d.rectangle((66, 386, 66 + (w + 28) * q, 476), fill=A + (255,))
    if q > 0.6: d.text((80, 392), "@trueyards.in", font=f3, fill=INK + (255,))
    r = fade(t, 1.1, 0.5); a = int(255 * r); d.text((80, 560), sp("TOMORROW"), font=f1, fill=DIM + (a,))
    d.text((80, 610 + int(20 * (1 - r))), "Billion Dollar Property #2", font=F("Black", 54), fill=OFF + (a,)); d.text((80, 690 + int(20 * (1 - r))), "Ek flat ki " + RS + "13 crore stamp duty", font=F("Light", 42), fill=OFF + (a,))
    s = fade(t, 1.6, 0.4); pu = 1 + 0.04 * math.sin(max(0, t - 2.0) * 5)
    if s > 0:
        bw, bh = int(360 * pu), int(96 * pu); d.rounded_rectangle((80, 830, 80 + bw, 830 + bh), 48, fill=OFF + (int(255 * s),)); ft = F("Black", 40)
        d.text((80 + (bw - d.textlength("+ FOLLOW", font=ft)) / 2, 830 + (bh - 48) / 2), "+ FOLLOW", font=ft, fill=CHAR + (int(255 * s),))
    return im
write_mp4("follow", follow, dur(9) + 0.5)
print("gfx done")
