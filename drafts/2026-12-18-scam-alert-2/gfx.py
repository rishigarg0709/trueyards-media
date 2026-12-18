"""Scam Alert #2 graphics (explainer world, red). RGBA overlays as PNG sequences + top-half cards as mp4."""
import sys, os, math, json
sys.path.insert(0, "/home/claude/trueyards-media/reels/_explainer")
from explainer import *
from PIL import Image, ImageDraw, ImageFilter
ACC = "red"; A = ACCENTS[ACC]; INK = INK_ON[ACC]
L = json.load(open("lines.json")); WD = json.load(open("words.json")); dur = {l[0]: l[3] - l[2] for l in L}
def wt(k, word, nth=0):
    s, e = L[k][2], L[k][3]
    return [w[1] for w in WD if s - .01 <= w[1] < e and w[0].lower().strip(".,:?") == word][nth] - s
def seq(name, fn, seconds):
    d = f"gfx/{name}"; os.makedirs(d, exist_ok=True)
    for i in range(int(round(seconds * FPS))): fn(i / FPS).save(f"{d}/{i:04d}.png")
def fade(t, a=0.0, d=0.35): return ease((t - a) / d)
def shadow(im, box, al=160):
    x0, y0, x1, y1 = box; sh = blank(); ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + 14, x1, y1 + 24), 26, fill=(0, 0, 0, al))
    return Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(22)))
def sp(s): return " ".join(s)
def block(d, x, y, txt, f, al=255, pad=14):
    bb = d.textbbox((x, y), txt, font=f); d.rectangle((bb[0] - pad, bb[1] - pad + 2, bb[2] + pad, bb[3] + pad), fill=A + (al,)); d.text((x, y), txt, font=f, fill=INK + (al,))

def deal(t):  # L1: what they paid
    im = blank(); p = fade(t, 0, .45); al = int(255 * p); oy = int(50 * (1 - p)); x0, y0, x1, y1 = 110, 640 + oy, 970, 1200 + oy
    im = shadow(im, (x0, y0, x1, y1), int(160 * p)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((x0, y0, x1, y1), 26, fill=(26, 29, 33, int(246 * p)), outline=(70, 74, 78, al), width=2)
    d.text((x0 + 44, y0 + 40), sp("REGISTERED SALE DEED"), font=F("Medium", 24), fill=DIM + (al,))
    d.text((x0 + 44, y0 + 84), "Patna, October 2012", font=F("Regular", 42), fill=OFF + (al,))
    v = 42.71 * ease((t - .4) / 1.3); d.text((x0 + 44, y0 + 190), "Flat price", font=F("Regular", 30), fill=DIM + (al,))
    d.text((x0 + 44, y0 + 226), f"₹{v:.2f} lakh", font=F("Black", 104), fill=OFF + (al,))
    q = fade(t, wt(1, "home"), .4)
    if q > 0:
        d.line((x0 + 44, y0 + 378, x0 + 44 + (x1 - x0 - 88) * q, y0 + 378), fill=(70, 74, 78, 255), width=2)
        d.text((x0 + 44, y0 + 400), "Home loan", font=F("Regular", 30), fill=DIM + (int(255 * q),))
        block(d, x0 + 58, y0 + 450, "₹28.40 lakh", F("Black", 56), int(255 * q))
    return im

def door(d, x, y, al, s=1.0, lit=True):
    w, h = 190 * s, 300 * s
    d.rectangle((x - w / 2 - 14, y - 14, x + w / 2 + 14, y + h), outline=OFF + (al,), width=5)
    d.rectangle((x - w / 2, y, x + w / 2, y + h), fill=(40, 44, 49, al), outline=OFF + (al,), width=3)
    d.ellipse((x + w / 2 - 34, y + h / 2 - 9, x + w / 2 - 16, y + h / 2 + 9), fill=A + (al,))
def twice(t):  # L2: one flat, two sales
    im = blank(); p = fade(t, 0, .45); al = int(255 * p); x0, y0, x1, y1 = 90, 620, 990, 1230
    im = shadow(im, (x0, y0, x1, y1), int(160 * p)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((x0, y0, x1, y1), 26, fill=(26, 29, 33, int(246 * p)), outline=(70, 74, 78, al), width=2)
    s = sp("SAME FLAT"); f = F("Medium", 26); d.text((540 - d.textlength(s, font=f) / 2, y0 + 36), s, font=f, fill=DIM + (al,))
    door(d, 540, y0 + 100, al, .85)
    def buyer(cx, yr, who, a0, hot):
        q = fade(t, a0, .4); a = int(255 * q)
        if q <= 0: return
        xe = 540 + (-100 if cx < 540 else 100); xs = cx + (70 if cx < 540 else -70); yy = y0 + 230
        d.line((xs, yy, xs + (xe - xs) * q, yy), fill=(A if hot else OFF) + (a,), width=6)
        c = (A if hot else OFF) + (a,); d.ellipse((cx - 34, yy - 74, cx + 34, yy - 6), fill=c); d.pieslice((cx - 62, yy + 4, cx + 62, yy + 124), 180, 360, fill=c)
        fy = F("Black", 64); tw = d.textlength(yr, font=fy)
        if hot: block(d, cx - tw / 2, y0 + 400, yr, fy, a)
        else: d.text((cx - tw / 2, y0 + 400), yr, font=fy, fill=OFF + (a,))
        fw = F("Regular", 32); d.text((cx - d.textlength(who, font=fw) / 2, y0 + 500), who, font=fw, fill=OFF + (a,))
    buyer(820, "2012", "Yeh couple", .4, False); buyer(260, "2011", "Pehla buyer", wt(2, "2011") - .1, True)
    return im

def court(t):  # L4
    im = blank(); p = fade(t, 0, .45); al = int(255 * p); oy = int(50 * (1 - p)); x0, y0, x1, y1 = 110, 640 + oy, 970, 1210 + oy
    im = shadow(im, (x0, y0, x1, y1), int(160 * p)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((x0, y0, x1, y1), 20, fill=(244, 241, 234, int(252 * p)))
    d.text((x0 + 50, y0 + 46), sp("26 NOVEMBER 2026"), font=F("Medium", 26), fill=(100, 100, 100, al))
    d.text((x0 + 50, y0 + 92), "Patna High Court", font=F("Black", 68), fill=(20, 20, 20, al))
    d.line((x0 + 50, y0 + 196, x1 - 50, y0 + 196), fill=(200, 196, 188, al), width=2)
    d.text((x0 + 50, y0 + 214), "Ek flat do buyers ko:", font=F("Regular", 32), fill=(90, 90, 90, al))
    d.text((x0 + 50, y0 + 256), "Deficiency in service", font=F("Medium", 50), fill=(20, 20, 20, al))
    d.text((x0 + 50, y0 + 340), "Aur yeh chhupana:", font=F("Regular", 32), fill=(90, 90, 90, al))
    q = fade(t, wt(4, "unfair") - .1, .4); f = F("Black", 56); tx = "Unfair trade practice"; w = d.textlength(tx, font=f)
    d.rectangle((x0 + 38, y0 + 392, x0 + 38 + (w + 26) * q, y0 + 474), fill=A + (255,))
    d.text((x0 + 50, y0 + 398), tx, font=f, fill=(INK if q > .5 else (20, 20, 20)) + (al,))
    d.text((x0 + 50, y1 - 62), "Findings summarised from reports of the judgment", font=F("Regular", 23), fill=(120, 120, 120, al))
    return im

bgp = Image.open("/home/claude/trueyards-media/library/stock/2026-12-18-patna.jpg").convert("RGB")
def refund(t):  # L5 top half 1080x1080 (over the real Patna photo)
    z = 1.0 + .03 * t; h = int(1150 * z); w = int(h * bgp.width / bgp.height); b = bgp.resize((w, h), Image.BILINEAR)
    x = int((w - W) * .55); b = b.crop((x, 0, x + W, 1120)).convert("RGBA"); b = Image.alpha_composite(b, Image.new("RGBA", b.size, (17, 19, 21, 150)))
    d = ImageDraw.Draw(b); p = fade(t, 0, .4); al = int(255 * p)
    d.text((80, 190), sp("FULL REFUND ORDERED"), font=F("Medium", 28), fill=OFF + (al,))
    d.text((80, 240), "₹42.71 lakh", font=F("Black", 136), fill=OFF + (al,))
    q = fade(t, wt(5, "9") - .1, .35)
    if q > 0:
        block(d, 94, 440, "+ 9% a year", F("Black", 96), int(255 * q)); d.text((80, 572), "from October 2012", font=F("Light", 50), fill=OFF + (int(255 * q),))
    return b.convert("RGB")

def ec(t):  # L6: 14 saal, then EC sheet
    a0 = wt(6, "ek"); im = blank(); d = ImageDraw.Draw(im)
    if t < a0 + .25:
        q = fade(t, 0, .3) * (1 - fade(t, a0 - .05, .25)); n = int(14 * ease((t) / .9)); f = F("Black", 330); w = d.textlength(str(n), font=f); al = int(255 * q)
        d.text((546 - w / 2, 626), str(n), font=f, fill=(0, 0, 0, int(140 * q))); d.text((540 - w / 2, 620), str(n), font=f, fill=OFF + (al,))
        f2 = F("Black", 84); w2 = d.textlength("SAAL", font=f2); block(d, 540 - w2 / 2, 1010, "SAAL", f2, al)
    if t >= a0:
        p = fade(t, a0, .4); al = int(255 * p); oy = int(50 * (1 - p)); x0, y0, x1, y1 = 110, 620 + oy, 970, 1210 + oy
        im = shadow(im, (x0, y0, x1, y1), int(160 * p)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((x0, y0, x1, y1), 20, fill=(244, 241, 234, int(252 * p)))
        d.text((x0 + 50, y0 + 40), sp("SUB-REGISTRAR OFFICE"), font=F("Medium", 24), fill=(110, 110, 110, al))
        d.text((x0 + 50, y0 + 80), "Encumbrance certificate", font=F("Black", 56), fill=(20, 20, 20, al))
        for k, (a_, b_) in enumerate((("Sale deed", "registered"), ("Mortgage", "registered"))):
            yy = y0 + 196 + k * 78; d.line((x0 + 50, yy - 12, x1 - 50, yy - 12), fill=(205, 201, 193, al), width=2)
            d.text((x0 + 50, yy), a_, font=F("Regular", 38), fill=(30, 30, 30, al)); d.text((x1 - 50 - d.textlength(b_, font=F("Medium", 34)), yy + 2), b_, font=F("Medium", 34), fill=(30, 130, 90, al))
        q = fade(t, wt(6, "sirf") - .1, .4)
        if q > 0:
            yy = y0 + 378; d.rounded_rectangle((x0 + 36, yy, x1 - 36, yy + 160), 14, fill=A + (int(255 * q),))
            d.text((x0 + 62, yy + 22), "Unregistered agreement", font=F("Black", 46), fill=INK + (int(255 * q),)); d.text((x0 + 62, yy + 88), "yahan nahi dikhega", font=F("Regular", 42), fill=INK + (int(255 * q),))
    return im

T3, T4 = wt(7, "teen"), wt(7, "chaar")
def rera(t):  # L7 a: booked units table; b: 10% rule
    im = blank(); d = ImageDraw.Draw(im)
    if t < T3 + .2:
        p = fade(t, 0, .4) * (1 - fade(t, T3 - .05, .25)); al = int(255 * p); x0, y0, x1, y1 = 110, 630, 970, 1200
        im = shadow(im, (x0, y0, x1, y1), int(160 * p)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((x0, y0, x1, y1), 26, fill=(26, 29, 33, int(248 * p)), outline=(70, 74, 78, al), width=2)
        for j in range(3): d.ellipse((x0 + 40 + j * 34, y0 + 34, x0 + 58 + j * 34, y0 + 52), fill=(80, 84, 88, al))
        d.text((x0 + 160, y0 + 28), "State RERA website", font=F("Medium", 26), fill=DIM + (al,))
        d.text((x0 + 44, y0 + 92), "Project details", font=F("Black", 52), fill=OFF + (al,))
        for k, (a_, b_) in enumerate((("Total units", "••"), ("Units booked", "••"), ("Updated", "har quarter"))):
            yy = y0 + 200 + k * 104; hot = k == 1; q = fade(t, .5, .4) if hot else 0
            if hot: d.rounded_rectangle((x0 + 28, yy - 16, x0 + 28 + (x1 - x0 - 56) * q, yy + 72), 12, fill=A + (int(255 * p),))
            d.text((x0 + 48, yy), a_, font=F("Black" if hot else "Regular", 42), fill=OFF + (al,)); d.text((x1 - 48 - d.textlength(b_, font=F("Medium", 42)), yy), b_, font=F("Medium", 42), fill=OFF + (al,))
        d.text((x0 + 48, y1 - 52), "Illustration. RERA Act s.11(1)(b)", font=F("Regular", 23), fill=DIM + (al,))
    if T3 <= t < T4 + .1:
        q = fade(t, T3, .35) * (1 - fade(t, T4 - .15, .25)); al = int(255 * q); n = int(10 * ease((t - T3) / .7)); f = F("Black", 300); s = f"{n}%"; w = d.textlength(s, font=f)
        d.text((546 - w / 2, 616), s, font=f, fill=(0, 0, 0, int(150 * q))); d.text((540 - w / 2, 610), s, font=f, fill=OFF + (al,))
        d.text((540 - d.textlength("se zyada? Pehle", font=F("Regular", 52)) / 2, 960), "se zyada? Pehle", font=F("Regular", 52), fill=OFF + (al,))
        f2 = F("Black", 62); tx = "Registered agreement"; block(d, 540 - d.textlength(tx, font=f2) / 2, 1050, tx, f2, al)
        tx = "RERA Act s.13(1)"; d.text((540 - d.textlength(tx, font=F("Regular", 28)) / 2, 1160), tx, font=F("Regular", 28), fill=OFF + (al,))
    return im

def follow(t):
    im = dark_bg().crop((0, 0, W, 1120)).convert("RGBA"); d = ImageDraw.Draw(im); p = fade(t, .1, .5); f1 = F("Medium", 28)
    d.text((80, 230), sp("EVERY MORNING · 8:30 AM"), font=f1, fill=A + (int(255 * p),))
    d.text((80, 300 + int(30 * (1 - p))), "Follow", font=F("Light", 66), fill=OFF + (int(255 * p),))
    f3 = F("Black", 66); q = fade(t, .5, .5); w = d.textlength("@trueyards.in", font=f3); d.rectangle((66, 386, 66 + (w + 28) * q, 476), fill=A + (255,))
    if q > .6: d.text((80, 392), "@trueyards.in", font=f3, fill=INK + (255,))
    r = fade(t, 1.1, .5); d.text((80, 560), sp("NEXT"), font=f1, fill=DIM + (int(255 * r),))
    d.text((80, 610 + int(20 * (1 - r))), "Scam Alert #3", font=F("Black", 54), fill=OFF + (int(255 * r),))
    d.text((80, 690 + int(20 * (1 - r))), "Fake RERA number kaise pakdein?", font=F("Light", 42), fill=OFF + (int(255 * r),))
    s = fade(t, 1.6, .4); pu = 1 + .04 * math.sin(max(0, t - 2) * 5)
    if s > 0:
        bw, bh = int(360 * pu), int(96 * pu); d.rounded_rectangle((80, 830, 80 + bw, 830 + bh), 48, fill=OFF + (int(255 * s),)); ft = F("Black", 40)
        tx = "+ FOLLOW" if t < 2.6 else "FOLLOWING"; d.text((80 + (bw - d.textlength(tx, font=ft)) / 2, 830 + (bh - 48) / 2), tx, font=ft, fill=CHAR + (int(255 * s),))
    return im

if __name__ == "__main__":
    seq("deal", deal, dur[1] + .3); seq("twice", twice, dur[2] + .3); seq("court", court, dur[4] + .3); seq("ec", ec, dur[6] + .3); seq("rera", rera, T4 + .2)
    write_mp4("refund", refund, dur[5] + .5); write_mp4("follow", lambda t: follow(t).convert("RGB"), dur[10] + 1); print("gfx ok")
