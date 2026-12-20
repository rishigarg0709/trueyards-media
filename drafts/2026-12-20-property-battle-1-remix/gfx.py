"""Property Battle #1 Remix graphics: five round cards (RGBA sequences) + follow card. Explainer world, yellow."""
import sys, os, math, json
sys.path.insert(0, "/home/claude/trueyards-media/reels/_explainer")
from explainer import *
from PIL import Image, ImageDraw, ImageFilter
ACC = "yellow"; A = ACCENTS[ACC]; INK = INK_ON[ACC]
def seq(name, fn, seconds):
    d = f"gfx/{name}"; os.makedirs(d, exist_ok=True)
    for i in range(int(round(seconds * FPS))): fn(i / FPS).save(f"{d}/{i:04d}.png", compress_level=1)
def fade(t, a=0.0, d=0.35): return ease((t - a) / d)
def ctext(d, cx, y, s, f, fill): d.text((cx - d.textlength(s, font=f) / 2, y), s, font=f, fill=fill)
X = (290, 790); CITY = ("PLOT", "FLAT"); BASE = 1200
def names(d, win, q, al):
    f = F("Black", 46)
    for i in (0, 1):
        tw = d.textlength(CITY[i], font=f)
        if i == win and q > 0: d.rectangle((X[i] - tw / 2 - 20, BASE + 24, X[i] - tw / 2 - 20 + (tw + 40) * q, BASE + 94), fill=A + (255,))
        ctext(d, X[i], BASE + 30, CITY[i], f, (INK if (i == win and q > .6) else OFF) + (al if (i == win or q < .5) else 150,))
def scrim():
    s = blank(); ImageDraw.Draw(s).rounded_rectangle((60, 560, 1020, 1320), 30, fill=(17, 19, 21, 205)); return s
SC = scrim()
def bars(vals, labs, sub, win, ta, hmax=430, style="bar"):
    m = max(vals)
    def fr(t):
        p = fade(t, 0, .3); im = SC.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * p))); d = ImageDraw.Draw(im); al = int(255 * p); q = fade(t, ta, .25)
        for i in (0, 1):
            g = ease((t - .15 - i * .12) / .7); h = hmax * vals[i] / m * g
            lit = i == win and q > 0; c = tuple(int(OFF[k] * .55 + (A[k] - OFF[k] * .55) * (q if lit else 0)) for k in range(3))
            x0, x1 = X[i] - 130, X[i] + 130; y = BASE - h
            if style == "tower":   # building with floors and windows, 2.5D side
                dx, dy = 46, 30
                d.polygon([(x1, BASE), (x1 + dx, BASE - dy), (x1 + dx, y - dy), (x1, y)], fill=tuple(int(v * .55) for v in c) + (al,))
                d.polygon([(x0, y), (x0 + dx, y - dy), (x1 + dx, y - dy), (x1, y)], fill=tuple(int(v * .8) for v in c) + (al,))
                d.rectangle((x0, y, x1, BASE), fill=c + (al,))
                yy = BASE - 34
                while yy > y + 14:
                    for k in range(5): d.rectangle((x0 + 22 + k * 46, yy, x0 + 50 + k * 46, yy + 18), fill=(17, 19, 21, int(al * .75)))
                    yy -= 38
            else: d.rectangle((x0, y, x1, BASE), fill=c + (al,))
            f = F("Black", 78); ctext(d, X[i] + (20 if style == "tower" else 0), y - (138 if style == "tower" else 100), labs[i], f, (A if lit else OFF) + (al,))
        d.line((90, BASE, 990, BASE), fill=OFF + (int(al * .5),), width=2); names(d, win, q, al)
        ctext(d, 540, 580, sub, F("Medium", 28), OFF + (int(al * .85),)); return im
    return fr
def card(t, title):
    p = fade(t, 0, .3); im = SC.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * p))); d = ImageDraw.Draw(im); al = int(255 * p)
    ctext(d, 540, 580, title, F("Medium", 28), OFF + (int(al * .85),)); return im, d, al
def mix(c, e, q): return tuple(int(c[k] + (e[k] - c[k]) * q) for k in range(3))
def house(d, cx, by, w, g, col, al, lw=8):   # line-drawn house that draws itself, g 0..1
    h = w * .62; P = [(cx - w / 2, by), (cx - w / 2, by - h), (cx, by - h - w * .42), (cx + w / 2, by - h), (cx + w / 2, by), (cx - w / 2, by)]
    L = [math.dist(P[i], P[i + 1]) for i in range(5)]; left = sum(L) * g
    for i, l in enumerate(L):
        if left <= 0: break
        r = min(1, left / l); d.line((P[i], (P[i][0] + (P[i + 1][0] - P[i][0]) * r, P[i][1] + (P[i + 1][1] - P[i][1]) * r)), fill=col + (al,), width=lw); left -= l
    if g >= 1: d.rectangle((cx - w * .1, by - h * .6, cx + w * .1, by), outline=col + (al,), width=lw)
def plotline(d, cx, by, w, col, al):   # dashed empty plot in perspective
    P = [(cx - w / 2, by), (cx - w * .34, by - w * .34), (cx + w * .34, by - w * .34), (cx + w / 2, by)]
    for i in range(4):
        a, b = P[i], P[(i + 1) % 4]
        for s in range(0, 14, 2): d.line((a[0] + (b[0] - a[0]) * s / 14, a[1] + (b[1] - a[1]) * s / 14, a[0] + (b[0] - a[0]) * (s + 1) / 14, a[1] + (b[1] - a[1]) * (s + 1) / 14), fill=col + (al,), width=6)
def flatblock(d, cx, by, w, h, g, col, al, lit=0):
    y = by - h * g; d.rectangle((cx - w / 2, y, cx + w / 2, by), fill=mix((70, 74, 78), col, .35 + .65 * lit) + (al,)); yy = by - 44
    while yy > y + 10:
        for k in range(4): d.rectangle((cx - w / 2 + 22 + k * (w - 34) / 4, yy, cx - w / 2 + 22 + k * (w - 34) / 4 + 32, yy + 24), fill=(17, 19, 21, int(al * .8)))
        yy -= 52
def tick(d, x, y, s, g, col, al):
    P = [(x - s * .5, y), (x - s * .12, y + s * .36), (x + s * .55, y - s * .42)]
    if g > 0:
        r = min(1, g / .4); d.line((P[0], (P[0][0] + (P[1][0] - P[0][0]) * r, P[0][1] + (P[1][1] - P[0][1]) * r)), fill=col + (al,), width=int(s * .2))
    if g > .4:
        r = (g - .4) / .6; d.line((P[1], (P[1][0] + (P[2][0] - P[1][0]) * r, P[1][1] + (P[2][1] - P[1][1]) * r)), fill=col + (al,), width=int(s * .2))
def rent(ta, tz):
    def fr(t):
        im, d, al = card(t, "Har mahine ka rent"); q = fade(t, ta, .25); z = fade(t, tz, .25)
        plotline(d, X[0], BASE - 20, 340, OFF, al); flatblock(d, X[1], BASE, 250, 380, ease((t - .1) / .7), A, al, q)
        if z > 0: ctext(d, X[0], 800 - 40 * (1 - z), "₹0", F("Black", 190), OFF + (int(255 * z),))
        if q > 0: ctext(d, X[1], 690, "RENT", F("Black", 64), A + (int(255 * q),))
        d.line((90, BASE, 990, BASE), fill=OFF + (int(al * .5),), width=2); names(d, 1, q, al); return im
    return fr
def loan(ta):
    def fr(t):
        im, d, al = card(t, "Property value ka kitna loan"); q = fade(t, ta, .25); g = ease((t - .2) / 1.0)
        for i, (n, v, lo, lab) in enumerate((("FLAT", .90, .90, "90% tak"), ("PLOT", .80, .70, "70 se 80%"))):
            y = 690 + i * 250; win = i == 0; c = mix(OFF, A, q) if win else OFF; f = F("Black", 52)
            if win and q > 0: d.rectangle((90, y - 4, 90 + (d.textlength(n, font=f) + 36) * q, y + 66), fill=A + (255,))
            d.text((108, y), n, font=f, fill=(INK if win and q > .6 else OFF) + (al,)); fl = F("Black", 58); d.text((990 - d.textlength(lab, font=fl), y - 4), lab, font=fl, fill=c + (al,))
            d.rounded_rectangle((90, y + 90, 990, y + 170), 14, fill=(60, 64, 68, al)); d.rounded_rectangle((90, y + 90, 90 + max(30, 900 * lo * g), y + 170), 14, fill=c + (al,))
            if v > lo and g > .99: d.rectangle((90 + 900 * lo, y + 90, 90 + 900 * v, y + 170), fill=mix((60, 64, 68), c, .4) + (al,))
        ctext(d, 540, 1225, "Bank aur loan size ke hisaab se badalta hai", F("Medium", 28), OFF + (int(al * .85),)); return im
    return fr
def tax(ta, tn):
    def fr(t):
        im, d, al = card(t, "Home loan vs plot loan"); q = fade(t, ta, .25); n = fade(t, tn, .3); g = ease((t - tn - .1) / 1.0)
        flatblock(d, X[1], BASE, 250, 330, ease((t - .1) / .6), A, al, q); plotline(d, X[0], BASE - 20, 340, OFF, al)
        if g > 0: house(d, X[0], BASE - 55, 210, g, OFF, int(al * .9), 7)
        if q > 0: ctext(d, X[1], 725, "TAX CHHOOT", F("Black", 46), A + (int(255 * q),)); tick(d, X[1], 700, 1, 0, A, al)
        if q > 0: tick(d, X[1], 690, 62, fade(t, ta, .4), A, 255)
        if n > 0: ctext(d, X[0], 690, "Pehle ghar,", F("Light", 46), OFF + (int(255 * n),)); ctext(d, X[0], 746, "phir chhoot", F("Black", 46), OFF + (int(255 * n),))
        d.line((90, BASE, 990, BASE), fill=OFF + (int(al * .5),), width=2); names(d, 1, q, al)
        return im
    return fr
def naksha(ta):   # a floor plan that draws itself
    Wl = [((240, 690), (840, 690)), ((840, 690), (840, 1180)), ((840, 1180), (240, 1180)), ((240, 1180), (240, 690)), ((540, 690), (540, 900)), ((240, 940), (430, 940)), ((540, 960), (840, 960)), ((540, 1040), (540, 1180))]
    R = [("BEDROOM", 390, 800), ("KITCHEN", 690, 800), ("POOJA", 390, 1040), ("AANGAN", 690, 1050)]
    def fr(t):
        im, d, al = card(t, "Building rules ke andar"); q = fade(t, ta, .25); c = mix(OFF, A, q)
        for i, (a, b) in enumerate(Wl):
            g = ease((t - .1 - i * .1) / .45)
            if g > 0: d.line((a, (a[0] + (b[0] - a[0]) * g, a[1] + (b[1] - a[1]) * g)), fill=c + (al,), width=10)
        for i, (n, x, y) in enumerate(R):
            r = fade(t, .5 + i * .12, .25); ctext(d, x, y, n, F("Medium", 30), OFF + (int(255 * r),))
        f = F("Black", 46); tw = d.textlength("PLOT", font=f)
        if q > 0: d.rectangle((540 - tw / 2 - 20, 1224, 540 - tw / 2 - 20 + (tw + 40) * q, 1294), fill=A + (255,)); ctext(d, 540, 1230, "PLOT", f, (INK if q > .6 else OFF) + (int(255 * q),))
        return im
    return fr
def topscrim():
    s = blank(); d = ImageDraw.Draw(s)
    for y in range(820): d.line((0, y, W, y), fill=(0, 0, 0, int(185 * (1 - y / 820) ** 1.1)))
    return s
TS = topscrim()
def score(t):   # final scoreboard on the face
    im = TS.copy(); p = fade(t, .1, .35); d = ImageDraw.Draw(im); al = int(255 * p)
    for i, (x, v, ta) in enumerate(((80, "3", .7), (560, "2", 1.3))):
        n = ("FLAT", "PLOT")[i]; q = fade(t, ta, .2); win = i == 0
        d.rounded_rectangle((x, 200, x + 440, 440), 24, fill=(A if win else CHAR) + (int((250 if win else 215) * p),))
        c = INK if win else OFF; d.text((x + 32, 222), n, font=F("Black", 46), fill=c + (al,)); d.text((x + 32, 272), v, font=F("Black", 140), fill=c + (int(255 * q),))
    d.text((80, 140), " ".join("SIRF IN 5 ROUNDS PAR"), font=F("Medium", 26), fill=OFF + (al,)); return im
def debate(t):
    im = TS.copy(); d = ImageDraw.Draw(im); f = F("Black", 76); x = 80
    for i, n in enumerate(("PLOT", "FLAT")):
        q = fade(t, .05 + i * .25, .3); tw = d.textlength(n, font=f)
        d.rectangle((x, 230, x + (tw + 40) * q, 345), fill=A + (255,))
        if q > .7: d.text((x + 20, 240), n, font=f, fill=INK + (255,))
        x += tw + 40
        if i == 0: d.text((x + 22, 240), "ya", font=F("Light", 76), fill=OFF + (int(255 * q),)); x += 22 + d.textlength("ya", font=F("Light", 76)) + 22
        else: d.text((x + 16, 232), "?", font=F("Black", 96), fill=OFF + (int(255 * q),))
    return im
def follow(t):
    im = dark_bg().crop((0, 0, W, 1120)).convert("RGBA"); d = ImageDraw.Draw(im); p = fade(t, .05, .4); f1 = F("Medium", 28)
    d.text((80, 230), " ".join("EVERY MORNING · 8:30 AM"), font=f1, fill=A + (int(255 * p),)); d.text((80, 300), "Follow", font=F("Light", 66), fill=OFF + (int(255 * p),))
    q = fade(t, .3, .4); f3 = F("Black", 66); w = d.textlength("@trueyards.in", font=f3); d.rectangle((66, 386, 66 + (w + 28) * q, 476), fill=A + (255,))
    if q > .6: d.text((80, 392), "@trueyards.in", font=f3, fill=INK + (255,))
    r = fade(t, .8, .4); a = int(255 * r); d.text((80, 545), " ".join("TOMORROW"), font=f1, fill=DIM + (a,)); d.text((80, 590), "Scam Alert #2", font=F("Black", 56), fill=OFF + (a,)); d.text((80, 668), "Ek flat, do maalik", font=F("Light", 48), fill=OFF + (a,))
    s = fade(t, 1.1, .3)
    if s > 0:
        on = t > 2.3; pl = 1 - .06 * max(0, 1 - abs(t - 2.3) / .12); bw, bh = int(360 * pl), int(92 * pl); tx = "Following" if on else "+ Follow"
        d.rounded_rectangle((80, 775, 80 + bw, 775 + bh), 46, fill=(A if on else OFF) + (int(255 * s),)); ft = F("Black", 40); d.text((80 + (bw - d.textlength(tx, font=ft)) / 2, 775 + (bh - 48) / 2), tx, font=ft, fill=CHAR + (int(255 * s),))
    return im
if __name__ == "__main__":
    L = json.load(open("lines.json")); AN = json.load(open("ans.json")); dur = {l[0]: l[3] - l[2] for l in L}; ta = {k: AN[str(k)] - L[k][2] for k in range(1, 6)}
    WD = json.load(open("words.json")); at = lambda w, k: next(x[1] for x in WD if x[0].lower().strip(".,?") == w and L[k][2] <= x[1] < L[k][3] and x[3] == "R") - L[k][2]
    seq("r1", bars((7, 2), ("7%", "2%"), "Daam har saal badhe, 8 cities, 2015 se (Housing.com)", 0, ta[1], 400), dur[1] + .2)
    seq("r2", rent(ta[2], at("zero", 2)), dur[2] + .2); seq("r3", loan(ta[3]), dur[3] + .2)
    seq("r4", tax(ta[4], at("ghar", 4)), dur[4] + .2); seq("r5", naksha(ta[5]), dur[5] + .2); seq("score", score, dur[6] + .2); seq("debate", debate, dur[7])
    write_mp4("follow", follow, dur[8] + .6); print("gfx ok")
